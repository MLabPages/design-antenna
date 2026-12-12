from PIL import Image, ImageDraw, ImageFont
# 第28回 コントラスト比（Contrast Ratio） 図。PILで描画。
# 比はWCAG 2.2の相対輝度の定義どおりにコードで計算して描く。スライドの文面は説明用の架空のもの。
S=1.5
BW,BH=1600,1440
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'
def lum(hexc):
    h=hexc.lstrip('#'); out=[]
    for i in (0,2,4):
        c=int(h[i:i+2],16)/255
        out.append(c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4)
    return 0.2126*out[0]+0.7152*out[1]+0.0722*out[2]
def ratio(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True)
    return (la+0.05)/(lb+0.05)
def fr(r): return f'{int(r*100)/100:.2f}'.rstrip('0').rstrip('.')+' : 1'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')
d.text((s(72),s(44)),'コントラスト比',font=F(bold,52),fill=INK)
tw=d.textlength('コントラスト比',font=F(bold,52))
d.text((s(72)+tw+s(24),s(70)),'Contrast Ratio ─ 文字と背景の明るさの差を「数字」で確かめる',font=F(reg,27),fill=MUTE)
L=72; CW=1600-144
# ---- 上段：灰色の段階
TY=136; TH=520
card(L,TY,CW,TH)
d.text((s(L+36),s(TY+46)),'白い背景に、灰色の文字を置くと',font=F(bold,30),fill=INK,anchor='lm')
grays=['#C4C4C4','#949494','#767676','#595959','#1F2430']
n=len(grays); colw=(CW-72)/n
by=TY+250
for i,g in enumerate(grays):
    cx=L+36+colw*i+colw/2
    r=ratio(g,'#FFFFFF')
    d.text((s(cx),s(TY+140)),'本文',font=F(bold,64),fill=g,anchor='mm')
    d.text((s(cx),s(TY+210)),g.upper(),font=F(reg,22),fill=MUTE,anchor='mm')
    ok=r>=4.5; big=r>=3
    col=ACC if ok else (BAD)
    d.rounded_rectangle((s(cx-110),s(by+20),s(cx+110),s(by+84)),radius=s(14),fill=col if ok else 'white',outline=col,width=s(3))
    d.text((s(cx),s(by+52)),fr(r),font=F(bold,32),fill='white' if ok else col,anchor='mm')
    lab='本文もOK' if ok else ('大きい文字だけOK' if big else '読みにくい')
    d.text((s(cx),s(by+122)),lab,font=F(bold,24),fill=col,anchor='mm')
# 4.5の境目
bx=L+36+colw*2-2
d.line((s(bx),s(TY+90),s(bx),s(TY+TH-95)),fill=INK,width=s(3))
d.rounded_rectangle((s(bx-130),s(TY+TH-96),s(bx+130),s(TY+TH-50)),radius=s(23),fill=INK)
d.text((s(bx),s(TY+TH-73)),'ここが 4.5 : 1 の境目',font=F(bold,24),fill='white',anchor='mm')
d.text((s(L+CW-36),s(TY+TH-73)),'大きい文字（18pt以上／太字14pt以上）は 3 : 1 以上',font=F(reg,22),fill=MUTE,anchor='rm')
# ---- 下段：スライドの悪い例・良い例
BY=TY+TH+36; BH2=BH-BY-100
GAP=32; PW=(CW-GAP)//2
for i,good in enumerate([False,True]):
    x0=L+i*(PW+GAP); card(x0,BY,PW,BH2)
    badge(x0+32,BY+46,'良い例：濃い色で、比を確かめた' if good else '悪い例：薄い灰色と淡い黄色',ACC if good else BAD)
    sx,sy,sw,sh=x0+48,BY+100,PW-96,370
    d.rectangle((s(sx),s(sy),s(sx+sw),s(sy+sh)),fill='#FFFFFF',outline='#B9B3A7',width=s(2))
    tcol='#1F2430'
    bcol='#595959' if good else '#B0B0B0'
    hcol='#B5461F' if good else '#F2C14E'
    d.text((s(sx+36),s(sy+60)),'結果：体験が長いほど',font=F(bold,38),fill=tcol,anchor='lm')
    d.text((s(sx+36),s(sy+110)),'愛着が強まった',font=F(bold,38),fill=tcol,anchor='lm')
    d.rectangle((s(sx+36),s(sy+150),s(sx+sw-36),s(sy+152)),fill='#E3DED4')
    lines=['・3か月の利用で評価が上がった','・とくに初心者で差が大きい']
    for k,t in enumerate(lines):
        d.text((s(sx+36),s(sy+200+k*52)),t,font=F(reg,28),fill=bcol,anchor='lm')
    d.text((s(sx+36),s(sy+318)),'効果量 d = 0.6',font=F(bold,34),fill=hcol,anchor='lm')
    # 比のラベル
    rb=ratio(bcol,'#FFFFFF'); rh=ratio(hcol,'#FFFFFF')
    ny=sy+sh+46
    for k,(nm,r,c) in enumerate([('箇条書き',rb,bcol),('強調の数字',rh,hcol)]):
        yy=ny+k*50
        d.rounded_rectangle((s(sx+8),s(yy-16),s(sx+40),s(yy+16)),radius=s(6),fill=c,outline='#B9B3A7',width=s(1))
        d.text((s(sx+56),s(yy)),nm,font=F(reg,26),fill=INK,anchor='lm')
        ok=r>=4.5
        d.text((s(sx+sw),s(yy)),fr(r)+('　OK' if ok else '　不足'),font=F(bold,28),fill=ACC if ok else BAD,anchor='rm')
d.text((s(800),s(BH-50)),'「なんとなく見える」で決めず、比を測る。本文は 4.5 : 1 以上',font=F(bold,30),fill=INK,anchor='mm')
img.save('/workspace/design-antenna/images/028.png')
for g in grays: print(g, round(ratio(g,'#FFFFFF'),2))
for c in ['#B0B0B0','#F2C14E','#595959','#B5461F']: print(c, round(ratio(c,'#FFFFFF'),2))
print(img.size)
