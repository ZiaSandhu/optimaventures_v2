"""Original drawings for the Skyline theme: a waterfront city at golden hour, and one building for each audience.
Nothing here copies a real landmark. Windows are small rects with class "w" so the page can light them up."""
import random

# palette: warm sky, violet buildings (Optima CRM's purple, softened), gold light in the windows
FAR = '#E6E0F0'
MID_T, MID_B = '#D3CAE7', '#C4B9DF'
NEAR_T, NEAR_B = '#9A8DC8', '#7A6CB3'
DEEP_T, DEEP_B = '#6F5FB0', '#55449A'
WIN_MID, WIN_NEAR = '#E3DCF1', '#B3A8D8'
PALM = '#5D4E98'


def f(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')


class Svg:
    def __init__(self, seed):
        self.r = random.Random(seed)
        self.out = []

    def add(self, s):
        self.out.append(s)

    def windows(self, x, y, w, h, cols, rows, fill, cls='w', gx=None, gy=None, skip=0.0, ww=None, wh=None):
        """A grid of windows inside the box x,y,w,h."""
        gx = gx if gx is not None else w / cols
        gy = gy if gy is not None else h / rows
        ww = ww or gx * 0.55
        wh = wh or gy * 0.55
        parts = []
        for r in range(rows):
            for c in range(cols):
                if self.r.random() < skip: continue
                wx = x + c * gx + (gx - ww) / 2
                wy = y + r * gy + (gy - wh) / 2
                parts.append('<rect class="%s" x="%s" y="%s" width="%s" height="%s"/>' % (cls, f(wx), f(wy), f(ww), f(wh)))
        return '<g fill="%s">%s</g>' % (fill, ''.join(parts))


def grad(gid, top, bottom, x2='0', y2='1'):
    return '<linearGradient id="%s" x1="0" y1="0" x2="%s" y2="%s"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (gid, x2, y2, top, bottom)


def palm(x, base, h, flip=False, color=PALM):
    """A date palm: a gently curved trunk and drooping fronds."""
    lean = -1 if flip else 1
    tx, ty = x + lean * h * 0.16, base - h
    out = ['<path d="M%s %s Q%s %s %s %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"/>' % (
        f(x), f(base), f(x + lean * h * 0.02), f(base - h * 0.55), f(tx), f(ty), color, f(max(2.4, h * 0.06)))]
    L = h * 0.62
    for dx, up, down, wgt in [(-1, .34, .42, 1), (-.62, .5, .3, 1), (-.25, .62, .08, .9), (.25, .62, .08, .9), (.62, .5, .3, 1), (1, .34, .42, 1), (-.85, .1, .62, .8), (.85, .1, .62, .8)]:
        ex, ey = tx + dx * L, ty + down * L
        cx, cy = tx + dx * L * 0.45, ty - up * L
        out.append('<path d="M%s %s Q%s %s %s %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"/>' % (
            f(tx), f(ty), f(cx), f(cy), f(ex), f(ey), color, f(max(1.3, h * 0.034 * wgt))))
    return ''.join(out)


def hero(seed=7):
    """The hero skyline, 1600 x 600. Low on the left, where the words sit; the city rises to the right.
    Groups: data-g="brokerage" | "lead" | "pm" | "dev". Also returns the anchor point above each group, in %."""
    s = Svg(seed)
    W, H, BASE = 1600, 600, 528
    s.add('<defs>%s%s%s%s%s%s</defs>' % (grad('gMid', MID_T, MID_B), grad('gNear', NEAR_T, NEAR_B), grad('gDeep', DEEP_T, DEEP_B),
          grad('gGlass', '#8C7FC2', '#6A5BAA', '1', '1'), grad('gSea', '#EEE7F5', '#E0D6EE'),
          '<linearGradient id="gEdge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".22"/></linearGradient>'))

    # far city: a soft band, low on the left and taller on the right
    far, x = [], 0
    while x < W:
        w = s.r.randint(26, 64)
        t = x / W
        h = s.r.randint(24, 60) + (t ** 1.6) * s.r.randint(60, 200)
        far.append('<rect x="%d" y="%s" width="%d" height="%s"/>' % (x, f(BASE - h), w, f(h + 4)))
        x += w + s.r.randint(-6, 4)
    s.add('<g fill="%s">%s</g>' % (FAR, ''.join(far)))

    # middle city
    mid, x = [], 600
    while x < W - 30:
        w = s.r.randint(34, 66)
        t = (x - 600) / (W - 600)
        h = s.r.randint(70, 130) + t * s.r.randint(80, 210)
        y = BASE - h
        mid.append('<rect x="%d" y="%s" width="%d" height="%s" fill="url(#gMid)"/>' % (x, f(y), w, f(h + 4)))
        if s.r.random() < 0.7:
            mid.append(s.windows(x + 4, y + 8, w - 8, int(h // 16) * 16 - 8, max(2, w // 12), int(h // 16), WIN_MID, cls='wm', skip=0.15))
        x += w + s.r.randint(10, 36)
    s.add('<g>%s</g>' % ''.join(mid))

    anchors = {}

    # brokerage: twin glass towers joined by a sky bridge
    g = []
    for bx, bw, top in [(780, 70, 188), (866, 70, 214)]:
        g.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#gGlass)"/>' % (bx, top, bw, BASE - top + 4))
        g.append('<rect x="%d" y="%d" width="18" height="%d" fill="url(#gEdge)"/>' % (bx + bw - 18, top, BASE - top))
        g.append('<rect x="%d" y="%d" width="%d" height="6" fill="%s"/>' % (bx - 3, top - 6, bw + 6, DEEP_T))
        g.append(s.windows(bx + 8, top + 14, bw - 16, BASE - top - 30, 4, int((BASE - top - 30) // 15), WIN_NEAR, skip=0.05, ww=9, wh=7))
    g.append('<rect x="850" y="286" width="16" height="12" fill="%s"/>' % DEEP_T)
    s.add('<g class="bld" data-g="brokerage">%s</g>' % ''.join(g))
    anchors['brokerage'] = (858, 188)

    # lead: the tallest, a tapering tower with a slim mast
    g = []
    cx, top = 1000, 92
    g.append('<polygon points="%d,%d %d,%d %d,%d %d,%d" fill="url(#gDeep)"/>' % (cx - 44, BASE + 4, cx + 44, BASE + 4, cx + 17, top, cx - 17, top))
    g.append('<polygon points="%d,%d %d,%d %d,%d %d,%d" fill="#fff" fill-opacity=".14"/>' % (cx, top, cx + 17, top, cx + 44, BASE + 4, cx + 26, BASE + 4))
    g.append('<rect x="%d" y="40" width="6" height="54" fill="%s"/>' % (cx - 3, DEEP_T))
    g.append('<rect x="%d" y="%d" width="18" height="6" fill="%s"/>' % (cx - 9, top - 4, DEEP_B))
    for r in range(int((BASE - top - 24) // 16)):
        y = top + 20 + r * 16
        half = 17 + (y - top) / (BASE - top) * 27
        for c in range(4):
            wx = cx - half + 6 + c * (2 * half - 12) / 3.0
            g.append('<rect class="w" x="%s" y="%d" width="7" height="7" fill="#8F80C6"/>' % (f(wx - 3.5), y))
    s.add('<g class="bld" data-g="lead">%s</g>' % ''.join(g))
    anchors['lead'] = (1000, 92)

    # property management: stepped residential blocks with balconies
    g = []
    for bx, bw, top in [(1068, 150, 300), (1094, 98, 254), (1208, 88, 338)]:
        g.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#gNear)"/>' % (bx, top, bw, BASE - top + 4))
    for bx, bw, top in [(1068, 150, 300), (1208, 88, 338)]:
        for y in range(top + 22, BASE - 10, 22):
            g.append('<rect x="%d" y="%d" width="%d" height="2.5" fill="%s"/>' % (bx + 4, y + 10, bw - 8, DEEP_T))
    g.append(s.windows(1074, 306, 138, BASE - 320, 7, int((BASE - 320) // 22), WIN_NEAR, gy=22, ww=10, wh=11, skip=0.04))
    g.append(s.windows(1100, 260, 86, 40, 4, 2, WIN_NEAR, gy=22, ww=10, wh=11))
    g.append(s.windows(1214, 344, 76, BASE - 358, 4, int((BASE - 358) // 22), WIN_NEAR, gy=22, ww=10, wh=11, skip=0.05))
    s.add('<g class="bld" data-g="pm">%s</g>' % ''.join(g))
    anchors['pm'] = (1143, 254)

    # developer: a tower going up, with its crane
    g = []
    bx, bw, top = 1330, 104, 210
    g.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#gNear)"/>' % (bx, top + 96, bw, BASE - top - 92))
    g.append(s.windows(bx + 8, top + 106, bw - 16, BASE - top - 120, 5, int((BASE - top - 120) // 17), WIN_NEAR, ww=10, wh=8, skip=0.03))
    for k in range(4):
        y = top + k * 24
        g.append('<rect x="%d" y="%d" width="%d" height="4" fill="%s"/>' % (bx, y + 20, bw, NEAR_T))
        for cx in range(bx + 4, bx + bw, 25):
            g.append('<rect x="%d" y="%d" width="3" height="20" fill="%s"/>' % (cx, y, NEAR_T))
    g.append('<g class="slabs">%s</g>' % ''.join('<rect class="slab" x="%d" y="%d" width="%d" height="20" fill="url(#gNear)" style="--k:%d"/>' % (bx, top + k * 24 + 2, bw, 3 - k) for k in range(4)))
    mx = bx + bw + 16
    mast = ['<rect x="%d" y="100" width="10" height="%d" fill="none" stroke="%s" stroke-width="2"/>' % (mx, BASE - 100, DEEP_T)]
    for y in range(104, BASE, 14):
        mast.append('<path d="M%d %d L%d %d" stroke="%s" stroke-width="1.4"/>' % (mx, y, mx + 10, y + 14, DEEP_T))
    g.append(''.join(mast))
    g.append('<g class="jib" style="transform-origin:%dpx 102px">' % (mx + 5) +
             '<rect x="%d" y="98" width="200" height="6" fill="%s"/>' % (mx - 150, DEEP_T) +
             '<rect x="%d" y="104" width="20" height="15" fill="%s"/>' % (mx + 26, DEEP_B) +
             '<path d="M%d 98 L%d 78 L%d 98" stroke="%s" stroke-width="2" fill="none"/>' % (mx - 110, mx + 5, mx + 40, DEEP_T) +
             '<g class="hook"><path d="M%d 104 V178" stroke="%s" stroke-width="1.5"/><rect x="%d" y="178" width="44" height="9" fill="%s"/></g>' % (mx - 82, DEEP_T, mx - 104, DEEP_T) +
             '</g>')
    s.add('<g class="bld" data-g="dev">%s</g>' % ''.join(g))
    anchors['dev'] = (1382, 210)

    # a crown top tower at the right edge
    g = ['<polygon points="1500,%d 1500,206 1550,176 1550,%d" fill="url(#gDeep)"/>' % (BASE + 4, BASE + 4),
         s.windows(1506, 216, 38, BASE - 230, 2, int((BASE - 230) // 15), '#8F80C6', ww=8, wh=7, skip=0.1),
         '<rect x="1560" y="300" width="40" height="%d" fill="url(#gNear)"/>' % (BASE - 300 + 4)]
    s.add('<g class="bld">%s</g>' % ''.join(g))

    # the low left side: villas along the water
    g, x = [], 16
    for k in range(9):
        w = s.r.randint(50, 72)
        h = s.r.randint(30, 50)
        g.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#gMid)"/>' % (x, BASE - h, w, h + 4))
        g.append('<rect x="%d" y="%d" width="%d" height="4" fill="%s"/>' % (x - 3, BASE - h - 4, w + 6, NEAR_T))
        g.append(s.windows(x + 6, BASE - h + 8, w - 12, h - 16, 3, 2, WIN_MID, cls='w', ww=9, wh=8))
        x += w + s.r.randint(8, 18)
    s.add('<g class="bld">%s</g>' % ''.join(g))

    # sea, promenade and palms
    s.add('<rect x="0" y="%d" width="%d" height="%d" fill="url(#gSea)"/>' % (BASE, W, H - BASE))
    s.add('<rect x="0" y="%d" width="%d" height="3" fill="%s" fill-opacity=".55"/>' % (BASE, W, NEAR_T))
    shim = ''.join('<rect x="%d" y="%d" width="%d" height="2" rx="1"/>' % (s.r.randint(0, W - 80), s.r.randint(BASE + 12, H - 10), s.r.randint(30, 120)) for _ in range(34))
    s.add('<g class="shim" fill="#fff" fill-opacity=".7">%s</g>' % shim)
    s.add('<g>%s</g>' % ''.join(palm(px, BASE + 2, ph, flip) for px, ph, flip in
                                 [(60, 72, False), (108, 54, True), (330, 66, False), (372, 50, True), (600, 60, False), (1470, 62, True), (1590, 70, True)]))
    svg = '<svg class="sky-svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">%s</svg>' % (W, H, ''.join(s.out))
    return svg, {k: (round(x / W * 100, 2), round(y / H * 100, 2)) for k, (x, y) in anchors.items()}


def building(kind, seed=3):
    """One building for an audience card or a page hero, 400 x 300."""
    s = Svg(seed)
    W, H, BASE = 400, 300, 286
    s.add('<defs>%s%s%s</defs>' % (grad('b1', NEAR_T, NEAR_B), grad('b2', DEEP_T, DEEP_B), grad('b3', MID_T, MID_B)))
    # a soft back row
    for x, h in [(10, 90), (60, 130), (300, 120), (346, 80)]:
        s.add('<rect x="%d" y="%d" width="44" height="%d" fill="url(#b3)"/>' % (x, BASE - h, h))
    if kind == 'brokerage':
        s.add('<rect x="130" y="40" width="96" height="%d" fill="url(#b1)"/>' % (BASE - 40))
        s.add('<rect x="206" y="40" width="20" height="%d" fill="#fff" fill-opacity=".18"/>' % (BASE - 40))
        s.add('<rect x="126" y="32" width="104" height="8" fill="%s"/>' % DEEP_T)
        s.add(s.windows(140, 52, 76, BASE - 70, 4, 14, WIN_NEAR, ww=10, wh=9))
        s.add('<rect x="236" y="120" width="70" height="%d" fill="url(#b2)"/>' % (BASE - 120))
        s.add(s.windows(244, 132, 54, BASE - 150, 3, 9, '#8F80C6', ww=9, wh=8))
        # a For sale sign on a post at street level
        s.add('<g class="sign"><rect x="300" y="218" width="4" height="68" fill="%s"/><rect x="268" y="214" width="78" height="30" rx="4" fill="#fff" stroke="%s" stroke-width="2"/>'
              '<text x="307" y="234" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="700" fill="%s">FOR SALE</text></g>' % (DEEP_B, DEEP_T, DEEP_T))
    elif kind == 'pm':
        s.add('<rect x="100" y="96" width="200" height="%d" fill="url(#b1)"/>' % (BASE - 96))
        s.add('<rect x="140" y="62" width="120" height="40" fill="url(#b1)"/>')
        for y in range(112, BASE - 10, 26):
            s.add('<rect x="104" y="%d" width="192" height="3" fill="%s"/>' % (y + 14, DEEP_T))
        s.add(s.windows(108, 104, 184, BASE - 120, 7, 7, WIN_NEAR, gy=26, ww=13, wh=13))
        s.add(s.windows(148, 70, 104, 26, 4, 1, WIN_NEAR, ww=13, wh=13))
        # a key tag hanging at the entrance
        s.add('<g class="tag"><path d="M318 226 V244" stroke="%s" stroke-width="2"/><circle cx="318" cy="252" r="9" fill="none" stroke="%s" stroke-width="3"/>'
              '<path d="M318 261 V282 M318 270 H326 M318 277 H324" stroke="%s" stroke-width="3" stroke-linecap="round"/></g>' % (DEEP_T, DEEP_T, DEEP_T))
    elif kind == 'lead':
        # a tapering tower; every lead walks in at the lobby
        s.add('<polygon points="150,%d 250,%d 222,46 178,46" fill="url(#b2)"/>' % (BASE, BASE))
        s.add('<polygon points="200,46 222,46 250,%d 228,%d" fill="#fff" fill-opacity=".14"/>' % (BASE, BASE))
        s.add('<rect x="197" y="10" width="6" height="38" fill="%s"/>' % DEEP_T)
        for r in range(14):
            y = 62 + r * 15
            half = 22 + (y - 46) / (BASE - 46) * 28
            for c in range(4):
                wx = 200 - half + 7 + c * (2 * half - 14) / 3.0
                s.add('<rect class="w" x="%s" y="%d" width="8" height="7" fill="#8F80C6"/>' % (f(wx - 4), y))
        s.add('<rect x="182" y="%d" width="36" height="26" rx="2" fill="#F4C46A"/>' % (BASE - 26))
        s.add('<rect x="270" y="150" width="60" height="%d" fill="url(#b1)"/>' % (BASE - 150))
        s.add(s.windows(276, 160, 48, BASE - 176, 3, 9, WIN_NEAR, ww=9, wh=8))
        s.add('<rect x="70" y="190" width="60" height="%d" fill="url(#b1)"/>' % (BASE - 190))
        s.add(s.windows(76, 200, 48, BASE - 216, 3, 7, WIN_NEAR, ww=9, wh=8))
    elif kind == 'dev':
        s.add('<rect x="120" y="150" width="130" height="%d" fill="url(#b1)"/>' % (BASE - 150))
        s.add(s.windows(128, 160, 114, BASE - 176, 6, 8, WIN_NEAR, ww=12, wh=9))
        for k in range(4):
            y = 54 + k * 24
            s.add('<rect x="120" y="%d" width="130" height="4" fill="%s"/>' % (y + 20, NEAR_T))
            for cx in range(124, 250, 31):
                s.add('<rect x="%d" y="%d" width="3" height="20" fill="%s"/>' % (cx, y, NEAR_T))
        s.add('<g class="slabs">%s</g>' % ''.join('<rect class="slab" x="120" y="%d" width="130" height="20" fill="url(#b1)" style="--k:%d"/>' % (56 + k * 24, 3 - k) for k in range(4)))
        mx = 272
        s.add('<rect x="%d" y="22" width="9" height="%d" fill="none" stroke="%s" stroke-width="2"/>' % (mx, BASE - 22, DEEP_T))
        s.add(''.join('<path d="M%d %d L%d %d" stroke="%s" stroke-width="1.3"/>' % (mx, y, mx + 9, y + 12, DEEP_T) for y in range(26, BASE, 12)))
        s.add('<g class="jib" style="transform-origin:%dpx 22px"><rect x="%d" y="18" width="190" height="5" fill="%s"/><rect x="%d" y="23" width="18" height="13" fill="%s"/>'
              '<g class="hook"><path d="M%d 23 V70" stroke="%s" stroke-width="1.4"/><rect x="%d" y="70" width="40" height="8" fill="%s"/></g></g>'
              % (mx + 4, mx - 150, DEEP_T, mx + 22, DEEP_B, mx - 110, DEEP_T, mx - 130, DEEP_T))
    s.add('<rect x="0" y="%d" width="%d" height="%d" fill="%s"/>' % (BASE, W, H - BASE, '#E7DFF2'))
    s.add(palm(40, BASE + 1, 52) + palm(372, BASE + 1, 44, True))
    return '<svg class="bsvg" viewBox="0 0 %d %d" aria-hidden="true" focusable="false">%s</svg>' % (W, H, ''.join(s.out))


def tower():
    """The floor by floor tower: lobby plus four floors and a roof, 320 x 760.
    Each floor is a group with data-floor, and the lift car is a rect with class "car"."""
    s = Svg(11)
    W, H = 320, 760
    s.add('<defs>%s%s</defs>' % (grad('t1', NEAR_T, NEAR_B), grad('t2', DEEP_T, DEEP_B)))
    s.add('<rect x="40" y="40" width="240" height="700" fill="url(#t1)"/>')
    s.add('<rect x="34" y="30" width="252" height="12" fill="%s"/>' % DEEP_T)
    s.add('<rect x="150" y="6" width="20" height="26" fill="%s"/>' % DEEP_T)
    # the lift shaft on the right
    s.add('<rect x="236" y="44" width="34" height="692" fill="#fff" fill-opacity=".18"/>')
    floors = [('developer-platform', 3), ('property-management', 2), ('brokerage-platform', 1), ('lead-management', 0)]
    fh = 150
    for k, (key, n) in enumerate(floors):
        y = 60 + k * fh
        s.add('<g class="fl-g" data-floor="%s"><rect class="fl-bg" x="48" y="%d" width="180" height="%d" rx="3" fill="#fff" fill-opacity=".08"/>%s'
              '<rect x="44" y="%d" width="232" height="6" fill="%s"/></g>'
              % (key, y, fh - 14, s.windows(56, y + 10, 164, fh - 34, 6, 4, WIN_NEAR, ww=16, wh=16), y + fh - 10, DEEP_T))
    s.add('<rect class="car" x="240" y="0" width="26" height="40" rx="3" fill="#F4C46A"/>')
    s.add('<rect x="0" y="736" width="%d" height="24" fill="#E7DFF2"/>' % W)
    return '<svg class="tsvg" viewBox="0 0 %d %d" aria-hidden="true" focusable="false">%s</svg>' % (W, H, ''.join(s.out))


def line_skyline():
    """A thin line drawing of the skyline for the footer and the closing band."""
    s = Svg(21)
    W, H, BASE = 1600, 140, 132
    d = ['M0 %d' % BASE]
    x = 0
    while x < W:
        w = s.r.randint(30, 80)
        h = s.r.randint(20, 70) + (50 if 700 < x < 1300 else 0)
        if s.r.random() < 0.12:
            d.append('L%d %d L%d %d L%d %d L%d %d' % (x, BASE - h, x + w // 2, BASE - h - 30, x + w, BASE - h, x + w, BASE))
        else:
            d.append('L%d %d L%d %d L%d %d' % (x, BASE - h, x + w, BASE - h, x + w, BASE))
        x += w + s.r.randint(0, 10)
        d.append('L%d %d' % (x, BASE))
    return ('<svg class="lsk" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">'
            '<path d="%s" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>' % (W, H, ' '.join(d)))


if __name__ == '__main__':
    svg, a = hero()
    open('/tmp/hero.svg', 'w').write(svg.replace('class="sky-svg"', 'xmlns="http://www.w3.org/2000/svg" class="sky-svg"'))
    print(len(svg), a)
    for k in ['brokerage', 'pm', 'dev']:
        open('/tmp/b_%s.svg' % k, 'w').write(building(k).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '))
    open('/tmp/tower.svg', 'w').write(tower().replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '))
