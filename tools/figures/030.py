from PIL import Image, ImageDraw, ImageFont
# 第30回 比例インクの原則（Principle of Proportional Ink） 図。PILで描画。
# 値（A=92, B=96）は説明用の架空のもの。
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'images/030.png'
S=1.5
BW,BH=1600,1060
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'; GRAY='#B9B3A7'; AX='#8A8F99'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-23),s(x+tw+40),s(y+23)),radius=s(23),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')
d.text((s(72),s(44)),'比例インクの原則',font=F(bold,52),fill=INK)
tw=d.textlength('比例インクの原則',font=F(bold,52))
d.text((s(72)+tw+s(24),s(70)),'Proportional Ink ─ 塗りの量は値に比例させる',font=F(reg,27),fill=MUTE)
L=72; CW=1600-144; GAP=32; PW=(CW-2*GAP)/3
TY=150; TH=840
vals=[92,96]; names=['A','B']
panels=[('① 棒の軸が90から',BAD,(90,97),'bar'),('② 棒の軸は0から',ACC,(0,100),'bar'),('③ 差を見るなら点で',ACC,(90,97),'dot')]
notes=[['B が A の約3倍に','見えてしまう'],['実際の差は約4%','見た目と値が一致'],['点なら軸を絞ってよい','差がはっきり読める']]
marks=['×','○','○']
for i,(lab,col,(lo,hi),kind) in enumerate(panels):
    x0=L+i*(PW+GAP); card(x0,TY,PW,TH)
    badge(x0+28,TY+48,lab,col)
    gx0,gx1=x0+110,x0+PW-40; gy0,gy1=TY+130,TY+560
    ticks=[90,92,94,96] if hi==97 else [0,25,50,75,100]
    def Y(v): return gy1-(gy1-gy0)*(v-lo)/(hi-lo)
    for tv in ticks:
        yy=Y(tv)
        d.line((s(gx0),s(yy),s(gx1),s(yy)),fill='#ECE8E0',width=s(2))
        d.text((s(gx0-14),s(yy)),str(tv),font=F(reg,26),fill=MUTE,anchor='rm')
    d.line((s(gx0),s(gy0-10),s(gx0),s(gy1)),fill=AX,width=s(2))
    d.line((s(gx0),s(gy1),s(gx1),s(gy1)),fill=AX,width=s(3))
    bw=(gx1-gx0)/2
    for k,v in enumerate(vals):
        cx=gx0+bw*(k+0.5)
        if kind=='bar':
            c=BAD if i==0 else ACC
            c=c if k==1 else ('#E2A495' if i==0 else '#9CC7BC')
            d.rectangle((s(cx-bw*0.28),s(Y(v)),s(cx+bw*0.28),s(gy1)),fill=c)
        else:
            r=16; c=ACC if k==1 else '#9CC7BC'
            d.ellipse((s(cx-r),s(Y(v)-r),s(cx+r),s(Y(v)+r)),fill=c)
        d.text((s(cx),s(Y(v)-(34 if kind=='bar' else 44))),str(v),font=F(bold,30),fill=INK,anchor='mm')
        d.text((s(cx),s(gy1+34)),names[k],font=F(bold,30),fill=INK,anchor='mm')
    if i==0:
        # 軸の途中から始まっていることを示す波線
        d.text((s(gx0-14),s(gy1+38)),'0は？',font=F(reg,22),fill=BAD,anchor='rm')
    # 下部の判定
    my=TY+690
    d.text((s(x0+PW/2),s(my-30)),marks[i],font=F(bold,64),fill=col,anchor='mm')
    d.text((s(x0+PW/2),s(my+40)),notes[i][0],font=F(bold,30),fill=INK,anchor='mm')
    d.text((s(x0+PW/2),s(my+84)),notes[i][1],font=F(reg,27),fill=MUTE,anchor='mm')
d.text((s(800),s(1030)),'値は説明用の架空のもの',font=F(reg,22),fill=MUTE,anchor='mm')
img.save(OUT)
print(OUT,img.size)
