"""Erzeugt assets/slides.scss (Hochschul-Folienlayout) aus Template-Bildern. Einmalig ausfuehren: python3 make_theme.py"""
import base64, io, zipfile, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, '..', 'assets')
z = zipfile.ZipFile(os.path.join(A, 'hs-template.pptx'))
def jpg(name):
    im = Image.open(io.BytesIO(z.read(name))).convert('RGB')
    w, h = im.size; tw = int(h * 564 / 376)
    if tw <= w: l = (w - tw) // 2; im = im.crop((l, 0, l + tw, h))
    else: th = int(w * 376 / 564); t = (h - th) // 2; im = im.crop((0, t, w, t + th))
    im = im.resize((1128, 752)); b = io.BytesIO(); im.save(b, 'JPEG', quality=80, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
logo = Image.open(io.BytesIO(z.read('ppt/media/image1.png'))); logo.thumbnail((614, 185)); b = io.BytesIO(); logo.save(b, 'PNG', optimize=True)
svg = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1280 720">'
       f'<image x="1010" y="4" width="307" height="92" xlink:href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
       '<line x1="64" y1="104" x2="1205" y2="104" stroke="#00B0F0" stroke-width="2"/>'
       '<line x1="65" y1="677" x2="1207" y2="677" stroke="#00B0F0" stroke-width="2"/>'
       '<circle cx="1222" cy="677" r="14" fill="#fff" stroke="#00B0F0" stroke-width="2"/></svg>')
master = 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()
scss = f'''/*-- scss:defaults --*/
$hs-cyan: #00B0F0;
$hs-navy: #1F3864;
$presentation-heading-color: #000000;
$link-color: #0070C0;
$body-bg: #fff;
$body-color: #222;
$presentation-font-size-root: 26px;
$font-family-sans-serif: Arial, Helvetica, sans-serif;
/*-- scss:rules --*/
.reveal {{ font-family: Arial, Helvetica, sans-serif; }}
/* Master: Logo, Linien, Kreis */
.reveal::before {{ content: ""; position: absolute; inset: 0; z-index: 1; pointer-events: none; background: url("{master}") center/contain no-repeat; }}
.reveal .slides section {{ box-sizing: border-box; height: 720px; padding: 118px 56px 64px; text-align: left; font-size: 1em; top: 0 !important; }}
/* Inhaltsfolien: Titel oben mittig */
.reveal .slides section.level2 > h2 {{ position: absolute; top: 14px; left: 150px; width: 850px; height: 80px; margin: 0; display: flex; align-items: center; justify-content: center; text-align: center; font: bold 40px/1.05 "Arial Narrow", "Liberation Sans Narrow", Arial, sans-serif; text-transform: none; }}
.reveal .slides section p, .reveal .slides section li {{ line-height: 1.3; }}
.reveal .slides section ul > li {{ margin-bottom: .25em; }}
.reveal .slides section strong {{ color: $hs-navy; }}
.reveal pre code {{ font-size: .62em; max-height: calc(520px * var(--fit, 1)); }}
.reveal table {{ font-size: .8em; }}
.reveal table th {{ background: $hs-cyan; color: #fff; }}
.reveal .callout {{ font-size: .8em; }}
.reveal .footer, .reveal .footer-default {{ position: absolute; bottom: 1%; z-index: 2; font: bold 13px Arial, sans-serif; color: #000; margin: 0; left: 5.4% !important; right: auto !important; width: auto !important; text-align: left !important; }}
.reveal .footer p {{ margin: 0; text-align: left; }}
.reveal .slide-number {{ position: absolute; right: 9.3%; bottom: 1%; z-index: 2; background: none; color: #000; font: 13px Arial, sans-serif; }}
.reveal .slide-number::before {{ content: "Folie "; }}
.reveal:lang(en) .slide-number::before, html[lang="en"] .reveal .slide-number::before {{ content: "Slide "; }}
/* PDF-Export (?print-pdf): Master je Seite, Innenabstand erzwingen */
html.print-pdf .reveal::before {{ display: none; }}
html.print-pdf .reveal .pdf-page::before {{ content: ""; position: absolute; inset: 0; z-index: 1; pointer-events: none; background: url("{master}") center/contain no-repeat; }}
html.print-pdf .reveal .slides .pdf-page section {{ box-sizing: border-box; height: 720px !important; }}
html.print-pdf .reveal .slides .pdf-page section:not(#title-slide):not(.level1) {{ padding: 118px 56px 64px !important; }}
html.print-pdf .reveal .slides .pdf-page section#title-slide, html.print-pdf .reveal .slides .pdf-page section.level1 {{ padding: 0 !important; }}
/* Titel- und Abschnittsfolien */
.reveal .slides section#title-slide, .reveal .slides section.level1 {{ padding: 0; }}
.reveal .slides section#title-slide::before, .reveal .slides section.level1::before {{ content: ""; position: absolute; left: 63px; top: 120px; width: 564px; height: 376px; background: url("{jpg('ppt/media/image2.jpeg')}") center/cover no-repeat; }}
.reveal .slides section.level1::before {{ background-image: url("{jpg('ppt/media/image3.jpg')}"); }}
.reveal .slides section#title-slide::after, .reveal .slides section.level1::after {{ content: ""; position: absolute; left: 655px; top: 481px; width: 561px; height: 2px; background: $hs-cyan; }}
.reveal .slides section#title-slide h1.title {{ position: absolute; left: 670px; top: 200px; width: 513px; height: 250px; margin: 0; display: flex; align-items: center; font: italic bold 38px/1.1 "Arial Narrow", Arial, sans-serif; }}
.reveal .slides section.level1 > h1 {{ position: absolute; left: 670px; top: 250px; width: 513px; height: 200px; margin: 0; display: flex; align-items: center; font: italic bold 38px/1.1 "Arial Narrow", Arial, sans-serif; text-transform: none; }}
.reveal .slides section#title-slide .subtitle {{ position: absolute; left: 655px; top: 498px; width: 561px; margin: 0; font: bold 19px/1.3 Arial, sans-serif; text-align: left; }}
.reveal .slides section#title-slide .quarto-title-authors {{ position: absolute; left: 655px; top: 560px; width: 561px; margin: 0; font: 16px/1.4 Arial, sans-serif; text-align: left; }}
.reveal .slides section#title-slide .quarto-title-author, .reveal .slides section#title-slide .quarto-title-author-name {{ position: static; margin: 0; padding: 0; font: 16px/1.4 Arial, sans-serif; text-align: left !important; }}
.reveal .slides section.level2 img {{ display: block; margin: 0 auto; max-height: calc(520px * var(--fit, 1)); max-width: 1168px; }}
.reveal .slides section.level2 figure, .reveal .slides section.level2 p:has(> img) {{ margin: 0; }}
.reveal .slides section.level2 img.r-stretch, .reveal .slides section.level2 .r-stretch img {{ height: auto !important; width: auto !important; max-height: calc(520px * var(--fit, 1)) !important; max-width: 1168px !important; }}
.reveal .slides p.dl {{ font-size: 15px !important; margin: 6px 0 0 !important; color: #004E7C; }}
.reveal .slides p.dl a {{ color: #0079B5; text-decoration: underline; }}
.reveal .slides section.example::before {{ content: "BEISPIEL"; position: absolute; top: 40px; left: 28px; background: #00B0F0; color: #fff; font: bold 15px Arial, sans-serif; letter-spacing: .08em; padding: 5px 12px; border-radius: 4px; z-index: 5; }}
html[lang=en] .reveal .slides section.example::before {{ content: "EXAMPLE"; }}
.reveal .slides section.level2 img[src*='/figs/'] {{ height: calc(400px * var(--fit, 1)) !important; width: auto !important; max-width: 1168px !important; max-height: none !important; display: block; margin: 0 auto; }}
.reveal .slides section.level2 img[src*='er-elmasri'], .reveal .slides section.level2 img[src*='/schema-'] {{ height: calc(520px * var(--fit, 1)) !important; }}
.reveal .slides section.stack {{ padding: 0 !important; }}
'''
open(os.path.join(A, 'slides.scss'), 'w').write(scss); print(len(scss))
