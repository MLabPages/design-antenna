from PIL import Image, ImageDraw, ImageFont
# 第40回 系列位置効果（Serial Position Effect）概念図＋スライド比較図。PILで描画。
import sys, math

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/040.png'
S = 1.5
BW, BH = 1600, 1090
W, H = int(BW * S), int(BH * S)
reg = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'

def F(p, z): return ImageFont.truetype(p, int(z * S), index=0)
def s(v): return int(round(v * S))

BG = '#F4F1EA'; INK = '#1F2430'; MUTE = '#5E636E'; LINE = '#D9D4CA'; SOFT = '#FAF8F4'
ACC = '#2E7D6B'; ACC_BG = '#E6F4F0'; BAD = '#C8553D'; BAD_BG = '#F9E7E2'; GRAY = '#B9B4AA'

img = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(img)
def R(x0, y0, x1, y1, **k): d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), **k)
def T(x, y, t, f, c, a='la'): d.text((s(x), s(y)), t, font=f, fill=c, anchor=a)
def tl(t, f): return d.textlength(t, font=f) / S
def card(x, y, w, h):
    R(x + 3, y + 5, x + w + 3, y + h + 5, radius=s(16), fill='#E3DED4')
    R(x, y, x + w, y + h, radius=s(16), fill='#FFFFFF', outline=LINE, width=s(2))
def badge(x, y, lab, col):
    f = F(bold, 24); tw = tl(lab, f)
    R(x, y - 21, x + tw + 34, y + 21, radius=s(21), fill=col)
    T(x + 17, y, lab, f, '#FFFFFF', 'lm')

# Header
T(60, 58, '系列位置効果', F(bold, 50), INK, 'ls')
T(60 + tl('系列位置効果', F(bold, 50)) + 20, 58, 'Serial Position Effect', F(reg, 28), MUTE, 'ls')
T(60, 112, '並べたものは「最初」と「最後」が記憶に残り、真ん中は埋もれやすい', F(reg, 28), INK, 'ls')

# ---- Left: concept curve ----
LX, LY, LWID, LH = 50, 160, 560, 880
card(LX, LY, LWID, LH)
T(LX + 36, LY + 58, '並び順と思い出しやすさ', F(bold, 30), INK, 'ls')
px0, px1, py0, py1 = LX + 70, LX + LWID - 40, LY + 170, LY + 640
def f(t): return 0.22 + 0.62 * math.exp(-5.5 * t) + 0.74 * math.exp(-6.5 * (1 - t))
vals = [f(i / 200) for i in range(201)]
lo, hi = min(vals), max(vals)
def P(t):
    v = (f(t) - lo) / (hi - lo)
    return px0 + t * (px1 - px0), py1 - 120 - v * (py1 - py0 - 170)
# zones
R(px0, py0, px0 + 0.22 * (px1 - px0), py1, radius=s(10), fill=ACC_BG)
R(px1 - 0.22 * (px1 - px0), py0, px1, py1, radius=s(10), fill=ACC_BG)
# axes
d.line((s(px0), s(py0 - 20), s(px0), s(py1)), fill=INK, width=s(2.5))
d.line((s(px0), s(py1), s(px1 + 10), s(py1)), fill=INK, width=s(2.5))
d.polygon([(s(px0), s(py0 - 32)), (s(px0 - 8), s(py0 - 16)), (s(px0 + 8), s(py0 - 16))], fill=INK)
d.polygon([(s(px1 + 22), s(py1)), (s(px1 + 6), s(py1 - 8)), (s(px1 + 6), s(py1 + 8))], fill=INK)
T(px0 + 14, py0 - 30, '思い出しやすさ', F(reg, 22), MUTE, 'lm')
# curve
pts = [P(i / 200) for i in range(201)]
d.line([(s(x), s(y)) for x, y in pts], fill=INK, width=s(5), joint='curve')
# 7 item dots
for i in range(7):
    t = 0.04 + i * (0.92 / 6)
    x, y = P(t)
    col = ACC if i in (0, 6) else (BAD if i == 3 else GRAY)
    r = 13 if col != GRAY else 10
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col, outline='#FFFFFF', width=s(3))
    T(x, py1 + 30, str(i + 1), F(bold if col != GRAY else reg, 24), col if col != GRAY else MUTE, 'mm')
T((px0 + px1) / 2, py1 + 72, '並び順（最初 → 最後）', F(reg, 22), MUTE, 'mm')
# zone labels
T(px0 + 0.11 * (px1 - px0), py0 + 30, '初頭効果', F(bold, 24), ACC, 'mm')
T(px1 - 0.11 * (px1 - px0), py0 + 30, '新近効果', F(bold, 24), ACC, 'mm')
mx, my = P(0.5)
T(mx, my + 54, '真ん中は埋もれやすい', F(bold, 24), BAD, 'mm')
# notes
T(LX + 36, LY + LH - 110, '最初 ＝ 初頭効果（primacy）', F(reg, 22), INK, 'ls')
T(LX + 36, LY + LH - 76, '最後 ＝ 新近効果（recency）', F(reg, 22), INK, 'ls')
T(LX + 36, LY + LH - 36, '※ 形を示す概念図です（実験の数値ではありません）', F(reg, 19), MUTE, 'ls')

# ---- Right: slide comparison ----
items_bad = ['調査の概要', '回答者の属性', '尺度の信頼性', '体験が満足を高めた', '先行研究との比較', '研究の限界', '今後の課題']
items_good = ['結論：体験が満足を高めた', '調査の概要', '回答者の属性', '尺度の信頼性', '先行研究との比較', '研究の限界', 'もう一度：体験が満足を高める']

def slide(x, y, w, h, title, badge_lab, badge_col, items, marks, notes):
    card(x, y, w, h)
    badge(x + 30, y + 44, badge_lab, badge_col)
    T(x + 30 + tl(badge_lab, F(bold, 24)) + 56, y + 44, title, F(reg, 23), MUTE, 'lm')
    sx0, sy0, sx1, sy1 = x + 30, y + 84, x + 560, y + h - 26
    R(sx0, sy0, sx1, sy1, radius=s(8), fill=SOFT, outline=LINE, width=s(2))
    T(sx0 + 24, sy0 + 34, 'まとめ', F(bold, 26), INK, 'lm')
    d.line((s(sx0 + 24), s(sy0 + 58), s(sx0 + 110), s(sy0 + 58)), fill=INK, width=s(2))
    rh = (sy1 - sy0 - 80) / 7
    for i, it in enumerate(items):
        cy = sy0 + 76 + rh * i + rh / 2
        kind = marks.get(i)
        if kind == 'good':
            R(sx0 + 14, cy - rh / 2 + 3, sx1 - 14, cy + rh / 2 - 3, radius=s(6), fill=ACC_BG)
            fc, ff, dc = ACC, F(bold, 22), ACC
        else:
            fc, ff, dc = INK, F(reg, 22), GRAY
            if kind == 'bad': dc = BAD
        d.ellipse((s(sx0 + 30 - 6), s(cy - 6), s(sx0 + 30 + 6), s(cy + 6)), fill=dc)
        T(sx0 + 50, cy, it, ff, fc, 'lm')
    # notes to the right
    for i, (txt, col) in notes.items():
        cy = sy0 + 76 + rh * i + rh / 2
        d.line((s(sx1 + 6), s(cy), s(sx1 + 40), s(cy)), fill=col, width=s(2.5))
        d.polygon([(s(sx1 + 4), s(cy)), (s(sx1 + 16), s(cy - 7)), (s(sx1 + 16), s(cy + 7))], fill=col)
        lines = txt.split('\n')
        for k, ln in enumerate(lines):
            T(sx1 + 52, cy + (k - (len(lines) - 1) / 2) * 32, ln, F(bold, 23), col, 'lm')

RX, RW = 650, 900
slide(RX, 160, RW, 425, '結論が4番目＝谷に埋もれる', '悪い例', BAD, items_bad, {3: 'bad'}, {3: ('結論が真ん中で\n他と同じ見た目', BAD)})
slide(RX, 615, RW, 425, '結論を最初と最後に', '良い例', ACC, items_good, {0: 'good', 6: 'good'}, {0: ('最初に結論', ACC), 6: ('最後にくり返す', ACC)})

img.save(OUT, optimize=True)
print(OUT, img.size)
