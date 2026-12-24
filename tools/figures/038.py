from PIL import Image, ImageDraw, ImageFont
# 第38回 視覚エンコーディングの精度（Graphical Perception）比較図。PILで描画。
import math
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/038.png'
S = 1.5
BW, BH = 1600, 1005
W, H = int(BW * S), int(BH * S)

reg = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'

def F(p, z): return ImageFont.truetype(p, int(z * S), index=0)
def s(v): return int(round(v * S))

BG = '#F4F1EA'
INK = '#1F2430'
MUTE = '#5E636E'
LINE = '#D9D4CA'
SOFT = '#FAF8F4'
ACC = '#2E7D6B'
ACC_MID = '#7AA89B'
ACC_BG = '#E6F4F0'
BAD = '#C8553D'
BAD_BG = '#F9E7E2'

img = Image.new('RGBA', (W, H), BG)
d = ImageDraw.Draw(img)

def R(draw, x0, y0, x1, y1, **k):
    draw.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), **k)

def T(draw, x, y, t, f, c, a='la'):
    draw.text((s(x), s(y)), t, font=f, fill=c, anchor=a)

def tl(draw, t, f):
    return draw.textlength(t, font=f) / S

def card(x, y, w, h):
    R(d, x + 3, y + 5, x + w + 3, y + h + 5, radius=s(14), fill='#E3DED4')
    R(d, x, y, x + w, y + h, radius=s(14), fill='#FFFFFF', outline=LINE, width=s(2))

def badge(x, y, lab, col):
    tw = tl(d, lab, F(bold, 22))
    R(d, x, y - 20, x + tw + 32, y + 20, radius=s(20), fill=col)
    T(d, x + 16, y, lab, F(bold, 22), '#FFFFFF', 'lm')

# --- Header ---
R(d, 56, 28, 250, 60, radius=s(16), fill='#E8E3D8')
T(d, 153, 44, 'データ可視化  #38', F(bold, 16), MUTE, 'mm')
T(d, 56, 72, '視覚エンコーディングの精度（Graphical Perception）', F(bold, 36), INK, 'la')
T(d, 56, 120, '数値を「共通の軸上の位置・長さ」で表すと、角度や面積より正確に大小を比べられる', F(reg, 20), MUTE, 'la')

# --- Two main comparison cards ---
CARD_Y = 164
CARD_H = 788
CARD_W = 720
LX, RX = 56, 824

card(LX, CARD_Y, CARD_W, CARD_H)
card(RX, CARD_Y, CARD_W, CARD_H)

badge(LX + 28, CARD_Y + 42, '悪い例', BAD)
T(d, LX + 138, CARD_Y + 42, '角度や面積は近い数値の差が読みにくい', F(bold, 21), BAD, 'lm')

badge(RX + 28, CARD_Y + 42, '良い例', ACC)
T(d, RX + 138, CARD_Y + 42, '共通の基準線にそろえると順位と差が一目', F(bold, 21), ACC, 'lm')

DATA = [
    ('使いやすさ', 24, '#3B6E8C'),
    ('価格の納得感', 22, '#5C8D89'),
    ('デザインの良さ', 19, '#C48B45'),
    ('口コミ評価', 18, '#B86B52'),
    ('ブランド信頼', 17, '#7B6D8D'),
]

# =========================================================
# LEFT CARD: BAD EXAMPLES (Pie Chart + Bubble Area)
# =========================================================

# --- Left Top Panel: Pie Chart (Angles) ---
LP1_X, LP1_Y, LP1_W, LP1_H = LX + 28, CARD_Y + 82, CARD_W - 56, 360
R(d, LP1_X, LP1_Y, LP1_X + LP1_W, LP1_Y + LP1_H, radius=s(12), fill=SOFT, outline=LINE, width=s(1.5))
T(d, LP1_X + 20, LP1_Y + 18, '① 円グラフ（角度・扇形の面積で比較）', F(bold, 18), INK, 'la')
T(d, LP1_X + 20, LP1_Y + 44, '購入の決め手（架空調査・計100%）', F(reg, 15), MUTE, 'la')

# Draw Pie Chart
cx, cy, rad = LP1_X + 185, LP1_Y + 200, 118
start_deg = -90.0
for name, val, col in DATA:
    sweep = val / 100.0 * 360.0
    end_deg = start_deg + sweep
    d.pieslice(
        (s(cx - rad), s(cy - rad), s(cx + rad), s(cy + rad)),
        start=start_deg, end=end_deg, fill=col, outline='#FFFFFF', width=s(2.5)
    )
    # Place subtle "?" or small value outside? Better: no numbers inside so viewer experiences ambiguity,
    # and show legend on the right without numbers (just color + name) or with tiny note
    mid = math.radians((start_deg + end_deg) / 2.0)
    lx = cx + rad * 0.62 * math.cos(mid)
    ly = cy + rad * 0.62 * math.sin(mid)
    T(d, lx, ly, '?', F(bold, 18), '#FFFFFF', 'mm')
    start_deg = end_deg

# Legend on right side of pie
leg_x = LP1_X + 350
leg_y = LP1_Y + 104
for i, (name, val, col) in enumerate(DATA):
    yy = leg_y + i * 38
    R(d, leg_x, yy - 9, leg_x + 18, yy + 9, radius=s(4), fill=col)
    T(d, leg_x + 28, yy, name, F(reg, 17), INK, 'lm')

# Callout inside left top panel
R(d, LP1_X + 340, LP1_Y + 298, LP1_X + LP1_W - 18, LP1_Y + 342, radius=s(8), fill=BAD_BG)
T(d, (LP1_X + 340 + LP1_X + LP1_W - 18) / 2, LP1_Y + 320, 'どれが1位・3位か一瞬でわからない', F(bold, 15), BAD, 'mm')

# --- Left Bottom Panel: Bubble Chart (Area) ---
LP2_X, LP2_Y, LP2_W, LP2_H = LX + 28, CARD_Y + 462, CARD_W - 56, 294
R(d, LP2_X, LP2_Y, LP2_X + LP2_W, LP2_Y + LP2_H, radius=s(12), fill=SOFT, outline=LINE, width=s(1.5))
T(d, LP2_X + 20, LP2_Y + 18, '② バブル比較（円の面積で比較）', F(bold, 18), INK, 'la')
T(d, LP2_X + 20, LP2_Y + 44, '同じ5項目を面積比で並べた例（半径は √値 に比例）', F(reg, 15), MUTE, 'la')

# Draw 5 circles horizontally, area proportional to val
# Max val = 24 -> radius = 44
max_r = 44.0
spacing = (LP2_W - 60) / 5.0
base_cy = LP2_Y + 150
for i, (name, val, col) in enumerate(DATA):
    r_i = max_r * math.sqrt(val / 24.0)
    bx = LP2_X + 30 + spacing * (i + 0.5)
    d.ellipse(
        (s(bx - r_i), s(base_cy - r_i), s(bx + r_i), s(base_cy + r_i)),
        fill=col, outline='#FFFFFF', width=s(2)
    )
    # Short label below
    short_name = name.replace('の納得感', '納得').replace('の良さ', '').replace('信頼', '')
    T(d, bx, LP2_Y + 216, short_name, F(reg, 14), INK, 'mm')

R(d, LP2_X + 20, LP2_Y + 238, LP2_X + LP2_W - 20, LP2_Y + 278, radius=s(8), fill=BAD_BG)
T(d, LP2_X + LP2_W / 2, LP2_Y + 258, '24% と 22%、19%・18%・17% の違いがほぼ同じ大きさに見える', F(bold, 15), BAD, 'mm')

# =========================================================
# RIGHT CARD: GOOD EXAMPLE (Horizontal Bar Chart + Accuracy Scale)
# =========================================================

# --- Right Top Panel: Sorted Horizontal Bar Chart ---
RP1_X, RP1_Y, RP1_W, RP1_H = RX + 28, CARD_Y + 82, CARD_W - 56, 360
R(d, RP1_X, RP1_Y, RP1_X + RP1_W, RP1_Y + RP1_H, radius=s(12), fill=SOFT, outline=LINE, width=s(1.5))
T(d, RP1_X + 20, RP1_Y + 18, '共通の基準線（0%）にそろえた横棒グラフ', F(bold, 18), INK, 'la')
T(d, RP1_X + 20, RP1_Y + 44, '同じ5項目を大きい順に並べ、値を棒の横に直接表示', F(reg, 15), MUTE, 'la')

axis_x0 = RP1_X + 162
axis_x1 = RP1_X + RP1_W - 80
axis_w = axis_x1 - axis_x0
max_axis = 30.0
bar_top = RP1_Y + 78
row_h = 42
bar_h = 25

# Vertical gridlines
for tick in [0, 10, 20, 30]:
    tx = axis_x0 + (tick / max_axis) * axis_w
    col_g = '#8C929D' if tick == 0 else '#E3DFD6'
    w_g = s(2) if tick == 0 else s(1)
    d.line((s(tx), s(bar_top - 8), s(tx), s(bar_top + row_h * 5 - 10)), fill=col_g, width=w_g)
    T(d, tx, bar_top + row_h * 5 + 2, f'{tick}%', F(reg, 14), MUTE, 'mt')

# Bars
for i, (name, val, _) in enumerate(DATA):
    by = bar_top + i * row_h
    bw = (val / max_axis) * axis_w
    bcol = ACC if i == 0 else ACC_MID
    T(d, axis_x0 - 14, by + bar_h / 2, name, F(bold if i == 0 else reg, 16), INK, 'rm')
    R(d, axis_x0, by, axis_x0 + bw, by + bar_h, radius=s(5), fill=bcol)
    T(d, axis_x0 + bw + 10, by + bar_h / 2, f'{val}%', F(bold, 17), ACC if i == 0 else INK, 'lm')

# Annotation on baseline
R(d, RP1_X + 20, RP1_Y + 318, RP1_X + RP1_W - 20, RP1_Y + 348, radius=s(7), fill=ACC_BG)
T(d, RP1_X + RP1_W / 2, RP1_Y + 333, '左端が0%にそろうため、24%と22%の差も18%と17%の差も正確に読める', F(bold, 14.5), ACC, 'mm')

# --- Right Bottom Panel: Cleveland & McGill (1984) Ranking ---
RP2_X, RP2_Y, RP2_W, RP2_H = RX + 28, CARD_Y + 462, CARD_W - 56, 294
R(d, RP2_X, RP2_Y, RP2_X + RP2_W, RP2_Y + RP2_H, radius=s(12), fill=SOFT, outline=LINE, width=s(1.5))
T(d, RP2_X + 20, RP2_Y + 18, '視覚エンコーディングの正確さの順位', F(bold, 18), INK, 'la')
T(d, RP2_X + 20, RP2_Y + 44, 'Cleveland & McGill (1984) / Munzner (2014) に基づく目安', F(reg, 15), MUTE, 'la')

# Accuracy bar header
T(d, RP2_X + 24, RP2_Y + 78, '正確（誤差が小さい）', F(bold, 14), ACC, 'la')
T(d, RP2_X + RP2_W - 24, RP2_Y + 78, '誤差が大きい', F(bold, 14), BAD, 'ra')

# Gradient-like segmented arrow bar
bar_y = RP2_Y + 102
seg_colors = ['#2E7D6B', '#549685', '#A59E7C', '#C98259', '#C8553D']
seg_w = (RP2_W - 48) / 5.0
for idx, sc in enumerate(seg_colors):
    sx0 = RP2_X + 24 + idx * seg_w
    sx1 = sx0 + seg_w - 4
    R(d, sx0, bar_y, sx1, bar_y + 10, radius=s(4), fill=sc)

# 5 Rank Cards
RANKS = [
    ('1. 共通軸の位置', '棒グラフ・ドット', '#2E7D6B'),
    ('2. 長さ', '積み上げ棒など', '#549685'),
    ('3. 角度・傾き', '円グラフ・折れ線', '#9A8B5A'),
    ('4. 面積', 'バブルチャート', '#C47A53'),
    ('5. 色の濃淡', 'ヒートマップ', '#C8553D'),
]

card_y0 = RP2_Y + 124
card_h0 = 152
for idx, (title_r, ex_r, col_r) in enumerate(RANKS):
    cx0 = RP2_X + 24 + idx * seg_w
    cw0 = seg_w - 6
    R(d, cx0, card_y0, cx0 + cw0, card_y0 + card_h0, radius=s(8), fill='#FFFFFF', outline=LINE, width=s(1.5))
    # Icon area (top 68px)
    icx = cx0 + cw0 / 2
    icy = card_y0 + 38
    if idx == 0:
        # Aligned bars on common baseline
        d.line((s(icx - 42), s(icy + 22), s(icx + 42), s(icy + 22)), fill=INK, width=s(2))
        R(d, icx - 35, icy - 14, icx - 17, icy + 21, radius=s(2), fill=col_r)
        R(d, icx - 9, icy - 2, icx + 9, icy + 21, radius=s(2), fill=ACC_MID)
        R(d, icx + 17, icy + 7, icx + 35, icy + 21, radius=s(2), fill=ACC_MID)
    elif idx == 1:
        # Unaligned lengths
        R(d, cx0 + 20, icy - 12, cx0 + 78, icy - 1, radius=s(2), fill=col_r)
        R(d, cx0 + 38, icy + 8, cx0 + 102, icy + 19, radius=s(2), fill=ACC_MID)
    elif idx == 2:
        # Angle / pie slice
        r_ic = 22
        d.pieslice((s(icx - r_ic), s(icy - r_ic), s(icx + r_ic), s(icy + r_ic)), start=-90, end=35, fill=col_r, outline='#FFFFFF', width=s(1.5))
        d.pieslice((s(icx - r_ic), s(icy - r_ic), s(icx + r_ic), s(icy + r_ic)), start=35, end=270, fill='#E6E0CF', outline='#FFFFFF', width=s(1.5))
    elif idx == 3:
        # Two circles (area)
        d.ellipse((s(icx - 32), s(icy - 18), s(icx + 4), s(icy + 18)), fill=col_r)
        d.ellipse((s(icx + 8), s(icy - 12), s(icx + 32), s(icy + 12)), fill='#DFAD91')
    else:
        # Color lightness swatches
        for j, sw in enumerate(['#F2CFC7', '#DF9381', '#C8553D']):
            R(d, icx - 43 + j * 30, icy - 12, icx - 17 + j * 30, icy + 14, radius=s(4), fill=sw)

    T(d, icx, card_y0 + 92, title_r, F(bold, 13.5), col_r, 'mm')
    T(d, icx, card_y0 + 122, ex_r, F(reg, 12), MUTE, 'mm')

# --- Footer ---
T(d, 56, 976, '※ 図中の調査データ（購入の決め手）は説明用の架空例です。順位は Cleveland & McGill (1984) / Munzner (2014) に基づきます。', F(reg, 14), MUTE, 'lm')
T(d, 1544, 976, 'デザインアンテナ  design-antenna.mlabcraft.com', F(reg, 14), MUTE, 'rm')

img.convert('RGB').save(OUT, 'PNG', optimize=True)
print('saved', OUT, img.size)
