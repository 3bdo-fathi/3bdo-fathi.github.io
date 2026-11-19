#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
0x3bdo Blog - Autonomous Local Management Control Panel
A self-contained, lightweight, and modern Web GUI for managing Jekyll posts,
site data, images, builds, and GitHub deployments.
"""

import os
import re
import sys
import glob
import json
import yaml
import subprocess
from datetime import datetime
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 32 * 1024 * 1024  # 32MB max upload

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
POSTS_DIR = os.path.join(BASE_DIR, '_posts')
DATA_DIR = os.path.join(BASE_DIR, '_data')
IMAGES_DIR = os.path.join(BASE_DIR, 'assets', 'images', 'posts')

os.makedirs(POSTS_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(IMAGES_DIR, exist_ok=True)


def parse_post(file_path):
    """Safely extracts frontmatter dict and markdown content from a post file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        raw = f.read()

    filename = os.path.basename(file_path)
    frontmatter = {}
    body = raw

    if raw.startswith('---'):
        parts = raw.split('---', 2)
        if len(parts) >= 3:
            try:
                frontmatter = yaml.safe_load(parts[1]) or {}
                body = parts[2].lstrip('\r\n')
            except Exception as e:
                frontmatter = {'parse_error': str(e)}

    # Ensure title fallback
    if 'title' not in frontmatter:
        # derive from filename
        clean_name = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', filename)
        clean_name = clean_name.replace('.md', '').replace('-', ' ').title()
        frontmatter['title'] = clean_name

    lines = len(body.splitlines())
    words = len(body.split())

    return {
        'filename': filename,
        'path': file_path,
        'frontmatter': frontmatter,
        'body': body,
        'lines': lines,
        'words': words
    }


# ==============================================================================
# REST API ENDPOINTS
# ==============================================================================

@app.route('/api/stats', methods=['GET'])
def get_stats():
    files = glob.glob(os.path.join(POSTS_DIR, '*.md'))
    total_posts = len(files)
    total_words = 0
    categories = {}
    series_map = {}

    for f in files:
        parsed = parse_post(f)
        total_words += parsed['words']
        fm = parsed['frontmatter']

        # Categories
        cats = fm.get('categories', [])
        if isinstance(cats, list):
            for c in cats:
                categories[c] = categories.get(c, 0) + 1
        elif isinstance(cats, str):
            categories[cats] = categories.get(cats, 0) + 1

        # Series
        ser = fm.get('series')
        if ser:
            series_map[ser] = series_map.get(ser, 0) + 1

    # Git status
    try:
        git_res = subprocess.run(['git', 'status', '-s'], cwd=BASE_DIR, capture_output=True, text=True)
        git_dirty = bool(git_res.stdout.strip())
        modified_count = len(git_res.stdout.strip().splitlines()) if git_dirty else 0
    except Exception:
        git_dirty = False
        modified_count = 0

    return jsonify({
        'total_posts': total_posts,
        'total_words': total_words,
        'categories_count': len(categories),
        'series_count': len(series_map),
        'top_categories': sorted(categories.items(), key=lambda x: x[1], reverse=True)[:6],
        'top_series': sorted(series_map.items(), key=lambda x: x[1], reverse=True)[:6],
        'git_dirty': git_dirty,
        'modified_count': modified_count
    })


@app.route('/api/posts', methods=['GET'])
def get_posts():
    files = sorted(glob.glob(os.path.join(POSTS_DIR, '*.md')), reverse=True)
    results = []
    for f in files:
        p = parse_post(f)
        fm = p['frontmatter']
        results.append({
            'filename': p['filename'],
            'title': fm.get('title', p['filename']),
            'date': str(fm.get('date', '')),
            'categories': fm.get('categories', []),
            'series': fm.get('series', ''),
            'tags': fm.get('tags', []),
            'words': p['words'],
            'lines': p['lines']
        })
    return jsonify(results)


@app.route('/api/post/<path:filename>', methods=['GET'])
def get_single_post(filename):
    file_path = os.path.join(POSTS_DIR, os.path.basename(filename))
    if not os.path.exists(file_path):
        return jsonify({'error': 'Post file not found'}), 404

    parsed = parse_post(file_path)
    return jsonify(parsed)


@app.route('/api/post/save', methods=['POST'])
def save_post():
    data = request.json or {}
    old_filename = data.get('old_filename')
    title = data.get('title', '').strip()
    date_str = data.get('date', '').strip()
    categories = data.get('categories', [])
    tags = data.get('tags', [])
    series = data.get('series', '').strip()
    description = data.get('description', '').strip()
    image_path = data.get('image_path', '').strip()
    image_alt = data.get('image_alt', '').strip()
    toc = data.get('toc', True)
    mermaid = data.get('mermaid', True)
    body = data.get('body', '').strip()

    if not title:
        return jsonify({'error': 'Title is strictly required'}), 400

    # Auto-generate date if empty
    if not date_str:
        now = datetime.now()
        date_str = now.strftime('%Y-%m-%d %H:%M:%S +0300')

    # Parse date component for filename prefix YYYY-MM-DD
    date_match = re.match(r'^(\d{4}-\d{2}-\d{2})', date_str)
    date_prefix = date_match.group(1) if date_match else datetime.now().strftime('%Y-%m-%d')

    # Determine slug and filename
    if old_filename:
        target_filename = os.path.basename(old_filename)
    else:
        clean_slug = re.sub(r'[^a-zA-Z0-9]+', '-', title.lower()).strip('-')
        target_filename = f"{date_prefix}-{clean_slug}.md"

    # Construct Frontmatter
    fm_dict = {
        'mermaid': mermaid,
        'title': title,
        'date': date_str,
        'categories': categories if isinstance(categories, list) else [c.strip() for c in categories.split(',') if c.strip()],
        'tags': tags if isinstance(tags, list) else [t.strip() for t in tags.split(',') if t.strip()],
        'description': description
    }

    if image_path:
        fm_dict['image'] = {
            'path': image_path,
            'alt': image_alt or title
        }

    if series:
        fm_dict['series'] = series

    fm_dict['toc'] = toc
    fm_dict['schema'] = {
        'type': 'Article',
        'author': 'Abdulrahman M. Fathi'
    }

    # Format file content
    fm_yaml = yaml.dump(fm_dict, sort_keys=False, allow_unicode=True, default_flow_style=False)
    file_content = f"---\n{fm_yaml}---\n\n{body}\n"

    target_path = os.path.join(POSTS_DIR, target_filename)
    with open(target_path, 'w', encoding='utf-8') as f:
        f.write(file_content)

    return jsonify({
        'success': True,
        'filename': target_filename,
        'message': f"Post '{target_filename}' successfully saved."
    })


@app.route('/api/post/delete', methods=['POST'])
def delete_post():
    data = request.json or {}
    filename = os.path.basename(data.get('filename', ''))
    target_path = os.path.join(POSTS_DIR, filename)

    if not os.path.exists(target_path):
        return jsonify({'error': 'Target file does not exist'}), 404

    os.remove(target_path)
    return jsonify({'success': True, 'message': f"Post '{filename}' deleted."})


@app.route('/api/supporters', methods=['GET'])
def get_supporters():
    file_path = os.path.join(DATA_DIR, 'supporters.yml')
    if not os.path.exists(file_path):
        return jsonify([])
    with open(file_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f) or []
    return jsonify(data)


@app.route('/api/supporters', methods=['POST'])
def save_supporters():
    data = request.json
    if not isinstance(data, list):
        return jsonify({'error': 'Data must be a list of supporters'}), 400

    file_path = os.path.join(DATA_DIR, 'supporters.yml')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write("# ==============================================================================\n")
        f.write("# Blog Supporters & Wall of Honor Directory\n")
        f.write("# ==============================================================================\n\n")
        yaml.dump(data, f, sort_keys=False, allow_unicode=True, default_flow_style=False)

    return jsonify({'success': True, 'message': 'Supporters data updated.'})


@app.route('/api/contributors', methods=['GET'])
def get_contributors():
    file_path = os.path.join(DATA_DIR, 'contributors.yml')
    if not os.path.exists(file_path):
        return jsonify([])
    with open(file_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f) or []
    return jsonify(data)


@app.route('/api/contributors', methods=['POST'])
def save_contributors():
    data = request.json
    if not isinstance(data, list):
        return jsonify({'error': 'Data must be a list of contributors'}), 400

    file_path = os.path.join(DATA_DIR, 'contributors.yml')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write("# ==============================================================================\n")
        f.write("# Technical & Knowledge Contributors Directory\n")
        f.write("# ==============================================================================\n\n")
        yaml.dump(data, f, sort_keys=False, allow_unicode=True, default_flow_style=False)

    return jsonify({'success': True, 'message': 'Contributors data updated.'})


@app.route('/api/git/status', methods=['GET'])
def git_status():
    try:
        proc = subprocess.run(['git', 'status', '-s'], cwd=BASE_DIR, capture_output=True, text=True)
        branch_proc = subprocess.run(['git', 'branch', '--show-current'], cwd=BASE_DIR, capture_output=True, text=True)
        ahead_proc = subprocess.run(['git', 'rev-list', '--count', '@{u}..HEAD'], cwd=BASE_DIR, capture_output=True, text=True)
        ahead_count = ahead_proc.stdout.strip() if ahead_proc.returncode == 0 else '0'

        return jsonify({
            'branch': branch_proc.stdout.strip() or 'main',
            'output': proc.stdout.strip() or 'Working tree is clean.',
            'ahead': ahead_count,
            'dirty': bool(proc.stdout.strip())
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/git/build', methods=['POST'])
def git_build():
    try:
        proc = subprocess.run(['bundle', 'exec', 'jekyll', 'build'], cwd=BASE_DIR, capture_output=True, text=True, timeout=90)
        return jsonify({
            'success': proc.returncode == 0,
            'output': (proc.stdout + '\n' + proc.stderr).strip()
        })
    except Exception as e:
        return jsonify({'success': False, 'output': str(e)}), 500


@app.route('/api/git/push', methods=['POST'])
def git_push():
    commit_msg = (request.json or {}).get('message', '').strip()
    if not commit_msg:
        commit_msg = f"content: update blog posts and data ({datetime.now().strftime('%Y-%m-%d %H:%M')})"

    try:
        # 1. Add changes
        subprocess.run(['git', 'add', '-A'], cwd=BASE_DIR, check=True)
        # 2. Commit
        commit_proc = subprocess.run(['git', 'commit', '-m', commit_msg], cwd=BASE_DIR, capture_output=True, text=True)
        # 3. Push
        push_proc = subprocess.run(['git', 'push', 'origin', 'main'], cwd=BASE_DIR, capture_output=True, text=True, timeout=60)

        return jsonify({
            'success': push_proc.returncode == 0,
            'commit_output': commit_proc.stdout.strip() or commit_proc.stderr.strip(),
            'push_output': push_proc.stdout.strip() or push_proc.stderr.strip()
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/upload', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['image']
    if not file.filename:
        return jsonify({'error': 'Filename is empty'}), 400

    clean_filename = re.sub(r'[^a-zA-Z0-9_.-]+', '_', file.filename.lower())
    target_path = os.path.join(IMAGES_DIR, clean_filename)
    file.save(target_path)

    relative_web_path = f"/assets/images/posts/{clean_filename}"
    return jsonify({
        'success': True,
        'path': relative_web_path,
        'filename': clean_filename,
        'message': 'Image uploaded successfully.'
    })


# ==============================================================================
# DASHBOARD HTML TEMPLATE
# ==============================================================================

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ar" dir="rtl" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>0x3bdo Blog | لوحة التحكم والإدارة</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;850&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <style>
    :root {
      --bg-base: #070a11;
      --bg-card: #0d121f;
      --bg-card-hover: #131a2b;
      --border-color: rgba(255, 255, 255, 0.08);
      --text-main: #f1f5f9;
      --text-muted: #94a3b8;
      --accent: #38bdf8;
      --accent-purple: #c084fc;
      --accent-green: #4ade80;
      --accent-red: #f87171;
      --sidebar-w: 240px;
    }

    [data-theme="light"] {
      --bg-base: #f8fafc;
      --bg-card: #ffffff;
      --bg-card-hover: #f1f5f9;
      --border-color: #e2e8f0;
      --text-main: #0f172a;
      --text-muted: #64748b;
      --accent: #0284c7;
      --accent-purple: #9333ea;
      --accent-green: #16a34a;
      --accent-red: #dc2626;
    }

    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: 'Cairo', system-ui, sans-serif;
      background: var(--bg-base);
      color: var(--text-main);
      display: flex;
      height: 100vh;
      overflow: hidden;
    }

    /* ── Sidebar ── */
    #sidebar {
      width: var(--sidebar-w);
      background: var(--bg-card);
      border-left: 1px solid var(--border-color);
      display: flex;
      flex-direction: column;
      flex-shrink: 0;
      padding: 1.25rem 0.85rem;
    }

    .brand-title {
      font-size: 1.15rem;
      font-weight: 850;
      color: var(--accent);
      margin-bottom: 0.25rem;
      letter-spacing: -0.01em;
    }

    .brand-sub {
      font-size: 0.76rem;
      color: var(--text-muted);
      margin-bottom: 1.75rem;
    }

    .nav-btn {
      display: flex;
      align-items: center;
      gap: 0.65rem;
      width: 100%;
      padding: 0.65rem 0.85rem;
      margin-bottom: 0.35rem;
      border-radius: 7px;
      font-size: 0.86rem;
      font-weight: 700;
      color: var(--text-muted);
      background: transparent;
      border: 1px solid transparent;
      cursor: pointer;
      text-align: right;
      transition: all 0.15s ease;
    }

    .nav-btn:hover {
      background: var(--bg-card-hover);
      color: var(--text-main);
    }

    .nav-btn.active {
      background: rgba(56, 189, 248, 0.12);
      border-color: rgba(56, 189, 248, 0.25);
      color: var(--accent);
    }

    .sidebar-footer {
      margin-top: auto;
      padding-top: 1rem;
      border-top: 1px solid var(--border-color);
    }

    .theme-toggle-btn {
      width: 100%;
      padding: 0.55rem;
      border-radius: 6px;
      font-size: 0.78rem;
      font-weight: 700;
      background: var(--bg-card-hover);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      cursor: pointer;
    }

    /* ── Main Content Area ── */
    #main-content {
      flex: 1;
      display: flex;
      flex-direction: column;
      overflow-y: auto;
      padding: 1.5rem 2rem;
    }

    .top-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 1.5rem;
      padding-bottom: 1rem;
      border-bottom: 1px solid var(--border-color);
    }

    .page-title {
      font-size: 1.45rem;
      font-weight: 850;
      margin: 0;
    }

    /* ── Cards Grid ── */
    .stats-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 1rem;
      margin-bottom: 1.5rem;
    }

    .stat-card {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 1.15rem 1.25rem;
    }

    .stat-label {
      font-size: 0.76rem;
      color: var(--text-muted);
      font-weight: 700;
      margin-bottom: 0.35rem;
    }

    .stat-val {
      font-size: 1.85rem;
      font-weight: 850;
      color: var(--accent);
      font-family: 'JetBrains Mono', monospace;
    }

    /* ── Action Buttons & Badges ── */
    .btn-primary {
      background: #78206c;
      border: 1px solid #78206c;
      color: #ffffff;
      padding: 0.55rem 1.25rem;
      border-radius: 6px;
      font-size: 0.84rem;
      font-weight: 750;
      cursor: pointer;
      transition: all 0.15s ease;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }

    .btn-primary:hover {
      background: #932884;
    }

    .btn-secondary {
      background: transparent;
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 0.55rem 1.15rem;
      border-radius: 6px;
      font-size: 0.84rem;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-danger {
      background: rgba(239, 68, 68, 0.12);
      border: 1px solid rgba(239, 68, 68, 0.3);
      color: var(--accent-red);
      padding: 0.35rem 0.75rem;
      border-radius: 5px;
      font-size: 0.78rem;
      font-weight: 700;
      cursor: pointer;
    }

    /* ── Search Bar & Filter ── */
    .search-input {
      width: 100%;
      max-width: 380px;
      padding: 0.55rem 0.95rem;
      border-radius: 7px;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      font-size: 0.86rem;
      font-family: inherit;
      outline: none;
    }

    .search-input:focus {
      border-color: var(--accent);
    }

    /* ── Table & Post List ── */
    .data-table-card {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      overflow: hidden;
      margin-bottom: 2rem;
    }

    .data-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.86rem;
      text-align: right;
    }

    .data-table th {
      padding: 0.75rem 1rem;
      background: var(--bg-card-hover);
      color: var(--text-muted);
      font-weight: 750;
      font-size: 0.76rem;
      border-bottom: 1px solid var(--border-color);
    }

    .data-table td {
      padding: 0.75rem 1rem;
      border-bottom: 1px solid var(--border-color);
    }

    .data-table tr:hover td {
      background: var(--bg-card-hover);
    }

    .badge-tag {
      display: inline-block;
      font-size: 0.68rem;
      font-weight: 700;
      padding: 0.1rem 0.45rem;
      border-radius: 4px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--border-color);
      color: var(--text-muted);
      margin-left: 0.25rem;
    }

    /* ── Editor Form ── */
    .form-group {
      margin-bottom: 1rem;
    }

    .form-label {
      display: block;
      font-size: 0.8rem;
      font-weight: 750;
      margin-bottom: 0.35rem;
      color: var(--text-muted);
    }

    .form-control {
      width: 100%;
      padding: 0.65rem 0.85rem;
      border-radius: 7px;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      font-size: 0.88rem;
      font-family: inherit;
      outline: none;
    }

    .form-control:focus {
      border-color: var(--accent);
    }

    .editor-layout {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 1.25rem;
      height: 520px;
      margin-bottom: 1.5rem;
    }

    .markdown-textarea {
      width: 100%;
      height: 100%;
      padding: 0.85rem;
      border-radius: 8px;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.86rem;
      line-height: 1.6;
      resize: none;
      direction: ltr;
      text-align: left;
    }

    .markdown-preview {
      width: 100%;
      height: 100%;
      padding: 1rem 1.25rem;
      border-radius: 8px;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      overflow-y: auto;
      font-size: 0.9rem;
      line-height: 1.65;
    }

    /* ── Terminal / Console Box ── */
    .console-box {
      background: #020408;
      border: 1px solid rgba(56, 189, 248, 0.25);
      border-radius: 8px;
      padding: 1rem;
      color: #38bdf8;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.82rem;
      min-height: 140px;
      max-height: 320px;
      overflow-y: auto;
      direction: ltr;
      text-align: left;
      white-space: pre-wrap;
    }

    .tab-section {
      display: none;
    }

    .tab-section.active {
      display: block;
    }
  </style>
</head>
<body>

  <!-- ── Sidebar ── -->
  <aside id="sidebar">
    <div class="brand-title">0x3bdo Control Panel</div>
    <div class="brand-sub">نظام الإدارة والتحكم الذاتي للمدونة</div>

    <button type="button" class="nav-btn active" onclick="switchTab('overview')">
      <span>• الإحصائيات ونظرة عامة</span>
    </button>
    <button type="button" class="nav-btn" onclick="switchTab('posts')">
      <span>• جميع المقالات (112)</span>
    </button>
    <button type="button" class="nav-btn" onclick="openNewPost()">
      <span>+ كتابة مقال جديد</span>
    </button>
    <button type="button" class="nav-btn" onclick="switchTab('supporters')">
      <span>• الداعمون ولوحة الشرف</span>
    </button>
    <button type="button" class="nav-btn" onclick="switchTab('contributors')">
      <span>• الباحثون والمساهمون</span>
    </button>
    <button type="button" class="nav-btn" onclick="switchTab('deploy')">
      <span>• البناء والنشر على GitHub</span>
    </button>

    <div class="sidebar-footer">
      <button type="button" class="theme-toggle-btn" onclick="toggleTheme()">تبديل الوضع (Dark / Light)</button>
    </div>
  </aside>

  <!-- ── Main Screen ── -->
  <main id="main-content">

    <!-- ── 1. Tab: Overview ── -->
    <section id="tab-overview" class="tab-section active">
      <div class="top-header">
        <div>
          <h1 class="page-title">نظرة عامة على محتوى المدونة</h1>
          <p style="font-size: 0.84rem; color: var(--text-muted); margin: 0.25rem 0 0 0;">إحصائيات المقالات، توزيع التصنيفات والسلاسل، وحالة المستودع.</p>
        </div>
        <button type="button" class="btn-primary" onclick="openNewPost()">كتابة مقال جديد</button>
      </div>

      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-label">إجمالي المقالات المنشورة</div>
          <div class="stat-val" id="stat-total-posts">--</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">إجمالي الكلمات الفنية</div>
          <div class="stat-val" id="stat-total-words">--</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">التصنيفات النشطة</div>
          <div class="stat-val" id="stat-total-categories">--</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">السلاسل التعليمية (Series)</div>
          <div class="stat-val" id="stat-total-series">--</div>
        </div>
      </div>

      <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; margin-bottom: 2rem;">
        <div class="stat-card">
          <h3 style="font-size: 0.95rem; font-weight: 850; margin: 0 0 0.85rem 0;">أعلى السلاسل التعليمية كثافة</h3>
          <div id="overview-top-series"></div>
        </div>
        <div class="stat-card">
          <h3 style="font-size: 0.95rem; font-weight: 850; margin: 0 0 0.85rem 0;">أبرز التصنيفات البرمجية</h3>
          <div id="overview-top-cats"></div>
        </div>
      </div>
    </section>

    <!-- ── 2. Tab: Posts List ── -->
    <section id="tab-posts" class="tab-section">
      <div class="top-header">
        <div>
          <h1 class="page-title">إدارة وتعديل المقالات</h1>
          <p style="font-size: 0.84rem; color: var(--text-muted); margin: 0.25rem 0 0 0;">استعراض والبحث الفوري في كافة المقالات المنشورة وتعديلها بنقرة واحدة.</p>
        </div>
        <div style="display: flex; gap: 0.75rem;">
          <input type="text" id="posts-search" class="search-input" placeholder="ابحث بالعنوان، السلسلة، أو الوسم..." oninput="filterPosts()">
          <button type="button" class="btn-primary" onclick="openNewPost()">مقال جديد</button>
        </div>
      </div>

      <div class="data-table-card">
        <table class="data-table">
          <thead>
            <tr>
              <th style="width: 45%;">عنوان المقال</th>
              <th>السلسلة</th>
              <th>التاريخ</th>
              <th>الكلمات</th>
              <th style="text-align: center;">الإجراءات</th>
            </tr>
          </thead>
          <tbody id="posts-tbody">
            <tr><td colspan="5" style="text-align: center; color: var(--text-muted);">جاري تحميل المقالات...</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- ── 3. Tab: Editor (Create / Edit Post) ── -->
    <section id="tab-editor" class="tab-section">
      <div class="top-header">
        <div>
          <h1 class="page-title" id="editor-heading">كتابة مقال جديد</h1>
          <p style="font-size: 0.84rem; color: var(--text-muted); margin: 0.25rem 0 0 0;">المحرر المتكامل مع المعاينة الفورية ودعم الـ Frontmatter التلقائي.</p>
        </div>
        <div style="display: flex; gap: 0.75rem;">
          <button type="button" class="btn-secondary" onclick="switchTab('posts')">إلغاء والعودة</button>
          <button type="button" class="btn-primary" onclick="saveCurrentPost()">حفظ المقال</button>
        </div>
      </div>

      <input type="hidden" id="edit-old-filename" value="">

      <div style="display: grid; grid-template-columns: 2fr 1fr; gap: 1rem; margin-bottom: 1rem;">
        <div class="form-group">
          <label class="form-label">عنوان المقال (Title) *</label>
          <input type="text" id="edit-title" class="form-control" placeholder="مثال: Advanced Active Directory Attacks..." required>
        </div>
        <div class="form-group">
          <label class="form-label">السلسلة (Series)</label>
          <input type="text" id="edit-series" class="form-control" placeholder="مثال: Hack The Box Academy">
        </div>
      </div>

      <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1rem; margin-bottom: 1rem;">
        <div class="form-group">
          <label class="form-label">التصنيفات (Categories - مفصولة بفاصلة)</label>
          <input type="text" id="edit-categories" class="form-control" placeholder="Cyber Security, Active Directory">
        </div>
        <div class="form-group">
          <label class="form-label">الوسوم (Tags - مفصولة بفاصلة)</label>
          <input type="text" id="edit-tags" class="form-control" placeholder="kerberoasting, ldap, bloodhound">
        </div>
        <div class="form-group">
          <label class="form-label">صورة الغلاف (Cover Image Path)</label>
          <div style="display: flex; gap: 0.45rem;">
            <input type="text" id="edit-image-path" class="form-control" placeholder="/assets/images/posts/cover.png">
            <label class="btn-secondary" style="cursor: pointer; padding: 0.55rem 0.85rem; font-size: 0.78rem;">
              رفع
              <input type="file" id="image-file-input" style="display: none;" onchange="uploadImage(this)">
            </label>
          </div>
        </div>
      </div>

      <div class="form-group">
        <label class="form-label">الوصف المختصر (Description)</label>
        <textarea id="edit-description" class="form-control" rows="2" placeholder="نبذة تعريفية سريعة عن المقال للظهور في محركات البحث وبطاقات العرض..."></textarea>
      </div>

      <div class="editor-layout">
        <div>
          <label class="form-label">محتوى المقال (Markdown)</label>
          <textarea id="edit-body" class="markdown-textarea" placeholder="اكتب محتوى المقال هنا بتنسيق Markdown..." oninput="updateLivePreview()"></textarea>
        </div>
        <div>
          <label class="form-label">معاينة فورية (Live HTML Preview)</label>
          <div id="live-preview" class="markdown-preview"></div>
        </div>
      </div>
    </section>

    <!-- ── 4. Tab: Supporters Management ── -->
    <section id="tab-supporters" class="tab-section">
      <div class="top-header">
        <div>
          <h1 class="page-title">إدارة لوحة الشرف والداعمين</h1>
          <p style="font-size: 0.84rem; color: var(--text-muted); margin: 0.25rem 0 0 0;">إضافة أو تعديل أسماء الداعمين ورسائلهم ودعواتهم في صفحة Thanks.</p>
        </div>
        <button type="button" class="btn-primary" onclick="addNewSupporterPrompt()">إضافة داعم جديد</button>
      </div>

      <div id="supporters-list-container" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1rem;">
        <!-- Supporters injected via JS -->
      </div>
    </section>

    <!-- ── 5. Tab: Contributors Management ── -->
    <section id="tab-contributors" class="tab-section">
      <div class="top-header">
        <div>
          <h1 class="page-title">إدارة الباحثين والمساهمين التقنيين</h1>
          <p style="font-size: 0.84rem; color: var(--text-muted); margin: 0.25rem 0 0 0;">التحكم في قائمة الباحثين المميزين وبطاقات Spotlight الشهرية في صفحة Thanks.</p>
        </div>
        <button type="button" class="btn-primary" onclick="addNewContributorPrompt()">إضافة مساهم جديد</button>
      </div>

      <div id="contributors-list-container" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 1rem;">
        <!-- Contributors injected via JS -->
      </div>
    </section>

    <!-- ── 6. Tab: Build & Deploy ── -->
    <section id="tab-deploy" class="tab-section">
      <div class="top-header">
        <div>
          <h1 class="page-title">البناء والنشر التلقائي على GitHub</h1>
          <p style="font-size: 0.84rem; color: var(--text-muted); margin: 0.25rem 0 0 0;">فحص حالة المستودع، اختبار التجميع، ورفع التعديلات بنقرة زر واحدة.</p>
        </div>
      </div>

      <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; margin-bottom: 1.5rem;">
        <div class="stat-card">
          <h3 style="font-size: 0.95rem; font-weight: 850; margin: 0 0 0.85rem 0;">اختبار بناء الموقع محلياً (Jekyll Build)</h3>
          <p style="font-size: 0.82rem; color: var(--text-muted); margin-bottom: 1rem;">يقوم بتشغيل `bundle exec jekyll build` للتحقق من عدم وجود أي خطأ أو تعارض في الصفحات.</p>
          <button type="button" class="btn-secondary" id="run-build-btn" onclick="runJekyllBuild()">بدء فحص البناء</button>
        </div>

        <div class="stat-card">
          <h3 style="font-size: 0.95rem; font-weight: 850; margin: 0 0 0.85rem 0;">الرفع المباشر إلى GitHub (One-Click Deploy)</h3>
          <p style="font-size: 0.82rem; color: var(--text-muted); margin-bottom: 1rem;">يقوم بعمل `git add` و `git commit` و `git push origin main` مباشرة إلى خوادم GitHub.</p>
          <div style="display: flex; gap: 0.5rem;">
            <input type="text" id="git-commit-msg" class="form-control" placeholder="رسالة التحديث (اختياري)...">
            <button type="button" class="btn-primary" id="run-push-btn" onclick="runGitPush()">رفع الآن</button>
          </div>
        </div>
      </div>

      <div class="stat-card">
        <h3 style="font-size: 0.9rem; font-weight: 850; margin: 0 0 0.65rem 0;">سجل العمليات والأوامر (Console Output):</h3>
        <div id="deploy-console" class="console-box">Ready. Press Build or Deploy to start.</div>
      </div>
    </section>

  </main>

  <script>
    let allPostsData = [];
    let currentSupporters = [];
    let currentContributors = [];

    // ── Theme Switcher ──
    function toggleTheme() {
      const current = document.documentElement.getAttribute('data-theme');
      const next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem('dashboard-theme', next);
    }
    const savedTheme = localStorage.getItem('dashboard-theme') || 'dark';
    document.documentElement.setAttribute('data-theme', savedTheme);

    // ── Tab Navigation ──
    function switchTab(tabId) {
      document.querySelectorAll('.tab-section').forEach(el => el.classList.remove('active'));
      document.querySelectorAll('.nav-btn').forEach(el => el.classList.remove('active'));

      const targetSection = document.getElementById('tab-' + tabId);
      if (targetSection) targetSection.classList.add('active');

      const activeNav = Array.from(document.querySelectorAll('.nav-btn')).find(b => b.getAttribute('onclick').includes(tabId));
      if (activeNav) activeNav.classList.add('active');

      if (tabId === 'overview') loadStats();
      if (tabId === 'posts') loadPosts();
      if (tabId === 'supporters') loadSupporters();
      if (tabId === 'contributors') loadContributors();
      if (tabId === 'deploy') checkGitStatus();
    }

    // ── Load Overview Stats ──
    function loadStats() {
      fetch('/api/stats')
        .then(res => res.json())
        .then(data => {
          document.getElementById('stat-total-posts').textContent = data.total_posts || 0;
          document.getElementById('stat-total-words').textContent = (data.total_words || 0).toLocaleString();
          document.getElementById('stat-total-categories').textContent = data.categories_count || 0;
          document.getElementById('stat-total-series').textContent = data.series_count || 0;

          // Render top series
          const seriesBox = document.getElementById('overview-top-series');
          seriesBox.innerHTML = data.top_series.map(([s, count]) => `
            <div style="display: flex; justify-content: space-between; font-size: 0.82rem; padding: 0.35rem 0; border-bottom: 1px solid var(--border-color);">
              <span>${s}</span>
              <strong style="color: var(--accent);">${count} مقال</strong>
            </div>
          `).join('');

          // Render top categories
          const catBox = document.getElementById('overview-top-cats');
          catBox.innerHTML = data.top_categories.map(([c, count]) => `
            <div style="display: flex; justify-content: space-between; font-size: 0.82rem; padding: 0.35rem 0; border-bottom: 1px solid var(--border-color);">
              <span>${c}</span>
              <strong style="color: var(--accent-purple);">${count} مقال</strong>
            </div>
          `).join('');
        });
    }

    // ── Load Posts Table ──
    function loadPosts() {
      fetch('/api/posts')
        .then(res => res.json())
        .then(posts => {
          allPostsData = posts;
          renderPostsTable(posts);
        });
    }

    function renderPostsTable(posts) {
      const tbody = document.getElementById('posts-tbody');
      if (!posts || posts.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: var(--text-muted); padding: 2rem;">لا توجد مقالات مطابقة.</td></tr>';
        return;
      }

      tbody.innerHTML = posts.map(p => `
        <tr>
          <td>
            <div style="font-weight: 750; font-size: 0.9rem; cursor: pointer; color: var(--text-main);" onclick="editPost('${p.filename}')">
              ${p.title}
            </div>
            <div style="font-size: 0.74rem; color: var(--text-muted); font-family: monospace; margin-top: 0.15rem;">${p.filename}</div>
          </td>
          <td>
            <span class="badge-tag">${p.series || 'مقال منفرد'}</span>
          </td>
          <td style="font-size: 0.78rem; color: var(--text-muted);">${(p.date || '').slice(0, 10)}</td>
          <td style="font-size: 0.8rem; font-family: monospace;">${p.words.toLocaleString()} كلمة</td>
          <td style="text-align: center;">
            <button type="button" class="btn-secondary" style="padding: 0.3rem 0.65rem; font-size: 0.76rem;" onclick="editPost('${p.filename}')">تعديل</button>
            <button type="button" class="btn-danger" style="margin-right: 0.3rem;" onclick="deletePost('${p.filename}')">حذف</button>
          </td>
        </tr>
      `).join('');
    }

    function filterPosts() {
      const q = document.getElementById('posts-search').value.toLowerCase().trim();
      if (!q) {
        renderPostsTable(allPostsData);
        return;
      }
      const filtered = allPostsData.filter(p =>
        p.title.toLowerCase().includes(q) ||
        p.filename.toLowerCase().includes(q) ||
        (p.series && p.series.toLowerCase().includes(q)) ||
        (p.tags && p.tags.some(t => t.toLowerCase().includes(q)))
      );
      renderPostsTable(filtered);
    }

    // ── Open Editor for New Post ──
    function openNewPost() {
      document.getElementById('editor-heading').textContent = 'كتابة مقال جديد';
      document.getElementById('edit-old-filename').value = '';
      document.getElementById('edit-title').value = '';
      document.getElementById('edit-series').value = '';
      document.getElementById('edit-categories').value = 'Cyber Security';
      document.getElementById('edit-tags').value = '';
      document.getElementById('edit-image-path').value = '';
      document.getElementById('edit-description').value = '';
      document.getElementById('edit-body').value = '# Introduction\\n\\nWrite your technical article here...';
      updateLivePreview();
      switchTab('editor');
    }

    // ── Edit Existing Post ──
    function editPost(filename) {
      fetch('/api/post/' + filename)
        .then(res => res.json())
        .then(p => {
          document.getElementById('editor-heading').textContent = 'تعديل مقال: ' + p.filename;
          document.getElementById('edit-old-filename').value = p.filename;
          const fm = p.frontmatter || {};
          document.getElementById('edit-title').value = fm.title || '';
          document.getElementById('edit-series').value = fm.series || '';
          document.getElementById('edit-categories').value = Array.isArray(fm.categories) ? fm.categories.join(', ') : (fm.categories || '');
          document.getElementById('edit-tags').value = Array.isArray(fm.tags) ? fm.tags.join(', ') : (fm.tags || '');
          document.getElementById('edit-image-path').value = (fm.image && fm.image.path) ? fm.image.path : '';
          document.getElementById('edit-description').value = fm.description || '';
          document.getElementById('edit-body').value = p.body || '';
          updateLivePreview();
          switchTab('editor');
        });
    }

    // ── Update Live Markdown Preview ──
    function updateLivePreview() {
      const src = document.getElementById('edit-body').value;
      document.getElementById('live-preview').innerHTML = marked.parse(src);
    }

    // ── Save Post ──
    function saveCurrentPost() {
      const title = document.getElementById('edit-title').value.trim();
      if (!title) {
        alert('الرجاء كتابة عنوان المقال أولاً.');
        return;
      }

      const payload = {
        old_filename: document.getElementById('edit-old-filename').value,
        title: title,
        series: document.getElementById('edit-series').value.trim(),
        categories: document.getElementById('edit-categories').value.split(',').map(s => s.trim()).filter(Boolean),
        tags: document.getElementById('edit-tags').value.split(',').map(s => s.trim()).filter(Boolean),
        image_path: document.getElementById('edit-image-path').value.trim(),
        description: document.getElementById('edit-description').value.trim(),
        body: document.getElementById('edit-body').value
      };

      fetch('/api/post/save', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(res => res.json())
      .then(res => {
        if (res.success) {
          alert('تم حفظ المقال بنجاح: ' + res.filename);
          switchTab('posts');
        } else {
          alert('حدث خطأ أثناء الحفظ: ' + (res.error || 'Unknown error'));
        }
      });
    }

    // ── Delete Post ──
    function deletePost(filename) {
      if (!confirm('هل أنت متأكد من حذف هذا المقال نهائياً: ' + filename + '؟')) return;

      fetch('/api/post/delete', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ filename: filename })
      })
      .then(res => res.json())
      .then(res => {
        if (res.success) {
          loadPosts();
        } else {
          alert('تعذر الحذف: ' + res.error);
        }
      });
    }

    // ── Image Upload ──
    function uploadImage(input) {
      if (!input.files || input.files.length === 0) return;
      const formData = new FormData();
      formData.append('image', input.files[0]);

      fetch('/api/upload', {
        method: 'POST',
        body: formData
      })
      .then(res => res.json())
      .then(res => {
        if (res.success) {
          document.getElementById('edit-image-path').value = res.path;
          alert('تم رفع الصورة بنجاح: ' + res.path);
        } else {
          alert('خطأ في الرفع: ' + res.error);
        }
      });
    }

    // ── Supporters Management ──
    function loadSupporters() {
      fetch('/api/supporters')
        .then(res => res.json())
        .then(data => {
          currentSupporters = data;
          renderSupporters();
        });
    }

    function renderSupporters() {
      const container = document.getElementById('supporters-list-container');
      if (!currentSupporters || currentSupporters.length === 0) {
        container.innerHTML = '<div style="color: var(--text-muted); padding: 1rem;">لا يوجد داعمون مسجلون حالياً.</div>';
        return;
      }
      container.innerHTML = currentSupporters.map((s, idx) => `
        <div class="stat-card">
          <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.5rem;">
            <div>
              <strong style="font-size: 0.95rem; color: var(--text-main);">${s.name}</strong>
              <div style="font-size: 0.74rem; color: var(--text-muted);">${s.role || ''} (${s.date || ''})</div>
            </div>
            <span class="badge-tag">${s.recognition || 'Community Supporter'}</span>
          </div>
          ${s.message ? `<p style="font-size: 0.8rem; line-height: 1.6; margin: 0.5rem 0; color: var(--text-muted);">"${s.message}"</p>` : ''}
          <div style="text-align: left; margin-top: 0.75rem;">
            <button type="button" class="btn-danger" onclick="deleteSupporter(${idx})">حذف</button>
          </div>
        </div>
      `).join('');
    }

    function addNewSupporterPrompt() {
      const name = prompt('اسم الداعم أو اللقب العام:');
      if (!name) return;
      const role = prompt('المسمى أو الصفة (اختياري):', 'Security Researcher') || '';
      const message = prompt('رسالة الدعم أو الدعاء (اختياري):') || '';

      currentSupporters.unshift({
        name: name,
        role: role,
        date: 'Nov 2026',
        recognition: 'Community Supporter',
        message: message,
        anonymous: false
      });

      saveSupportersToServer();
    }

    function deleteSupporter(idx) {
      if (!confirm('حذف هذا الداعم من لوحة الشرف؟')) return;
      currentSupporters.splice(idx, 1);
      saveSupportersToServer();
    }

    function saveSupportersToServer() {
      fetch('/api/supporters', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(currentSupporters)
      }).then(() => renderSupporters());
    }

    // ── Contributors Management ──
    function loadContributors() {
      fetch('/api/contributors')
        .then(res => res.json())
        .then(data => {
          currentContributors = data;
          renderContributors();
        });
    }

    function renderContributors() {
      const container = document.getElementById('contributors-list-container');
      if (!currentContributors || currentContributors.length === 0) {
        container.innerHTML = '<div style="color: var(--text-muted); padding: 1rem;">لا يوجد مساهمون مسجلون حالياً.</div>';
        return;
      }
      container.innerHTML = currentContributors.map((c, idx) => `
        <div class="stat-card">
          <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.45rem;">
            <div>
              <strong style="font-size: 0.95rem; color: var(--text-main);">${c.name}</strong>
              <div style="font-size: 0.74rem; color: var(--accent);">${c.handle || ''} &bull; ${c.title || ''}</div>
            </div>
            <span class="badge-tag">${c.category || 'Security Researchers'}</span>
          </div>
          <p style="font-size: 0.78rem; color: var(--text-muted); margin: 0.5rem 0;">${c.contribution || ''}</p>
          <div style="text-align: left; margin-top: 0.75rem;">
            <button type="button" class="btn-danger" onclick="deleteContributor(${idx})">حذف</button>
          </div>
        </div>
      `).join('');
    }

    function addNewContributorPrompt() {
      const name = prompt('اسم الباحث أو المساهم:');
      if (!name) return;
      const title = prompt('التخصص أو الصفة:', 'Malware Analyst & Security Researcher') || '';
      const contribution = prompt('نبذة عن إسهامه التقني:') || '';

      currentContributors.push({
        id: name.toLowerCase().replace(/\\s+/g, '-'),
        name: name,
        title: title,
        category: 'Security Researchers',
        contribution: contribution,
        spotlight: false
      });

      saveContributorsToServer();
    }

    function deleteContributor(idx) {
      if (!confirm('حذف هذا الباحث من قائمة المساهمين؟')) return;
      currentContributors.splice(idx, 1);
      saveContributorsToServer();
    }

    function saveContributorsToServer() {
      fetch('/api/contributors', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(currentContributors)
      }).then(() => renderContributors());
    }

    // ── Build & Git Deploy ──
    function checkGitStatus() {
      const c = document.getElementById('deploy-console');
      fetch('/api/git/status')
        .then(res => res.json())
        .then(res => {
          c.textContent = `[Branch: ${res.branch}] Ahead: ${res.ahead} commits\\n\\nModified / Untracked files:\\n${res.output}`;
        });
    }

    function runJekyllBuild() {
      const c = document.getElementById('deploy-console');
      const btn = document.getElementById('run-build-btn');
      btn.disabled = true;
      btn.textContent = 'جاري الفحص والتجميع...';
      c.textContent = 'Running bundle exec jekyll build... Please wait.';

      fetch('/api/git/build', { method: 'POST' })
        .then(res => res.json())
        .then(res => {
          c.textContent = res.output;
          btn.disabled = false;
          btn.textContent = 'بدء فحص البناء';
        })
        .catch(err => {
          c.textContent = 'Error: ' + err;
          btn.disabled = false;
          btn.textContent = 'بدء فحص البناء';
        });
    }

    function runGitPush() {
      const msg = document.getElementById('git-commit-msg').value.trim();
      const c = document.getElementById('deploy-console');
      const btn = document.getElementById('run-push-btn');

      if (!confirm('هل تريد فعلاً رفع كافة التعديلات وحفظها ونشرها مباشرة على GitHub؟')) return;

      btn.disabled = true;
      btn.textContent = 'جاري الرفع...';
      c.textContent = 'Executing git commit and pushing to origin main...';

      fetch('/api/git/push', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: msg })
      })
      .then(res => res.json())
      .then(res => {
        if (res.success) {
          c.textContent = 'SUCCESS! Changes pushed to GitHub successfully.\\n\\nCommit:\\n' + res.commit_output + '\\n\\nPush Log:\\n' + res.push_output;
          document.getElementById('git-commit-msg').value = '';
        } else {
          c.textContent = 'FAILED! Error during push:\\n' + (res.error || res.push_output || 'Unknown error');
        }
        btn.disabled = false;
        btn.textContent = 'رفع الآن';
      })
      .catch(err => {
        c.textContent = 'Error: ' + err;
        btn.disabled = false;
        btn.textContent = 'رفع الآن';
      });
    }

    // Initial load
    loadStats();
  </script>
</body>
</html>
"""


@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)


if __name__ == '__main__':
    port = 5000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            pass

    print("=" * 60)
    print(f"0x3bdo Blog Autonomous Control Panel is LIVE!")
    print(f"URL: http://127.0.0.1:{port}")
    print("Press CTRL+C to terminate.")
    print("=" * 60)
    app.run(host='127.0.0.1', port=port, debug=False)
