#!/usr/bin/env python3
"""
Automated Multi-Source Cybersecurity News Aggregator
Fetches real-time headlines from top global cybersecurity news outlets:
1. The Hacker News (THN)
2. BleepingComputer
3. SecurityWeek
4. Dark Reading
5. The Record (Recorded Future)
6. Krebs on Security
7. CISA Alerts & Advisories
Generates unified, sorted, deduplicated JSON data for the Security News Wire.
"""

import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "_data", "security_news.json")
ASSET_DATA_FILE = os.path.join(BASE_DIR, "assets", "data", "security_news.json")

FEEDS = [
    {
        "name": "The Hacker News",
        "code": "THN",
        "url": "https://feeds.feedburner.com/TheHackersNews",
        "badge_color": "src-thn",
        "limit": 8
    },
    {
        "name": "BleepingComputer",
        "code": "Bleeping",
        "url": "https://www.bleepingcomputer.com/feed/",
        "badge_color": "src-bleeping",
        "limit": 8
    },
    {
        "name": "The Record",
        "code": "TheRecord",
        "url": "https://therecord.media/feed",
        "badge_color": "src-record",
        "limit": 6
    },
    {
        "name": "SecurityWeek",
        "code": "SecurityWeek",
        "url": "https://www.securityweek.com/feed/",
        "badge_color": "src-secweek",
        "limit": 6
    },
    {
        "name": "Dark Reading",
        "code": "DarkReading",
        "url": "https://www.darkreading.com/rss.xml",
        "badge_color": "src-darkreading",
        "limit": 6
    },
    {
        "name": "Krebs on Security",
        "code": "Krebs",
        "url": "https://krebsonsecurity.com/feed/",
        "badge_color": "src-krebs",
        "limit": 5
    },
    {
        "name": "CISA Alerts",
        "code": "CISA",
        "url": "https://www.cisa.gov/cybersecurity-advisories/all.xml",
        "badge_color": "src-cisa",
        "limit": 5
    }
]

def clean_html(text):
    if not text:
        return ""
    clean = re.sub(r'<[^>]+>', '', text)
    clean = clean.replace('&amp;', '&').replace('&quot;', '"').replace('&#39;', "'").replace('&lt;', '<').replace('&gt;', '>')
    clean = re.sub(r'\s+', ' ', clean).strip()
    return clean

def detect_tag(title, desc=""):
    content = (title + " " + desc).lower()
    if any(k in content for k in ["ransomware", "encryptor", "lockbit", "akira", "blackcat"]):
        return "Ransomware"
    elif any(k in content for k in ["zero-day", "0-day", "rce", "cve-", "flaw", "vulnerability", "exploited"]):
        return "Zero-Day / Exploit"
    elif any(k in content for k in ["breach", "leak", "compromised", "database leaked", "stolen data"]):
        return "Data Breach"
    elif any(k in content for k in ["malware", "trojan", "stealer", "backdoor", "rootkit", "spyware"]):
        return "Malware"
    elif any(k in content for k in ["apt", "espionage", "nation-state", "china", "russia", "iran"]):
        return "Cyber Espionage"
    elif any(k in content for k in ["cloud", "aws", "azure", "kubernetes", "docker", "gcp"]):
        return "Cloud Security"
    elif any(k in content for k in ["ai", "llm", "deepfake", "chatgpt"]):
        return "AI Security"
    return "Cyber Intelligence"

def fetch_feed(feed_cfg):
    items = []
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    
    try:
        req = urllib.request.Request(feed_cfg["url"], headers=headers)
        with urllib.request.urlopen(req, timeout=12) as response:
            raw_data = response.read()
            root = ET.fromstring(raw_data)
            
            # Find all item or entry tags
            xml_items = root.findall(".//item")
            if not xml_items:
                xml_items = root.findall(".//{http://www.w3.org/2005/Atom}entry")
                
            for item in xml_items[:feed_cfg["limit"]]:
                # Title
                title_elem = item.find("title")
                if title_elem is None:
                    title_elem = item.find("{http://www.w3.org/2005/Atom}title")
                title = clean_html(title_elem.text if title_elem is not None and title_elem.text else "")
                if not title:
                    continue
                    
                # Link
                link = ""
                link_elem = item.find("link")
                if link_elem is not None:
                    link = (link_elem.text or link_elem.attrib.get("href", "") or "").strip()
                if not link:
                    link_atom = item.find("{http://www.w3.org/2005/Atom}link")
                    if link_atom is not None:
                        link = (link_atom.attrib.get("href", "") or link_atom.text or "").strip()
                if not link:
                    guid_elem = item.find("guid")
                    if guid_elem is not None and guid_elem.text and guid_elem.text.startswith("http"):
                        link = guid_elem.text.strip()
                        
                # Date
                date_elem = item.find("pubDate")
                if date_elem is None:
                    date_elem = item.find("{http://www.w3.org/2005/Atom}published")
                if date_elem is None:
                    date_elem = item.find("{http://www.w3.org/2005/Atom}updated")
                date_str = date_elem.text if date_elem is not None and date_elem.text else ""
                
                parsed_dt = None
                if date_str:
                    try:
                        parsed_dt = parsedate_to_datetime(date_str)
                    except Exception:
                        try:
                            parsed_dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
                        except Exception:
                            pass
                            
                if not parsed_dt:
                    parsed_dt = datetime.now(timezone.utc)
                    
                # Description
                desc_elem = item.find("description")
                if desc_elem is None:
                    desc_elem = item.find("{http://www.w3.org/2005/Atom}summary")
                desc = clean_html(desc_elem.text if desc_elem is not None and desc_elem.text else "")
                if len(desc) > 190:
                    desc = desc[:187] + "..."
                    
                tag = detect_tag(title, desc)
                human_date = parsed_dt.strftime("%b %d, %Y")
                iso_date = parsed_dt.isoformat()
                
                items.append({
                    "title": title,
                    "link": link or "https://3bdo-fathi.github.io",
                    "source": feed_cfg["name"],
                    "source_code": feed_cfg["code"],
                    "badge_class": feed_cfg["badge_color"],
                    "tag": tag,
                    "desc": desc or title,
                    "date": human_date,
                    "iso_date": iso_date,
                    "timestamp": int(parsed_dt.timestamp())
                })
                
        print(f"[+] {feed_cfg['name']}: Successfully parsed {len(items)} items")
    except Exception as e:
        print(f"[!] Warning: Failed fetching {feed_cfg['name']}: {e}")
        
    return items

def main():
    print("[*] Starting multi-source security news aggregation...")
    all_news = []
    
    for feed in FEEDS:
        all_news.extend(fetch_feed(feed))
        
    # Deduplicate by title
    seen_titles = set()
    deduped = []
    for item in all_news:
        key = re.sub(r'[^a-z0-9]', '', item["title"].lower())
        if key and key not in seen_titles:
            seen_titles.add(key)
            deduped.append(item)
            
    # Sort strictly descending by publication timestamp
    deduped.sort(key=lambda x: x["timestamp"], reverse=True)
    
    # Top 30 stories across all platforms
    final_news = deduped[:30]
    
    now_utc = datetime.now(timezone.utc)
    output = {
        "version": "1.0",
        "last_updated": now_utc.strftime("%Y-%m-%d %H:%M UTC"),
        "total_count": len(final_news),
        "sources": [f["name"] for f in FEEDS],
        "news": final_news
    }
    
    # Save to _data
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"[+] Wrote {len(final_news)} aggregated security news items to {DATA_FILE}")
    
    # Save to assets/data for live browser polling/ticker
    os.makedirs(os.path.dirname(ASSET_DATA_FILE), exist_ok=True)
    with open(ASSET_DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"[+] Mirrored live security news to {ASSET_DATA_FILE}")

if __name__ == "__main__":
    main()
