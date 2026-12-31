from PIL import Image, ImageDraw, ImageFont
# 第43回 ハリー・ベックの路線図：地理どおりの図（悪い例）と、水平・垂直・45度・等間隔の図（良い例）。PILで描画。
import sys, math, random

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/043.png'
S = 1.5
reg = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p, z): return ImageFont.truetype(p, int(z * S), index=0)
def s(v): return int(round(v * S))

BG = '#F4F1EA'; INK = '#1F2430'; MUTE = '#5E636E'; CARD = '#FFFFFF'; SHADOW = '#DDD7CC'
ACC = '#2E7D6B'; BAD = '#C8553D'; GRID = '#E6E1D7'
# Okabe-Ito の3色
LINES = {
    'red':   ('#D55E00', [(0,3),(1,3),(2,3),(3,3),(4,3),(5,3),(6,3),(7,3),(8,3)]),
    'blue':  ('#0072B2', [(4,0),(4,1),(4,2),(4,3),(4,4),(4,5),(3,6)]),
    'green': ('#009E73', [(0,1),(1,1),(2,1),(3,1),(4,1),(5,2),(6,3),(6,4),(6,5),(7,6)]),
}
INTER = {(4,1),(4,3),(6,3)}

BW = 1200; W = s(BW); H = s(1940)
img = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(img)
def R(x0, y0, x1, y1, **k): d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), **k)
def T(x, y, t, f, c, a='la'): d.text((s(x), s(y)), t, font=f, fill=c, anchor=a)
def tl(t, f): return d.textlength(t, font=f) / S
def badge(x, y, lab, col):
    f = F(bold, 26); tw = tl(lab, f)
    R(x, y - 23, x + tw + 36, y + 23, radius=s(23), fill=col)
    T(x + 18, y, lab, f, '#FFFFFF', 'lm')
    return tw + 36

title = 'ハリー・ベックの路線図'
T(60, 70, title, F(bold, 50), INK, 'ls')
T(60 + tl(title, F(bold, 50)) + 20, 70, "Harry Beck's Tube Map, 1933", F(reg, 26), MUTE, 'ls')
T(60, 124, '正確な地図より、つながりが一目でわかる「図」にする', F(reg, 29), INK, 'ls')

PX, PW, PH = 60, 1080, 700
def poly(pts, col, w):
    P = [(s(x), s(y)) for x, y in pts]
    d.line(P, fill=col, width=s(w), joint='curve')
    for x, y in pts[::max(1, len(pts)-1)]:
        r = w / 2; d.ellipse((s(x-r), s(y-r), s(x+r), s(y+r)), fill=col)
def station(x, y, col, inter, big):
    if inter:
        r = 15 if big else 9
        d.ellipse((s(x-r), s(y-r), s(x+r), s(y+r)), fill='#FFFFFF', outline=INK, width=s(5 if big else 3))
    else:
        r = 7 if big else 5
        d.ellipse((s(x-r), s(y-r), s(x+r), s(y+r)), fill='#FFFFFF', outline=col, width=s(3 if big else 2))

def catmull(pts, n=16):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
        for k in range(n):
            t = k / n; t2 = t*t; t3 = t2*t
            out.append(tuple(0.5*((2*p1[j]) + (-p0[j]+p2[j])*t + (2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2 + (-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in range(2)))
    out.append(pts[-1]); return out

def panel_frame(y):
    R(PX + 4, y + 7, PX + PW + 4, y + PH + 7, radius=s(14), fill=SHADOW)
    R(PX, y, PX + PW, y + PH, radius=s(14), fill=CARD)

def notes(y, items, col):
    x = PX + 10
    for t in items:
        d.ellipse((s(x), s(y-7), s(x+14), s(y+7)), fill=col)
        T(x + 26, y, t, F(bold, 26), INK, 'lm')
        x += 26 + tl(t, F(bold, 26)) + 44

# ---- 悪い例：地理どおり（中心が詰まり、線がうねり、駅間がばらばら）
random.seed(7)
def geo(p):
    dx, dy = p[0] - 4, p[1] - 3
    r = math.hypot(dx, dy)
    if r == 0: return (0.0, 0.0)
    k = 4.2 * (r / 4.6) ** 1.9 / r
    return (dx * k + random.uniform(-0.32, 0.32), dy * k + random.uniform(-0.32, 0.32))
GEO = {}
for col, pts in LINES.values():
    for p in pts:
        if p not in GEO: GEO[p] = geo(p)
GEO[(4,3)] = (0.0, 0.0)

def draw_bad(y0):
    panel_frame(y0)
    xs = [v[0] for v in GEO.values()]; ys = [v[1] for v in GEO.values()]
    mx, Mx, my, My = min(xs), max(xs), min(ys), max(ys)
    sc = min((PW - 160) / (Mx - mx), (PH - 140) / (My - my))
    ox = PX + PW/2 - (mx + Mx)/2 * sc; oy = y0 + PH/2 - (my + My)/2 * sc
    M = lambda p: (ox + GEO[p][0]*sc, oy + GEO[p][1]*sc)
    for name, (col, pts) in LINES.items():
        ctrl = []
        for a, b in zip(pts, pts[1:]):
            A, B = M(a), M(b)
            ctrl.append(A)
            mxp, myp = (A[0]+B[0])/2, (A[1]+B[1])/2
            L = math.hypot(B[0]-A[0], B[1]-A[1]) or 1
            off = random.uniform(-0.28, 0.28) * L
            ctrl.append((mxp + (A[1]-B[1])/L*off, myp + (B[0]-A[0])/L*off))
        ctrl.append(M(pts[-1]))
        poly(catmull(ctrl), col, 8)
    for name, (col, pts) in LINES.items():
        for p in pts: station(*M(p), col, p in INTER, False)
    # 混み合う中心を示す破線の円
    cx, cy = M((4,3)); rr = 92
    for a in range(0, 360, 16):
        a0, a1 = math.radians(a), math.radians(a + 9)
        d.arc((s(cx-rr), s(cy-rr), s(cx+rr), s(cy+rr)), a, a + 9, fill=BAD, width=s(3))
    T(cx + rr + 14, cy - rr + 10, '中心が詰まって', F(bold, 24), BAD, 'ls')
    T(cx + rr + 14, cy - rr + 42, '乗換がわからない', F(bold, 24), BAD, 'ls')

# ---- 良い例：水平・垂直・45度、等間隔、中心を大きく
def draw_good(y0):
    panel_frame(y0)
    U = 104
    ox = PX + (PW - 8*U)/2; oy = y0 + (PH - 6*U)/2
    M = lambda p: (ox + p[0]*U, oy + p[1]*U)
    for i in range(9):
        x = ox + i*U; d.line((s(x), s(oy - 20), s(x), s(oy + 6*U + 20)), fill=GRID, width=s(1))
    for j in range(7):
        yy = oy + j*U; d.line((s(ox - 20), s(yy), s(ox + 8*U + 20), s(yy)), fill=GRID, width=s(1))
    for name, (col, pts) in LINES.items():
        poly([M(p) for p in pts], col, 12)
    for name, (col, pts) in LINES.items():
        for p in pts: station(*M(p), col, p in INTER, True)
    # 45度の角度記号
    ax, ay = M((4,1)); r = 46
    d.arc((s(ax-r), s(ay-r), s(ax+r), s(ay+r)), 0, 45, fill=INK, width=s(3))
    T(ax + r + 8, ay + 32, '45°', F(bold, 26), INK, 'ls')

y = 190
w = badge(60, y, '悪い例', BAD)
T(60 + w + 20, y, '地理どおりに描く', F(reg, 27), MUTE, 'lm')
draw_bad(y + 44)
notes(y + 44 + PH + 48, ['線がうねる', '駅間がばらばら', '中心が混み合う'], BAD)

y = 190 + 44 + PH + 48 + 90
w = badge(60, y, '良い例', ACC)
T(60 + w + 20, y, 'ベック式：つながりだけを描く', F(reg, 27), MUTE, 'lm')
draw_good(y + 44)
notes(y + 44 + PH + 48, ['水平・垂直・45°だけ', '駅間を等しく', '乗換を目立たせる'], ACC)

T(BW - 60, 1940 - 34, '※ 架空の路線網で描いた説明用の図です', F(reg, 20), MUTE, 'rs')
img.save(OUT, optimize=True)
print(OUT, img.size)
