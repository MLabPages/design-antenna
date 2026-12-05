from PIL import Image, ImageDraw, ImageFont
# 第21回 モジュラースケール（Modular Scale） 図。PILで描画。
# 左＝悪い例（思いつきの大きさ：差が2ずつ）、右＝良い例（1.25倍ずつの表から選ぶ）。
S=1.5
BW,BH=1600,940
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(round(z*S)),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'モジュラースケール',font=F(bold,50),fill=INK)
tw=d.textlength('モジュラースケール',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Modular Scale ─ 文字の大きさを、決まった比率の表から選ぶ',font=F(reg,26),fill=MUTE)

def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')

TW=713; GAP=30; TY=220; TH=660
L=72; R=72+TW+GAP
badge(L,170,'悪い例',BAD); badge(R,170,'良い例',ACC)
d.text((s(L+150),s(170)),'思いつきの大きさ（2ずつ違う）',font=F(reg,26),fill=SUB,anchor='lm')
d.text((s(R+150),s(170)),'1.25倍ずつの表から選ぶ',font=F(reg,26),fill=SUB,anchor='lm')
card(L,TY,TW,TH); card(R,TY,TW,TH)

lines=[('研究の目的',bold,INK),('背景と問い',bold,SUB),('なぜ人は推しを応援し続けるのか',reg,INK),('※ 先行研究の整理は次のスライド',reg,MUTE)]
def slide(x,sizes,col):
    base=[TY+112,TY+170,TY+228,TY+268]
    for (t,f,c),z,b in zip(lines,sizes,base):
        d.text((s(x+48),s(b)),t,font=F(f,z),fill=c,anchor='ls')
        d.text((s(x+TW-48),s(b)),str(z),font=F(bold,20),fill=col,anchor='rs')
    d.line((s(x+48),s(TY+304),s(x+TW-48),s(TY+304)),fill=LINE,width=s(2))
    d.text((s(x+48),s(TY+338)),'使っている大きさ',font=F(bold,22),fill=MUTE,anchor='lm')
def ladder(x,sizes,step,col):
    n=len(sizes); inner=TW-96
    xs=[x+48+inner*(i+0.5)/n for i in range(n)]
    for cx,z in zip(xs,sizes):
        d.text((s(cx),s(TY+440)),'あ',font=F(bold,z),fill=INK,anchor='ms')
        d.text((s(cx),s(TY+478)),str(z),font=F(bold,22),fill=SUB,anchor='mm')
    for i in range(n-1):
        d.text((s((xs[i]+xs[i+1])/2),s(TY+478)),step,font=F(reg,18),fill=col,anchor='mm')

slide(L,[26,24,22,20],BAD); ladder(L,[20,22,24,26],'+2',BAD)
slide(R,[49,31,20,16],ACC); ladder(R,[16,20,25,31,39,49],'×1.25',ACC)
d.text((s(L+TW/2),s(TY+TH-112)),'どれが見出しか、ひと目でわからない',font=F(bold,26),fill=BAD,anchor='mm')
d.text((s(L+TW/2),s(TY+TH-66)),'差が小さすぎて、大きさの役割が伝わらない',font=F(reg,23),fill=SUB,anchor='mm')
d.text((s(R+TW/2),s(TY+TH-112)),'大きさの役割が、ひと目でわかる',font=F(bold,26),fill=ACC,anchor='mm')
d.text((s(R+TW/2),s(TY+TH-66)),'基準20に1.25をかけ・わった表から、必要な段だけ使う',font=F(reg,23),fill=SUB,anchor='mm')
img.save('images/021.png',optimize=True)
