from PIL import Image, ImageDraw, ImageFont
# 第42回 等輝度（Equiluminance）を避ける：悪い例／良い例をカラーとグレースケールで比較。PILで描画。
import sys, colorsys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/042.png'
S = 1.5
reg = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p, z): return ImageFont.truetype(p, int(z * S), index=0)
def s(v): return int(round(v * S))

def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def Lstar(rgb):
    Y = 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2])
    return 116 * (Y ** (1 / 3)) - 16 if Y > 0.008856 else 903.3 * Y
def hsl(h, sat, l):
    r, g, b = colorsys.hls_to_rgb(h / 360, l, sat)
    return (round(r * 255), round(g * 255), round(b * 255))
def match(h, sat, target):
    lo, hi = 0.0, 1.0
    for _ in range(40):
        m = (lo + hi) / 2
        if Lstar(hsl(h, sat, m)) < target: lo = m
        else: hi = m
    return hsl(h, sat, (lo + hi) / 2)
def gray(rgb):
    v = round(Lstar(rgb) / 100 * 255)
    return (v, v, v)

TARGET = 55
BAD_BG = match(140, 0.45, TARGET)    # green
BAD_FG = match(5, 0.75, TARGET)      # red, same L*
GOOD_BG = match(140, 0.45, 28)       # dark green
GOOD_FG = match(45, 0.95, 90)        # light yellow
GOOD_AC = match(5, 0.80, 62)         # red-orange accent

BG = '#F4F1EA'; INK = '#1F2430'; MUTE = '#5E636E'; LINE = '#D9D4CA'
ACC = '#2E7D6B'; BAD = '#C8553D'
BW = 1200
W = s(BW); H = s(1900)
img = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(img)
def R(x0, y0, x1, y1, **k): d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), **k)
def T(x, y, t, f, c, a='la'): d.text((s(x), s(y)), t, font=f, fill=c, anchor=a)
def tl(t, f): return d.textlength(t, font=f) / S
def badge(x, y, lab, col):
    f = F(bold, 26); tw = tl(lab, f)
    R(x, y - 23, x + tw + 36, y + 23, radius=s(23), fill=col)
    T(x + 18, y, lab, f, '#FFFFFF', 'lm')

T(60, 70, '等輝度を避ける', F(bold, 52), INK, 'ls')
T(60 + tl('等輝度を避ける', F(bold, 52)) + 20, 70, 'Equiluminance', F(reg, 28), MUTE, 'ls')
T(60, 124, '色相がちがっても、明るさが同じだと形と文字はにじむ', F(reg, 29), INK, 'ls')

PW, PH = 510, 380
def panel(x, y, bg, fg, ac, g):
    cv = (lambda c: gray(c)) if g else (lambda c: c)
    R(x + 4, y + 7, x + PW + 4, y + PH + 7, radius=s(12), fill='#DDD7CC')
    R(x, y, x + PW, y + PH, radius=s(12), fill=cv(bg))
    T(x + 40, y + 88, '体験が', F(bold, 54), cv(fg), 'ls')
    T(x + 40, y + 158, '知覚を変える', F(bold, 54), cv(fg), 'ls')
    # two bars
    bx = x + 40; by = y + 220
    for k, (v, c) in enumerate([(0.45, fg), (0.85, ac)]):
        yy = by + k * 64
        R(bx, yy, bx + (PW - 80) * v, yy + 44, radius=s(6), fill=cv(c))

def row(y, kind):
    good = kind == 'good'
    badge(60, y, '良い例' if good else '悪い例', ACC if good else BAD)
    msg = '明るさに差をつける → 白黒でも読める' if good else '赤と緑を同じ明るさに → 白黒にすると消える'
    T(60 + tl('良い例', F(bold, 26)) + 56, y, msg, F(reg, 25), MUTE, 'lm')
    py = y + 80
    T(60, py - 14, 'カラー', F(bold, 24), INK, 'ls')
    T(630, py - 14, 'グレースケールにすると', F(bold, 24), INK, 'ls')
    if good: args = (GOOD_BG, GOOD_FG, GOOD_AC)
    else: args = (BAD_BG, BAD_FG, BAD_FG)
    panel(60, py, *args, False)
    panel(630, py, *args, True)
    # arrow
    ax = 60 + PW + 30; ay = py + PH / 2
    d.polygon([(s(ax - 8), s(ay - 14)), (s(ax + 10), s(ay)), (s(ax - 8), s(ay + 14))], fill=MUTE)
    # L* chips
    cy = py + PH + 52
    chips = [('背景', args[0]), ('文字', args[1])] + ([('強調', args[2])] if good else [])
    x = 60
    for lab, c in chips:
        d.ellipse((s(x), s(cy - 18), s(x + 36), s(cy + 18)), fill=c, outline='#FFFFFF', width=s(3))
        t = f'{lab}  明度 L* {Lstar(c):.0f}'
        T(x + 48, cy, t, F(reg, 25), INK, 'lm')
        x += 48 + tl(t, F(reg, 25)) + 44
    return cy

end = row(220, 'bad')
end = row(end + 100, 'good')
T(BW - 60, end + 70, 'L*：CIELAB 明度（0＝黒、100＝白）', F(reg, 20), MUTE, 'rs')
img = img.crop((0, 0, W, s(end + 100)))
img.save(OUT, optimize=True)
print(OUT, img.size, [round(Lstar(c)) for c in (BAD_BG, BAD_FG, GOOD_BG, GOOD_FG, GOOD_AC)])
