"""Make the hero reel photos: landscape (1920, 1280) and a portrait for phones (720x1280).
Every photo gets the same night grade so the reel reads as one set.
The originals are the Unsplash photos in assets/photos/CREDITS.md, downloaded at 2400px wide
(https://images.unsplash.com/<photo>?w=2400&q=85&fm=jpg) into SRC, named by their Unsplash id.
usage: python3 hero_reel.py [preview]   (preview writes /tmp/ath/reel_sheet.jpg only)"""
import sys, cv2, numpy as np
SRC = '/tmp/ath/full/'
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'photos') + '/'
NAVY = (48, 22, 11)  # BGR of #0B1630

# name: source, landscape crop (x0, y0, w, h), portrait crop centre x (fraction) and (y0, h), flip, grade (bright, gamma, sat, navy)
SLIDES = {
    'hero-basketball': ('xF57vRli0NM.jpg', (0, 330, 2100, 1270), (0.58, 0, 1600), False, (1.0, 1.0, 0.72, 0.2)),
    'hero-swimming':   ('dN1bqVy45v8.jpg', (0, 150, 2400, 1500), (0.55, 0, 1799), True,  (0.72, 1.1, 0.9, 0.2)),
    'hero-tennis':     ('K9HgyI3qmqA.jpg', (0, 0, 2400, 1500), (0.66, 0, 1604), True,  (0.85, 1.05, 0.9, 0.12)),
    'hero-padel':      ('Cj35lHL4atY.jpg', (270, 640, 1536, 960), (0.56, 600, 1000), False, (0.62, 1.12, 0.85, 0.2)),
    'hero-athletics':  ('c_PdBxnMKbk.jpg', (100, 159, 2300, 1437), (0.62, 159, 1437), True, (0.64, 1.15, 0.8, 0.22)),
    'hero-cricket':    ('PCHpORsUNIo.jpg', (0, 50, 2400, 1500), (0.64, 0, 1600), True, (0.64, 1.15, 0.82, 0.22)),
}

def lut(fn):
    return np.clip(np.array([fn(i) for i in range(256)]), 0, 255).astype(np.uint8)

def grade(img, bright, gamma, sat, navy):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    hsv[:, :, 1] = cv2.LUT(hsv[:, :, 1], lut(lambda v: v * sat))
    img = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    img = cv2.LUT(img, lut(lambda v: 255 * ((v / 255) ** gamma) * bright))
    solid = np.full_like(img, NAVY)
    return cv2.addWeighted(img, 1 - navy, solid, navy, 0)

def save(img, path, q):
    cv2.imwrite(path, img, [cv2.IMWRITE_WEBP_QUALITY, q])

def make(name, preview=False):
    src, (x, y, w, h), (pcx, py, ph), flip, g = SLIDES[name]
    im = cv2.imread(SRC + src)
    if flip:
        im = cv2.flip(im, 1)
    land = grade(im[y:y + h, x:x + w], *g)
    pw = int(ph * 9 / 16)
    W = im.shape[1]
    px = int(min(max(pcx * W - pw / 2, 0), W - pw))
    port = grade(im[py:py + ph, px:px + pw], *g)
    if preview:
        return land, port
    for tw, q in ((1920, 60), (1280, 58)):
        th = round(h * tw / w)
        save(cv2.resize(land, (tw, th), interpolation=cv2.INTER_AREA if tw <= w else cv2.INTER_CUBIC), OUT + '%s-%d.webp' % (name, tw), q)
    save(cv2.resize(port, (720, 1280), interpolation=cv2.INTER_AREA if pw >= 720 else cv2.INTER_CUBIC), OUT + '%s-port.webp' % name, 58)

def football_port(preview=False):
    im = cv2.imread(OUT + 'hero-pitch-night-1920.webp')
    H, W = im.shape[:2]; pw = int(H * 9 / 16); px = int(0.6 * W - pw / 2)
    port = im[:, px:px + pw]
    if preview:
        return im, port
    save(cv2.resize(port, (720, 1280), interpolation=cv2.INTER_AREA), OUT + 'hero-pitch-night-port.webp', 58)

if __name__ == '__main__':
    if sys.argv[1:] == ['preview']:
        tiles = [football_port(True)] + [make(n, True) for n in SLIDES]
        rows = []
        for land, port in tiles:
            l = cv2.resize(land, (640, int(land.shape[0] * 640 / land.shape[1])))[:400]
            l = cv2.copyMakeBorder(l, 0, 400 - l.shape[0], 0, 0, cv2.BORDER_CONSTANT)
            # the hero's left shade, roughly, so we judge what the visitor sees
            sh = np.linspace(0.9, 0, 640) ** 1.0
            sh = np.clip(np.where(np.arange(640) < 256, 0.9 - (np.arange(640) / 256) * 0.24, 0.66 - (np.arange(640) - 256) / 205 * 0.54), 0, 1)
            sh = np.clip(sh, 0, 1)[None, :, None]
            l = (l * (1 - sh) + np.array(NAVY) * sh).astype(np.uint8)
            p = cv2.resize(port, (225, 400))
            rows.append(np.hstack([l, np.zeros((400, 10, 3), np.uint8), p]))
        sheet = np.vstack([np.vstack([r, np.zeros((10, r.shape[1], 3), np.uint8)]) for r in rows])
        cv2.imwrite('/tmp/ath/reel_sheet.jpg', sheet, [cv2.IMWRITE_JPEG_QUALITY, 80])
        print(sheet.shape)
    else:
        football_port()
        for n in SLIDES:
            make(n)
        print('ok')
