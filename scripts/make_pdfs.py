"""PDF-Downloads erzeugen (Folien 14x2, Uebungen 10x2 + Hinweise).
Voraussetzung: gerenderte Seite in _site (quarto render), Python-Playwright mit Chromium.
Aufruf:  python3 scripts/make_pdfs.py      danach erneut:  quarto render
Die PDFs landen in {de,en}/{folien,uebungen}/downloads/ und werden von _quarto.yml als Ressourcen ausgeliefert.
Folien: exakt das Hochschul-Layout (Reveal ?print-pdf). Uebungen: Druckansicht der Seite (A4)."""
import os, sys, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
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
            p.pdf(path=f'{ROOT}/{lang}/folien/downloads/vl{i:02d}.pdf', width='1280px', height='720px', print_background=True, prefer_css_page_size=True); n += 1
        p.close()
        p = b.new_page(viewport={'width': 1200, 'height': 1600})
        for name in [f'uebung-{k:02d}' for k in range(1, 11)] + ['hinweise']:
            if only and name not in only: continue
            p.goto(f'{base}/{lang}/uebungen/{name}.html'); p.wait_for_timeout(500)
            p.emulate_media(media='print')
            p.pdf(path=f'{ROOT}/{lang}/uebungen/downloads/{name}.pdf', format='A4', print_background=True, margin={'top': '16mm', 'bottom': '16mm', 'left': '16mm', 'right': '16mm'}); n += 1
        p.close()
    b.close()
print(n, 'PDFs erzeugt')
