from PIL import Image, ImageDraw, ImageFont
# 第29回 シグナリング原則（Signaling Principle） 図。PILで描画。
# 棒グラフの値とスライドの文面は説明用の架空のもの。
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'images/029.png'
S=1.5
BW,BH=1600,1120
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'; WARN='#B07A12'; GRAY='#C9C4BA'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-23),s(x+tw+40),s(y+23)),radius=s(23),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')
def arrow(x1,y1,x2,y2,col,w=5):
    import math
    d.line((s(x1),s(y1),s(x2),s(y2)),fill=col,width=s(w))
    a=math.atan2(y2-y1,x2-x1); L=20
    p=[(x2,y2),(x2-L*math.cos(a-0.45),y2-L*math.sin(a-0.45)),(x2-L*math.cos(a+0.45),y2-L*math.sin(a+0.45))]
    d.polygon([(s(u),s(v)) for u,v in p],fill=col)
d.text((s(72),s(44)),'シグナリング原則',font=F(bold,52),fill=INK)
tw=d.textlength('シグナリング原則',font=F(bold,52))
d.text((s(72)+tw+s(24),s(70)),'Signaling Principle ─ 見てほしい所に「合図」を置く',font=F(reg,27),fill=MUTE)
L=72; CW=1600-144; GAP=32; PW=(CW-2*GAP)/3
TY=150; TH=820
vals=[42,48,80,45]; names=['A','B','C','D']
panels=[('① 合図なし',BAD),('② 合図だらけ',WARN),('③ 要点に合図を1つ',ACC)]
notes=[['どこを見ればよいか','わからない'],['目が散って','要点が埋もれる'],['目が自然に','要点へ向かう']]
marks=['×','×','○']
for i,(lab,col) in enumerate(panels):
    x0=L+i*(PW+GAP); card(x0,TY,PW,TH)
    badge(x0+28,TY+48,lab,col)
    sx,sy,sw,sh=x0+28,TY+100,PW-56,440
    d.rectangle((s(sx),s(sy),s(sx+sw),s(sy+sh)),fill='#FFFFFF',outline='#B9B3A7',width=s(2))
    # スライドの見出し
    ty=sy+52
    if i==0:
        d.text((s(sx+28),s(ty)),'結果',font=F(bold,34),fill=INK,anchor='lm')
    elif i==1:
        t='結果：Cが最も高い！'
        tw2=d.textlength(t,font=F(bold,34))/S
        d.rectangle((s(sx+20),s(ty-26),s(sx+36+tw2),s(ty+26)),fill='#FFE14D')
        d.text((s(sx+28),s(ty)),t,font=F(bold,34),fill='#D62828',anchor='lm')
        d.line((s(sx+28),s(ty+30),s(sx+28+tw2),s(ty+30)),fill='#D62828',width=s(4))
    else:
        d.text((s(sx+28),s(ty)),'結果：',font=F(bold,34),fill=INK,anchor='lm')
        t0=d.textlength('結果：',font=F(bold,34))/S
        d.text((s(sx+28+t0),s(ty)),'Cが最も高い',font=F(bold,34),fill=ACC,anchor='lm')
    # 棒グラフ
    gx0,gx1=sx+44,sx+sw-30; gy0,gy1=sy+130,sy+sh-60
    d.line((s(gx0),s(gy1),s(gx1),s(gy1)),fill='#8A8F99',width=s(2))
    bw=(gx1-gx0)/4
    bright=['#1F77FF','#FF7F0E','#D62828','#2CA02C']
    for k,v in enumerate(vals):
        bx=gx0+bw*k+bw*0.18; bx2=gx0+bw*(k+1)-bw*0.18
        top=gy1-(gy1-gy0-20)*v/80
        if i==0: c='#9AA0AA'
        elif i==1: c=bright[k]
        else: c=ACC if k==2 else GRAY
        d.rectangle((s(bx),s(top),s(bx2),s(gy1)),fill=c)
        d.text((s((bx+bx2)/2),s(gy1+26)),names[k],font=F(bold if (i==2 and k==2) else reg,26),fill=(ACC if (i==2 and k==2) else MUTE),anchor='mm')
        if i==1:
            d.text((s((bx+bx2)/2),s(top-22)),str(v),font=F(bold,26),fill=c,anchor='mm')
        if i==2 and k==2:
            d.text((s((bx+bx2)/2),s(top-24)),str(v),font=F(bold,30),fill=ACC,anchor='mm')
    if i==1:
        # 矢印と丸をあちこちに
        cxA=gx0+bw*0.5; cxC=gx0+bw*2.5; cxD=gx0+bw*3.5
        arrow(sx+sw-40,sy+120,cxD+18,gy1-(gy1-gy0-20)*45/80-40,'#D62828')
        arrow(sx+60,sy+150,cxA-6,gy1-(gy1-gy0-20)*42/80-44,'#1F77FF')
        d.ellipse((s(cxC-46),s(gy1-(gy1-gy0-20)*80/80-50),s(cxC+46),s(gy1-(gy1-gy0-20)*80/80+10)),outline='#FF7F0E',width=s(4))
        d.text((s(gx0+bw*1.5),s(gy0+6)),'★',font=F(bold,34),fill='#D62828',anchor='mm')
    # 下の説明
    my=sy+sh+70
    d.text((s(x0+PW/2),s(my)),marks[i],font=F(bold,64),fill=col,anchor='mm')
    for k,t in enumerate(notes[i]):
        d.text((s(x0+PW/2),s(my+86+k*46)),t,font=F(bold,30),fill=INK,anchor='mm')
d.text((s(800),s(TY+TH+56)),'合図は「いちばん見てほしい1点」に。色・太字・矢印で、目の行き先を示す',font=F(bold,30),fill=INK,anchor='mm')
d.text((s(1600-72),s(TY+TH+104)),'※ 数値は説明用の架空のもの',font=F(reg,20),fill=MUTE,anchor='rm')
img.save(OUT)
print(img.size)
