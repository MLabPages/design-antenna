from PIL import Image, ImageDraw, ImageFont, ImageFilter
# 第41回 コヒーレンス原則（Coherence Principle）悪い例／良い例のスライド比較図。PILで描画。
import sys, math

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/041.png'
S = 1.5
BW, BH = 1200, 2000
W, H = int(BW * S), int(BH * S)
reg = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p, z): return ImageFont.truetype(p, int(z * S), index=0)
def s(v): return int(round(v * S))

BG = '#F4F1EA'; INK = '#1F2430'; MUTE = '#5E636E'; LINE = '#D9D4CA'
ACC = '#2E7D6B'; ACC_BG = '#E6F4F0'; BAD = '#C8553D'; BAD_BG = '#F9E7E2'; GRAY = '#B9B4AA'

img = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(img)
def R(x0, y0, x1, y1, **k): d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), **k)
def T(x, y, t, f, c, a='la', dd=None): (dd or d).text((s(x), s(y)), t, font=f, fill=c, anchor=a)
def tl(t, f): return d.textlength(t, font=f) / S
def badge(x, y, lab, col):
    f = F(bold, 26); tw = tl(lab, f)
    R(x, y - 23, x + tw + 36, y + 23, radius=s(23), fill=col)
    T(x + 18, y, lab, f, '#FFFFFF', 'lm')
def num(x, y, n, col):
    d.ellipse((s(x - 19), s(y - 19), s(x + 19), s(y + 19)), fill=col, outline='#FFFFFF', width=s(3))
    T(x, y + 1, str(n), F(bold, 24), '#FFFFFF', 'mm')

# Header
T(60, 70, 'コヒーレンス原則', F(bold, 52), INK, 'ls')
T(60 + tl('コヒーレンス原則', F(bold, 52)) + 20, 70, 'Coherence Principle', F(reg, 28), MUTE, 'ls')
T(60, 124, '本題と関係のない飾りや雑談は、足すより削るほうが伝わる', F(reg, 29), INK, 'ls')

SX, SW = 80, 1040; SH = SW * 9 / 16  # 16:9 slide

def slide_frame(y):
    R(SX + 4, y + 7, SX + SW + 4, y + SH + 7, radius=s(10), fill='#DDD7CC')
    R(SX - 1, y - 1, SX + SW + 1, y + SH + 1, radius=s(10), fill=LINE)

# ---------- BAD ----------
y0 = 220
badge(60, y0, '悪い例', BAD)
T(60 + tl('悪い例', F(bold, 26)) + 56, y0, '飾りとこぼれ話が、本題のグラフを押しのけている', F(reg, 25), MUTE, 'lm')
by = y0 + 50
slide_frame(by)
# gradient background
g = Image.new('RGB', (s(SW), s(SH)))
gd = ImageDraw.Draw(g)
for i in range(s(SW)):
    t = i / s(SW)
    c = tuple(int(a + (b - a) * t) for a, b in zip((86, 70, 160), (236, 150, 90)))
    gd.line((i, 0, i, s(SH)), fill=c)
mask = Image.new('L', (s(SW), s(SH)), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, s(SW) - 1, s(SH) - 1), radius=s(10), fill=255)
img.paste(g, (s(SX), s(by)), mask)
# title with shadow
tf = F(bold, 46)
T(SX + 44, by + 62, '★ 研究結果 ★', tf, '#3A2560', 'ls')
T(SX + 40, by + 58, '★ 研究結果 ★', tf, '#FFE873', 'ls')
# decorative "photo": landscape
px, py, pw, ph = SX + 40, by + 100, 360, 300
R(px, py, px + pw, py + ph, radius=s(6), fill='#9FD3F0', outline='#FFFFFF', width=s(6))
d.ellipse((s(px + 250), s(py + 40), s(px + 310), s(py + 100)), fill='#FFD54F')
d.polygon([(s(px + 6), s(py + ph - 6)), (s(px + 120), s(py + 110)), (s(px + 230), s(py + ph - 6))], fill='#5D8A5E')
d.polygon([(s(px + 140), s(py + ph - 6)), (s(px + 250), s(py + 150)), (s(px + pw - 6), s(py + ph - 6))], fill='#3F6B48')
T(px + pw / 2, py + ph + 26, '（イメージ写真）', F(reg, 20), '#FFFFFF', 'mm')
# 3D bar chart, small, heavy grid
cx, cy, cw, chh = SX + 450, by + 100, 300, 260
R(cx, cy, cx + cw, cy + chh, radius=s(4), fill='#FFFFFF')
for k in range(6):
    yy = cy + 30 + k * 40
    d.line((s(cx + 20), s(yy), s(cx + cw - 15), s(yy)), fill='#555555', width=s(2.5))
bars = [(cx + 60, 110, '#E5533D'), (cx + 170, 190, '#3D7BE5')]
for bx, bh, col in bars:
    base = cy + 230; dx, dy = 22, 14
    d.polygon([(s(bx), s(base - bh)), (s(bx + dx), s(base - bh - dy)), (s(bx + 70 + dx), s(base - bh - dy)), (s(bx + 70), s(base - bh))], fill='#DDDDDD')
    d.polygon([(s(bx + 70), s(base - bh)), (s(bx + 70 + dx), s(base - bh - dy)), (s(bx + 70 + dx), s(base - dy)), (s(bx + 70), s(base))], fill='#777777')
    d.rectangle((s(bx), s(base - bh), s(bx + 70), s(base)), fill=col)
T(cx + 95, cy + 248, 'なし', F(reg, 15), INK, 'mm'); T(cx + 205, cy + 248, 'あり', F(reg, 15), INK, 'mm')
# clipart sparkles
def star(x, y, r, col):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.42
        pts.append((s(x + rr * math.cos(a)), s(y + rr * math.sin(a))))
    d.polygon(pts, fill=col)
star(SX + 860, by + 70, 30, '#FFE873'); star(SX + 960, by + 140, 20, '#FFFFFF'); star(SX + 880, by + 200, 14, '#FFE873')
# trivia box
tx, ty = SX + 790, by + 250
R(tx, ty, tx + 220, ty + 170, radius=s(14), fill='#FFF6C9', outline='#E0A800', width=s(3))
T(tx + 18, ty + 36, 'こぼれ話', F(bold, 22), '#8A5A00', 'ls')
T(tx + 18, ty + 76, '調査の日は', F(reg, 20), INK, 'ls')
T(tx + 18, ty + 106, 'あいにくの', F(reg, 20), INK, 'ls')
T(tx + 18, ty + 136, '雨でした…', F(reg, 20), INK, 'ls')
# annotations
num(px + 18, py + 18, 1, BAD); num(cx + 16, cy + 16, 2, BAD); num(tx + 10, ty + 10, 3, BAD)
ly = by + SH + 44
for i, lab in enumerate(['飾りの写真', '立体効果と濃い罫線', '本題と無関係なこぼれ話']):
    x = [80, 330, 680][i]
    num(x + 19, ly, i + 1, BAD)
    T(x + 50, ly, lab, F(reg, 25), INK, 'lm')

# ---------- GOOD ----------
y1 = ly + 90
badge(60, y1, '良い例', ACC)
T(60 + tl('良い例', F(bold, 26)) + 56, y1, '飾りを削り、結論と必要なグラフだけを残す', F(reg, 25), MUTE, 'lm')
gy = y1 + 50
slide_frame(gy)
R(SX, gy, SX + SW, gy + SH, radius=s(10), fill='#FFFFFF')
T(SX + 56, gy + 82, '体験した人ほど、満足度が高い', F(bold, 46), INK, 'ls')
d.line((s(SX + 56), s(gy + 108), s(SX + 156), s(gy + 108)), fill=ACC, width=s(5))
# flat horizontal bars, direct labels
bx0 = SX + 260; bmax = 560
rows = [('体験なし', 0.52, GRAY), ('体験あり', 0.86, ACC)]
for k, (lab, v, col) in enumerate(rows):
    yy = gy + 200 + k * 130
    T(bx0 - 30, yy + 34, lab, F(bold if col == ACC else reg, 34), col if col == ACC else MUTE, 'rm')
    R(bx0, yy, bx0 + bmax * v, yy + 68, radius=s(6), fill=col)
d.line((s(bx0), s(gy + 175)), (s(bx0), s(gy + 450)), fill=INK, width=s(2)) if False else d.line((s(bx0), s(gy + 175), s(bx0), s(gy + 448)), fill=INK, width=s(2))
T(bx0 + 4, gy + 478, '満足度（平均）→', F(reg, 22), MUTE, 'lm')
T(SX + SW - 30, gy + SH - 24, '説明用の架空データ', F(reg, 18), GRAY, 'rs')
# annotations
ly2 = gy + SH + 44
for i, lab in enumerate(['結論を見出しに', '必要なグラフだけ', '色は強調したい1本に']):
    x = [80, 380, 700][i]
    d.ellipse((s(x), s(ly2 - 19), s(x + 38), s(ly2 + 19)), fill=ACC, outline='#FFFFFF', width=s(3))
    T(x + 19, ly2 + 1, '✓', F(bold, 22), '#FFFFFF', 'mm')
    T(x + 50, ly2, lab, F(reg, 25), INK, 'lm')

H2 = ly2 + 60
img = img.crop((0, 0, W, s(H2)))
img.save(OUT, optimize=True)
print(OUT, img.size)
