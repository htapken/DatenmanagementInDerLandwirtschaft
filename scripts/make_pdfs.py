"""PDF-Downloads erzeugen (Folien 14x2, Uebungen 10x2 + Hinweise).
Voraussetzung: gerenderte Seite in _site (quarto render), Python-Playwright mit Chromium.
Aufruf:  python3 scripts/make_pdfs.py      danach erneut:  quarto render
Die PDFs landen in {de,en}/{folien,uebungen}/downloads/ und werden von _quarto.yml als Ressourcen ausgeliefert.
Folien: exakt das Hochschul-Layout (Reveal ?print-pdf). Uebungen: Druckansicht der Seite (A4)."""
import os, sys, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = os.path.join(ROOT, '_site')
if not os.path.isdir(SITE): sys.exit('_site fehlt: erst quarto render')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a, **k): pass
H = functools.partial(Q, directory=SITE)
class S(socketserver.TCPServer): allow_reuse_address = True
srv = S(('127.0.0.1', 0), H); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{port}'
MOD = {'de': 'Datenmanagement in der Landwirtschaft', 'en': 'Data Management in Agriculture'}
AUTH = 'Prof. Dr. Heiko Tapken'
ORG = {'de': 'Hochschule Osnabrück', 'en': 'Osnabrück University of Applied Sciences'}
def stamp(path, title, lang):
    r = PdfReader(path); w = PdfWriter(); w.append(r)
    w.add_metadata({'/Title': f'{MOD[lang]}: {title}', '/Author': AUTH, '/Subject': f'{MOD[lang]} · {ORG[lang]}', '/Creator': 'CC BY 4.0'})
    with open(path, 'wb') as fh: w.write(fh)
PUB = 'https://htapken.github.io/DatenmanagementInDerLandwirtschaft'
FIXLINKS = '''pub => { const here = location.href.split('?')[0].split('#')[0];
  const rel = location.pathname; document.querySelectorAll('a[href]').forEach(a => {
  const h = a.getAttribute('href'); if (!h || h.startsWith('#') || h.startsWith('mailto:') || /^https?:/.test(h) && !h.startsWith(location.origin)) return;
  const u = new URL(h, here); if (u.origin !== location.origin) return;
  a.setAttribute('href', pub + u.pathname + u.hash); }); }'''
only = sys.argv[1:]  # optional: Filter, z.B. vl03
with sync_playwright() as pw:
    b = pw.chromium.launch(); n = 0
    for lang in ('de', 'en'):
        os.makedirs(f'{ROOT}/{lang}/folien/downloads', exist_ok=True); os.makedirs(f'{ROOT}/{lang}/uebungen/downloads', exist_ok=True)
        p = b.new_page(viewport={'width': 1280, 'height': 720})
        for i in range(1, 15):
            if only and f'vl{i:02d}' not in only: continue
            p.goto(f'{base}/{lang}/folien/vl{i:02d}.html?print-pdf')
            p.wait_for_function('window.Reveal && Reveal.isReady && Reveal.isReady()', timeout=30000); p.wait_for_timeout(1500)
            ft = f"{AUTH} · {MOD[lang]} · {ORG[lang]} · {'VL' if lang=='de' else 'L'} {i}"
            p.evaluate('t => document.querySelectorAll(".footer").forEach(e => { e.textContent = t; })', ft)
            p.evaluate(FIXLINKS, PUB)
            ttl = p.title().split(' – ')[-1].strip()
            p.pdf(path=f'{ROOT}/{lang}/folien/downloads/vl{i:02d}.pdf', width='1280px', height='720px', print_background=True, prefer_css_page_size=True); stamp(f'{ROOT}/{lang}/folien/downloads/vl{i:02d}.pdf', ttl, lang); n += 1
        p.close()
        p = b.new_page(viewport={'width': 1200, 'height': 1600})
        for name in [f'uebung-{k:02d}' for k in range(1, 11)] + ['hinweise']:
            if only and name not in only: continue
            p.goto(f'{base}/{lang}/uebungen/{name}.html'); p.wait_for_timeout(500); p.evaluate(FIXLINKS, PUB)
            p.evaluate('''t => { const b = document.querySelector('.hs-topbar'); if (!b) return;
              b.querySelectorAll('.hs-links').forEach(e => e.remove());
              b.style.cssText += ';display:flex;align-items:center;gap:18px;border-bottom:1px solid #009fe3;padding-bottom:8px;margin-bottom:14px';
              const d = document.createElement('div'); d.style.cssText = 'margin-left:auto;text-align:right;line-height:1.35;font-size:12px;color:#1d3557';
              d.innerHTML = '<div style="font-size:14px;font-weight:700">' + t[0] + '</div><div>' + t[1] + ' · ' + t[2] + '</div>';
              b.appendChild(d); }''', [MOD[lang], AUTH, ORG[lang]])
            ttl = (p.locator('h1').first.inner_text() if p.locator('h1').count() else name).strip()
            p.emulate_media(media='print')
            p.pdf(path=f'{ROOT}/{lang}/uebungen/downloads/{name}.pdf', format='A4', print_background=True, display_header_footer=True,
                  header_template='<div></div>',
                  footer_template=f'<div style="font-size:8px;width:100%;padding:0 16mm;color:#555;font-family:sans-serif;display:flex;justify-content:space-between"><span>{MOD[lang]} · {AUTH} · CC BY 4.0</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
                  margin={'top': '16mm', 'bottom': '20mm', 'left': '16mm', 'right': '16mm'}); stamp(f'{ROOT}/{lang}/uebungen/downloads/{name}.pdf', ttl, lang); n += 1
        p.close()
    b.close()
print(n, 'PDFs erzeugt')
