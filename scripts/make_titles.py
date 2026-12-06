"""Titelbilder (handgezeichneter Stil) fuer alle 14 Vorlesungen, DE + EN -> assets/titel/vlNN-{de,en}.svg
Zeigt Landwirt/in mit Tablet und die Themen der Vorlesung als Skizzenkarten."""
import os, sys, json, re, textwrap
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon, Ellipse, Circle, FancyBboxPatch
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf'
fm.fontManager.addfont(FONT)
plt.rcParams.update({'font.family': 'Comic Relief', 'svg.fonttype': 'path'})
INK, NAVY, CYAN = '#2b2b2b', '#004E7C', '#00B0F0'
PAPER = '#FBF6E9'
rng = np.random.default_rng(5)

def wob(x, y, amp=1.2, n=None):
    x = np.asarray(x, float); y = np.asarray(y, float)
    k = len(x)
    # dichter machen und leicht wackeln lassen
    t = np.linspace(0, 1, k); tt = np.linspace(0, 1, max(k, 40))
    xs, ys = np.interp(tt, t, x), np.interp(tt, t, y)
    nx = np.cumsum(rng.normal(0, .35, len(tt))); ny = np.cumsum(rng.normal(0, .35, len(tt)))
    nx -= np.linspace(nx[0], nx[-1], len(tt)); ny -= np.linspace(ny[0], ny[-1], len(tt))
    return xs + amp * nx, ys + amp * ny

def line(ax, pts, c=INK, lw=1.8, amp=.9, z=5, **k):
    x, y = zip(*pts); ax.plot(*wob(x, y, amp), c=c, lw=lw, solid_capstyle='round', solid_joinstyle='round', zorder=z, **k)

def poly(ax, pts, fc, ec=INK, lw=1.8, z=4, amp=.8, closed=True, alpha=1):
    x, y = zip(*pts)
    if closed: x, y = list(x) + [x[0]], list(y) + [y[0]]
    xs, ys = wob(x, y, amp)
    ax.fill(xs, ys, fc=fc, ec='none', zorder=z, alpha=alpha)
    ax.plot(xs, ys, c=ec, lw=lw, zorder=z + .1, solid_capstyle='round', solid_joinstyle='round')

def ell(ax, cx, cy, rx, ry, fc='none', ec=INK, lw=1.8, z=5, a0=0, a1=360):
    th = np.radians(np.linspace(a0, a1, 50))
    xs, ys = wob(cx + rx * np.cos(th), cy + ry * np.sin(th), .6)
    if fc != 'none': ax.fill(xs, ys, fc=fc, ec='none', zorder=z)
    ax.plot(xs, ys, c=ec, lw=lw, zorder=z + .1, solid_capstyle='round')

def rbox(ax, x, y, w, h, fc, ec=INK, lw=1.8, z=4, r=8):
    pts = []
    for cx, cy, a in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        th = np.radians(np.linspace(a, a + 90, 8)); pts += list(zip(cx + r * np.cos(th), cy + r * np.sin(th)))
    poly(ax, pts, fc, ec, lw, z)

# ------------------------------------------------------------------ Icons (Box 0..S um (cx, cy))
def ic(ax, name, cx, cy, S=44):
    u = S / 2.0
    X = lambda a: cx + a * u; Y = lambda b: cy + b * u
    P = lambda *pp: [(X(a), Y(b)) for a, b in pp]
    L = lambda *pp, **k: line(ax, P(*pp), **k)
    if name == 'database':
        for i, yy in enumerate((.55, .0, -.55)):
            ell(ax, X(0), Y(yy), .8 * u, .28 * u, fc='#CDE8F6' if i else '#9FD3F0', z=6 + i * 0)
        L((-.8, .55), (-.8, -.55)); L((.8, .55), (.8, -.55)); L((-.8, -.55), (-.8, -.8)); L((.8, -.55), (.8, -.8))
        ell(ax, X(0), Y(-.8), .8 * u, .28 * u, a0=180, a1=360)
    elif name == 'globe':
        ell(ax, X(0), Y(0), .9 * u, .9 * u, fc='#CDE8F6'); ell(ax, X(0), Y(0), .4 * u, .9 * u, lw=1.2)
        L((-.9, 0), (.9, 0), lw=1.2); L((-.7, .5), (.7, .5), lw=1.2); L((-.7, -.5), (.7, -.5), lw=1.2)
    elif name == 'layers':
        for k, fc in enumerate(('#BFE3C0', '#CDE8F6', '#FFE9A8')):
            poly(ax, P((-.9, -.5 + k * .5), (0, -.9 + k * .5), (.9, -.5 + k * .5), (0, -.1 + k * .5)), fc, z=6 + k)
    elif name == 'doc':
        poly(ax, P((-.6, -.9), (.6, -.9), (.6, .6), (.3, .9), (-.6, .9)), '#FFFFFF', z=6)
        for yy in (.4, .05, -.3, -.65): L((-.4, yy), (.35, yy), lw=1.2, z=7)
    elif name == 'warning':
        poly(ax, P((-.95, -.8), (.95, -.8), (0, .9)), '#FFD966', z=6); L((0, .45), (0, -.15), lw=2.4, z=7); ell(ax, X(0), Y(-.5), .07 * u, .07 * u, fc=INK, z=7)
    elif name == 'overlap':
        ell(ax, X(-.3), Y(0), .65 * u, .65 * u, fc='#FFB3A7'); ell(ax, X(.3), Y(0), .65 * u, .65 * u, fc='#9FD3F0')
    elif name == 'polygon':
        poly(ax, P((-.8, -.4), (-.3, .8), (.6, .6), (.8, -.2), (.1, -.8)), '#BFE3C0', z=6)
        for a, b in ((-.8, -.4), (-.3, .8), (.6, .6), (.8, -.2), (.1, -.8)): ell(ax, X(a), Y(b), .09 * u, .09 * u, fc=INK, z=8)
    elif name == 'grid':
        for i in range(4):
            for j in range(4):
                fc = ['#E3F2E1', '#BFE3C0', '#8FCB93', '#5FB36A'][(i + j) % 4]
                poly(ax, P((-.9 + i * .45, -.9 + j * .45), (-.45 + i * .45, -.9 + j * .45), (-.45 + i * .45, -.45 + j * .45), (-.9 + i * .45, -.45 + j * .45)), fc, lw=1, z=6, amp=.3)
    elif name == 'pin':
        poly(ax, P((0, -.9), (-.5, .15), (-.4, .6), (0, .9), (.4, .6), (.5, .15)), '#F28C82', z=6); ell(ax, X(0), Y(.35), .17 * u, .17 * u, fc='white', z=8)
    elif name == 'tractor':
        poly(ax, P((-.9, -.2), (-.9, .3), (-.1, .3), (-.1, .8), (.35, .8), (.35, -.2)), '#8FCB93', z=6)
        ell(ax, X(-.5, ), Y(-.4), .4 * u, .4 * u, fc='#555555', z=7); ell(ax, X(.55), Y(-.5), .28 * u, .28 * u, fc='#555555', z=7)
        L((.0, .8), (.0, 1.0), lw=1.5)
    elif name == 'sensor':
        L((0, -.9), (0, .2), lw=2.4); poly(ax, P((-.35, .2), (.35, .2), (.3, .6), (-.3, .6)), '#FFD966', z=6)
        for r in (.5, .85): ell(ax, X(0), Y(.6), r * u, r * u, a0=30, a1=150, lw=1.4)
    elif name == 'broker':
        for a, b in ((-.8, .6), (-.8, -.6), (.8, .6), (.8, -.6)):
            L((a, b), (0, 0), lw=1.4); ell(ax, X(a), Y(b), .2 * u, .2 * u, fc='#FFD966', z=7)
        ell(ax, X(0), Y(0), .35 * u, .35 * u, fc='#9FD3F0', z=8)
    elif name == 'cloud':
        for a, b, r in ((-.4, -.1, .45), (.1, .25, .55), (.55, -.1, .4)): ell(ax, X(a), Y(b), r * u, r * u, fc='#EAF4FB', z=6)
        poly(ax, P((-.7, -.5), (.9, -.5), (.9, -.05), (-.7, -.05)), '#EAF4FB', ec='none', z=6.5, lw=0)
        for a in (-.4, 0, .4): L((a, -.65), (a - .12, -.95), lw=1.4, c=NAVY)
    elif name == 'thermo':
        poly(ax, P((-.15, .85), (.15, .85), (.15, -.2), (-.15, -.2)), 'white', z=6); ell(ax, X(0), Y(-.5), .38 * u, .38 * u, fc='#F28C82', z=7)
        poly(ax, P((-.06, -.3), (.06, -.3), (.06, .4), (-.06, .4)), '#F28C82', ec='none', z=8, lw=0)
    elif name == 'sun':
        ell(ax, X(0), Y(0), .4 * u, .4 * u, fc='#FFD966')
        for a in np.radians(np.arange(0, 360, 45)): L((.6 * np.cos(a), .6 * np.sin(a)), (.95 * np.cos(a), .95 * np.sin(a)), lw=1.6)
    elif name == 'satellite':
        poly(ax, P((-.25, -.2), (.25, -.2), (.25, .3), (-.25, .3)), '#C9C9C9', z=7)
        poly(ax, P((-.95, -.1), (-.4, -.1), (-.4, .25), (-.95, .25)), '#5FA8D3', z=6); poly(ax, P((.4, -.1), (.95, -.1), (.95, .25), (.4, .25)), '#5FA8D3', z=6)
        for a in (-.4, 0, .4): L((a, -.4), (a - .15, -.85), lw=1.2, ls=':')
    elif name == 'leaf':
        poly(ax, P((-.8, -.7), (-.7, .1), (-.2, .7), (.8, .8), (.7, 0), (.2, -.6)), '#7FC47F', z=6); L((-.8, -.8), (.4, .3), lw=1.4, z=7)
    elif name == 'search':
        ell(ax, X(-.15), Y(.15), .5 * u, .5 * u, fc='#EAF4FB'); L((.2, -.2), (.8, -.8), lw=3)
    elif name == 'chart':
        for k, h in enumerate((.4, .9, .65, 1.4)): poly(ax, P((-.85 + k * .45, -.8), (-.5 + k * .45, -.8), (-.5 + k * .45, -.8 + h), (-.85 + k * .45, -.8 + h)), ['#9FD3F0', '#7FC47F', '#FFD966', '#F28C82'][k], z=6, lw=1.4)
    elif name == 'line':
        poly(ax, P((-.9, -.9), (.9, -.9), (.9, .9), (-.9, .9)), '#FFFFFF', z=5, lw=1.4); L((-.9, -.9), (-.9, .9), lw=1.4); L((-.9, -.9), (.9, -.9), lw=1.4)
        L((-.8, -.5), (-.4, .0), (0, -.2), (.4, .5), (.8, .35), c=NAVY, lw=2.2, z=7)
    elif name == 'zones':
        poly(ax, P((-.9, -.8), (.9, -.8), (.9, .8), (-.9, .8)), '#E3F2E1', z=5, lw=1.4)
        poly(ax, P((-.9, -.1), (-.2, -.2), (.1, .8), (-.9, .8)), '#5FB36A', z=6, lw=1.2); poly(ax, P((.1, .8), (.9, .8), (.9, .1), (.3, .2)), '#BFE3C0', z=6, lw=1.2)
    elif name == 'drone':
        poly(ax, P((-.3, -.1), (.3, -.1), (.3, .2), (-.3, .2)), '#C9C9C9', z=7); 
        for a in (-.8, .8): L((a, .35), (a, .0), lw=1.4); L((a - .3, .4), (a + .3, .4), lw=2.4); L((a, .0), (a * .35, .05), lw=1.4)
    elif name == 'brain':
        for a, b in ((-.6, .3), (-.2, .7), (.3, .6), (.7, .2), (.55, -.4), (0, -.7), (-.55, -.45)): ell(ax, X(a), Y(b), .3 * u, .3 * u, fc='#F7C6D3', z=6)
        for a, b in ((-.1, .2), (.1, -.2)): ell(ax, X(a), Y(b), .3 * u, .3 * u, fc='#F7C6D3', z=7)
    elif name == 'check':
        poly(ax, P((-.7, -.9), (.7, -.9), (.7, .8), (-.7, .8)), 'white', z=5, lw=1.4); poly(ax, P((-.3, .8), (.3, .8), (.3, 1.0), (-.3, 1.0)), '#C9C9C9', z=6, lw=1.2)
        L((-.4, .1), (-.15, -.2), (.3, .45), c='#2E9E4F', lw=3.2, z=8); L((-.4, -.45), (.3, -.45), lw=1.2, z=7)
    elif name == 'funnel':
        poly(ax, P((-.9, .8), (.9, .8), (.15, -.1), (.15, -.9), (-.15, -.7), (-.15, -.1)), '#CDE8F6', z=6)
    elif name == 'puzzle':
        poly(ax, P((-.8, -.8), (.0, -.8), (.0, 0), (-.8, 0)), '#FFD966', z=6); poly(ax, P((.1, -.8), (.9, -.8), (.9, 0), (.1, 0)), '#9FD3F0', z=6)
        poly(ax, P((-.8, .1), (.0, .1), (.0, .9), (-.8, .9)), '#BFE3C0', z=6); L((.1, .1), (.9, .1), (.9, .9), (.1, .9), (.1, .1), ls='--', lw=1.4)
    elif name == 'cycle':
        ell(ax, X(0), Y(0), .75 * u, .75 * u, a0=30, a1=320, lw=2.4); L((.55, .6), (.7, .2), (.25, .3), lw=2.4)
    elif name == 'tag':
        poly(ax, P((-.9, .0), (-.3, .7), (.9, .7), (.9, -.7), (-.3, -.7)), '#FFD966', z=6); ell(ax, X(-.4, ), Y(0), .12 * u, .12 * u, fc='white', z=8)
    elif name == 'plug':
        poly(ax, P((-.5, -.3), (.5, -.3), (.5, .5), (-.5, .5)), '#9FD3F0', z=6); L((-.25, .5), (-.25, .9), lw=3); L((.25, .5), (.25, .9), lw=3); L((0, -.3), (0, -.9), lw=3)
    elif name == 'book':
        poly(ax, P((-.9, -.7), (0, -.5), (0, .8), (-.9, .6)), '#F7C6D3', z=6); poly(ax, P((0, -.5), (.9, -.7), (.9, .6), (0, .8)), '#FFE9A8', z=6)
    elif name == 'question':
        ell(ax, X(0), Y(0), .9 * u, .9 * u, fc='#FFE9A8'); ax.text(X(0), Y(-.05), '?', ha='center', va='center', fontsize=S * .8, color=INK, zorder=9)
    elif name == 'network':
        pts = ((-.8, .5), (-.8, -.5), (0, .7), (0, -.1), (0, -.8), (.8, .1))
        for a, b in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 5), (3, 5), (4, 5)): L(pts[a], pts[b], lw=1.2)
        for a, b in pts: ell(ax, X(a), Y(b), .17 * u, .17 * u, fc='#9FD3F0', z=7)
    elif name == 'image':
        poly(ax, P((-.9, -.7), (.9, -.7), (.9, .7), (-.9, .7)), '#EAF4FB', z=5); poly(ax, P((-.9, -.7), (-.3, .1), (.1, -.4), (.5, .0), (.9, -.7)), '#7FC47F', z=6, lw=1.2); ell(ax, X(.5), Y(.4), .15 * u, .15 * u, fc='#FFD966', z=7)
    elif name == 'chat':
        poly(ax, P((-.9, -.4), (.9, -.4), (.9, .8), (-.9, .8)), '#EAF4FB', z=5); poly(ax, P((-.5, -.4), (-.5, -.9), (0, -.4)), '#EAF4FB', z=5)
        for yy in (.45, .15): L((-.65, yy), (.65 - (.0 if yy > .3 else .4), yy), lw=1.2)
    elif name == 'blocks':
        for a, b, fc in ((-.9, -.9, '#9FD3F0'), (.0, -.9, '#FFD966'), (-.45, .0, '#BFE3C0')): poly(ax, P((a, b), (a + .9, b), (a + .9, b + .9), (a, b + .9)), fc, z=6)
    elif name == 'flow':
        for a, fc in ((-.8, '#9FD3F0'), (-.1, '#FFD966'), (.6, '#BFE3C0')):
            poly(ax, P((a, -.3), (a + .45, -.3), (a + .45, .3), (a, .3)), fc, z=6, lw=1.4)
        L((-.33, 0), (-.17, 0), lw=1.6); L((.37, 0), (.53, 0), lw=1.6)
    elif name == 'gear':
        for a in np.radians(np.arange(0, 360, 45)): L((.6 * np.cos(a), .6 * np.sin(a)), (.95 * np.cos(a), .95 * np.sin(a)), lw=4)
        ell(ax, X(0), Y(0), .65 * u, .65 * u, fc='#C9C9C9'); ell(ax, X(0), Y(0), .25 * u, .25 * u, fc='white', z=8)
    elif name == 'cube':
        poly(ax, P((-.6, -.4), (.2, -.4), (.2, .4), (-.6, .4)), '#9FD3F0', z=6); poly(ax, P((.2, -.4), (.7, -.7 + .3), (.7, .3), (.2, .4)), '#5FA8D3', z=6); poly(ax, P((-.6, .4), (.2, .4), (.7, .3 + .2), (-.1, .7 + .1)), '#CDE8F6', z=6)
    elif name == 'paragraph':
        ax.text(X(0), Y(-.05), '§', ha='center', va='center', fontsize=S * .8, color=NAVY, zorder=9)
    elif name == 'shield':
        poly(ax, P((-.7, .8), (.7, .8), (.7, -.1), (0, -.95), (-.7, -.1)), '#9FD3F0', z=6); L((-.3, -.05), (-.05, -.35), (.4, .3), c='white', lw=3.2, z=8)
    elif name == 'scale':
        L((0, .9), (0, -.8), lw=2.2); L((-.8, .5), (.8, .5), lw=2.2); L((-.8, .5), (-1.0, -.1), (-.6, -.1), (-.8, .5), lw=1.4); L((.8, .5), (.6, -.1), (1.0, -.1), (.8, .5), lw=1.4); L((-.4, -.8), (.4, -.8), lw=2.4)
    elif name == 'list':
        for k, yy in enumerate((.6, .1, -.4)): L((-.8, yy), (-.55, yy - .15), (-.35, yy + .15), c='#2E9E4F', lw=2.2); L((-.1, yy), (.9, yy), lw=1.4)
    elif name == 'code':
        ax.text(X(0), Y(0), '</>', ha='center', va='center', fontsize=S * .55, color=NAVY, zorder=9)
    elif name == 'xml':
        ax.text(X(0), Y(0), '<xml>', ha='center', va='center', fontsize=S * .38, color=NAVY, zorder=9)

# ------------------------------------------------------------------ Landwirt/in
def farmer(ax, x, y, s=1.0):
    S = lambda a, b: (x + a * s, y + b * s)
    # Schatten
    ell(ax, x, y - 2, 42 * s, 7 * s, fc='#C8D8B0', ec='none', z=2)
    # Beine / Stiefel
    for dx in (-10, 10):
        poly(ax, [S(dx - 6, 0), S(dx + 6, 0), S(dx + 5, 40), S(dx - 5, 40)], '#3C6E9E', z=5)
        poly(ax, [S(dx - 9, 0), S(dx + 9, 0), S(dx + 9, 10), S(dx - 8, 12)], '#6B4A2B', z=6, lw=1.4)
    # Koerper (Latzhose + Hemd)
    poly(ax, [S(-24, 40), S(24, 40), S(22, 100), S(-22, 100)], '#3C6E9E', z=6)
    poly(ax, [S(-22, 100), S(22, 100), S(20, 78), S(-20, 78)], '#E8433F', ec=INK, z=6.5, alpha=.0)
    poly(ax, [S(-20, 100), S(20, 100), S(14, 78), S(-14, 78)], '#F2C14E', z=6.6, lw=1.2)
    # Arme (zum Tablet)
    line(ax, [S(-22, 96), S(-34, 80), S(-14, 70)], c=INK, lw=7 * s, z=7); line(ax, [S(-22, 96), S(-34, 80), S(-14, 70)], c='#F2C14E', lw=4.6 * s, z=7.1)
    line(ax, [S(22, 96), S(32, 80), S(14, 68)], c=INK, lw=7 * s, z=7); line(ax, [S(22, 96), S(32, 80), S(14, 68)], c='#F2C14E', lw=4.6 * s, z=7.1)
    # Tablet
    poly(ax, [S(-18, 60), S(18, 60), S(18, 84), S(-18, 84)], '#2f3a46', z=8, lw=1.6)
    poly(ax, [S(-15, 63), S(15, 63), S(15, 81), S(-15, 81)], '#BFE3F7', ec='none', z=8.2, lw=0)
    line(ax, [S(-12, 68), S(-5, 74), S(2, 66), S(12, 77)], c=NAVY, lw=1.6, z=8.4)
    for dx in (-8, 0, 8): ell(ax, x + dx * s, y + 65.5 * s, 1.1 * s, 1.1 * s, fc=INK, ec='none', z=8.5)
    # Haende
    ell(ax, *S(-14, 70), 4.5 * s, 4.5 * s, fc='#F3C6A0', z=9); ell(ax, *S(14, 68), 4.5 * s, 4.5 * s, fc='#F3C6A0', z=9)
    # Hals + Kopf
    poly(ax, [S(-5, 100), S(5, 100), S(5, 108), S(-5, 108)], '#F3C6A0', z=5.5, lw=1.2)
    ell(ax, *S(0, 122), 15 * s, 16 * s, fc='#F3C6A0', z=7)
    ell(ax, *S(-5.5, 124), 1.6 * s, 2 * s, fc=INK, ec='none', z=9); ell(ax, *S(5.5, 124), 1.6 * s, 2 * s, fc=INK, ec='none', z=9)
    ell(ax, *S(0, 119), 6 * s, 4 * s, ec=INK, lw=1.4, z=9, a0=200, a1=340)
    ell(ax, *S(-9, 119), 2.6 * s, 1.8 * s, fc='#F2A6A0', ec='none', z=8.5); ell(ax, *S(9, 119), 2.6 * s, 1.8 * s, fc='#F2A6A0', ec='none', z=8.5)
    # Strohhut
    poly(ax, [S(-30, 133), S(30, 133), S(26, 139), S(-26, 139)], '#E8C766', z=9.5, lw=1.6)
    poly(ax, [S(-14, 138), S(14, 138), S(11, 152), S(-11, 152)], '#E8C766', z=9.4, lw=1.6)
    line(ax, [S(-13, 141), S(13, 141)], c='#C0392B', lw=2.2, z=9.8)

def sky_field(ax):
    ax.add_patch(plt.Rectangle((0, 0), 564, 376, fc=PAPER, ec='none', zorder=0))
    # Wolken (weich)
    for cx, cy in ((90, 335), (360, 350)):
        for dx, dy, r in ((0, 0, 14), (16, 5, 18), (34, 0, 13)): ell(ax, cx + dx, cy + dy, r * 1.4, r, fc='#E8F3FA', ec='none', z=1)
    # Huegel
    poly(ax, [(0, 95), (110, 130), (240, 105), (380, 138), (564, 100), (564, 0), (0, 0)], '#CFE6B8', ec=INK, lw=1.4, z=1.5, amp=1.2)
    poly(ax, [(0, 50), (140, 78), (300, 55), (440, 82), (564, 58), (564, 0), (0, 0)], '#A9D18E', ec=INK, lw=1.4, z=1.6, amp=1.2)
    # Furchen
    for k in range(5):
        y0 = 12 + k * 7
        line(ax, [(30 + k * 6, y0), (150, y0 + 6), (280, y0 + 2), (400, y0 + 7), (540 - k * 6, y0 + 2)], c='#7FAE66', lw=1.1, z=1.8, amp=.5)
    # Sonne
    ell(ax, 536, 354, 12, 12, fc='#FFD966', z=2)
    for a in np.radians(np.arange(0, 360, 30)): line(ax, [(536 + 16 * np.cos(a), 354 + 16 * np.sin(a)), (536 + 22 * np.cos(a), 354 + 22 * np.sin(a))], c='#E0A800', lw=1.6, z=2)

def card(ax, x, y, w, h, icon, label, fc):
    rbox(ax, x + 3, y - 3, w, h, '#BDB6A3', ec='none', lw=0, z=3)
    rbox(ax, x, y, w, h, fc, z=4)
    ic(ax, icon, x + w / 2, y + h - 28, S=36)
    for a_, b_ in HY.items(): label = label.replace(a_, b_)
    lines = textwrap.wrap(label, 14 if w < 120 else 18, break_long_words=False)[:4]
    lw_ = max(len(x) for x in lines); fs_ = min(9.6 if w < 120 else 10.4, (w - 8) / (lw_ * 0.80))
    for i, t in enumerate(lines):
        ax.text(x + w / 2, y + h - 56 - i * 13, t, ha='center', va='center', fontsize=fs_, color=INK, zorder=9)

HY = {'Bewirtschaftungszonen': 'Bewirt-schaftungs-zonen', 'Agrarmeteorologische': 'Agrarmeteo-rologische', 'Datensouveränität': 'Daten-souveränität', 'Maschinenprotokoll': 'Maschinen-protokoll', 'Reproduzierbarkeit': 'Reproduzier-barkeit', 'Vegetationsindizes': 'Vegetations-indizes', 'Grundlagen der Fernerkundung': 'Grundlagen der Fern-erkundung', 'Harmonisierung': 'Harmoni-sierung', 'Integrationsmuster': 'Integrations-muster', 'Erdbeobachtung': 'Erdbeobachtung'}
CARD_POS = {3: [(26, 222), (206, 236), (392, 222)], 4: [(12, 228), (150, 240), (288, 240), (426, 228)]}
CARD_FC = ['#FFFFFF', '#FFF6D6', '#EAF4FB', '#EAF6E6']
ICONS = {
 1: ['chart', 'cycle', 'pin'], 2: ['database', 'code', 'cube'], 3: ['globe', 'layers', 'doc', 'warning'],
 4: ['overlap', 'polygon', 'database', 'grid'], 5: ['tractor', 'xml', 'line', 'shield'], 6: ['sensor', 'broker', 'database'],
 7: ['cloud', 'thermo', 'pin', 'sun'], 8: ['satellite', 'leaf', 'search', 'cloud'], 9: ['line', 'zones', 'drone', 'brain'],
 10: ['check', 'funnel', 'puzzle', 'cycle'], 11: ['tag', 'plug', 'book'], 12: ['question', 'network', 'image', 'chat'],
 13: ['blocks', 'flow', 'gear', 'cube'], 14: ['paragraph', 'shield', 'scale', 'list']}

def sections(vl, lang):
    from gen import t
    d = json.load(open(f'{ROOT}/scripts/slides.json'))
    key = list(d.keys())[vl - 1]; v = d[key]; sl = v if isinstance(v, list) else v['slides']
    out = []
    for s in sl:
        if s.get('layout') == 'Abschnittsüberschrift':
            tt = re.sub(r'^\d+\s+', '', t(s['title'], lang)); out.append(tt.replace('\n', ' ').strip())
    return out

def make(vl, lang):
    rng.bit_generator.state = np.random.default_rng(vl * 7 + (0 if lang == 'de' else 1)).bit_generator.state
    secs = sections(vl, lang); n = len(secs)
    fig = plt.figure(figsize=(5.64, 3.76), dpi=100); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 564); ax.set_ylim(0, 376); ax.axis('off')
    sky_field(ax)
    # Schild "Hof Hasetal"
    line(ax, [(500, 18), (500, 70)], c='#7a5230', lw=4, z=5)
    poly(ax, [(462, 70), (540, 70), (540, 96), (462, 96)], '#E8C766', lw=1.6, z=6)
    ax.text(501, 83, 'Hof Hasetal', ha='center', va='center', fontsize=8.8, color=INK, zorder=9)
    # Karten
    for (cx, cy), ico, lab, fc in zip(CARD_POS[n], ICONS[vl], secs, CARD_FC):
        card(ax, cx, cy, 112 if n == 4 else 146, 104, ico, lab, fc)
    # Datenlinien Landwirt -> Karten
    fx, fy = 282, 22
    for (cx, cy) in CARD_POS[n]:
        w = 112 if n == 4 else 146
        line(ax, [(fx + 8, fy + 150), ((fx + cx + w / 2) / 2 + (6 if cx < 250 else -6), 190), (cx + w / 2, cy - 4)], c=CYAN, lw=1.5, ls=(0, (2, 3)), z=3.5, amp=.5)
    farmer(ax, fx, fy, 1.05)
    # kleine Herz-/Datenpunkte
    return fig

def main():
    outd = f'{ROOT}/assets/titel'; os.makedirs(outd, exist_ok=True)
    only = [int(a) for a in sys.argv[1:]] or range(1, 15)
    for vl in only:
        for lang in ('de', 'en'):
            fig = make(vl, lang)
            fig.savefig(f'{outd}/vl{vl:02d}-{lang}.svg', format='svg'); fig.savefig(f'/tmp/t_vl{vl:02d}-{lang}.png', dpi=150)
            plt.close(fig)
    print('titel ok')
if __name__ == '__main__': main()
