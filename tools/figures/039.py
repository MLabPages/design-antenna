from PIL import Image, ImageDraw, ImageFont
# 第39回 等幅数字とプロポーショナル数字（Tabular & Proportional Figures）比較図。PILで描画。
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/039.png'
S = 1.5
BW, BH = 1600, 1005
W, H = int(BW * S), int(BH * S)

reg = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
sans_bold = '/usr/share/fonts/truetype/sand-box/custom/Source Sans Pro/SourceSansPro-Bold.ttf'

def F(p, z):
    if p.endswith('.ttc'):
        return ImageFont.truetype(p, int(z * S), index=0)
    return ImageFont.truetype(p, int(z * S))

def s(v): return int(round(v * S))

BG = '#F4F1EA'
INK = '#1F2430'
MUTE = '#5E636E'
LINE = '#D9D4CA'
SOFT = '#FAF8F4'
ACC = '#2E7D6B'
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

def dashed_vline(draw, x, y0, y1, color, dash=6, gap=5, width=1.6):
    y = y0
    while y < y1:
        y_end = min(y + dash, y1)
        draw.line((s(x), s(y), s(x), s(y_end)), fill=color, width=s(width))
        y += dash + gap

def card(x, y, w, h):
    R(d, x + 3, y + 5, x + w + 3, y + h + 5, radius=s(14), fill='#E3DED4')
    R(d, x, y, x + w, y + h, radius=s(14), fill='#FFFFFF', outline=LINE, width=s(2))

def badge(x, y, lab, col):
    tw = tl(d, lab, F(bold, 22))
    R(d, x, y - 20, x + tw + 32, y + 20, radius=s(20), fill=col)
    T(d, x + 16, y, lab, F(bold, 22), '#FFFFFF', 'lm')

# Proportional advance ratios (natural spacing, clearly narrower '1' than '8'/'0')
PROP_ADV = {
    '1': 0.63,
    '2': 0.90,
    '3': 0.92,
    '4': 0.98,
    '5': 0.92,
    '6': 0.96,
    '7': 0.85,
    '8': 1.04,
    '9': 0.96,
    '0': 1.04,
    '.': 0.42,
    ',': 0.42,
    '%': 1.28,
}
TAB_ADV = {
    '.': 0.44,
    ',': 0.44,
    '%': 1.28,
}

def layout_num_right(right_x, text, unit_w, tabular=True):
    widths = []
    for ch in text:
        w = unit_w * (TAB_ADV.get(ch, 1.0) if tabular else PROP_ADV.get(ch, 1.0))
        widths.append((ch, w))
    total_w = sum(w for _, w in widths)
    cx = right_x - total_w
    positions = []
    marks = {}
    for ch, w in widths:
        mid_x = cx + w / 2.0
        positions.append((ch, mid_x))
        if ch in ('.', ','):
            marks[ch] = mid_x
        cx += w
    return positions, marks

# --- Header ---
R(d, 56, 26, 252, 58, radius=s(16), fill='#E8E3D8')
T(d, 154, 42, 'タイポグラフィ  #39', F(bold, 16), MUTE, 'mm')
T(d, 56, 70, '等幅数字とプロポーショナル数字（Tabular & Proportional Figures）', F(bold, 34), INK, 'la')
T(d, 56, 118, '表や統計値では数字の幅をそろえるだけで、桁と小数点が縦に並び一目で比較できる', F(reg, 20), MUTE, 'la')

# --- Two main comparison cards ---
CARD_Y = 160
CARD_H = 796
CARD_W = 720
LX, RX = 56, 824

card(LX, CARD_Y, CARD_W, CARD_H)
card(RX, CARD_Y, CARD_W, CARD_H)

badge(LX + 28, CARD_Y + 42, '悪い例', BAD)
T(d, LX + 136, CARD_Y + 42, 'プロポーショナル数字（幅がバラバラで桁がずれる）', F(bold, 20), BAD, 'lm')

badge(RX + 28, CARD_Y + 42, '良い例', ACC)
T(d, RX + 136, CARD_Y + 42, '等幅数字（すべての桁と小数点が縦一直線にそろう）', F(bold, 20), ACC, 'lm')

ROWS = [
    ('条件A（体験あり）', '1,111', '41.1%', '4.11'),
    ('条件B（動画のみ）', '8,880', '38.8%', '3.88'),
    ('条件C（説明のみ）', '1,118', '11.1%', '2.11'),
    ('条件D（対照群）',   '4,808', '28.0%', '3.80'),
]

def draw_table_panel(card_x, tabular):
    px, py, pw, ph = card_x + 28, CARD_Y + 82, CARD_W - 56, 368
    R(d, px, py, px + pw, py + ph, radius=s(12), fill=SOFT, outline=LINE, width=s(1.5))
    title = '① 消費者調査の集計表（等幅数字・右揃え）' if tabular else '① 消費者調査の集計表（プロポーショナル数字・右揃え）'
    T(d, px + 20, py + 18, title, F(bold, 18), INK, 'la')
    T(d, px + 20, py + 44, '架空の調査データ（n=15,917）  ※線はカンマ・小数点の位置', F(reg, 14), MUTE, 'la')

    tx, ty, tw = px + 20, py + 74, pw - 40
    col_label_x = tx + 14
    col_n_rx = tx + 332
    col_pct_rx = tx + 480
    col_avg_rx = tx + tw - 16

    hdr_h = 42
    R(d, tx, ty, tx + tw, ty + hdr_h, radius=s(8), fill='#EDE9E0')
    f_hdr = F(bold, 15)
    T(d, col_label_x, ty + hdr_h / 2, '条件', f_hdr, MUTE, 'lm')
    T(d, col_n_rx, ty + hdr_h / 2, '回答数 (n)', f_hdr, MUTE, 'rm')
    T(d, col_pct_rx, ty + hdr_h / 2, '購入意向', f_hdr, MUTE, 'rm')
    T(d, col_avg_rx, ty + hdr_h / 2, '平均値', f_hdr, MUTE, 'rm')

    row_h = 50
    f_lab = F(reg, 17)
    f_num = F(sans_bold, 21)
    unit_w = 15.0

    row_ys = []
    for idx in range(len(ROWS)):
        ry = ty + hdr_h + 6 + idx * row_h
        row_ys.append(ry)
        if idx % 2 == 1:
            R(d, tx, ry, tx + tw, ry + row_h - 4, radius=s(6), fill='#FFFFFF')
        d.line((s(tx + 8), s(ry + row_h - 2), s(tx + tw - 8), s(ry + row_h - 2)), fill='#E9E4DA', width=s(1))

    # Pre-compute layouts so guide lines draw BEHIND text
    laid_out = []
    n_marks, pct_marks, avg_marks = [], [], []
    for idx, (lab, n_val, pct_val, avg_val) in enumerate(ROWS):
        ry_mid = row_ys[idx] + (row_h - 4) / 2
        p1, m1 = layout_num_right(col_n_rx, n_val, unit_w, tabular=tabular)
        p2, m2 = layout_num_right(col_pct_rx, pct_val, unit_w, tabular=tabular)
        p3, m3 = layout_num_right(col_avg_rx, avg_val, unit_w, tabular=tabular)
        laid_out.append((lab, ry_mid, p1, p2, p3))
        n_marks.append((m1.get(','), ry_mid + 5))
        pct_marks.append((m2.get('.'), ry_mid + 5))
        avg_marks.append((m3.get('.'), ry_mid + 5))

    guide_top = ty + hdr_h + 6
    guide_bot = row_ys[-1] + row_h - 6

    if tabular:
        for marks in (n_marks, pct_marks, avg_marks):
            x0 = marks[0][0]
            if x0 is not None:
                # Soft highlight band + dashed center line behind text
                R(d, x0 - 4, guide_top, x0 + 4, guide_bot, radius=s(3), fill='#DDF0EA')
                dashed_vline(d, x0, guide_top, guide_bot, '#2E7D6B', dash=5, gap=4, width=1.6)
    else:
        for marks in (n_marks, pct_marks, avg_marks):
            pts = [(s(mx), s(my)) for mx, my in marks if mx is not None]
            if len(pts) >= 2:
                d.line(pts, fill='#E08976', width=s(2.4))
                for px_m, py_m in pts:
                    d.ellipse((px_m - s(4.0), py_m - s(4.0), px_m + s(4.0), py_m + s(4.0)), fill='#F3C5BA', outline=BAD, width=s(1.4))

    # Draw text crisp on top
    for lab, ry_mid, p1, p2, p3 in laid_out:
        T(d, col_label_x, ry_mid, lab, f_lab, INK, 'lm')
        for pos_list in (p1, p2, p3):
            for ch, mx in pos_list:
                d.text((s(mx), s(ry_mid)), ch, font=f_num, fill=INK, anchor='mm')

    # Bottom note pill with generous spacing
    note_y0 = py + ph - 40
    if tabular:
        R(d, px + 20, note_y0, px + pw - 20, note_y0 + 28, radius=s(7), fill=ACC_BG)
        T(d, px + pw / 2, note_y0 + 14, 'カンマも小数点も一直線にそろう → 縦に視線を落とすだけで大小がわかる', F(bold, 14), ACC, 'mm')
    else:
        R(d, px + 20, note_y0, px + pw - 20, note_y0 + 28, radius=s(7), fill=BAD_BG)
        T(d, px + pw / 2, note_y0 + 14, '右揃えでもカンマと小数点が左右にガタガタ → 桁の比較に視線が迷う', F(bold, 14), BAD, 'mm')

draw_table_panel(LX, tabular=False)
draw_table_panel(RX, tabular=True)

# =========================================================
# BOTTOM PANELS: ZOOMED GLYPH WIDTH COMPARISON (1111 vs 8888)
# =========================================================
def draw_zoom_panel(card_x, tabular):
    px, py, pw, ph = card_x + 28, CARD_Y + 470, CARD_W - 56, 296
    R(d, px, py, px + pw, py + ph, radius=s(12), fill=SOFT, outline=LINE, width=s(1.5))
    T(d, px + 20, py + 18, '② 1文字ごとの幅を拡大（1111 と 8888）', F(bold, 18), INK, 'la')
    sub = '0〜9がすべて同じ幅のマスに収まる' if tabular else '「1」は細く「8」は広いため、同じ4桁でも幅がずれる'
    T(d, px + 20, py + 44, sub, F(reg, 15), MUTE, 'la')

    f_big = F(sans_bold, 52)
    box_h = 70
    unit = 56.0
    start_x = px + 110

    y1 = py + 86
    T(d, px + 28, y1 + box_h / 2, '4桁:', F(bold, 16), MUTE, 'lm')
    cx = start_x
    for ch in '1111':
        w = unit if tabular else unit * PROP_ADV[ch]
        fill_c = ACC_BG if tabular else BAD_BG
        out_c = ACC if tabular else BAD
        R(d, cx, y1, cx + w - 2, y1 + box_h, radius=s(6), fill=fill_c, outline=out_c, width=s(1.8))
        T(d, cx + (w - 2) / 2, y1 + box_h / 2, ch, f_big, INK, 'mm')
        cx += w
    end_x1 = cx - 2

    y2 = py + 172
    T(d, px + 28, y2 + box_h / 2, '4桁:', F(bold, 16), MUTE, 'lm')
    cx = start_x
    for ch in '8888':
        w = unit if tabular else unit * PROP_ADV[ch]
        fill_c = ACC_BG if tabular else BAD_BG
        out_c = ACC if tabular else BAD
        R(d, cx, y2, cx + w - 2, y2 + box_h, radius=s(6), fill=fill_c, outline=out_c, width=s(1.8))
        T(d, cx + (w - 2) / 2, y2 + box_h / 2, ch, f_big, INK, 'mm')
        cx += w
    end_x2 = cx - 2

    if not tabular:
        dashed_vline(d, end_x1, y1 + box_h + 2, y2 - 2, BAD, dash=4, gap=3, width=1.6)
        by = y1 + box_h / 2
        d.line((s(end_x1 + 8), s(by), s(end_x2), s(by)), fill=BAD, width=s(2.5))
        d.line((s(end_x2), s(by), s(end_x2), s(y2 - 6)), fill=BAD, width=s(2.5))
        T(d, end_x2 + 18, (y1 + y2 + box_h) / 2 - 12, '幅が大きく', F(bold, 18), BAD, 'lm')
        T(d, end_x2 + 18, (y1 + y2 + box_h) / 2 + 14, 'ずれる！', F(bold, 18), BAD, 'lm')
        R(d, px + 20, py + ph - 38, px + pw - 20, py + ph - 10, radius=s(7), fill=BAD_BG)
        T(d, px + pw / 2, py + ph - 24, '文章中では自然だが、表や統計数値では縦の比較を妨げる', F(bold, 14), BAD, 'mm')
    else:
        dashed_vline(d, end_x1, y1 - 4, y2 + box_h + 4, ACC, dash=5, gap=4, width=2.0)
        T(d, end_x1 + 24, (y1 + y2 + box_h) / 2 - 26, '同じ4桁は', F(bold, 18), ACC, 'lm')
        T(d, end_x1 + 24, (y1 + y2 + box_h) / 2, 'ぴったり同幅', F(bold, 18), ACC, 'lm')
        pill_x = end_x1 + 24
        pill_y = (y1 + y2 + box_h) / 2 + 22
        pill_w = 170
        R(d, pill_x, pill_y, pill_x + pill_w, pill_y + 34, radius=s(8), fill='#1F2430')
        T(d, pill_x + pill_w / 2, pill_y + 17, 'tabular-nums', F(sans_bold, 16), '#E6F4F0', 'mm')
        R(d, px + 20, py + ph - 38, px + pw - 20, py + ph - 10, radius=s(7), fill=ACC_BG)
        T(d, px + pw / 2, py + ph - 24, 'CSS: font-variant-numeric: tabular-nums;  ／  OpenType: tnum', F(bold, 14), ACC, 'mm')

draw_zoom_panel(LX, tabular=False)
draw_zoom_panel(RX, tabular=True)

# --- Footer ---
T(d, 56, 976, '出典: Google Fonts Knowledge「Understanding numerals」/ MDN Web Docs / W3C CSS Fonts Level 4（表の数値は説明用の架空例）', F(reg, 14), MUTE, 'lm')
T(d, 1544, 976, 'design-antenna.mlabcraft.com', F(reg, 14), MUTE, 'rm')

img.convert('RGB').save(OUT, 'PNG', optimize=True)
print('Saved:', OUT, img.size)
