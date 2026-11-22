---
icon: fi fi-br-layers
order: 4
title: Series
permalink: /series/
hide_stats: true
description: "Every multi-part series on the blog in one place — OWASP WSTG, HTB Academy, Android internals, reverse engineering, OSINT and more, each listed part-by-part in reading order."
---

{% assign series_groups = site.posts | where_exp: 'item', 'item.series' | group_by: 'series' | sort: 'size' | reverse %}

<div class="sx-hero">
  <h1 class="sx-hero-title">Series</h1>
  <p class="sx-hero-sub">Multi-part deep dives, each meant to be read front to back. {{ series_groups.size }} series · {{ site.posts | where_exp: 'item', 'item.series' | size }} parts in total.</p>
</div>

<nav class="sx-toc" aria-label="Jump to a series">
  {% for group in series_groups %}
    {% assign meta = site.data.series[group.name] %}
    <a href="#{{ group.name | slugify }}" class="sx-toc-pill">{{ meta.title | default: group.name }} <span>{{ group.items.size }}</span></a>
  {% endfor %}
</nav>

{% for group in series_groups %}
  {% assign meta = site.data.series[group.name] %}
  {% assign ordered = site.posts | where: "series", group.name | reverse %}
  {% assign first_part = ordered.first %}
  {% assign unit = meta.unit | default: "Parts" %}
  {% assign cover = first_part.image.path | default: first_part.image | default: "/assets/images/default-cover.png" %}

  <section class="sx-series" id="{{ group.name | slugify }}" aria-labelledby="{{ group.name | slugify }}-h">
    <div class="sx-series-head">
      <a class="sx-series-cover" href="{{ first_part.url | relative_url }}">
        <img src="{{ cover | relative_url }}" alt="" loading="lazy" decoding="async">
      </a>
      <div class="sx-series-meta">
        <span class="sx-kicker">{{ group.items.size }} {{ unit }}{% if meta.category %} · {{ meta.category | replace: '-', ' ' }}{% endif %}</span>
        <h2 class="sx-series-title" id="{{ group.name | slugify }}-h">{{ meta.title | default: group.name }}</h2>
        <p class="sx-series-desc">{{ meta.desc | default: first_part.description | strip_html | truncatewords: 28 }}</p>
        <a class="sx-start" href="{{ first_part.url | relative_url }}">Start from part 1 &rarr;</a>
      </div>
    </div>

    <ol class="sx-parts">
      {% for post in ordered %}
        <li class="sx-part">
          <a class="sx-part-link" href="{{ post.url | relative_url }}">
            <span class="sx-part-num">{{ forloop.index }}</span>
            <span class="sx-part-body">
              <span class="sx-part-title">{{ post.title }}</span>
              <span class="sx-part-desc">{{ post.description | strip_html | truncatewords: 20 }}</span>
            </span>
            <span class="sx-part-go" aria-hidden="true">&rarr;</span>
          </a>
        </li>
      {% endfor %}
    </ol>
  </section>
{% endfor %}

<style>
  /* Hide the layout's duplicate page title; the hero below replaces it */
  h1.dynamic-title { display: none; }
  .sx-hero { margin: 0 0 1.5rem; }
  .sx-hero-title { font-size: clamp(1.9rem, 5vw, 2.6rem); font-weight: 800; letter-spacing: -0.02em; margin: 0 0 .4rem; color: var(--tac-text); }
  .sx-hero-sub { color: var(--tac-muted); font-size: 1rem; max-width: 60ch; margin: 0; }

  .sx-toc { display: flex; flex-wrap: wrap; gap: .5rem; margin: 0 0 2.5rem; }
  .sx-toc-pill { display: inline-flex; align-items: center; gap: .45rem; padding: .4rem .8rem; border: 1px solid var(--tac-border); border-radius: 999px; background: var(--tac-surface); color: var(--tac-text); font-size: .85rem; font-weight: 600; text-decoration: none; transition: border-color .15s ease, color .15s ease, background .15s ease; }
  .sx-toc-pill:hover { border-color: var(--tac-green); color: var(--tac-green); }
  .sx-toc-pill span { display: inline-flex; align-items: center; justify-content: center; min-width: 1.3rem; height: 1.3rem; padding: 0 .3rem; border-radius: 999px; background: var(--tac-elevated); color: var(--tac-muted); font-size: .72rem; }

  .sx-series { margin: 0 0 3rem; scroll-margin-top: 5rem; }
  .sx-series-head { display: flex; gap: 1.1rem; align-items: flex-start; padding-bottom: 1rem; border-bottom: 1px solid var(--tac-border); margin-bottom: 1rem; }
  .sx-series-cover { flex: 0 0 120px; border-radius: 12px; overflow: hidden; border: 1px solid var(--tac-border); line-height: 0; }
  .sx-series-cover img { width: 120px; height: 80px; object-fit: cover; display: block; }
  .sx-series-meta { min-width: 0; }
  .sx-kicker { display: inline-block; font-size: .72rem; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: var(--tac-green); margin-bottom: .35rem; }
  .sx-series-title { font-size: clamp(1.25rem, 3vw, 1.6rem); font-weight: 800; letter-spacing: -0.01em; margin: 0 0 .4rem; color: var(--tac-text); }
  .sx-series-desc { color: var(--tac-muted); font-size: .94rem; line-height: 1.55; margin: 0 0 .6rem; max-width: 70ch; }
  .sx-start { font-weight: 700; font-size: .9rem; color: var(--tac-green); text-decoration: none; }
  .sx-start:hover { text-decoration: underline; }

  .sx-parts { list-style: none; margin: 0; padding: 0; display: grid; gap: .4rem; }
  .sx-part { margin: 0; }
  .sx-part-link { display: flex; align-items: center; gap: .9rem; padding: .7rem .9rem; border: 1px solid transparent; border-radius: 10px; text-decoration: none; transition: background .15s ease, border-color .15s ease; }
  .sx-part-link:hover { background: var(--tac-surface); border-color: var(--tac-border); }
  .sx-part-num { flex: 0 0 auto; display: inline-flex; align-items: center; justify-content: center; width: 1.9rem; height: 1.9rem; border-radius: 8px; background: var(--tac-elevated); color: var(--tac-muted); font-weight: 700; font-size: .85rem; font-variant-numeric: tabular-nums; }
  .sx-part-link:hover .sx-part-num { background: var(--tac-green); color: #fff; }
  .sx-part-body { min-width: 0; flex: 1; }
  .sx-part-title { display: block; color: var(--tac-text); font-weight: 650; font-size: .96rem; line-height: 1.35; }
  .sx-part-desc { display: block; color: var(--tac-faint); font-size: .82rem; line-height: 1.4; margin-top: .15rem; overflow: hidden; text-overflow: ellipsis; display: -webkit-box; -webkit-line-clamp: 1; -webkit-box-orient: vertical; }
  .sx-part-go { flex: 0 0 auto; color: var(--tac-faint); font-size: 1.1rem; transition: transform .15s ease, color .15s ease; }
  .sx-part-link:hover .sx-part-go { color: var(--tac-green); transform: translateX(3px); }

  @media (max-width: 560px) {
    .sx-series-head { flex-direction: column; gap: .8rem; }
    .sx-series-cover { flex-basis: auto; }
    .sx-series-cover img { width: 100%; height: 120px; }
    .sx-part-desc { display: none; }
  }
</style>
