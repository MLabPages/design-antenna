from PIL import Image, ImageDraw, ImageFont
# 第18回 整列（Alignment） 図。PILで描画。
# 左＝悪い例（要素の左端がばらばら）、右＝良い例（左端を1本の線に揃える）。
S=1.5
BW,BH=1600,940
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'
TXT='#2B3040'; BAR='#C9CED6'; FIG='#E6E9EE'; FIGL='#8A93A3'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'整列',font=F(bold,50),fill=INK)
tw=d.textlength('整列',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Alignment ─ ページ上のものは、すべて何かと揃える（R. ウィリアムズ）',font=F(reg,26),fill=MUTE)

def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')
def dash(x,y0,y1,col):
    y=y0
    while y<y1:
        d.line((s(x),s(y),s(x),s(min(y+10,y1))),fill=col,width=s(3)); y+=18
def bar(x,y,w,h=12,c=BAR): d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(6),fill=c)

TW=713; GAP=30; TY=220; TH=660
L=72; R=72+TW+GAP
badge(L,170,'悪い例',BAD); badge(R,170,'良い例',ACC)
d.text((L+s(0)+s(150)*0+s(170)/S*0+s(0),0),'',font=F(reg,10))
d.text((s(L+150),s(170)),'空いている所に置いただけ',font=F(reg,26),fill=SUB,anchor='lm')
d.text((s(R+150),s(170)),'1本の線に左端を揃えた',font=F(reg,26),fill=SUB,anchor='lm')
card(L,TY,TW,TH); card(R,TY,TW,TH)

# スライド枠（16:9）
def frame(x):
    sx=x+40; sy=TY+40; sw=TW-80; sh=sw*9/16
    d.rounded_rectangle((s(sx),s(sy),s(sx+sw),s(sy+sh)),radius=s(8),fill='white',outline='#B9BEC8',width=s(2))
    return sx,sy,sw,sh
def figbox(x,y,w,h):
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(6),fill=FIG)
    bw=w/7
    for i,v in enumerate([0.45,0.7,0.55]):
        bx=x+bw*(1+2*i); bh=(h-30)*v
        d.rectangle((s(bx),s(y+h-14-bh),s(bx+bw),s(y+h-14)),fill=FIGL)

# ---- 悪い例
sx,sy,sw,sh=frame(L)
b1=sx+58
tl=sx+sw/2-d.textlength('調査の概要',font=F(bold,30))/S/2
fx=sx+sw-222
cap='図1　回答の分布'; cl=fx+180-d.textlength(cap,font=F(reg,18))/S
e=[tl,b1,fx,cl,sx+110]
for x in e: dash(x-3,sy-12,sy+sh+12,'#E9A898')
d.rounded_rectangle((s(sx),s(sy),s(sx+sw),s(sy+sh)),radius=s(8),outline='#B9BEC8',width=s(2))
d.text((s(sx+sw/2),s(sy+40)),'調査の概要',font=F(bold,30),fill=TXT,anchor='mm')
for k,(dx,w) in enumerate([(0,190),(0,150),(0,170)]):
    yy=sy+92+k*34; d.ellipse((s(b1),s(yy),s(b1+10),s(yy+10)),fill=TXT); bar(b1+22,yy-1,w)
figbox(fx,sy+118,180,128)        # 図だけ少し下にずれている
d.text((s(fx+180),s(sy+268)),'図1　回答の分布',font=F(reg,18),fill=MUTE,anchor='rm')   # 右揃え
bar(sx+110,sy+sh-50,200,10,'#DDE0E5')   # 出典だけ別の位置
d.text((s(sx+110),s(sy+sh-30)),'出典',font=F(reg,15),fill=MUTE,anchor='lm')
d.text((s(L+TW/2),s(sy+sh+60)),'左端が 5 か所、見出しは中央、図の説明は右',font=F(bold,26),fill=BAD,anchor='mm')
d.text((s(L+TW/2),s(sy+sh+102)),'目がどこから読めばよいか迷う',font=F(reg,23),fill=SUB,anchor='mm')
d.text((s(L+TW/2),s(TY+TH-44)),'「散らかった台所」の状態',font=F(reg,23),fill=MUTE,anchor='mm')

# ---- 良い例
sx,sy,sw,sh=frame(R)
g=sx+46
fx=sx+sw-226; ft=sy+86
for x in (g,fx): dash(x-3,sy-12,sy+sh+12,'#9CCBBE')
d.rounded_rectangle((s(sx),s(sy),s(sx+sw),s(sy+sh)),radius=s(8),outline='#B9BEC8',width=s(2))
d.text((s(g),s(sy+40)),'調査の概要',font=F(bold,30),fill=TXT,anchor='lm')
for k,w in enumerate([190,150,170]):
    yy=sy+92+k*34; d.ellipse((s(g),s(yy),s(g+10),s(yy+10)),fill=TXT); bar(g+22,yy-1,w)
figbox(fx,ft,180,128)                                         # 図の上端＝本文1行目
d.text((s(fx),s(ft+150)),'図1　回答の分布',font=F(reg,18),fill=MUTE,anchor='lm')   # 図の左端に揃える
bar(g,sy+sh-50,200,10,'#DDE0E5')
d.text((s(g),s(sy+sh-30)),'出典',font=F(reg,15),fill=MUTE,anchor='lm')
d.text((s(R+TW/2),s(sy+sh+60)),'左端は 1 本の線（図は図の線）',font=F(bold,26),fill=ACC,anchor='mm')
d.text((s(R+TW/2),s(sy+sh+102)),'見えない線が、まとまりと読む順を示す',font=F(reg,23),fill=SUB,anchor='mm')
d.text((s(R+TW/2),s(TY+TH-44)),'置く前に「どの端に揃えるか」を決める',font=F(reg,23),fill=ACC,anchor='mm')

img.save('images/018.png',optimize=True)
