from PIL import Image, ImageDraw, ImageFont
# 第44回 リンクテキスト：「こちら」リンク（悪い例）と、行き先がわかるリンク（良い例）。PILで描画。
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/044.png'
S = 1.5
reg = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p, z): return ImageFont.truetype(p, int(z * S), index=0)
def s(v): return int(round(v * S))
BG = '#F4F1EA'; INK = '#1F2430'; MUTE = '#5E636E'; CARD = '#FFFFFF'; SHADOW = '#DDD7CC'
ACC = '#2E7D6B'; BAD = '#C8553D'; LINK = '#1A5FB4'; SOFT = '#F7F5F0'; LINE = '#E3DED4'
W = s(1200); H = s(1800)
img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
def R(x0, y0, x1, y1, **k): d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), **k)
def T(x, y, t, f, c, a='la'): d.text((s(x), s(y)), t, font=f, fill=c, anchor=a)
def tl(t, f): return d.textlength(t, font=f) / S
def badge(x, y, lab, col):
    f = F(bold, 26); tw = tl(lab, f)
    R(x, y - 23, x + tw + 36, y + 23, radius=s(23), fill=col); T(x + 18, y, lab, f, '#FFFFFF', 'lm')
def runs(x, y, parts, f):
    # parts: (text, is_link)
    for t, lk in parts:
        w = tl(t, f)
        T(x, y, t, f, LINK if lk else INK, 'ls')
        if lk: d.line((s(x), s(y + 6), s(x + w), s(y + 6)), fill=LINK, width=s(2.5))
        x += w
    return x

title = 'リンクは行き先がわかる言葉に'
T(60, 76, title, F(bold, 50), INK, 'ls')
T(60, 124, 'Link Purpose ／ WCAG 2.4.4', F(reg, 27), MUTE, 'ls')
T(60, 172, '「こちら」だけ拾い読みされても、どこへ行くかが伝わるように', F(reg, 29), INK, 'ls')

PX, PW = 60, 1080
def panel(y, lab, col, rows, links, note):
    PH = 710
    R(PX + 4, y + 7, PX + PW + 4, y + PH + 7, radius=s(14), fill=SHADOW)
    R(PX, y, PX + PW, y + PH, radius=s(14), fill=CARD)
    badge(PX + 36, y + 52, lab, col)
    T(PX + 36 + tl(lab, F(bold, 26)) + 56, y + 52, note, F(reg, 27), MUTE, 'lm')
    # ページ見本
    T(PX + 44, y + 130, '研究室サイトの「業績」', F(bold, 27), MUTE, 'ls')
    f = F(reg, 30); yy = y + 190
    for parts in rows:
        T(PX + 48, yy, '・', f, INK, 'ls')
        runs(PX + 80, yy, parts, f)
        yy += 62
    # 区切りと矢印
    ay = y + 380
    d.line((s(PX + 44), s(ay), s(PX + PW - 44), s(ay)), fill=LINE, width=s(2))
    T(PX + 44, ay + 52, '▼ リンクだけを読み上げると（スクリーンリーダーのリンク一覧）', F(bold, 26), INK, 'ls')
    R(PX + 44, ay + 80, PX + PW - 44, ay + 290, radius=s(12), fill=SOFT)
    fy = ay + 132
    for i, t in enumerate(links):
        T(PX + 80, fy, str(i + 1), F(bold, 28), col, 'ls')
        T(PX + 124, fy, t, F(reg, 30), INK, 'ls')
        fy += 60
    return y + PH

bad_rows = [
    [('2025年の論文PDFは', False), ('こちら', True)],
    [('学会発表のスライドは', False), ('こちら', True)],
    [('調査データの詳細は', False), ('詳しくはこちら', True)],
]
good_rows = [
    [('論文PDF（2025年・紀要）', True)],
    [('学会発表スライド（2024年・秋季大会）', True)],
    [('調査データの一覧と使い方', True)],
]
y1 = panel(230, '悪い例', BAD, bad_rows, ['こちら', 'こちら', '詳しくはこちら'], '同じ言葉が並び、行き先がわからない')
y2 = panel(y1 + 60, '良い例', ACC, good_rows, ['論文PDF（2025年・紀要）', '学会発表スライド（2024年・秋季大会）', '調査データの一覧と使い方'], 'リンクだけ読んでも行き先がわかる')
T(PX, y2 + 56, '※ 研究室サイトは説明用の架空の例です', F(reg, 24), MUTE, 'ls')
img.save(OUT, optimize=True)
print(OUT, img.size)
