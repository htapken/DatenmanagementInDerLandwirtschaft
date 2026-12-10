"""Kapitel-Trennfolien: sachliche Illustrationen (kein Foto) -> assets/kapitel/vlNN-sK.svg"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(f'{HERE}/make_titles.py', encoding='utf-8').read()
src = src.replace("INK, NAVY, CYAN = '#2b2b2b', '#004E7C', '#00B0F0'", "INK, NAVY, CYAN = '#0B3550', '#004E7C', '#00B0F0'")
src = src.replace("def wob(x, y, amp=1.2, n=None):", "def wob(x, y, amp=0, n=None):\n    x = np.asarray(x, float); y = np.asarray(y, float); return x, y\n\ndef wob_old(x, y, amp=1.2, n=None):")
src = src.replace("lw=1.8", "lw=2.4").replace("if __name__ == '__main__': main()", "")

def patch(src):
    def swap(name, nxt, new):
        a = src.index(f"    elif name == '{name}':"); b = src.index(f"    elif name == '{nxt}':")
        return src[:a] + new + src[b:]
    src = swap('tractor', 'sensor', """    elif name == 'tractor':
        poly(ax, P((-.15, -.25), (.95, -.25), (.95, .15), (.45, .15), (.4, .2), (-.15, .2)), '#5FB36A', z=6)
        poly(ax, P((-.95, -.25), (-.15, -.25), (-.15, .75), (-.85, .75), (-.95, .55)), '#8FCB93', z=6)
        poly(ax, P((-.8, .0), (-.3, .0), (-.3, .6), (-.8, .6)), '#D3EAF7', z=7, lw=1.6)
        L((.7, .15), (.7, .6), lw=2.4)
        ell(ax, X(-.6), Y(-.4), .5 * u, .5 * u, fc='#444444', z=7); ell(ax, X(-.6), Y(-.4), .18 * u, .18 * u, fc='#C9C9C9', z=8)
        ell(ax, X(.65), Y(-.55), .32 * u, .32 * u, fc='#444444', z=7); ell(ax, X(.65), Y(-.55), .12 * u, .12 * u, fc='#C9C9C9', z=8)
""")
    src = swap('satellite', 'leaf', """    elif name == 'satellite':
        poly(ax, P((-.28, -.3), (.28, -.3), (.28, .3), (-.28, .3)), '#C9C9C9', z=7)
        for sx in (-1, 1):
            poly(ax, P((sx * .35, -.35), (sx * .95, -.35), (sx * .95, .35), (sx * .35, .35)), '#5FA8D3', z=6)
            for t in (-.15, .05, .25): L((sx * .35, t), (sx * .95, t), lw=1.2, z=7)
            L((sx * .28, 0), (sx * .35, 0), lw=2.4)
        L((0, .3), (0, .75), lw=2.2); ell(ax, X(0), Y(.8), .13 * u, .13 * u, fc='#FFD966', z=8)
        for a_ in (-.4, 0, .4): L((a_ * .6, -.45), (a_, -.9), lw=1.4, ls=':', c=NAVY)
""")
    src = swap('drone', 'brain', """    elif name == 'drone':
        poly(ax, P((-.3, -.12), (.3, -.12), (.3, .18), (-.3, .18)), '#444444', z=7)
        ell(ax, X(0), Y(-.22), .12 * u, .12 * u, fc='#9FD3F0', z=8)
        for sx in (-1, 1):
            L((sx * .3, .05), (sx * .75, .25), lw=3); L((sx * .75, .25), (sx * .75, .4), lw=2.4)
            ell(ax, X(sx * .75), Y(.45), .3 * u, .06 * u, fc='#9FD3F0', z=8)
""")
    return src.replace("fontsize=S * .38", "fontsize=S * .2").replace("'</>', ha='center', va='center', fontsize=S * .55", "'</>', ha='center', va='center', fontsize=S * .3").replace("'§', ha='center', va='center', fontsize=S * .8", "'§', ha='center', va='center', fontsize=S * .5").replace("'?', ha='center', va='center', fontsize=S * .8", "'?', ha='center', va='center', fontsize=S * .5")
src = patch(src)
ns = {'__name__': 'mt', '__file__': f'{HERE}/make_titles.py'}
sys.path.insert(0, HERE)
exec(compile(src, 'make_titles_serious', 'exec'), ns)
plt, np, ic, ell, line, poly, ICONS = ns['plt'], ns['np'], ns['ic'], ns['ell'], ns['line'], ns['poly'], ns['ICONS']
plt.rcParams.update({'font.family': 'DejaVu Sans'})
NAVY, CYAN = '#004E7C', '#00B0F0'

def make(vl, k):
    fig = plt.figure(figsize=(5.64, 3.76), dpi=100); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 564); ax.set_ylim(0, 376); ax.axis('off')
    g = np.linspace(0, 1, 256).reshape(1, -1)
    ax.imshow(g, extent=(0, 564, 0, 376), cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list('b', ['#F3F8FC', '#D3E4F0']), aspect='auto', zorder=0)
    for x in range(0, 565, 28): ax.plot([x, x], [0, 376], c='#C4D7E6', lw=.6, zorder=1)
    for y in range(0, 377, 28): ax.plot([0, 564], [y, y], c='#C4D7E6', lw=.6, zorder=1)
    cx, cy = 282, 188
    for r, a in ((170, .25), (140, .4)):
        th = np.linspace(0, 2 * np.pi, 200); ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), c=CYAN, lw=1, alpha=a, zorder=2)
    th = np.linspace(0, 2 * np.pi, 200)
    ax.fill(cx + 118 * np.cos(th), cy + 118 * np.sin(th), c='white', zorder=3); ax.plot(cx + 118 * np.cos(th), cy + 118 * np.sin(th), c=NAVY, lw=2.6, zorder=3.1)
    ic(ax, ICONS[vl][k], cx, cy, S=176)
    # Datenknoten-Ornament
    pts = [(46, 322), (104, 286), (70, 232), (520, 60), (468, 98), (500, 150)]
    for a, b in ((0, 1), (1, 2), (3, 4), (4, 5)): ax.plot([pts[a][0], pts[b][0]], [pts[a][1], pts[b][1]], c=NAVY, lw=1.4, alpha=.5, zorder=2)
    for x, y in pts: ax.add_patch(plt.Circle((x, y), 6, fc=CYAN, ec=NAVY, lw=1.4, zorder=4))
    ax.add_patch(plt.Rectangle((0, 0), 564, 8, fc=NAVY, ec='none', zorder=5))
    return fig

def main():
    out = f'{ROOT}/assets/kapitel'; os.makedirs(out, exist_ok=True)
    only = [int(a) for a in sys.argv[1:]]
    for vl, icons in ICONS.items():
        if only and vl not in only: continue
        for k in range(len(icons)):
            f = make(vl, k); f.savefig(f'{out}/vl{vl:02d}-s{k + 1}.svg', format='svg'); f.savefig(f'/tmp/k_{vl:02d}_{k + 1}.png', dpi=100); plt.close(f)
    print('kapitel ok')
main()
