from PIL import Image, ImageDraw, ImageFont
import math
# 第26回 知覚的に均一なカラーマップ 図。PILで描画。
# 同じなめらかなデータを jet（虹色）と viridis で塗り、白黒にした版と、明度L*の変化を並べる。
S=1.5
BW,BH=1600,1390
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; LINE='#D9D4CA'; GOOD='#2E7D6B'; BAD='#C8553D'
# --- カラーマップ
def jet(x):
    c=lambda v:max(0.0,min(1.0,v))
    return (c(1.5-abs(4*x-3)),c(1.5-abs(4*x-2)),c(1.5-abs(4*x-1)))
VIR=['#440154','#482878','#3e4989','#31688e','#26828e','#1f9e89','#35b779','#6ece58','#b5de2b','#fde725']
VIR=[tuple(int(h[i:i+2],16)/255 for i in (1,3,5)) for h in VIR]
def viridis(x):
    t=x*(len(VIR)-1); i=min(int(t),len(VIR)-2); f=t-i
    return tuple(VIR[i][k]*(1-f)+VIR[i+1][k]*f for k in range(3))
def lin(c): return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def Lstar(rgb):
    Y=0.2126*lin(rgb[0])+0.7152*lin(rgb[1])+0.0722*lin(rgb[2])
    return 116*(Y**(1/3))-16 if Y>216/24389 else Y*24389/27
def grayY(rgb):
    Y=0.2126*lin(rgb[0])+0.7152*lin(rgb[1])+0.0722*lin(rgb[2])
    v=12.92*Y if Y<=0.0031308 else 1.055*Y**(1/2.4)-0.055
    return v
def to255(rgb): return tuple(int(round(max(0,min(1,v))*255)) for v in rgb)
# --- なめらかなデータ（山がひとつ＋ゆるい傾き）
GW,GH=300,230
def field(i,j):
    x=i/(GW-1); y=j/(GH-1)
    return 0.75*math.exp(-((x-0.62)**2+(y-0.45)**2)/0.06)+0.25*x
vals=[[field(i,j) for i in range(GW)] for j in range(GH)]
mx=max(max(r) for r in vals); mn=min(min(r) for r in vals)
def heat(cmap,gray=False):
    im=Image.new('RGB',(GW,GH))
    px=im.load()
    for j in range(GH):
        for i in range(GW):
            c=cmap((vals[j][i]-mn)/(mx-mn))
            if gray: g=grayY(c); c=(g,g,g)
            px[i,j]=to255(c)
    return im
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'知覚的に均一なカラーマップ',font=F(bold,50),fill=INK)
tw=d.textlength('知覚的に均一なカラーマップ',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Perceptually Uniform Colormap',font=F(reg,26),fill=MUTE)
d.text((s(72),s(128)),'同じなめらかなデータを、2つのカラーマップで塗りました',font=F(reg,28),fill=MUTE,anchor='lm')
def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')
    return x+tw+40
L=72; CW=1600-144; HW,HH=360,276
def row(y,cmap,lab,col,title,note1,note2,note3):
    card(L,y,CW,548)
    bx=badge(L+36,y+50,lab,col)
    d.text((s(bx+18),s(y+50)),title,font=F(bold,30),fill=INK,anchor='lm')
    cols=[(L+48,'カラーで見ると'),(L+48+HW+48,'白黒にすると')]
    for k,(x,cap) in enumerate(cols):
        d.text((s(x),s(y+112)),cap,font=F(bold,24),fill=MUTE,anchor='lm')
        im=heat(cmap,gray=(k==1)).resize((s(HW),s(HH)),Image.BICUBIC)
        img.paste(im,(s(x),s(y+136)))
        d.rectangle((s(x),s(y+136),s(x+HW),s(y+136+HH)),outline=LINE,width=s(1))
    # 色の帯
    for k,(x,_) in enumerate(cols):
        n=s(HW)
        for p in range(n):
            c=cmap(p/(n-1))
            if k==1: g=grayY(c); c=(g,g,g)
            d.line((s(x)+p,s(y+426),s(x)+p,s(y+450)),fill=to255(c))
        d.text((s(x),s(y+470)),'低い',font=F(reg,20),fill=MUTE,anchor='lm')
        d.text((s(x+HW),s(y+470)),'高い',font=F(reg,20),fill=MUTE,anchor='rm')
    # 明度グラフ
    gx=L+48+2*(HW+48)+20; gw=L+CW-48-gx; gy=y+136; gh=220
    d.text((s(gx-20),s(y+112)),'明るさ（L*）の変化',font=F(bold,24),fill=MUTE,anchor='lm')
    for v in (0,50,100):
        yy=gy+gh-gh*v/100
        d.line((s(gx+40),s(yy),s(gx+gw),s(yy)),fill='#ECE8E0',width=s(1))
        d.text((s(gx+30),s(yy)),str(v),font=F(reg,18),fill=MUTE,anchor='rm')
    pts=[]
    for p in range(201):
        x=p/200; c=cmap(x)
        pts.append((s(gx+40+(gw-40)*x),s(gy+gh-gh*Lstar(c)/100)))
    d.line(pts,fill=col,width=s(5),joint='curve')
    d.text((s(gx+40),s(gy+gh+22)),'低い',font=F(reg,20),fill=MUTE,anchor='lm')
    d.text((s(gx+gw),s(gy+gh+22)),'高い',font=F(reg,20),fill=MUTE,anchor='rm')
    for i,t in enumerate((note1,note2,note3)):
        d.text((s(gx-20),s(gy+gh+76+i*40)),t,font=F(bold if i==0 else reg,24),fill=col if i==0 else INK,anchor='lm')
row(180,jet,'悪い例',BAD,'jet（虹色）','明るさが上下する','黄・水色に「境目」が見える','白黒では山の形が崩れる')
row(768,viridis,'良い例',GOOD,'viridis','明るさが一方向に増える','なめらかな変化はなめらかに','白黒でも、色覚の違いがあっても読める')
d.text((s(800),s(BH-46)),'色相ではなく「明るさの順」で量を表すカラーマップを選ぶ',font=F(bold,30),fill=INK,anchor='mm')
img.save('images/026.png',optimize=True)
print('ok',img.size)
