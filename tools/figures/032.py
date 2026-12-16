from PIL import Image, ImageDraw, ImageFont
# 第32回 見出しの改行位置（Phrase-Aware Line Breaking） 図。PILで描画。
# 見出しの文は説明用の例。
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'images/032.png'
S=1.5
BW,BH=1600,1000
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'; PALE='#EEEAE2'
BADBG='#F6DCD4'; ACCBG='#D5EAE3'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
def R(x0,y0,x1,y1,**k): d.rounded_rectangle((s(x0),s(y0),s(x1),s(y1)),**k)
def T(x,y,t,f,c,a='la'): d.text((s(x),s(y)),t,font=f,fill=c,anchor=a)
def tl(t,f): return d.textlength(t,font=f)/S
def card(x,y,w,h):
    R(x+3,y+5,x+w+3,y+h+5,radius=s(12),fill='#E3DED4')
    R(x,y,x+w,y+h,radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=tl(lab,F(bold,28))
    R(x,y-23,x+tw+40,y+23,radius=s(23),fill=col)
    T(x+20,y,lab,F(bold,28),'white','lm')
T(72,44,'見出しの改行位置',F(bold,52),INK)
tw=tl('見出しの改行位置',F(bold,52))
T(72+tw+24,70,'Phrase-Aware Line Breaking ─ 意味の切れ目で改行する',F(reg,27),MUTE)
L=72; GAP=40; PW=(1600-144-GAP)/2; TY=150; TH=730
HF=F(bold,46); LH=70
panels=[('× 自動の折り返しまかせ',BAD,BADBG,['身体経験がイノベーショ','ンの知覚に与える影響を','探る'],
         [('単語の途中で切れる','「イノベーショ／ン」で読みがつまずく'),('最後の行が2文字だけ','「探る」が取り残され、形が不安定')]),
        ('○ 文節で改行',ACC,ACCBG,['身体経験が','イノベーションの知覚に','与える影響を探る'],
         [('意味のまとまりで切る','「身体経験が／イノベーションの…」と読める'),('行の長さを整える','短い行が取り残されない')])]
for i,(lab,col,bg,lines,notes) in enumerate(panels):
    x0=L+i*(PW+GAP); card(x0,TY,PW,TH); badge(x0+28,TY+48,lab,col)
    sx0,sy0=x0+36,TY+100; sx1=x0+PW-36; sy1=sy0+(sx1-sx0)*9/16
    R(sx0,sy0,sx1,sy1,radius=s(6),fill='#FBFAF7',outline='#C9C3B8',width=s(2))
    d.rectangle((s(sx0+2),s(sy0+2),s(sx0+12),s(sy1-2)),fill=col)
    tx=sx0+48; ty=sy0+44
    for k,ln in enumerate(lines):
        y=ty+k*LH
        if i==0 and k==0:
            a=tl('身体経験がイノベー',HF); b=tl(ln,HF)
            R(tx+a-4,y-2,tx+b+6,y+58,radius=s(6),fill=bg)
        if i==0 and k==1:
            b=tl('ン',HF); R(tx-6,y-2,tx+b+4,y+58,radius=s(6),fill=bg)
        if i==0 and k==2:
            b=tl(ln,HF); R(tx-6,y-2,tx+b+6,y+58,radius=s(6),fill=bg)
        T(tx,y,ln,HF,INK)
    # body placeholder bars
    by=ty+3*LH+26
    for k,wl in enumerate([0.86,0.62]):
        R(tx,by+k*28,tx+(sx1-sx0-96)*wl,by+k*28+12,radius=s(6),fill=PALE)
    if i==0:
        # right edge guide: text hits the box edge
        gx=tx+tl('身体経験がイノベーショ',HF)+6
        for yy in range(int(sy0+30),int(ty+3*LH-6),14):
            d.line((s(gx),s(yy),s(gx),s(yy+7)),fill=BAD,width=s(2))
    ny=sy1+52
    for k,(h,t) in enumerate(notes):
        yy=ny+k*96
        d.ellipse((s(x0+44),s(yy+4),s(x0+64),s(yy+24)),fill=col)
        T(x0+80,yy-2,h,F(bold,30),INK)
        T(x0+80,yy+40,t,F(reg,25),MUTE)
msg='見出しは、字数ではなく「意味の切れ目」で改行する'
T(800,TY+TH+58,msg,F(bold,32),INK,'mm')
img.save(OUT)
print('saved',OUT,img.size)
