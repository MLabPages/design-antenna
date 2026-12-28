from PIL import Image, ImageDraw, ImageFont
# 第34回 ホワイトスペース（余白 / Whitespace）図。PILで描画。
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/034.png'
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
BAD = '#C8553D'
ACCLINE = '#8BC0B1'
BADBG = '#F7E3DD'
SURFACE = '#FBFAF7'
CARD_INNER = '#FFFFFF'
MACRO_TINT = '#D7EFE7'
MACRO_EDGE = '#7DB8A6'
MICRO_TINT = '#FDE5C8'
MICRO_EDGE = '#D9944A'

img = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(img)

def R(x0, y0, x1, y1, **k):
    d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), **k)

def rect(x0, y0, x1, y1, **k):
    d.rectangle((s(x0), s(y0), s(x1), s(y1)), **k)

def T(x, y, t, f, c, a='la'):
    d.text((s(x), s(y)), t, font=f, fill=c, anchor=a)

def tl(t, f):
    return d.textlength(t, font=f) / S

def card(x, y, w, h):
    R(x + 3, y + 5, x + w + 3, y + h + 5, radius=s(12), fill='#E3DED4')
    R(x, y, x + w, y + h, radius=s(12), fill='white', outline=LINE, width=s(2))

def badge(x, y, lab, col):
    tw = tl(lab, F(bold, 26))
    R(x, y - 22, x + tw + 36, y + 22, radius=s(22), fill=col)
    T(x + 18, y, lab, F(bold, 26), 'white', 'lm')

def notes(x0, ny, items, col):
    for k, (h_, t_) in enumerate(items):
        yy = ny + k * 88
        d.ellipse((s(x0 + 40), s(yy + 6), s(x0 + 58), s(yy + 24)), fill=col)
        T(x0 + 74, yy, h_, F(bold, 27), INK)
        T(x0 + 74, yy + 38, t_, F(reg, 23), MUTE)

# 見出し
T(72, 42, 'ホワイトスペース（余白）', F(bold, 48), INK)
tw = tl('ホワイトスペース（余白）', F(bold, 48))
T(72 + tw + 20, 66, 'Whitespace ─ マクロ余白とミクロ余白で構造と読みやすさをつくる', F(reg, 24), MUTE)

L = 72
GAP = 40
PW = (1600 - 144 - GAP) / 2  # 708
TY = 142
TH = 810

# ===== 左カード：悪い例（余白が詰まっている） =====
x0 = L
card(x0, TY, PW, TH)
badge(x0 + 28, TY + 46, '× 余白を詰めて情報を敷き詰める', BAD)

sx0, sy0 = x0 + 34, TY + 94
sx1, sy1 = x0 + PW - 34, sy0 + 490
R(sx0, sy0, sx1, sy1, radius=s(8), fill=SURFACE, outline='#C9C3B8', width=s(2))

# 悪い例のスライド本体（窮屈に要素を敷き詰める）
mx0, my0 = sx0 + 14, sy0 + 14
mx1, my1 = sx1 - 14, sy1 - 54
R(mx0, my0, mx1, my1, radius=s(4), fill=CARD_INNER, outline='#C4BFB6', width=s(2))

bx = mx0 + 10
by = my0 + 8
T(bx, by, '消費者調査の結果まとめ（N=240）', F(bold, 30), INK)
T(bx, by + 37, '2026年12月 マーケティングゼミ発表資料／担当：デザイン班', F(reg, 19), MUTE)
d.line((s(bx), s(by + 64), s(mx1 - 10), s(by + 64)), fill='#CFCAC0', width=s(1.5))

ky0 = by + 70
ky1 = ky0 + 88
R(bx, ky0, mx1 - 10, ky1, radius=s(3), fill=BADBG, outline='#DFA99B', width=s(1.5))
T(bx + 8, ky0 + 6, '要点：余白がある画面のほうが理解度・満足度が高い', F(bold, 21), '#8E2F1B')
T(bx + 8, ky0 + 36, '周囲のマージンを設けた条件は、マージンなしの条件に比べ', F(reg, 19), INK)
T(bx + 8, ky0 + 60, '読解のしやすさと満足度の両面で優位な傾向が確認された。', F(reg, 19), INK)

ly = ky1 + 8
T(bx, ly, '主な観察ポイント', F(bold, 22), INK)
items_bad = [
    '・マージンなし条件では視線の入口が定まらず読み始めに迷う',
    '・セクションの切れ目が狭いと見出しと本文の対応が曖昧になる',
    '・枠の内側が窮屈だと同じ文字数でも情報量が過剰に見える',
    '・行間や項目間が詰まると次の行へ目を移す負担が大きくなる',
    '・補足を同じ密度で並べると本当に大事な結論が埋もれてしまう',
]
for idx, line in enumerate(items_bad):
    T(bx, ly + 29 + idx * 27, line, F(reg, 19), INK)

fy0 = ly + 168
R(bx, fy0, mx1 - 10, my1 - 8, radius=s(3), fill='#EFECE5', outline='#D4CFC5', width=s(1))
T(bx + 8, fy0 + 7, '次回予定：発表スライドと調査画面の双方で余白比率を検証する', F(reg, 18), MUTE)
T(bx + 8, fy0 + 31, '※外周・セクション間・枠内・行間すべてに余裕がない状態', F(reg, 17), MUTE)

# 左のプレビュー下部キャプション
T((sx0 + sx1) / 2, sy1 - 22, '余白を「空き」とみなして詰め込むと、視線が迷い圧迫感が出る', F(bold, 19), BAD, 'mm')

notes(x0, sy1 + 30, [
    ('外周とセクション間が詰まる', 'どこからどこまでが一塊か分かりにくい'),
    ('枠の内側や項目間が窮屈', '同じ情報量でも圧迫感が出て読みにくい'),
], BAD)

# ===== 右カード：良い例（マクロ余白＋ミクロ余白） =====
x1 = L + PW + GAP
card(x1, TY, PW, TH)
badge(x1 + 28, TY + 46, '○ マクロ余白とミクロ余白を設計する', ACC)

rx0, ry0 = x1 + 34, TY + 94
rx1, ry1 = x1 + PW - 34, ry0 + 490
R(rx0, ry0, rx1, ry1, radius=s(8), fill=SURFACE, outline='#C9C3B8', width=s(2))

# スライド本体
pm = 26  # 外周マクロ余白
gx0, gy0 = rx0 + 14, ry0 + 14
gx1, gy1 = rx1 - 14, ry1 - 54
R(gx0, gy0, gx1, gy1, radius=s(6), fill=CARD_INNER, outline='#C4BFB6', width=s(2))

# 外周のマクロ余白（淡いティール）
rect(gx0 + 2, gy0 + 2, gx1 - 2, gy0 + pm, fill=MACRO_TINT)
rect(gx0 + 2, gy1 - pm, gx1 - 2, gy1 - 2, fill=MACRO_TINT)
rect(gx0 + 2, gy0 + pm, gx0 + pm, gy1 - pm, fill=MACRO_TINT)
rect(gx1 - pm, gy0 + pm, gx1 - 2, gy1 - pm, fill=MACRO_TINT)

cx0 = gx0 + pm
cx1 = gx1 - pm
cy = gy0 + pm

# タイトル
T(cx0, cy + 2, '消費者調査の結果まとめ', F(bold, 29), INK)
T(cx0, cy + 40, '2026年12月 マーケティングゼミ（N=240）', F(reg, 19), MUTE)

# セクション間のマクロ余白
gap1_y0 = cy + 68
gap1_y1 = gap1_y0 + 22
rect(cx0, gap1_y0, cx1, gap1_y1, fill=MACRO_TINT)

# 強調ボックス（上下左右に均等なミクロ余白）
ky0 = gap1_y1
ky1 = ky0 + 114
R(cx0, ky0, cx1, ky1, radius=s(6), fill='#F5FBF8', outline=ACCLINE, width=s(2))
# 内側パディング（ミクロ余白）を上・下・左に表示
rect(cx0 + 2, ky0 + 2, cx1 - 2, ky0 + 16, fill=MICRO_TINT)
rect(cx0 + 2, ky1 - 16, cx1 - 2, ky1 - 2, fill=MICRO_TINT)
rect(cx0 + 2, ky0 + 16, cx0 + 18, ky1 - 16, fill=MICRO_TINT)
T(cx0 + 20, ky0 + 18, '要点：余白がある画面のほうが理解度・満足度が高い', F(bold, 20), ACC)
T(cx0 + 20, ky0 + 50, '周囲にマージンを設けた条件は、読解のしやすさと', F(reg, 19), INK)
T(cx0 + 20, ky0 + 75, '満足度の両面で優位な傾向が確認されました。', F(reg, 19), INK)

# セクション間のマクロ余白
gap2_y0 = ky1
gap2_y1 = gap2_y0 + 22
rect(cx0, gap2_y0, cx1, gap2_y1, fill=MACRO_TINT)

# 箇条書き（項目間にミクロ余白）
ly = gap2_y1
T(cx0, ly, '主な観察ポイント', F(bold, 21), INK)
items_good = [
    'マージンがあると視線の入口が定まり読み始めやすい',
    'セクション間の空きが情報のまとまりを自然に区切る',
    '枠内と項目間に余白があると、同じ文章でも軽く読める',
]
item_y = ly + 34
for idx, line in enumerate(items_good):
    d.ellipse((s(cx0 + 4), s(item_y + 7), s(cx0 + 12), s(item_y + 15)), fill=ACC)
    T(cx0 + 22, item_y, line, F(reg, 19), INK)
    if idx < len(items_good) - 1:
        rect(cx0 + 22, item_y + 26, cx1, item_y + 36, fill=MICRO_TINT)
    item_y += 38

# 右プレビュー下部の凡例（実際の色スウォッチで示す）
leg_y = sy1 - 22
# マクロ余白凡例
R(rx0 + 26, leg_y - 11, rx0 + 52, leg_y + 11, radius=s(4), fill=MACRO_TINT, outline=MACRO_EDGE, width=s(2))
T(rx0 + 62, leg_y, 'マクロ余白（外周・要素間）', F(bold, 19), INK, 'lm')
# ミクロ余白凡例
R(rx0 + 344, leg_y - 11, rx0 + 370, leg_y + 11, radius=s(4), fill=MICRO_TINT, outline=MICRO_EDGE, width=s(2))
T(rx0 + 380, leg_y, 'ミクロ余白（枠内・項目間）', F(bold, 19), INK, 'lm')

notes(x1, ry1 + 30, [
    ('マクロ余白で構造と注目点をつくる', '外周と要素間の空きが視線の入口になる'),
    ('ミクロ余白で読みやすさを支える', '枠内の余白と項目間で負担なく読める'),
], ACC)

# フッター
T(72, 990, '※図中の調査内容は説明用の架空例　出典：Mark Boulton (2007) "Whitespace" (A List Apart) / Chaparro et al. (2004)', F(reg, 20), MUTE)

img.save(OUT, 'PNG', optimize=True)
print('saved', OUT, img.size)
