"""Erzeugt Abbildungen (SVG) fuer die Folien aus den synthetischen Daten. Aufruf: python3 scripts/make_figs.py"""
import os, numpy as np, pandas as pd, geopandas as gpd, rasterio
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{ROOT}/assets/figs'; os.makedirs(OUT, exist_ok=True)
D = f'{ROOT}/daten'
NAVY, CY, RED, GRN, GRY = '#1F3864', '#00B0F0', '#C0504D', '#9BBB59', '#7F7F7F'
CROP = {'Winterweizen': '#E8C65A', 'Zuckerrüben': '#B07AA1', 'Silomais': '#8CB369', 'Grünland': '#4E9F6B'}
EN = {'Winterweizen': 'Winter wheat', 'Zuckerrüben': 'Sugar beet', 'Silomais': 'Silage maize', 'Grünland': 'Grassland'}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'svg.fonttype': 'none'})
LANGS = ['de', 'en']
TX = {  # (de, en)
 'bach': ('Bach', 'Stream'), 'nord': ('N', 'N'), 'rw': ('Rechtswert (m)', 'Easting (m)'), 'hw': ('Hochwert (m)', 'Northing (m)'),
}
def tx(k, l): return TX[k][LANGS.index(l)]
def save(fig, name, l):
    fig.savefig(f'{OUT}/{name}-{l}.svg', format='svg', bbox_inches='tight'); plt.close(fig)

def box(ax, x, y, w, h, text, fc=NAVY, tc='white', fs=12):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.08', fc=fc, ec='none'))
    ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', color=tc, fontsize=fs, fontweight='bold', linespacing=1.3)
def arrow(ax, a, b, c=GRY, rad=0, ls='-'):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=18, color=c, lw=2, connectionstyle=f'arc3,rad={rad}', ls=ls))
def canvas(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(0, xl); ax.set_ylim(0, yl); ax.axis('off'); return fig, ax

# ---------- 1 Hofkarte
def hofkarte():
    h = gpd.read_file(f'{D}/hof_hasetal.gpkg'); b = gpd.read_file(f'{D}/gewaesser.gpkg')
    for l in LANGS:
        fig, ax = plt.subplots(figsize=(9, 5.6))
        for _, r in h.iterrows():
            gpd.GeoSeries([r.geometry]).plot(ax=ax, color=CROP[r.kultur_2026], ec='white', lw=2)
            c = r.geometry.centroid; ax.text(c.x, c.y, str(r.schlag_id), ha='center', va='center', fontsize=15, fontweight='bold', color=NAVY)
        b.plot(ax=ax, color=CY, lw=4)
        ax.set_aspect('equal'); ax.axis('off')
        hs = [Rectangle((0, 0), 1, 1, fc=v) for v in CROP.values()]
        ax.legend(hs, [k if l == 'de' else EN[k] for k in CROP], loc='lower center', bbox_to_anchor=(.5, -.1), ncol=4, frameon=False)
        save(fig, 'hofkarte', l)
# ---------- 2 Datenkreislauf
def kreislauf():
    N = {'de': ['Messen', 'Entscheiden', 'Ausführen', 'Dokumentieren'], 'en': ['Measure', 'Decide', 'Execute', 'Document']}
    S = {'de': ['Sensor, Satellit', 'Modell, Beratung', 'Maschine', 'Schlagkartei'], 'en': ['sensor, satellite', 'model, advice', 'machine', 'field register']}
    for l in LANGS:
        fig, ax = canvas(9, 4.6, 9, 4.6)
        pos = [(0.4, 1.9), (2.8, 3.3), (5.2, 3.3), (7.0, 1.9)]
        pos = [(0.3, 1.9), (2.4, 0.3), (5.1, 0.3), (7.2, 1.9)]
        pos = [(3.2, 3.5), (6.4, 1.9), (3.2, 0.3), (0.0, 1.9)]
        for (x, y), n, s in zip(pos, N[l], S[l]): box(ax, x, y, 2.6, 0.95, f'{n}\n{s}', fc=NAVY if n != N[l][3] else CY)
        arrow(ax, (5.9, 3.85), (7.5, 2.9), rad=-.2); arrow(ax, (7.5, 1.9), (5.9, 0.9), rad=-.2)
        arrow(ax, (3.2, 0.75), (1.3, 1.9), rad=-.2); arrow(ax, (1.3, 2.85), (3.2, 3.95), rad=-.2)
        ax.text(4.5, 2.3, 'Daten' if l == 'de' else 'Data', ha='center', fontsize=20, color=NAVY, fontweight='bold')
        save(fig, 'kreislauf', l)
# ---------- 3 Lebenszyklus (6 Stufen)
def lebenszyklus():
    N = {'de': ['Erfassen', 'Übertragen', 'Speichern', 'Bereinigen', 'Integrieren', 'Analysieren', 'Nutzen', 'Archivieren\noder Löschen'], 'en': ['Capture', 'Transfer', 'Store', 'Clean', 'Integrate', 'Analyse', 'Use', 'Archive\nor delete']}
    for l in LANGS:
        fig, ax = canvas(10, 4.6, 10, 4.6)
        row = [(0.0 + 2.6 * i, 3.2) for i in range(4)] + [(0.0 + 2.6 * (3 - i), 0.5) for i in range(4)]
        for k, ((x, y), n) in enumerate(zip(row, N[l])):
            box(ax, x, y, 2.2, 1.0, f'{k + 1}  {n}', fc=NAVY if k < 7 else GRY, fs=13)
        for k in range(7):
            (x1, y1), (x2, y2) = row[k], row[k + 1]
            if y1 == y2: arrow(ax, (x1 + 2.2 if x2 > x1 else x1, y1 + .5), (x2 if x2 > x1 else x2 + 2.2, y2 + .5))
            else: arrow(ax, (x1 + 1.1, y1), (x2 + 1.1, y2 + 1.0))
        arrow(ax, (1.1, 1.5), (1.1, 3.2), c=RED, ls='--')
        ax.text(1.35, 2.35, 'Rückkopplung' if l == 'de' else 'feedback', color=RED, fontsize=11, va='center')
        save(fig, 'lebenszyklus', l)
# ---------- 4 ER
def er():
    T = {'schlag': ['schlag_id', 'bezeichnung', 'flaeche_ha'], 'kultur': ['kultur_id', 'name'], 'anbau': ['schlag_id', 'jahr', 'kultur_id'], 'duengung': ['duengung_id', 'schlag_id', 'datum', 'n_kg_ha']}
    P = {'schlag': (0.2, 1.6), 'anbau': (3.5, 1.6), 'kultur': (6.8, 1.6), 'duengung': (0.2, -1.3)}
    for l in LANGS:
        fig, ax = canvas(9.6, 4.6, 9.6, 4.6); ax.set_ylim(-1.6, 3.6)
        for n, (x, y) in P.items():
            rows = T[n]; hh = .42 * (len(rows) + 1)
            ax.add_patch(Rectangle((x, y), 2.6, hh, fc='white', ec=NAVY, lw=2)); ax.add_patch(Rectangle((x, y + hh - .42), 2.6, .42, fc=NAVY))
            ax.text(x + 1.3, y + hh - .21, n, color='white', ha='center', va='center', fontweight='bold')
            for j, r in enumerate(rows):
                ax.text(x + .15, y + hh - .42 * (j + 1) - .21, ('🔑 ' if j == 0 and n in ('schlag', 'kultur', 'duengung') else '') + r, va='center', fontsize=11, fontfamily='DejaVu Sans')
        for a, b in [((2.8, 2.4), (3.5, 2.4)), ((6.1, 2.4), (6.8, 2.4)), ((1.5, 1.6), (1.5, 0.8))]: ax.plot([a[0], b[0]], [a[1], b[1]], color=GRY, lw=2)
        ax.text(2.95, 2.5, '1', ha='center'); ax.text(3.35, 2.5, 'n', ha='center'); ax.text(6.25, 2.5, 'n', ha='center'); ax.text(6.65, 2.5, '1', ha='center')
        ax.text(1.62, 1.35, '1', ha='left'); ax.text(1.62, .9, 'n', ha='left')
        save(fig, 'er', l)
# ---------- 5 Aufloesung (Pixelraster, 3 Aufloesungen)
def rasterstufen():
    rng = np.random.default_rng(3); n = 270
    y, x = np.mgrid[0:n, 0:n]
    base = 0.55 + 0.25 * np.sin(x / 38.0) * np.cos(y / 55.0) + 0.1 * (((x // 45) % 2)) + rng.normal(0, .02, (n, n))
    # Fahrgassen
    base[:, ::45] -= .25
    def down(a, f): return a.reshape(n // f, f, n // f, f).mean(axis=(1, 3))
    for l in LANGS:
        fig, axs = plt.subplots(1, 3, figsize=(11, 4))
        lab = [('10 m (Sentinel-2)', 'Pixel: 1.350', 27), ('3 m (PlanetScope)', 'Pixel: 15.000', 9), ('0,1 m (Drohne)', 'Pixel: 13,5 Mio.', 1)]
        lab_en = [('10 m (Sentinel-2)', 'pixels: 1,350', 27), ('3 m (PlanetScope)', 'pixels: 15,000', 9), ('0.1 m (drone)', 'pixels: 13.5 million', 1)]
        for ax, (a, b, f) in zip(axs, lab if l == 'de' else lab_en):
            ax.imshow(down(base, f) if f > 1 else base, cmap='RdYlGn', vmin=.2, vmax=.9, interpolation='nearest'); ax.axis('off')
            ax.set_title(f'{a}\n{b}', fontsize=12, color=NAVY)
        fig.tight_layout(); save(fig, 'rasterstufen', l)
# ---------- 6 GNSS Ueberlappung
def gnss():
    for l in LANGS:
        fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
        for ax, off, t in zip(axs, [0, 2.0], [('Ideal: 24 m Arbeitsbreite', 'Ideal: 24 m working width'), ('Mit 2 m Positionsfehler', 'With 2 m position error')]):
            for i in range(4):
                x0 = i * 24 + (off if i % 2 else 0)
                ax.add_patch(Rectangle((x0, 0), 24, 10, fc=CY, alpha=.5, ec=NAVY))
            ax.set_xlim(-2, 100); ax.set_ylim(-1, 14); ax.set_aspect('equal'); ax.set_yticks([]); ax.set_xlabel('m'); ax.set_title(t[0 if l == 'de' else 1], color=NAVY)
            if off:
                 ax.text(25, 11.3, '2 m ' + ('Lücke' if l == 'de' else 'gap'), color=RED, ha='center', fontweight='bold'); ax.text(49, 11.3, '2 m ' + ('Überlappung' if l == 'de' else 'overlap'), color=RED, ha='center', fontweight='bold')
        fig.tight_layout(); save(fig, 'gnss', l)
# ---------- 7 MQTT
def mqtt():
    for l in LANGS:
        fig, ax = canvas(10, 3.4, 10, 3.4)
        box(ax, 0, 1.2, 2.0, 1.0, 'Sensor\nESP32', fc=GRN); box(ax, 2.7, 1.2, 2.0, 1.0, 'Gateway\nLoRaWAN', fc=GRY)
        box(ax, 5.4, 1.2, 2.0, 1.0, 'Broker\nMosquitto'); box(ax, 8.1, 2.1, 1.9, .9, 'DB\nSubscriber', fc=CY); box(ax, 8.1, .3, 1.9, .9, 'Dashboard', fc=CY)
        arrow(ax, (2.0, 1.7), (2.7, 1.7)); arrow(ax, (4.7, 1.7), (5.4, 1.7)); arrow(ax, (7.4, 1.9), (8.1, 2.5)); arrow(ax, (7.4, 1.5), (8.1, .8))
        ax.text(5.0, .5, 'hof/schlag3/boden/feuchte' if l == 'de' else 'farm/field3/soil/moisture', ha='center', fontsize=12, family='DejaVu Sans Mono', color=NAVY)
        ax.text(5.0, .05, 'Topic', ha='center', fontsize=11, color=GRY)
        ax.text(2.35, 2.45, 'publish', ha='center', color=GRY); ax.text(7.75, 3.15, 'subscribe', ha='center', color=GRY)
        save(fig, 'mqtt', l)
# ---------- 8 Band -> Index
def baender():
    r = rasterio.open(f'{D}/szenen/s2_20260412.tif'); red, nir = r.read(1).astype(float), r.read(2).astype(float)
    sc = 10000.0 if nir.max() > 2 else 1.0
    red, nir = red / sc, nir / sc; ndvi = (nir - red) / (nir + red + 1e-9)
    h = gpd.read_file(f'{D}/hof_hasetal.gpkg'); ext = [r.bounds.left, r.bounds.right, r.bounds.bottom, r.bounds.top]
    titles = {'de': ['Rot (Band 4)', 'Nahinfrarot (Band 8)', 'NDVI = (NIR − Rot) / (NIR + Rot)'], 'en': ['Red (band 4)', 'Near infrared (band 8)', 'NDVI = (NIR − Red) / (NIR + Red)']}
    for l in LANGS:
        fig, axs = plt.subplots(1, 3, figsize=(12, 4.2))
        for ax, a, cm, vm, t in zip(axs, [red, nir, ndvi], ['gray', 'gray', 'RdYlGn'], [(0, .3), (0, .6), (0, .9)], titles[l]):
            ax.imshow(a, extent=ext, cmap=cm, vmin=vm[0], vmax=vm[1]); h.boundary.plot(ax=ax, color='white', lw=.8); ax.axis('off'); ax.set_title(t, fontsize=11, color=NAVY)
        fig.tight_layout(); save(fig, 'baender', l)
# ---------- 9 Wetter
def wetter():
    w = pd.read_csv(f'{D}/wetter_tag.csv', parse_dates=['datum']); tm = ((w.tmax + w.tmin) / 2).clip(lower=0).cumsum()
    for l in LANGS:
        fig, ax = plt.subplots(figsize=(10, 4.2)); ax2 = ax.twinx()
        ax.bar(w.datum, w.regen_mm, color=CY, width=1, label='Niederschlag (mm/Tag)' if l == 'de' else 'Rainfall (mm/day)')
        ax2.plot(w.datum, tm, color=RED, lw=2.5, label='Temperatursumme (°C·d)' if l == 'de' else 'Growing degree days (°C·d)')
        ax.set_ylabel('mm/Tag' if l == 'de' else 'mm/day', color=CY); ax2.set_ylabel('°C·d', color=RED)
        for a in (ax, ax2): a.spines[['top']].set_visible(False)
        fig.legend(loc='upper left', bbox_to_anchor=(.1, .93), frameon=False); import matplotlib.dates as md; ax.xaxis.set_major_formatter(md.DateFormatter('%d.%m.' if l == 'de' else '%b %d')); fig.tight_layout(); save(fig, 'wetter', l)
# ---------- 10 API
def api():
    for l in LANGS:
        fig, ax = canvas(10, 3.6, 10, 3.6)
        box(ax, 0, 1.3, 2.2, 1.0, 'Client\nPython, FMIS', fc=GRN); box(ax, 3.9, 1.3, 2.2, 1.0, 'REST-API\nFastAPI'); box(ax, 7.8, 1.3, 2.2, 1.0, 'PostgreSQL\nPostGIS', fc=CY)
        arrow(ax, (2.2, 2.0), (3.9, 2.0)); arrow(ax, (3.9, 1.6), (2.2, 1.6), ls='--'); arrow(ax, (6.1, 2.0), (7.8, 2.0)); arrow(ax, (7.8, 1.6), (6.1, 1.6), ls='--')
        ax.text(3.05, 2.35, 'GET /schlaege/3', ha='center', family='DejaVu Sans Mono', fontsize=10); ax.text(3.05, 1.05, '200 OK + JSON', ha='center', family='DejaVu Sans Mono', fontsize=10, color=GRY)
        ax.text(6.95, 2.35, 'SELECT …', ha='center', family='DejaVu Sans Mono', fontsize=10)
        ax.text(5.0, .3, 'Token im Header  ·  Ratenlimit  ·  Version /v1' if l == 'de' else 'token in header · rate limit · version /v1', ha='center', color=NAVY)
        save(fig, 'api', l)
# ---------- 11 Pipeline
def pipeline():
    for l in LANGS:
        fig, ax = canvas(10, 3.4, 10, 3.4)
        nm = [('Bronze', 'Rohdaten\n(unverändert)', '#B08D57'), ('Silber', 'bereinigt,\nvalidiert', '#8A9BA8'), ('Gold', 'Auswertung,\nBericht', '#D4AF37')]
        nm_en = [('Bronze', 'raw data\n(unchanged)', '#B08D57'), ('Silver', 'cleaned,\nvalidated', '#8A9BA8'), ('Gold', 'analysis,\nreport', '#D4AF37')]
        for i, (a, b, c) in enumerate(nm if l == 'de' else nm_en):
            box(ax, i * 3.4, 1.1, 2.6, 1.5, f'{a}\n{b}', fc=c, tc='black')
        arrow(ax, (2.6, 1.85), (3.4, 1.85)); arrow(ax, (6.0, 1.85), (6.8, 1.85))
        ax.text(3.0, 2.0, 'prüfen', ha='center', fontsize=10, color=GRY) if l == 'de' else ax.text(3.0, 2.0, 'check', ha='center', fontsize=10, color=GRY)
        ax.text(5.0, .5, 'idempotent: zweiter Lauf = gleiches Ergebnis, keine Dubletten' if l == 'de' else 'idempotent: second run = same result, no duplicates', ha='center', color=NAVY)
        save(fig, 'pipeline', l)
# ---------- 12 Twin
def zwilling():
    for l in LANGS:
        fig, ax = canvas(10, 3.8, 10, 3.8)
        box(ax, 0, 1.4, 2.4, 1.0, 'Realer Schlag' if l == 'de' else 'Real field', fc=GRN)
        box(ax, 3.8, 2.5, 2.4, 1.0, 'Messdaten\nWetter, Sensor' if l == 'de' else 'Measurements\nweather, sensor')
        box(ax, 3.8, .3, 2.4, 1.0, 'Modell\nEimermodell' if l == 'de' else 'Model\nbucket model')
        box(ax, 7.6, 1.4, 2.4, 1.0, 'Empfehlung\nBewässern?' if l == 'de' else 'Advice\nirrigate?', fc=CY)
        arrow(ax, (2.4, 2.1), (3.8, 2.9)); arrow(ax, (6.2, 2.9), (7.6, 2.1)); arrow(ax, (6.2, .8), (7.6, 1.6)); arrow(ax, (5.0, 2.5), (5.0, 1.3)); arrow(ax, (7.6, 1.8), (2.4, 1.8), c=RED, ls='--', rad=.0)
        ax.text(5.0, 1.95, 'Abgleich' if l == 'de' else 'calibration', ha='center', color=RED, fontsize=10)
        save(fig, 'zwilling', l)
# ---------- 13 FAIR
def fair():
    L = {'de': [('Findable', 'auffindbar', 'Persistente ID, Metadaten'), ('Accessible', 'zugänglich', 'Standardprotokoll, Rechte'), ('Interoperable', 'austauschbar', 'offenes Format, Codelisten'), ('Reusable', 'nachnutzbar', 'Lizenz, Herkunft, Qualität')],
         'en': [('Findable', 'findable', 'persistent ID, metadata'), ('Accessible', 'accessible', 'standard protocol, rights'), ('Interoperable', 'interoperable', 'open format, code lists'), ('Reusable', 'reusable', 'licence, provenance, quality')]}
    for l in LANGS:
        fig, ax = canvas(10, 3.2, 10, 3.2)
        for i, (a, b, c) in enumerate(L[l]):
            box(ax, i * 2.55, .4, 2.3, 2.3, f'{a[0]}\n\n{b}', fc=[NAVY, '#2E5090', CY, GRN][i], fs=13)
            ax.text(i * 2.55 + 1.15, .1, c, ha='center', fontsize=9, color=GRY)
        save(fig, 'fair', l)
# ---------- 14 Akteure
def akteure():
    for l in LANGS:
        fig, ax = canvas(10, 4.4, 10, 4.4)
        c = (5, 2.2); box(ax, 3.9, 1.75, 2.2, .9, 'Betrieb\nHof Hasetal' if l == 'de' else 'Farm\nHof Hasetal', fc=GRN)
        A = [((0.0, 3.2), 'Lohnunternehmer' if l == 'de' else 'Contractor'), ((7.6, 3.2), 'Hersteller, Cloud' if l == 'de' else 'Maker, cloud'), ((0.0, .3), 'Berater, FMIS' if l == 'de' else 'Advisor, FMIS'), ((7.6, .3), 'Behörde (GAP)' if l == 'de' else 'Authority (CAP)')]
        ends = [((2.4, 3.4), (3.9, 2.45)), ((7.6, 3.4), (6.1, 2.45)), ((2.4, 1.2), (3.9, 1.95)), ((7.6, 1.2), (6.1, 1.95))]
        for ((x, y), n), (a, b) in zip(A, ends):
            box(ax, x, y, 2.4, .9, n); arrow(ax, a, b)
        save(fig, 'akteure', l)

# ---------- ER (Elmasri/Navathe) und relationales Schema
from matplotlib.patches import Ellipse, Polygon
def _er_draw(l):
    fig, ax = plt.subplots(figsize=(12.5, 6.4)); ax.set_xlim(0, 12.5); ax.set_ylim(-1.0, 6.0); ax.axis('off'); ax.set_aspect('equal')
    FS = 11
    def ln(a, b, dbl=False):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=NAVY, lw=1.6, zorder=1)
        if dbl:
            import numpy as _n; d = _n.array([b[1]-a[1], a[0]-b[0]], float); d = d/_n.linalg.norm(d)*.05
            ax.plot([a[0]+d[0], b[0]+d[0]], [a[1]+d[1], b[1]+d[1]], color='white', lw=1.0, zorder=2)
    def ent(x, y, t, weak=False, hw=.9):
        ax.add_patch(Rectangle((x-hw, y-.35), 2*hw, .7, fc='#DCE6F4', ec=NAVY, lw=2, zorder=3))
        if weak: ax.add_patch(Rectangle((x-.82, y-.27), 1.64, .54, fc='none', ec=NAVY, lw=1.4, zorder=3))
        ax.text(x, y, t, ha='center', va='center', fontsize=FS+1, fontweight='bold', zorder=4)
    def rel(x, y, t, ident=False):
        pts = [(x, y+.55), (x+.95, y), (x, y-.55), (x-.95, y)]
        ax.add_patch(Polygon(pts, fc='#FFF2CC', ec=NAVY, lw=2, zorder=3))
        if ident: ax.add_patch(Polygon([(x, y+.45), (x+.78, y), (x, y-.45), (x-.78, y)], fc='none', ec=NAVY, lw=1.3, zorder=3))
        ax.text(x, y, t, ha='center', va='center', fontsize=FS-1, zorder=4)
    def attr(x, y, t, to, key=False, partial=False, w=1.45):
        ln((x, y), to)
        ax.add_patch(Ellipse((x, y), w, .56, fc='white', ec=NAVY, lw=1.5, zorder=3))
        tt = ax.text(x, y, t, ha='center', va='center', fontsize=FS-1, zorder=4)
        if key or partial:
            half = .042 * len(t) * .62 + .05
            ax.plot([x-half-.05, x+half+.05], [y-.14, y-.14], color='black', lw=1.3, ls='-' if key else (0, (2, 1.5)), zorder=5)
    def card(x, y, t): ax.text(x, y, t, ha='center', va='center', fontsize=FS+1, color=RED, fontweight='bold', zorder=5, bbox=dict(fc='white', ec='none', pad=.5))
    de = l == 'de'
    N = dict(betrieb='Betrieb' if de else 'Farm', schlag='Schlag' if de else 'Field', kultur='Kultur' if de else 'Crop', mass='Maßnahme' if de else 'Operation', mittel='Betriebsmittel' if de else 'Input')
    R = dict(bes='besitzt' if de else 'owns', bau='baut an' if de else 'grows', erh='erhält' if de else 'receives', ver='verwendet' if de else 'uses')
    ent(1.3, 3.2, N['betrieb']); ent(5.4, 3.2, N['schlag']); ent(9.6, 3.2, N['kultur']); ent(5.4, .9, N['mass']); ent(10.4, .9, N['mittel'], hw=1.15)
    rel(3.35, 3.2, R['bes']); rel(7.5, 3.2, R['bau']); rel(5.4, 2.05, R['erh']); rel(7.9, .9, R['ver'])
    ln((2.2, 3.2), (2.4, 3.2)); ln((4.3, 3.2), (4.5, 3.2)); ln((6.3, 3.2), (6.55, 3.2)); ln((8.45, 3.2), (8.7, 3.2))
    ln((5.4, 2.6), (5.4, 2.55)); ln((5.4, 2.55), (5.4, 2.85)); ln((5.4, 1.5), (5.4, 1.25))
    ln((6.3, .9), (6.95, .9)); ln((8.85, .9), (9.25, .9))
    card(2.2, 3.5, '1'); card(4.5, 3.5, 'N'); card(6.3, 3.5, 'N'); card(8.7, 3.5, 'M'); card(5.65, 2.75, '1'); card(5.65, 1.4, 'N'); card(6.5, 1.15, 'N'); card(9.05, 1.15, '1')
    attr(.8, 4.9, 'betrieb_id', (1.15, 3.55), key=True); attr(2.3, 4.9, 'name', (1.45, 3.55))
    attr(4.4, 4.9, 'schlag_id', (5.1, 3.55), key=True); attr(6.05, 4.9, 'bezeichnung', (5.7, 3.55), w=1.65); attr(3.7, 2.25, 'flaeche_ha', (4.9, 3.0), w=1.5)
    attr(7.5, 1.95 + .0, 'jahr', (7.5, 2.65), w=1.0)
    attr(9.0, 4.9, 'kultur_id', (9.4, 3.55), key=True); attr(10.6, 4.9, 'name', (9.9, 3.55))
    attr(3.1, -.35, 'massnahme_id', (4.7, .55), key=True, w=1.9); attr(4.75, -.35, 'datum', (5.1, .55), w=1.0); attr(5.9, -.35, 'art', (5.5, .55), w=.9); attr(7.35, -.35, 'menge_kg_ha', (5.9, .55), w=1.7)
    attr(9.0, -.35, 'mittel_id', (10.0, .55), key=True, w=1.3); attr(10.4, -.35 - .0, 'name', (10.4, .55), w=1.0); attr(11.7, -.35, 'typ', (10.8, .55), w=.9); attr(11.2, 2.0, 'n_gehalt_prozent', (10.8, 1.25), w=2.1)
    return fig
def er_en():
    for l in LANGS: save(_er_draw(l), 'er-elmasri', l)
def schema():
    T = {
     'betrieb': (.2, 4.0, [('betrieb_id', 'PK'), ('name', '')]),
     'schlag': (3.4, 3.3, [('schlag_id', 'PK'), ('betrieb_id', 'FK'), ('bezeichnung', ''), ('flaeche_ha', '')]),
     'anbau': (6.8, 3.7, [('anbau_id', 'PK'), ('schlag_id', 'FK'), ('jahr', ''), ('kultur_id', 'FK')]),
     'kultur': (10.0, 4.0, [('kultur_id', 'PK'), ('name', '')]),
     'massnahme': (3.4, -.3, [('massnahme_id', 'PK'), ('schlag_id', 'FK'), ('datum', ''), ('art', ''), ('mittel_id', 'FK'), ('menge_kg_ha', '')]),
     'betriebsmittel': (7.4, .3, [('mittel_id', 'PK'), ('name', ''), ('typ', ''), ('n_gehalt_prozent', '')]),
    }
    W = 2.4; RH = .38
    for l in LANGS:
        fig, ax = plt.subplots(figsize=(12.5, 6.2)); ax.set_xlim(0, 12.6); ax.set_ylim(-.4, 6.1); ax.axis('off'); ax.set_aspect('equal')
        pos = {}
        for n, (x, y, rows) in T.items():
            h = RH * (len(rows) + 1); top = y + h
            ax.add_patch(Rectangle((x, y), W, h, fc='white', ec=NAVY, lw=2, zorder=2)); ax.add_patch(Rectangle((x, top - RH), W, RH, fc=NAVY, zorder=3))
            ax.text(x + W / 2, top - RH / 2, n, color='white', ha='center', va='center', fontweight='bold', zorder=4)
            pos[n] = {'x': x, 'top': top, 'rows': {}}
            for j, (a, f) in enumerate(rows):
                yy = top - RH * (j + 1) - RH / 2; pos[n]['rows'][a] = yy
                if 'PK' in f: ax.add_patch(Rectangle((x, yy - RH / 2), W, RH, fc='#FFF2CC', zorder=2))
                elif 'FK' in f: ax.add_patch(Rectangle((x, yy - RH / 2), W, RH, fc='#DCE6F4', zorder=2))
                ax.text(x + .12, yy, a, va='center', fontsize=11, fontweight='bold' if 'PK' in f else 'normal', zorder=4)
                if 'PK' in f: ax.plot([x + .12, x + .12 + .095 * len(a)], [yy - .13, yy - .13], color='black', lw=1.2, zorder=5)
                if f: ax.text(x + W - .1, yy, f, va='center', ha='right', fontsize=9, color=RED, fontweight='bold', zorder=4)
        def fk(n1, a1, n2, side1, side2, rad=0):
            x1 = pos[n1]['x'] + (W if side1 == 'r' else 0); y1 = pos[n1]['rows'][a1]
            x2 = pos[n2]['x'] + (W if side2 == 'r' else 0); y2 = pos[n2]['rows'][list(pos[n2]['rows'])[0]]
            ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>', mutation_scale=16, color=RED, lw=1.8, connectionstyle=f'arc3,rad={rad}', zorder=6))
        fk('schlag', 'betrieb_id', 'betrieb', 'l', 'r'); fk('anbau', 'schlag_id', 'schlag', 'l', 'r', .0); fk('anbau', 'kultur_id', 'kultur', 'r', 'l')
        fk('massnahme', 'schlag_id', 'schlag', 'l', 'l', -.6); fk('massnahme', 'mittel_id', 'betriebsmittel', 'r', 'l')
        yl = 5.85; ax.add_patch(Rectangle((.3, yl - .12), .3, .24, fc='#FFF2CC', ec=GRY)); ax.text(.7, yl, 'PK = ' + ('Primärschlüssel (unterstrichen)' if l == 'de' else 'primary key (underlined)'), va='center', fontsize=11)
        ax.add_patch(Rectangle((4.8, yl - .12), .3, .24, fc='#DCE6F4', ec=GRY)); ax.text(5.2, yl, 'FK = ' + ('Fremdschlüssel' if l == 'de' else 'foreign key'), va='center', fontsize=11)
        ax.add_patch(FancyArrowPatch((8.0, yl), (8.6, yl), arrowstyle='-|>', mutation_scale=14, color=RED, lw=1.8)); ax.text(8.75, yl, ('verweist auf den PK' if l == 'de' else 'references the PK'), va='center', fontsize=11)
        save(fig, 'schema', l)

def normalisiert():
    for l in LANGS:
        de = l == 'de'
        TB = {
         'schlag': (.2, 3.3, 5.0, [('id', 'PK'), ('bezeichnung' if de else 'name', ''), ('ha', '')], [('1', 'Schlag 1' if de else 'Field 1', '13,5'), ('2', 'Schlag 2' if de else 'Field 2', '13,5'), ('3', 'Schlag 3' if de else 'Field 3', '13,5')]),
         'betriebsmittel': (.2, .7, 5.0, [('id', 'PK'), ('name', ''), ('N %', '')], [('1', 'KAS 27' if de else 'CAN 27', '27'), ('2', 'Harnstoff' if de else 'Urea', '46')]),
         'massnahme': (7.0, 1.6, 5.0, [('id', 'PK'), ('schlag', 'FK'), ('datum' if de else 'date', ''), ('mittel' if de else 'input', 'FK'), ('kg/ha', '')], [('1', '1', '10.03.', '1', '250'), ('2', '1', '20.04.', '1', '200'), ('3', '2', '05.04.', '2', '150'), ('4', '3', '12.05.', '1', '444')]),
        }
        fig, ax = plt.subplots(figsize=(12, 5.3)); ax.set_xlim(0, 12); ax.set_ylim(-.1, 5.3); ax.axis('off'); ax.set_aspect('equal')
        RH = .4; geo = {}
        for n, (x, y, w, cols, rows) in TB.items():
            h = RH * (len(rows) + 2); top = y + h; cw = w / len(cols)
            ax.add_patch(Rectangle((x, y), w, h, fc='white', ec=NAVY, lw=2, zorder=2)); ax.add_patch(Rectangle((x, top - RH), w, RH, fc=NAVY, zorder=3))
            ax.text(x + w / 2, top - RH / 2, n, color='white', ha='center', va='center', fontweight='bold', zorder=4)
            for j, (c, f) in enumerate(cols):
                cx = x + j * cw; yy = top - RH * 1.5
                ax.add_patch(Rectangle((cx, top - 2 * RH), cw, RH, fc='#FFF2CC' if 'PK' in f else ('#DCE6F4' if 'FK' in f else '#F2F2F2'), ec=GRY, lw=.6, zorder=3))
                ax.text(cx + .1, top - 1.5 * RH, c, va='center', fontweight='bold', fontsize=11, zorder=4)
                if 'PK' in f: ax.plot([cx + .1, cx + .1 + .1 * len(c)], [top - 1.5 * RH - .13] * 2, color='black', lw=1.2, zorder=5)
            for r, row in enumerate(rows):
                for j, v in enumerate(row): ax.text(x + j * cw + .1, top - 2 * RH - RH * (r + .5), v, va='center', fontsize=11, zorder=4)
                if r: ax.plot([x, x + w], [top - 2 * RH - RH * r] * 2, color='#D0D0D0', lw=.8, zorder=3)
            geo[n] = (x, y, w, top)
        def arr(a, b, rad=0): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=16, color=RED, lw=1.8, connectionstyle=f'arc3,rad={rad}', zorder=6))
        arr((7.0, 3.4), (5.2, 4.1), .0); arr((7.0, 2.0), (5.2, 1.55), .0)
        ax.text(6.1, 4.1, 'schlag → schlag.id' if de else 'schlag → schlag.id', ha='center', fontsize=9, color=RED); ax.text(6.1, 1.2, ('mittel → betriebsmittel.id' if de else 'input → betriebsmittel.id'), ha='center', fontsize=9, color=RED)
        ax.add_patch(Rectangle((.2, .08), .3, .24, fc='#FFF2CC', ec=GRY)); ax.text(.6, .2, 'PK ' + ('Primärschlüssel (unterstrichen)' if de else 'primary key (underlined)'), va='center', fontsize=10)
        ax.add_patch(Rectangle((6.2, .08), .3, .24, fc='#DCE6F4', ec=GRY)); ax.text(6.6, .2, 'FK ' + ('Fremdschlüssel' if de else 'foreign key'), va='center', fontsize=10)
        save(fig, 'normalisiert', l)

def sensoren():
    import random
    from datetime import datetime, timedelta
    random.seed(1); vwc = {1: .30, 2: .28, 3: .33}; ser = {1: [], 2: [], 3: []}
    for i in range(600):
        for sn in (1, 2, 3):
            vwc[sn] = min(.5, max(.1, vwc[sn] + random.gauss(-.0003, .002)))
            if sn == 2 and 200 <= i < 260: ser[2].append(None); continue
            w = vwc[sn]
            if sn == 3 and i >= 400: w = .331
            if sn == 1 and i == 300: w = 1.9
            ser[sn].append(w)
    h = [i / 6 for i in range(600)]
    for l in LANGS:
        de = l == 'de'
        fig, axs = plt.subplots(1, 3, figsize=(12, 3.8))
        T = [('Schlag 1: Ausreißer' if de else 'Field 1: outlier'), ('Schlag 2: Ausfall' if de else 'Field 2: outage'), ('Schlag 3: festhängend' if de else 'Field 3: stuck')]
        for ax, sn, t in zip(axs, (1, 2, 3), T):
            y = [float('nan') if v is None else v for v in ser[sn]]
            ax.plot(h, y, color=NAVY, lw=1.6)
            ax.set_title(t, color=NAVY, fontsize=12); ax.set_xlabel('Stunden seit 1.5.' if de else 'hours since 1 May'); ax.spines[['top', 'right']].set_visible(False)
            if sn == 1:
                ax.set_ylim(0, 2.1); ax.plot([50], [1.9], 'o', color=RED, ms=9); ax.annotate('1,9' if de else '1.9', (50, 1.9), (68, 1.85), color=RED, fontweight='bold', fontsize=12, arrowprops=dict(arrowstyle='-', color=RED))
                ax.set_ylabel('Bodenfeuchte (m³/m³)' if de else 'soil moisture (m³/m³)')
            else:
                ax.set_ylim(.1, .5)
            if sn == 2: ax.axvspan(200 / 6, 260 / 6, color=RED, alpha=.15); ax.text(230 / 6, .45, '10 h 10 min', color=RED, ha='center', fontweight='bold')
            if sn == 3: ax.axvline(400 / 6, color=RED, ls='--'); ax.text(405 / 6, .42, '0,331' if de else '0.331', color=RED, fontweight='bold')
        fig.tight_layout(); save(fig, 'sensoren', l)

if __name__ == '__main__':
    for f in (hofkarte, kreislauf, lebenszyklus, er, rasterstufen, gnss, mqtt, baender, wetter, api, pipeline, zwilling, fair, akteure, er_en, schema, normalisiert, sensoren):
        f(); print(f.__name__)
