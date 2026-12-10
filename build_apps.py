#!/usr/bin/env python3
"""Γράφει τις κάρτες της «Συλλογής Birigogo» στο index.html από το apps_data.json.
Χρήση: python3 build_apps.py   (αλλάζει μόνο ό,τι είναι ανάμεσα στα APPS:START / APPS:END)"""
import json, html, re, pathlib

ROOT = pathlib.Path(__file__).parent
D = json.loads((ROOT / 'apps_data.json').read_text(encoding='utf-8'))

_svgs = re.findall(r'<svg viewBox="0 0 24 24" fill="currentColor"><path d="[^"]*"/></svg>', (ROOT / 'index.html').read_text(encoding='utf-8'))
APPLE = next(x for x in _svgs if 'M18.71' in x)
GOOGLE = next(x for x in _svgs if 'M3.18' in x)
e = lambda s: html.escape(s, quote=True)
bi = lambda en, gr: f'<span class="en-text">{e(en)}</span><span class="gr-text">{e(gr)}</span>'


def store(live, cls, icon, url, top_en, top_gr, name):
    if live:
        return (f'<a href="{url}" class="store-btn {cls}" target="_blank" rel="noopener">{icon}'
                f'<div class="store-btn-label"><span>{bi(top_en, top_gr)}</span><span>{name}</span></div></a>')
    return (f'<span class="store-btn {cls} store-soon" aria-disabled="true">{icon}'
            f'<div class="store-btn-label"><span>{bi("Coming soon", "Σύντομα")}</span><span>{name}</span></div></span>')


def card(k, a, author):
    shots = ','.join(str(i) for i in range(1, 9))
    return f'''
          <article class="app-card" id="app-{k}">
            <button class="app-feature" onclick="openGallery('{k}')" aria-label="{e(a['en'])} — screenshots">
              <img class="en-text" src="images/apps/{k}/feature_EN.jpg" alt="{e(a['en'])} by {e(author['en'])}" loading="lazy">
              <img class="gr-text" src="images/apps/{k}/feature_GR.jpg" alt="{e(a['gr'])} — {e(author['gr'])}" loading="lazy">
              <span class="app-shots-tag">{bi('Screenshots', 'Εικόνες')} ▸</span>
            </button>
            <div class="app-body">
              <div class="app-head">
                <img class="app-icon" src="library/icons/{k}.png" alt="" loading="lazy">
                <div>
                  <h3 class="app-title">{bi(a['en'], a['gr'])}</h3>
                  <p class="app-kind">{bi(a['kind_en'], a['kind_gr'])}</p>
                </div>
              </div>
              <p class="app-promo">{bi(a['promo_en'], a['promo_gr'])}</p>
              <div class="store-buttons app-stores">
                {store(a['apple_live'], 'apple', APPLE, f"https://apps.apple.com/app/id{a['apple']}", 'Download on the', 'Κατέβασε από', 'App Store')}
                {store(a['android_live'], 'google', GOOGLE, f"https://play.google.com/store/apps/details?id={a['android']}", 'Get it on', 'Διαθέσιμο στο', 'Google Play')}
              </div>
            </div>
          </article>'''


out = ['<!-- APPS:START (παράγεται από build_apps.py — μην το αλλάζεις με το χέρι) -->']
for g in D['groups']:
    out.append(f'''
      <div class="poet-group">
        <p class="poet-name">{bi(g['en'].upper(), g['gr'].upper())}</p>
        <div class="app-grid">''')
    for k in g['apps']:
        out.append(card(k, D['apps'][k], g))
    out.append('''
        </div>
      </div>''')
out.append('\n      <!-- APPS:END -->')
block = ''.join(out)

p = ROOT / 'index.html'
s = p.read_text(encoding='utf-8')
s2, n = re.subn(r'<!-- APPS:START.*?<!-- APPS:END -->', lambda m: block, s, flags=re.S)
assert n == 1, 'markers not found'
p.write_text(s2, encoding='utf-8')
print('ok', len(D['apps']), 'apps')
