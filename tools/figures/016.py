from PIL import Image, ImageDraw, ImageFont, ImageFilter
# 第16回 F型パターン（F-Shaped Pattern） 図。PILで描画。視線の濃さは NN/g の研究をもとにした模式図（実測データではない）
S=1.5
BW,BH=1600,1040
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; BAD='#C8553D'; GOOD='#2E7D6B'; LINE='#D9D4CA'
TXT='#C3C7CE'; HEAT=(230,120,20)
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img,'RGBA')
d.text((s(72),s(44)),'F型パターン',font=F(bold,50),fill=INK)
tw=d.textlength('F型パターン',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'F-Shaped Pattern ─ 流し読みの目は、上と左に集まる',font=F(reg,26),fill=MUTE)

def card(x,y,w,h,outline=LINE,width=2):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=outline,width=s(width))

def badge(x,y,good,lab,sub):
    col=GOOD if good else BAD; r=20
    d.ellipse((s(x-r),s(y-r),s(x+r),s(y+r)),fill=col)
    if good: d.ellipse((s(x-9),s(y-9),s(x+9),s(y+9)),outline='white',width=s(4))
    else:
        d.line((s(x-8),s(y-8),s(x+8),s(y+8)),fill='white',width=s(4)); d.line((s(x-8),s(y+8),s(x+8),s(y-8)),fill='white',width=s(4))
    d.text((s(x+34),s(y)),lab,font=F(bold,30),fill=INK,anchor='lm')
    lw=d.textlength(lab,font=F(bold,30))
    d.text((s(x+34)+lw+s(12),s(y+2)),sub,font=F(reg,22),fill=SUB,anchor='lm')

TW=713; GAP=30; TY=220; TH=700
L=72; R=72+TW+GAP
badge(L+20,170,False,'文字の壁','大事なことが右の奥に')
badge(R+20,170,True,'要点を左上と見出しの頭に','')
card(L,TY,TW,TH); card(R,TY,TW,TH,outline=GOOD,width=3)

def heat(rects):
    m=Image.new('L',(W,H),0); md=ImageDraw.Draw(m)
    for (x0,y0,x1,y1,a) in rects: md.rounded_rectangle((s(x0),s(y0),s(x1),s(y1)),radius=s(14),fill=a)
    m=m.filter(ImageFilter.GaussianBlur(s(16)))
    m=m.point(lambda v:int(v*0.55))
    col=Image.new('RGB',(W,H),HEAT)
    img.paste(col,(0,0),m)

px0=L+48; px1=L+TW-48
# ---- 左：文字の壁
ly0=TY+150; lh=44; nlines=10
heat([
 (px0-14,TY+70,px1+10,TY+130,255),          # 見出し
 (px0-14,ly0-20,px1-10,ly0+lh+20,240),        # 上のバー（1〜2行目）
 (px0-14,ly0+3*lh-20,px0+(px1-px0)*0.58,ly0+4*lh+20,220), # 下のバー（短い）
 (px0-14,ly0-20,px0+120,ly0+nlines*lh,200),   # 縦の棒
])
d=ImageDraw.Draw(img,'RGBA')
d.text((s(px0),s(TY+100)),'研究室からのお知らせ',font=F(bold,32),fill=INK,anchor='lm')
key_line=6
for i in range(nlines):
    y=ly0+i*lh
    end=px1 if i<nlines-1 else px0+(px1-px0)*0.45
    if i==key_line:
        kx=px0+(px1-px0)*0.60
        d.rounded_rectangle((s(px0),s(y+10),s(kx-14),s(y+24)),radius=s(7),fill=TXT)
        d.text((s(kx),s(y+17)),'締切は12/10',font=F(reg,22),fill=SUB,anchor='lm')
        kw=d.textlength('締切は12/10',font=F(reg,22))/S
        d.rounded_rectangle((s(kx+kw+14),s(y+10),s(end),s(y+24)),radius=s(7),fill=TXT)
        # 見落とし注記
        d.rounded_rectangle((s(kx-12),s(y-6),s(kx+kw+12),s(y+40)),radius=s(10),outline=BAD,width=s(3))
        pill=(kx+kw/2,y)
    else:
        d.rounded_rectangle((s(px0),s(y+10),s(end),s(y+24)),radius=s(7),fill=TXT)
cx,py_=pill; lab='ここは読まれにくい'; lw2=d.textlength(lab,font=F(bold,22))/S
d.rounded_rectangle((s(cx-lw2/2-14),s(py_+50),s(cx+lw2/2+14),s(py_+86)),radius=s(18),fill=BAD)
d.text((s(cx),s(py_+68)),lab,font=F(bold,22),fill='white',anchor='mm')
d.text((s(L+TW/2),s(TY+TH-40)),'書式のない長文は、上の数行と左端だけが読まれやすい',font=F(reg,23),fill=BAD,anchor='mm')

# ---- 右：要点を左上と見出しの頭に
qx0=R+48; qx1=R+TW-48
rows=[]  # (y, kind, text)
y=TY+100
heat([
 (qx0-14,TY+70,qx1-60,TY+130,255),
 (qx0-14,TY+150,qx1-10,TY+220,210),
 (qx0-14,TY+270,qx0+330,TY+320,230),
 (qx0-14,TY+340,qx0+300,TY+440,200),
 (qx0-14,TY+480,qx0+330,TY+530,230),
 (qx0-14,TY+550,qx0+250,TY+600,190),
])
d=ImageDraw.Draw(img,'RGBA')
d.text((s(qx0),s(TY+100)),'締切は12月10日です',font=F(bold,34),fill=INK,anchor='lm')
for k,yy in enumerate([TY+170,TY+214]):
    end=qx1 if k==0 else qx0+(qx1-qx0)*0.55
    d.rounded_rectangle((s(qx0),s(yy-7),s(end),s(yy+7)),radius=s(7),fill=TXT)
def sub(yy,head,rest):
    d.rectangle((s(qx0),s(yy-16),s(qx0+6),s(yy+16)),fill=GOOD)
    d.text((s(qx0+20),s(yy)),head,font=F(bold,27),fill=INK,anchor='lm')
    hw=d.textlength(head,font=F(bold,27))/S
    d.text((s(qx0+20+hw+10),s(yy)),rest,font=F(reg,23),fill=SUB,anchor='lm')
sub(TY+295,'提出方法','：フォームから')
for k,(b,t) in enumerate([('PDF','を1ファイル'),('ファイル名','は学籍番号')]):
    yy=TY+365+k*48
    d.ellipse((s(qx0+18),s(yy-5),s(qx0+28),s(yy+5)),fill=INK)
    d.text((s(qx0+44),s(yy)),b,font=F(bold,24),fill=INK,anchor='lm')
    bw=d.textlength(b,font=F(bold,24))/S
    d.text((s(qx0+44+bw+4),s(yy)),t,font=F(reg,24),fill=SUB,anchor='lm')
sub(TY+505,'問い合わせ','：研究室まで')
yy=TY+575
d.rounded_rectangle((s(qx0+20),s(yy-7),s(qx0+(qx1-qx0)*0.7),s(yy+7)),radius=s(7),fill=TXT)
d.text((s(R+TW/2),s(TY+TH-40)),'流し読みでも、左の頭だけで要点が拾える',font=F(reg,23),fill=GOOD,anchor='mm')

# 凡例
lx=72; ly=BH-58
for k in range(5):
    a=int(255*0.55*(k+1)/5)
    d.rectangle((s(lx+k*22),s(ly-10),s(lx+k*22+22),s(ly+10)),fill=HEAT+(a,))
d.text((s(lx+130),s(ly)),'橙の濃さ＝視線が集まりやすい場所のイメージ（NN/g の視線計測研究をもとにした模式図。実測データではありません）',font=F(reg,20),fill=MUTE,anchor='lm')

img=img.resize((BW,BH),Image.LANCZOS)
img.save('images/016.png',optimize=True)
