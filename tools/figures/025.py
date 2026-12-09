from PIL import Image, ImageDraw, ImageFont
# 第25回 ロゴのアイソレーション（クリアスペース） 図。PILで描画。
# 上段＝クリアスペースの決め方（マークの直径の1/4）、下段＝ポスター下端のロゴ帯の悪い例・良い例。ロゴは架空。
S=1.5
BW,BH=1600,1160
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'
NAVY='#2F4A7A'; ORG='#E07A2F'; TEAL='#2E7D6B'; GUIDE='#D0642F'; TL='#E4E7EC'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'ロゴのアイソレーション',font=F(bold,50),fill=INK)
tw=d.textlength('ロゴのアイソレーション',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Clear Space ─ ロゴのまわりに、何も入れない余白を',font=F(reg,26),fill=MUTE)
def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')
    return x+tw+40
def dash(x0,y0,x1,y1,col,w=2,on=8,off=6):
    import math
    L=math.hypot(x1-x0,y1-y0); n=0.0
    while n<L:
        e=min(n+on,L)
        d.line((s(x0+(x1-x0)*n/L),s(y0+(y1-y0)*n/L),s(x0+(x1-x0)*e/L),s(y0+(y1-y0)*e/L)),fill=col,width=s(w))
        n+=on+off
def drect(x0,y0,x1,y1,col,w=2):
    dash(x0,y0,x1,y0,col,w); dash(x1,y0,x1,y1,col,w); dash(x1,y1,x0,y1,col,w); dash(x0,y1,x0,y0,col,w)
def logo(x,y,h,kind,label):
    # x,y = 左上。h = マークの高さ（直径）。戻り値＝全体の幅
    if kind=='circle':
        d.ellipse((s(x),s(y),s(x+h),s(y+h)),fill=TEAL)
        r=h*0.2; c=(x+h*0.5,y+h*0.5)
        d.ellipse((s(c[0]-r),s(c[1]-r),s(c[0]+r),s(c[1]+r)),fill='white')
    elif kind=='square':
        d.rounded_rectangle((s(x),s(y),s(x+h),s(y+h)),radius=s(h*0.18),fill=NAVY)
        d.rectangle((s(x+h*0.22),s(y+h*0.42),s(x+h*0.78),s(y+h*0.58)),fill='white')
    else:
        d.polygon([(s(x+h/2),s(y)),(s(x+h),s(y+h/2)),(s(x+h/2),s(y+h)),(s(x),s(y+h/2))],fill=ORG)
    f=F(bold,h*0.42)
    gx=x+h*1.22
    d.text((s(gx),s(y+h/2)),label,font=f,fill=INK,anchor='lm')
    return h*1.22+d.textlength(label,font=f)/S
CW=1600-144; L=72
# ---------- 上段：決め方
TY=140; TH=360
card(L,TY,CW,TH)
d.text((s(L+36),s(TY+42)),'余白は「ロゴ自身の大きさ」で決める',font=F(bold,28),fill=INK,anchor='lm')
# 大きいロゴ
h=120; A=h/4; lx=L+120; ly=TY+130
w=logo(lx,ly,h,'circle','Sample Lab')
drect(lx-A,ly-A,lx+w+A,ly+h+A,GUIDE)
d.rectangle((s(lx-A),s(ly-A),s(lx+w+A),s(ly+h+A)),outline=None)
# 寸法 A（上と左）
def dimv(x,y0,y1):
    d.line((s(x),s(y0),s(x),s(y1)),fill=GUIDE,width=s(2))
    d.line((s(x-7),s(y0),s(x+7),s(y0)),fill=GUIDE,width=s(2)); d.line((s(x-7),s(y1),s(x+7),s(y1)),fill=GUIDE,width=s(2))
def dimh(y,x0,x1):
    d.line((s(x0),s(y),s(x1),s(y)),fill=GUIDE,width=s(2))
    d.line((s(x0),s(y-7),s(x0),s(y+7)),fill=GUIDE,width=s(2)); d.line((s(x1),s(y-7),s(x1),s(y+7)),fill=GUIDE,width=s(2))
dimv(lx+h/2,ly-A,ly); d.text((s(lx+h/2+12),s(ly-A/2)),'A',font=F(bold,24),fill=GUIDE,anchor='lm')
dimh(ly+h/2,lx-A,lx); d.text((s(lx-A/2),s(ly+h/2-22)),'A',font=F(bold,24),fill=GUIDE,anchor='mm')
dimv(lx-A-26,ly,ly+h); d.text((s(lx-A-38),s(ly+h/2)),'直径',font=F(reg,20),fill=MUTE,anchor='rm')
# 小さいロゴ（同じ比率）
h2=60; A2=h2/4; sx=L+870; sy=ly+(h-h2)/2
w2=logo(sx,sy,h2,'circle','Sample Lab')
drect(sx-A2,sy-A2,sx+w2+A2,sy+h2+A2,GUIDE)
d.text((s(sx+w2/2),s(ly+h+A+10)),'小さくしても、余白は同じ比率',font=F(reg,22),fill=SUB,anchor='mm')
# 説明
tx=L+1230
d.text((s(tx),s(ly+18)),'A ＝ 直径の 1/4',font=F(bold,30),fill=GUIDE,anchor='lm')
for i,t in enumerate(['点線の内側に','文字・ほかのロゴ・','紙面の端を入れない']):
    d.text((s(tx),s(ly+70+i*34)),t,font=F(reg,22),fill=SUB,anchor='lm')
d.text((s(L+36),s(TY+TH-28)),'例：九州大学のマニュアルは、シンボルの直径の1/4を最小の余白としています',font=F(reg,20),fill=MUTE,anchor='lm')
# ---------- 下段：ポスター下端
TW=713; GAP=30; R=L+TW+GAP
BY=575; BH2=545
e1=badge(L,BY-30,'悪い例',BAD); e2=badge(R,BY-30,'良い例',ACC)
d.text((s(e1+18),s(BY-30)),'詰めて並べた',font=F(reg,25),fill=SUB,anchor='lm')
d.text((s(e2+18),s(BY-30)),'余白をとり、高さをそろえた',font=F(reg,25),fill=SUB,anchor='lm')
BY+=10
card(L,BY,TW,BH2); card(R,BY,TW,BH2)
def poster(x):
    px=x+40; py=BY+36; pw=TW-80; ph=BH2-110
    d.rectangle((s(px),s(py),s(px+pw),s(py+ph)),fill='#FBFBFC',outline='#B9BEC8',width=s(2))
    # 本文の代わりの灰色の帯
    d.rectangle((s(px+30),s(py+30),s(px+pw*0.62),s(py+52)),fill='#C9CED6')
    for i in range(5):
        d.rectangle((s(px+30),s(py+84+i*30),s(px+pw-30-(i%2)*80),s(py+96+i*30)),fill=TL)
    d.rectangle((s(px+30),s(py+250),s(px+pw*0.45),s(py+262)),fill=TL)
    return px,py,pw,ph
px,py,pw,ph=poster(L)
# 悪い例：大きさばらばら、間隔ほぼゼロ、下端に接する、文字が近い
d.text((s(px+30),s(py+ph-98)),'発表者：山田 花子（架空）',font=F(reg,20),fill='#8A8F98',anchor='lm')
bx=px+4; by=py+ph-1
w=logo(bx,by-60,60,'circle','Sample Univ.'); bx+=w+5
w=logo(bx,by-42,42,'square','Design Lab'); bx+=w+4
logo(bx,by-50,50,'diamond','Research Fund')
d.text((s(L+TW/2),s(BY+BH2-38)),'どこまでが1つのロゴか、分かりにくい',font=F(reg,24),fill=SUB,anchor='mm')
# 良い例
px,py,pw,ph=poster(R)
h=44; A=h/4
d.text((s(px+30),s(py+ph-118)),'発表者：山田 花子（架空）',font=F(reg,20),fill='#8A8F98',anchor='lm')
items=[('circle','Sample Univ.'),('square','Design Lab'),('diamond','Research Fund')]
ws=[]
tmp=Image.new('RGB',(10,10)); 
f=F(bold,h*0.42)
for k,lb in items: ws.append(h*1.22+d.textlength(lb,font=f)/S)
total=sum(ws); gap=(pw-60-total)/2
gy=py+ph-30-h; gx=px+30
for (k,lb),w in zip(items,ws):
    drect(gx-A,gy-A,gx+w+A,gy+h+A,'#E9A27C',w=1.5)
    logo(gx,gy,h,k,lb); gx+=w+gap
d.text((s(R+TW/2),s(BY+BH2-38)),'1つずつ独立して読め、落ち着いて見える',font=F(bold,24),fill=ACC,anchor='mm')
d.text((s(1600-72),s(BH-22)),'ロゴと氏名は説明用の架空のもの',font=F(reg,18),fill=MUTE,anchor='rm')
img.save('images/025.png',optimize=True)
