#!/usr/bin/env python3
"""
OBAOBA sitemap 產生器
自動掃描所有 HTML 頁面並產生 sitemap.xml
"""

import glob
import os
from datetime import datetime

# 自我定位：優先真正的倉庫（AppData/Local/Temp/FH），退回腳本上層目錄
_CANDIDATES = [
    os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')),
    'C:/tmp/obaoba_marketing/FH',
]
SITE_DIR = next((d for d in _CANDIDATES if os.path.isfile(os.path.join(d, 'index.html'))), _CANDIDATES[-1])
os.chdir(SITE_DIR)

# 排除的頁面
EXCLUDE = {
    'b1xb689gu3wgchds0j20dytklnhzda.html',  # FB 驗證檔
    'google9a752659dccb2d6f.html',           # Google 驗證檔（不收 sitemap）
    'google1798bed44632c997.html',            # Google 驗證檔
    'KTV_party.html',                        # noindex 轉址樁
    'pricing-guide-2026.html',                # noindex 轉址頁（已整併至 how-much）
}

# 優先級設定
PRIORITY = {
    '': '1.0',           # 首頁
    'news.html': '0.9',
    'faq-all-in-one.html': '0.9',
    'pricing-guide-2026.html': '0.9',
    'safety-guide-2026.html': '0.9',
    'privacy-policy.html': '0.3',
    'terms-of-service.html': '0.3',
}

pages = sorted(glob.glob('*.html'))
pages = [p for p in pages if p not in EXCLUDE]

today = datetime.now().strftime('%Y-%m-%d')

def lastmod_for(p):
    return datetime.fromtimestamp(os.path.getmtime(p)).strftime('%Y-%m-%d')

lines = ['<?xml version="1.0" encoding="UTF-8"?>']
lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
lines.append('  <!-- 首頁 -->')
lines.append('  <url>')
lines.append('    <loc>https://obaoba.online/</loc>')
lines.append(f'    <lastmod>{lastmod_for("index.html")}</lastmod>')
lines.append('    <changefreq>weekly</changefreq>')
lines.append('    <priority>1.0</priority>')
lines.append('  </url>')

for p in pages:
    if p == 'index.html':
        continue  # 首頁已用根網址
    priority = PRIORITY.get(p, '0.7')
    lines.append('  <url>')
    lines.append(f'    <loc>https://obaoba.online/{p}</loc>')
    lines.append(f'    <lastmod>{lastmod_for(p)}</lastmod>')
    lines.append('    <changefreq>monthly</changefreq>')
    lines.append(f'    <priority>{priority}</priority>')
    lines.append('  </url>')

lines.append('</urlset>')

with open('sitemap.xml', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

print(f'✅ sitemap.xml 已更新：{len(pages)} 個頁面')
print(f'日期：{today}')
