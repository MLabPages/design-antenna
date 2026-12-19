from PIL import Image, ImageDraw, ImageFont
# 第35回 段階的開示（Progressive Disclosure）図。PILで描画。
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/035.png'
S = 1.5
BW, BH = 1600, 1040
W, H = int(BW * S), int(BH * S)

reg = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'

def F(p, z): return ImageFont.truetype(p, int(z * S), index=0)
def s(v): return int(round(v * S))

BG = '#F4F1EA'
INK = '#1F2430'
MUTE = '#6B6F78'
LINE = '#D9D4CA'
ACC = '#2E7D6B'
ACC_DARK = '#215E50'
ACC_BG = '#E6F4F0'
ACC_LINE = '#8BC0B1'
BAD = '#C8553D'
BAD_BG = '#F9E7E2'
BAD_LINE = '#E2A090'
SURFACE = '#FBFAF7'
PANEL = '#F6F4EF'
INPUT_BG = '#FFFFFF'
INPUT_LINE = '#CFCAC0'
LAYER2_BG = '#F3F7F5'

img = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(img)

def R(x0, y0, x1, y1, **k):
    d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), **k)

def T(x, y, t, f, c, a='la'):
    d.text((s(x), s(y)), t, font=f, fill=c, anchor=a)

def tl(t, f):
    return d.textlength(t, font=f) / S

def card(x, y, w, h):
    R(x + 3, y + 5, x + w + 3, y + h + 5, radius=s(14), fill='#E3DED4')
    R(x, y, x + w, y + h, radius=s(14), fill='white', outline=LINE, width=s(2))

def badge(x, y, lab, col):
    tw = tl(lab, F(bold, 25))
    R(x, y - 22, x + tw + 36, y + 22, radius=s(22), fill=col)
    T(x + 18, y, lab, F(bold, 25), 'white', 'lm')

def notes(x0, ny, items, col):
    for k, (h_, t_) in enumerate(items):
        yy = ny + k * 82
        d.ellipse((s(x0 + 36), s(yy + 7), s(x0 + 52), s(yy + 23)), fill=col)
        T(x0 + 68, yy, h_, F(bold, 25), INK)
        T(x0 + 68, yy + 35, t_, F(reg, 21), MUTE)

def input_box(x, y, w, h, placeholder='', border=INPUT_LINE, fill=INPUT_BG, text_col=MUTE, fz=18):
    R(x, y, x + w, y + h, radius=s(6), fill=fill, outline=border, width=s(1.5))
    if placeholder:
        T(x + 12, y + h / 2, placeholder, F(reg, fz), text_col, 'lm')

def dropdown_box(x, y, w, h, label='', border=INPUT_LINE, fz=17):
    input_box(x, y, w, h, label, border=border, text_col=INK, fz=fz)
    # small down caret
    cx, cy = x + w - 18, y + h / 2
    d.polygon([(s(cx - 5), s(cy - 3)), (s(cx + 5), s(cy - 3)), (s(cx), s(cy + 4))], fill=MUTE)

def dashed_rect(x0, y0, x1, y1, col, dash=8, gap=6, width=2):
    w_px = s(width)
    # top & bottom
    for y in (y0, y1):
        x = x0
        while x < x1:
            nx = min(x + dash, x1)
            d.line((s(x), s(y), s(nx), s(y)), fill=col, width=w_px)
            x += dash + gap
    # left & right
    for x in (x0, x1):
        y = y0
        while y < y1:
            ny = min(y + dash, y1)
            d.line((s(x), s(y), s(x), s(ny)), fill=col, width=w_px)
            y += dash + gap

# 見出し
T(72, 40, '段階的開示', F(bold, 48), INK)
tw = tl('段階的開示', F(bold, 48))
T(72 + tw + 20, 64, 'Progressive Disclosure ─ 最初は最小限だけ見せ、詳細は求められたとき開く', F(reg, 23), MUTE)

L = 72
GAP = 40
PW = (1600 - 144 - GAP) / 2  # 708
TY = 136
TH = 824

# ==============================================================================
# 左カード：悪い例（最初から全項目を表示）
# ==============================================================================
x0 = L
card(x0, TY, PW, TH)
badge(x0 + 36, TY + 50, '悪い例', BAD)
T(x0 + 168, TY + 50, '最初からすべての条件を並べる', F(bold, 25), INK, 'lm')

# モック画面フレーム
mx, my, mw, mh = x0 + 36, TY + 96, PW - 72, 514
R(mx, my, mx + mw, my + mh, radius=s(10), fill=SURFACE, outline=BAD_LINE, width=s(2))
# ウィンドウ上部バー
R(mx, my, mx + mw, my + 42, radius=s(10), fill=BAD_BG)
d.rectangle((s(mx), s(my + 26), s(mx + mw), s(my + 42)), fill=BAD_BG)
d.line((s(mx), s(my + 42), s(mx + mw), s(my + 42)), fill=BAD_LINE, width=s(1.5))
T(mx + 18, my + 21, '論文データベース検索', F(bold, 20), INK, 'lm')
T(mx + mw - 18, my + 21, '10項目すべてが初期表示', F(bold, 16), BAD, 'rm')

# 詰め込まれたフォーム要素
fx = mx + 20
fw = mw - 40
cw = (fw - 16) / 2  # 2列幅

# Row 1: キーワード
ry = my + 56
T(fx, ry, 'キーワード', F(bold, 17), INK)
input_box(fx, ry + 24, fw, 36, '例：ブランド経験', fz=17)

# Row 2: 出版年 + 言語
ry += 72
T(fx, ry, '出版年（開始〜終了）', F(bold, 17), INK)
input_box(fx, ry + 24, cw * 0.46, 34, '2015', fz=16)
T(fx + cw * 0.5, ry + 41, '〜', F(reg, 16), MUTE, 'mm')
input_box(fx + cw * 0.54, ry + 24, cw * 0.46, 34, '2026', fz=16)

T(fx + cw + 16, ry, '言語', F(bold, 17), INK)
dropdown_box(fx + cw + 16, ry + 24, cw, 34, '日本語・英語すべて', fz=16)

# Row 3: 査読 + ファイル形式
ry += 68
T(fx, ry, '査読の有無', F(bold, 17), INK)
R(fx, ry + 28, fx + 20, ry + 48, radius=s(4), fill='white', outline=INPUT_LINE, width=s(1.5))
T(fx + 28, ry + 38, '査読付きのみ', F(reg, 16), INK, 'lm')
R(fx + 136, ry + 28, fx + 156, ry + 48, radius=s(4), fill='white', outline=INPUT_LINE, width=s(1.5))
T(fx + 164, ry + 38, '未査読も含む', F(reg, 16), INK, 'lm')

T(fx + cw + 16, ry, 'ファイル形式', F(bold, 17), INK)
dropdown_box(fx + cw + 16, ry + 24, cw, 34, 'PDF / HTML / XML', fz=16)

# Row 4: 引用数下限 + 並び順
ry += 68
T(fx, ry, '引用数の下限', F(bold, 17), INK)
input_box(fx, ry + 24, cw, 34, '0 以上', fz=16)

T(fx + cw + 16, ry, '並び順', F(bold, 17), INK)
dropdown_box(fx + cw + 16, ry + 24, cw, 34, '関連度順（降順）', fz=16)

# Row 5: 除外キーワード + 著者所属
ry += 68
T(fx, ry, '除外キーワード', F(bold, 17), INK)
input_box(fx, ry + 24, cw, 34, '除外したい語を入力', fz=16)

T(fx + cw + 16, ry, '著者所属機関', F(bold, 17), INK)
input_box(fx + cw + 16, ry + 24, cw, 34, '大学・研究所名', fz=16)

# Row 6: オープンアクセス + 検索ボタン（窮屈）
ry += 68
R(fx, ry + 12, fx + 20, ry + 32, radius=s(4), fill='white', outline=INPUT_LINE, width=s(1.5))
T(fx + 28, ry + 22, 'オープンアクセスのみ', F(reg, 16), INK, 'lm')
R(fx + fw - 130, ry + 4, fx + fw, ry + 42, radius=s(8), fill='#8A8F99')
T(fx + fw - 65, ry + 23, '検索する', F(bold, 18), 'white', 'mm')

# 左カードの解説
notes(x0, TY + 636, [
    ('選択肢が多すぎて迷う', 'よく使う検索欄が細かい条件に埋もれる'),
    ('初心者も熟練者も負担が増える', '毎回すべての項目を読み飛ばす必要がある'),
], BAD)

# ==============================================================================
# 右カード：良い例（2階層に段階的開示）
# ==============================================================================
x1 = L + PW + GAP
card(x1, TY, PW, TH)
badge(x1 + 36, TY + 50, '良い例', ACC)
T(x1 + 168, TY + 50, '頻度の高い項目だけ先に見せる', F(bold, 25), INK, 'lm')

# モック画面フレーム
mx2, my2, mw2, mh2 = x1 + 36, TY + 96, PW - 72, 514
R(mx2, my2, mx2 + mw2, my2 + mh2, radius=s(10), fill=SURFACE, outline=ACC_LINE, width=s(2))
# ウィンドウ上部バー
R(mx2, my2, mx2 + mw2, my2 + 42, radius=s(10), fill=ACC_BG)
d.rectangle((s(mx2), s(my2 + 26), s(mx2 + mw2), s(my2 + 42)), fill=ACC_BG)
d.line((s(mx2), s(my2 + 42), s(mx2 + mw2), s(my2 + 42)), fill=ACC_LINE, width=s(1.5))
T(mx2 + 18, my2 + 21, '論文データベース検索', F(bold, 20), INK, 'lm')
T(mx2 + mw2 - 18, my2 + 21, '初期表示は最小限（2階層）', F(bold, 16), ACC_DARK, 'rm')

fx2 = mx2 + 24
fw2 = mw2 - 48

# 第1階層ブロック
l1y = my2 + 58
R(fx2 - 6, l1y, fx2 + fw2 + 6, l1y + 224, radius=s(10), fill='#FFFFFF', outline='#DCEAE5', width=s(2))
# 第1階層ピル
R(fx2 + 8, l1y + 12, fx2 + 196, l1y + 40, radius=s(14), fill=ACC_BG)
T(fx2 + 102, l1y + 26, '第1階層：初期表示', F(bold, 16), ACC_DARK, 'mm')

# キーワード（大きく見やすく）
T(fx2 + 10, l1y + 54, 'キーワード', F(bold, 19), INK)
input_box(fx2 + 10, l1y + 82, fw2 - 20, 44, '例：ブランド経験', border=ACC_LINE, fz=19)

# 出版年 + 検索ボタン（横並びでスッキリ）
T(fx2 + 10, l1y + 140, '出版年（任意）', F(bold, 17), INK)
input_box(fx2 + 10, l1y + 166, 128, 40, '2015', fz=17)
T(fx2 + 150, l1y + 186, '〜', F(reg, 17), MUTE, 'mm')
input_box(fx2 + 164, l1y + 166, 128, 40, '2026', fz=17)

# プライマリ検索ボタン
R(fx2 + fw2 - 196, l1y + 162, fx2 + fw2 - 10, l1y + 208, radius=s(10), fill=ACC)
T(fx2 + fw2 - 103, l1y + 185, '検索する', F(bold, 20), 'white', 'mm')

# 第2階層トグルバー
l2y = l1y + 242
R(fx2 - 6, l2y, fx2 + fw2 + 6, l2y + 50, radius=s(10), fill=ACC_BG, outline=ACC_LINE, width=s(2))
# 右向き三角
tx, ty = fx2 + 16, l2y + 25
d.polygon([(s(tx), s(ty - 7)), (s(tx), s(ty + 7)), (s(tx + 11), s(ty))], fill=ACC_DARK)
T(fx2 + 38, l2y + 25, '詳細な絞り込み（言語・査読・形式）', F(bold, 19), ACC_DARK, 'lm')
R(fx2 + fw2 - 118, l2y + 10, fx2 + fw2 - 4, l2y + 40, radius=s(14), fill='white', outline=ACC_LINE, width=s(1.5))
T(fx2 + fw2 - 61, l2y + 25, '必要時のみ', F(bold, 15), ACC_DARK, 'mm')

# 第2階層（折りたたみ中のイメージを点線枠で示す）
p2y = l2y + 64
R(fx2 - 6, p2y, fx2 + fw2 + 6, p2y + 128, radius=s(10), fill=LAYER2_BG)
dashed_rect(fx2 - 6, p2y, fx2 + fw2 + 6, p2y + 128, ACC_LINE, dash=9, gap=6, width=2)
T(fx2 + 12, p2y + 14, '第2階層：ボタンを押したときだけ展開', F(bold, 16), ACC_DARK)

# チップ風に格納された詳細条件を表示
chips = ['言語', '査読の有無', 'ファイル形式', '引用数の下限', '並び順', '除外語', '著者所属', 'OAのみ']
cx, cy = fx2 + 12, p2y + 48
for ch in chips:
    cw_chip = tl(ch, F(reg, 17)) + 28
    if cx + cw_chip > fx2 + fw2 - 8:
        cx = fx2 + 12
        cy += 40
    R(cx, cy, cx + cw_chip, cy + 32, radius=s(16), fill='white', outline='#C5DDD6', width=s(1.5))
    T(cx + cw_chip / 2, cy + 16, ch, F(reg, 17), MUTE, 'mm')
    cx += cw_chip + 10

# 右カードの解説
notes(x1, TY + 636, [
    ('よく使う操作に集中できる', '初期画面は必須項目だけで学習しやすい'),
    ('中身がわかるラベルで2階層まで', '必要な人だけが迷わず詳細を開ける'),
], ACC)

# フッター注記
T(72, 992, '※ 画面は説明用の架空例。階層が3段階以上になると現在地を見失いやすいため、原則2段階までに収めます。', F(reg, 18), MUTE)

img.save(OUT, 'PNG')
print('Saved:', OUT, img.size)
