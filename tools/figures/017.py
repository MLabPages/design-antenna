from PIL import Image, ImageDraw, ImageFont
# 第17回 ジョセフ・アルバースと同時対比（Simultaneous Contrast） 図。PILで描画。
# 左右の小さな四角・つなぎの帯はすべて同じ色 MID（実際に同一のRGB値）。
S=1.5
BW,BH=1600,940
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'
DARK='#1F2C5C'; LIGHT='#F2C94C'; MID='#9A8F7A'
NAVY='#1C2541'; GRAY='#9AA0A8'; ORANGE='#E0782F'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'同時対比',font=F(bold,50),fill=INK)
tw=d.textlength('同時対比',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Simultaneous Contrast ─ 色は、となりの色で変わって見える（J. アルバース）',font=F(reg,26),fill=MUTE)

def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def num(x,y,n,lab):
    d.ellipse((s(x-20),s(y-20),s(x+20),s(y+20)),fill=INK)
    d.text((s(x),s(y)),str(n),font=F(bold,24),fill='white',anchor='mm')
    d.text((s(x+34),s(y)),lab,font=F(bold,30),fill=INK,anchor='lm')

TW=713; GAP=30; TY=220; TH=660
L=72; R=72+TW+GAP
num(L+20,170,1,'同じ色が、2色に見える')
num(R+20,170,2,'スライドでも起きる')
card(L,TY,TW,TH); card(R,TY,TW,TH)

# ---- 左：アルバース式の「1色を2色に見せる」
px=L+48; pw=TW-96; half=(pw-20)/2; top=TY+50; bh=340
d.rectangle((s(px),s(top),s(px+half),s(top+bh)),fill=DARK)
d.rectangle((s(px+half+20),s(top),s(px+pw),s(top+bh)),fill=LIGHT)
sq=110
for cx in (px+half/2, px+half+20+half/2):
    d.rectangle((s(cx-sq/2),s(top+bh/2-sq/2),s(cx+sq/2),s(top+bh/2+sq/2)),fill=MID)
d.text((s(px+half/2),s(top+bh-34)),'明るく見える',font=F(bold,24),fill='white',anchor='mm')
d.text((s(px+half+20+half/2),s(top+bh-34)),'暗く見える',font=F(bold,24),fill=INK,anchor='mm')
# つなぎの帯（同じ色で左右の四角を下でつなぐ）
by=top+bh+60
cxl=px+half/2; cxr=px+half+20+half/2
d.text((s(px+pw/2),s(by)),'まわりを消して、つなげてみると…',font=F(reg,23),fill=SUB,anchor='mm')
sy=by+40
d.rectangle((s(cxl-sq/2),s(sy),s(cxr+sq/2),s(sy+70)),fill=MID)
d.text((s(px+pw/2),s(sy+35)),'まったく同じ色',font=F(bold,26),fill='white',anchor='mm')
d.text((s(L+TW/2),s(TY+TH-44)),'色の見え方は、色そのものより「となり」で決まる',font=F(reg,23),fill=ACC,anchor='mm')

# ---- 右：同じ配色を白地と紺地のスライドに
qx=R+48; qw=TW-96; sh=qw*9/16*0.62
def slide(y0,bgc,txtc,lab,labc):
    x0=qx; x1=qx+qw; y1=y0+sh
    d.rounded_rectangle((s(x0),s(y0),s(x1),s(y1)),radius=s(8),fill=bgc,outline=LINE,width=s(2))
    d.text((s(x0+28),s(y0+34)),'満足度の比較（例）',font=F(bold,24),fill=txtc,anchor='lm')
    base=y1-30; bars=[0.45,0.62,0.95,0.54]; bw=56; gap=34
    bx=x0+40
    for i,v in enumerate(bars):
        c=ORANGE if i==2 else GRAY
        hh=(sh-100)*v
        d.rectangle((s(bx),s(base-hh),s(bx+bw),s(base)),fill=c)
        bx+=bw+gap
    d.text((s(x1-28),s(y0+sh/2+10)),lab,font=F(reg,22),fill=labc,anchor='rm')
y1s=TY+36
slide(y1s,'white',INK,'灰色は濃く沈む',SUB)
y2s=y1s+sh+30
slide(y2s,NAVY,'white','灰色が明るく浮く','white')
# 色見本
cy=y2s+sh+44
d.text((s(qx),s(cy)),'2枚とも同じ色：',font=F(reg,22),fill=SUB,anchor='lm')
xx=qx+d.textlength('2枚とも同じ色：',font=F(reg,22))/S+10
for c,name in ((GRAY,'灰 #9AA0A8'),(ORANGE,'橙 #E0782F')):
    d.rounded_rectangle((s(xx),s(cy-14),s(xx+28),s(cy+14)),radius=s(5),fill=c)
    d.text((s(xx+38),s(cy)),name,font=F(reg,22),fill=SUB,anchor='lm')
    xx+=38+d.textlength(name,font=F(reg,22))/S+30
d.text((s(R+TW/2),s(TY+TH-44)),'色は、本番の背景の上で決める',font=F(reg,23),fill=ACC,anchor='mm')
img=img.resize((BW,BH),Image.LANCZOS)
import sys
img.save(sys.argv[1] if len(sys.argv)>1 else 'images/017.png',optimize=True)
