from PIL import Image, ImageDraw, ImageFont
# 第36回 色だけに頼らない情報伝達（Use of Color / WCAG 2.2 SC 1.4.1）図。PILで描画。
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'images/036.png'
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
PANEL = '#FBFAF7'
GRID = '#E7E3DA'
GRAY_LINE_1 = '#6E7075'
GRAY_LINE_2 = '#7A7D82'

# Colorblind-unfriendly red/green with similar luminance for Bad example
RED_BAD = '#C94A38'
GREEN_BAD = '#4E8C57'

# Distinct hues + shapes + line styles for Good example
BLUE_GOOD = '#1F5FA8'
ORANGE_GOOD = '#C8641E'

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
    tw = tl(lab, F(bold, 24))
    R(x, y - 22, x + tw + 36, y + 22, radius=s(22), fill=col)
    T(x + 18, y, lab, F(bold, 24), 'white', 'lm')

def draw_dashed_polyline(pts, col, width=3.5, dash=12, gap=8):
    w_px = s(width)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        dist = (dx * dx + dy * dy) ** 0.5
        if dist == 0:
            continue
        ux, uy = dx / dist, dy / dist
        pos = 0.0
        while pos < dist:
            end = min(pos + dash, dist)
            d.line(
                (s(x0 + ux * pos), s(y0 + uy * pos), s(x0 + ux * end), s(y0 + uy * end)),
                fill=col, width=w_px
            )
            pos += dash + gap

def draw_solid_polyline(pts, col, width=3.5):
    d.line([(s(x), s(y)) for x, y in pts], fill=col, width=s(width), joint='curve')

def draw_circle_marker(x, y, r, fill, outline='white'):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=fill, outline=outline, width=s(2))

def draw_triangle_marker(x, y, r, fill, outline='white'):
    pts = [(s(x), s(y - r * 1.15)), (s(x - r * 1.1), s(y + r * 0.9)), (s(x + r * 1.1), s(y + r * 0.9))]
    d.polygon(pts, fill=fill, outline=outline)

def draw_chart_panel(px, py, pw, ph, good=False):
    R(px, py, px + pw, py + ph, radius=s(10), fill=PANEL, outline=LINE, width=s(1.5))
    T(px + 20, py + 16, '1. グラフ（折れ線）', F(bold, 20), INK)

    # Main chart box (left ~62%)
    cx0, cy0 = px + 36, py + 58
    cw, ch = 365, 175
    cx1, cy1 = cx0 + cw, cy0 + ch

    # Grid lines
    for i in range(4):
        gy = cy0 + i * (ch / 3)
        d.line((s(cx0), s(gy), s(cx1), s(gy)), fill=GRID, width=s(1.5))
    d.line((s(cx0), s(cy0), s(cx0), s(cy1)), fill='#B8B3A8', width=s(2))
    d.line((s(cx0), s(cy1), s(cx1), s(cy1)), fill='#B8B3A8', width=s(2))

    # Data points (4 time steps)
    xs = [cx0 + 25 + i * 95 for i in range(4)]
    # Series A: rises steadily
    ys_a = [cy1 - 42, cy1 - 78, cy1 - 118, cy1 - 148]
    # Series B: crosses and flattens
    ys_b = [cy1 - 110, cy1 - 92, cy1 - 68, cy1 - 58]
    pts_a = list(zip(xs, ys_a))
    pts_b = list(zip(xs, ys_b))

    if not good:
        draw_solid_polyline(pts_a, RED_BAD, width=4)
        draw_solid_polyline(pts_b, GREEN_BAD, width=4)
        # Legend with color only
        ly = py + 250
        d.line((s(cx0), s(ly), s(cx0 + 28), s(ly)), fill=RED_BAD, width=s(4))
        T(cx0 + 36, ly, '条件A（赤）', F(reg, 17), MUTE, 'lm')
        d.line((s(cx0 + 165), s(ly), s(cx0 + 193), s(ly)), fill=GREEN_BAD, width=s(4))
        T(cx0 + 201, ly, '条件B（緑）', F(reg, 17), MUTE, 'lm')
    else:
        draw_solid_polyline(pts_a, BLUE_GOOD, width=4)
        draw_dashed_polyline(pts_b, ORANGE_GOOD, width=4, dash=11, gap=7)
        for x, y in pts_a:
            draw_circle_marker(x, y, 7, BLUE_GOOD)
        for x, y in pts_b:
            draw_triangle_marker(x, y, 8, ORANGE_GOOD)
        # Direct labels at right end
        T(pts_a[-1][0] + 13, pts_a[-1][1], '条件A', F(bold, 17), BLUE_GOOD, 'lm')
        T(pts_b[-1][0] + 13, pts_b[-1][1], '条件B', F(bold, 17), ORANGE_GOOD, 'lm')
        # Legend with color + line style + shape
        ly = py + 250
        d.line((s(cx0), s(ly), s(cx0 + 34), s(ly)), fill=BLUE_GOOD, width=s(4))
        d.ellipse((s(cx0 + 11.5), s(ly - 5.5), s(cx0 + 22.5), s(ly + 5.5)), fill=BLUE_GOOD)
        T(cx0 + 42, ly, '条件A（実線＋●）', F(reg, 17), INK, 'lm')
        draw_dashed_polyline([(cx0 + 206, ly), (cx0 + 240, ly)], ORANGE_GOOD, width=4, dash=8, gap=5)
        draw_triangle_marker(cx0 + 223, ly, 6.2, ORANGE_GOOD, outline=PANEL)
        T(cx0 + 248, ly, '条件B（破線＋▲）', F(reg, 17), INK, 'lm')

    # Grayscale simulation mini-box on right side
    gx0, gy0 = px + 448, py + 58
    gw, gh = 175, 175
    R(gx0, gy0, gx0 + gw, gy0 + gh, radius=s(8), fill='#EFEFEF', outline='#CCCCCC', width=s(1.5))
    T(gx0 + gw / 2, gy0 + 18, '白黒印刷だと…', F(bold, 16), '#4A4D52', 'mm')

    # Mini axes
    mx0, my0, mx1, my1 = gx0 + 18, gy0 + 44, gx0 + gw - 18, gy0 + gh - 34
    d.line((s(mx0), s(my1), s(mx1), s(my1)), fill='#B5B5B5', width=s(1.5))
    d.line((s(mx0), s(my0), s(mx0), s(my1)), fill='#B5B5B5', width=s(1.5))

    mxs = [mx0 + 12 + i * 38 for i in range(4)]
    # Scale ys proportionally
    mys_a = [my1 - 18, my1 - 38, my1 - 62, my1 - 80]
    mys_b = [my1 - 56, my1 - 46, my1 - 32, my1 - 26]
    mpts_a = list(zip(mxs, mys_a))
    mpts_b = list(zip(mxs, mys_b))

    if not good:
        draw_solid_polyline(mpts_a, GRAY_LINE_1, width=3)
        draw_solid_polyline(mpts_b, GRAY_LINE_2, width=3)
        T(gx0 + gw / 2, gy0 + gh - 16, '区別できない', F(bold, 16), BAD, 'mm')
    else:
        draw_solid_polyline(mpts_a, '#3D4045', width=3)
        draw_dashed_polyline(mpts_b, '#5A5E66', width=3, dash=7, gap=5)
        for x, y in mpts_a:
            draw_circle_marker(x, y, 4.5, '#3D4045', outline='#EFEFEF')
        for x, y in mpts_b:
            draw_triangle_marker(x, y, 5.2, '#5A5E66', outline='#EFEFEF')
        T(gx0 + gw / 2, gy0 + gh - 16, '線種と形で判別可', F(bold, 16), ACC, 'mm')

def draw_form_panel(px, py, pw, ph, good=False):
    R(px, py, px + pw, py + ph, radius=s(10), fill=PANEL, outline=LINE, width=s(1.5))
    T(px + 20, py + 16, '2. 入力フォームのエラー表示', F(bold, 20), INK)

    fx, fy, fw, fh = px + 36, py + 82, pw - 72, 48
    T(fx, fy - 26, 'メールアドレス', F(bold, 17), INK)

    if not good:
        R(fx, fy, fx + fw, fy + fh, radius=s(7), fill='white', outline=RED_BAD, width=s(3))
        T(fx + 14, fy + fh / 2, 'yamada@example', F(reg, 19), INK, 'lm')
        T(fx, fy + fh + 22, '※ 赤枠だけで示しており、何が問題か文字で書かれていない', F(reg, 16), MUTE)
    else:
        R(fx, fy, fx + fw, fy + fh, radius=s(7), fill='#FFF8F6', outline=RED_BAD, width=s(3))
        T(fx + 14, fy + fh / 2, 'yamada@example', F(reg, 19), INK, 'lm')
        # Warning icon badge inside right side of input
        icx, icy = fx + fw - 26, fy + fh / 2
        d.ellipse((s(icx - 12), s(icy - 12), s(icx + 12), s(icy + 12)), fill=RED_BAD)
        T(icx, icy, '!', F(bold, 17), 'white', 'mm')
        # Explicit error text below with small icon
        ey = fy + fh + 24
        d.polygon([(s(fx + 9), s(ey - 8)), (s(fx), s(ey + 8)), (s(fx + 18), s(ey + 8))], fill=RED_BAD)
        T(fx + 9, ey + 2.5, '!', F(bold, 13), 'white', 'mm')
        T(fx + 26, ey, '入力エラー：正しいメールアドレス形式で入力してください', F(bold, 17), '#A83222', 'lm')

def notes(x0, ny, items, col):
    for k, (h_, t_) in enumerate(items):
        yy = ny + k * 78
        d.ellipse((s(x0 + 36), s(yy + 8), s(x0 + 52), s(yy + 24)), fill=col)
        T(x0 + 68, yy, h_, F(bold, 24), INK)
        T(x0 + 68, yy + 34, t_, F(reg, 20), MUTE)

# Header
T(72, 46, '色だけに頼らない情報伝達（Use of Color）', F(bold, 40), INK)
T(72, 102, 'WCAG 2.2 SC 1.4.1：色の違いに「形・線種・アイコン・文字」を重ねて伝える', F(reg, 24), MUTE)

# Two comparison cards
CW, CH = 710, 812
CY = 152
LX, RX = 72, 818

# Left card (Bad)
card(LX, CY, CW, CH)
badge(LX + 32, CY + 46, '悪い例：色だけで区別', BAD)
draw_chart_panel(LX + 32, CY + 88, CW - 64, 282, good=False)
draw_form_panel(LX + 32, CY + 390, CW - 64, 205, good=False)
notes(LX, CY + 622, [
    ('色が見分けにくいと情報が落ちる', '色覚特性・白黒印刷・暗いプロジェクターで判別不能'),
    ('枠の色だけでは理由が伝わらない', 'エラー箇所や修正方法が文字で示されていない'),
], BAD)

# Right card (Good)
card(RX, CY, CW, CH)
badge(RX + 32, CY + 46, '良い例：色＋形・線種・文字', ACC)
draw_chart_panel(RX + 32, CY + 88, CW - 64, 282, good=True)
draw_form_panel(RX + 32, CY + 390, CW - 64, 205, good=True)
notes(RX, CY + 622, [
    ('線種・マーカー・ラベルを重ねる', 'モノクロにしても系列の違いを一目で読み取れる'),
    ('アイコンと具体的な文言を添える', '色が見えなくてもエラー内容と対処法がすぐわかる'),
], ACC)

img.save(OUT, optimize=True)
print('saved', OUT, img.size)
