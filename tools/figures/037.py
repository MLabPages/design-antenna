from PIL import Image, ImageDraw, ImageFont, ImageFilter
# 第37回 図と地（Figure–Ground）比較図。PILで描画。
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/037.png'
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

def card(x, y, w, h):
    R(d, x + 3, y + 5, x + w + 3, y + h + 5, radius=s(14), fill='#E3DED4')
    R(d, x, y, x + w, y + h, radius=s(14), fill='#FFFFFF', outline=LINE, width=s(2))

def badge(x, y, lab, col):
    tw = tl(d, lab, F(bold, 22))
    R(d, x, y - 20, x + tw + 32, y + 20, radius=s(20), fill=col)
    T(d, x + 16, y, lab, F(bold, 22), '#FFFFFF', 'lm')

# --- Header ---
R(d, 56, 30, 260, 62, radius=s(16), fill='#E8E3D8')
T(d, 158, 46, 'ゲシュタルト原則  #37', F(bold, 16), MUTE, 'mm')
T(d, 56, 74, '図と地（Figure–Ground）', F(bold, 38), INK, 'la')
T(d, 56, 122, '主役（図＝前景）と背景（地）の差をはっきりさせると、視線が迷わず焦点が定まる', F(reg, 20), MUTE, 'la')

# --- Two main comparison cards ---
CARD_Y = 166
CARD_H = 786
CARD_W = 720
LX, RX = 56, 824

card(LX, CARD_Y, CARD_W, CARD_H)
card(RX, CARD_Y, CARD_W, CARD_H)

badge(LX + 28, CARD_Y + 42, '悪い例', BAD)
T(d, LX + 138, CARD_Y + 42, '図と地が競合し、主役が埋もれる', F(bold, 22), BAD, 'lm')

badge(RX + 28, CARD_Y + 42, '良い例', ACC)
T(d, RX + 138, CARD_Y + 42, 'スクリムと影で、図がくっきり浮かぶ', F(bold, 22), ACC, 'lm')

def make_slide_panel(w_log, h_log, with_scrim=False):
    pw, ph = s(w_log), s(h_log)
    layer = Image.new('RGBA', (pw, ph), '#DDE5EE')
    ld = ImageDraw.Draw(layer)
    # Busy high-contrast geometric shapes (simulating a complex photo)
    ld.rectangle((0, 0, pw, ph), fill='#CBD6E2')
    ld.polygon([(0, ph), (s(240), 0), (s(420), 0), (s(180), ph)], fill='#2C3E50')
    ld.polygon([(s(300), ph), (s(520), 0), (pw, 0), (pw, ph)], fill='#E8EEF4')
    ld.polygon([(s(430), ph), (s(610), s(30)), (pw, s(120)), (pw, ph)], fill='#1E2A38')
    ld.ellipse((s(60), s(-30), s(260), s(165)), fill='#F6C95E')
    ld.rectangle((s(210), s(35), s(360), s(185)), fill='#FFFFFF')
    ld.rectangle((s(380), s(16), s(520), s(145)), fill='#D96B43')
    ld.ellipse((s(450), s(85), s(630), s(255)), fill='#F4F6F9')
    for i in range(0, 700, 48):
        ld.line((s(i), 0, s(i - 90), ph), fill='#1A2433', width=s(5))
    if with_scrim:
        scrim = Image.new('RGBA', (pw, ph), (20, 27, 40, 198))
        layer = Image.alpha_composite(layer, scrim)
        ld = ImageDraw.Draw(layer)
        R(ld, 34, 42, 42, 160, radius=s(4), fill='#4ECDC4')
        T(ld, 58, 46, '行動経験がイノベーション知覚に', F(bold, 25), '#FFFFFF', 'la')
        T(ld, 58, 82, '与える影響の検証', F(bold, 25), '#FFFFFF', 'la')
        T(ld, 58, 132, '第12回 消費者行動研究会  |  2026', F(reg, 17), '#D6E2EC', 'la')
    else:
        T(ld, 44, 46, '行動経験がイノベーション知覚に', F(bold, 25), '#FFFFFF', 'la')
        T(ld, 44, 82, '与える影響の検証', F(bold, 25), '#FFFFFF', 'la')
        T(ld, 44, 132, '第12回 消費者行動研究会  |  2026', F(reg, 17), '#F2F4F8', 'la')

    mask = Image.new('L', (pw, ph), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=s(10), fill=255)
    out = Image.new('RGBA', (pw, ph), (0, 0, 0, 0))
    out.paste(layer, (0, 0), mask)
    od = ImageDraw.Draw(out)
    od.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=s(10), outline=LINE, width=s(2))
    return out

def make_modal_panel(w_log, h_log, with_scrim=False):
    pw, ph = s(w_log), s(h_log)
    layer = Image.new('RGBA', (pw, ph), '#F7F8FA')
    ld = ImageDraw.Draw(layer)

    # Top nav bar
    ld.rectangle((0, 0, pw, s(40)), fill='#FFFFFF')
    ld.line((0, s(40), pw, s(40)), fill='#E1E5EC', width=s(2))
    T(ld, 20, 20, '研究データ管理', F(bold, 15), '#334155', 'lm')
    R(ld, w_log - 110, 9, w_log - 18, 31, radius=s(6), fill='#E2E8F0')
    T(ld, w_log - 64, 20, '新規作成', F(bold, 12), '#475569', 'mm')

    # Background cards
    R(ld, 20, 54, 318, 170, radius=s(8), fill='#FFFFFF', outline='#DCE2EA', width=s(1.5))
    T(ld, 34, 67, '実験データ一覧', F(bold, 14), '#334155', 'la')
    for idx, y0 in enumerate([94, 115, 136]):
        R(ld, 34, y0, 160 + (idx % 2) * 50, y0 + 10, radius=s(4), fill='#CBD5E1')
        R(ld, 250, y0, 300, y0 + 10, radius=s(4), fill='#94A3B8')

    R(ld, 336, 54, w_log - 20, 170, radius=s(8), fill='#FFFFFF', outline='#DCE2EA', width=s(1.5))
    T(ld, 350, 67, '回答推移', F(bold, 14), '#334155', 'la')
    bars = [40, 66, 52, 76, 58]
    for idx, bh in enumerate(bars):
        bx = 356 + idx * 54
        R(ld, bx, 156 - bh, bx + 32, 156, radius=s(4), fill='#94A3B8')

    R(ld, 20, 184, w_log - 20, 246, radius=s(8), fill='#FFFFFF', outline='#DCE2EA', width=s(1.5))
    T(ld, 34, 196, '最近の更新ログ', F(bold, 14), '#334155', 'la')
    R(ld, 34, 222, 420, 232, radius=s(4), fill='#CBD5E1')

    mx0, my0, mx1, my1 = 152, 56, w_log - 152, 214

    if with_scrim:
        scrim = Image.new('RGBA', (pw, ph), (18, 25, 38, 138))
        layer = Image.alpha_composite(layer, scrim)
        shadow = Image.new('RGBA', (pw, ph), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        R(sd, mx0 + 2, my0 + 10, mx1 + 2, my1 + 10, radius=s(12), fill=(10, 16, 28, 110))
        shadow = shadow.filter(ImageFilter.GaussianBlur(radius=s(12)))
        layer = Image.alpha_composite(layer, shadow)
        ld = ImageDraw.Draw(layer)
        R(ld, mx0, my0, mx1, my1, radius=s(12), fill='#FFFFFF', outline='#E2E8F0', width=s(1.5))
    else:
        ld = ImageDraw.Draw(layer)
        R(ld, mx0, my0, mx1, my1, radius=s(8), fill='#FFFFFF', outline='#D2D7DF', width=s(1.5))

    T(ld, mx0 + 24, my0 + 22, '研究データを公開しますか？', F(bold, 19), INK, 'la')
    T(ld, mx0 + 24, my0 + 56, '公開後は学外の研究者からも閲覧できます。', F(reg, 14), MUTE, 'la')

    R(ld, mx1 - 216, my1 - 52, mx1 - 120, my1 - 18, radius=s(7), fill='#F1F5F9', outline='#CBD5E1', width=s(1.5))
    T(ld, mx1 - 168, my1 - 35, 'キャンセル', F(bold, 14), '#475569', 'mm')
    btn_col = ACC if with_scrim else '#64748B'
    R(ld, mx1 - 108, my1 - 52, mx1 - 22, my1 - 18, radius=s(7), fill=btn_col)
    T(ld, mx1 - 65, my1 - 35, '公開する', F(bold, 14), '#FFFFFF', 'mm')

    mask = Image.new('L', (pw, ph), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=s(10), fill=255)
    out = Image.new('RGBA', (pw, ph), (0, 0, 0, 0))
    out.paste(layer, (0, 0), mask)
    od = ImageDraw.Draw(out)
    od.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=s(10), outline=LINE, width=s(2))
    return out

# --- Case 1 ---
C1_Y = CARD_Y + 86
PANEL_W = CARD_W - 56
SLIDE_H = 198

for side_x, is_good, note, note_bg, note_col in [
    (LX, False, '× 背景の明暗が強く、文字（図）と背景（地）が競合', BAD_BG, BAD),
    (RX, True,  '○ 暗めのスクリムで背景を「地」へ退かせ、文字を浮かせる', ACC_BG, ACC),
]:
    T(d, side_x + 28, C1_Y, '例1：スライドのタイトル画面（背景＋見出し）', F(bold, 18), INK, 'la')
    sp = make_slide_panel(PANEL_W, SLIDE_H, with_scrim=is_good)
    img.alpha_composite(sp, (s(side_x + 28), s(C1_Y + 30)))
    R(d, side_x + 28, C1_Y + 30 + SLIDE_H + 12, side_x + 28 + PANEL_W, C1_Y + 30 + SLIDE_H + 50, radius=s(8), fill=note_bg)
    T(d, side_x + 44, C1_Y + 30 + SLIDE_H + 31, note, F(bold, 16), note_col, 'lm')

# --- Divider ---
DIV_Y = C1_Y + 30 + SLIDE_H + 72
for side_x in [LX, RX]:
    d.line((s(side_x + 28), s(DIV_Y), s(side_x + CARD_W - 28), s(DIV_Y)), fill='#EAE5DC', width=s(2))

# --- Case 2 ---
C2_Y = DIV_Y + 18
MODAL_H = 262

for side_x, is_good, note, note_bg, note_col in [
    (LX, False, '× 背面と同じ明るさで境界が曖昧、操作箇所に迷う', BAD_BG, BAD),
    (RX, True,  '○ 背面のスクリム＋柔らかな影で、手前の「図」に即集中', ACC_BG, ACC),
]:
    T(d, side_x + 28, C2_Y, '例2：Webアプリの確認モーダル', F(bold, 18), INK, 'la')
    mp = make_modal_panel(PANEL_W, MODAL_H, with_scrim=is_good)
    img.alpha_composite(mp, (s(side_x + 28), s(C2_Y + 30)))
    R(d, side_x + 28, C2_Y + 30 + MODAL_H + 12, side_x + 28 + PANEL_W, C2_Y + 30 + MODAL_H + 50, radius=s(8), fill=note_bg)
    T(d, side_x + 44, C2_Y + 30 + MODAL_H + 31, note, F(bold, 16), note_col, 'lm')

# --- Footer ---
T(d, BW - 56, BH - 22, '※ 図中のスライド・画面は説明用の架空例です', F(reg, 15), MUTE, 'rm')

img.convert('RGB').save(OUT, 'PNG', optimize=True)
print('saved', OUT)
