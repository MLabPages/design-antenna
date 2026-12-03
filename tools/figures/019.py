from PIL import Image, ImageDraw, ImageFont
# 第19回 直接ラベル（Direct Labeling） 図。PILで描画。
# 左＝悪い例（凡例を離れた所に置く）、右＝良い例（線の終わりに同じ色で名前を書く）。データは説明用の架空の値。
S=1.5
BW,BH=1600,940
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'
GRID='#E6E8EC'; AX='#9AA0A8'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'直接ラベル',font=F(bold,50),fill=INK)
tw=d.textlength('直接ラベル',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Direct Labeling ─ 凡例をやめて、線のそばに名前を書く',font=F(reg,26),fill=MUTE)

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
d.text((s(L+150),s(170)),'凡例を離れた所に置く',font=F(reg,26),fill=SUB,anchor='lm')
d.text((s(R+150),s(170)),'線の終わりに名前を書く',font=F(reg,26),fill=SUB,anchor='lm')
card(L,TY,TW,TH); card(R,TY,TW,TH)

# 架空データ（4群×6時点）。線の色はOkabe–Ito系、文字は同じ色相の濃い色。
series=[('1年生',[38,45,52,60,66,72],'#0072B2','#00507E'),
        ('2年生',[42,46,49,53,56,58],'#E69F00','#9A6A00'),
        ('3年生',[35,37,40,41,43,44],'#009E73','#006E50'),
        ('4年生',[30,31,30,32,31,33],'#CC79A7','#9B4F7C')]
def chart(x0,legend):
    cx=x0+70; cy=TY+60; cw=(TW-70-40-(150 if not legend else 40)); ch=380
    if legend: cw=TW-70-60
    # 目盛り
    for v in (20,40,60,80):
        y=cy+ch-(v-20)/60*ch
        d.line((s(cx),s(y),s(cx+cw),s(y)),fill=GRID,width=s(2))
        d.text((s(cx-14),s(y)),str(v),font=F(reg,18),fill=MUTE,anchor='rm')
    d.line((s(cx),s(cy+ch),s(cx+cw),s(cy+ch)),fill=AX,width=s(2))
    for i in range(6):
        x=cx+i*cw/5
        d.text((s(x),s(cy+ch+22)),f'{i+1}月',font=F(reg,18),fill=MUTE,anchor='mm')
    d.text((s(cx-50),s(cy-30)),'回答率（%）',font=F(reg,18),fill=MUTE,anchor='lm')
    ends=[]
    for name,vals,c,dk in series:
        pts=[(s(cx+i*cw/5),s(cy+ch-(v-20)/60*ch)) for i,v in enumerate(vals)]
        d.line(pts,fill=c,width=s(5),joint='curve')
        r=s(6); px,py=pts[-1]; d.ellipse((px-r,py-r,px+r,py+r),fill=c)
        ends.append((name,pts[-1],dk,c))
    return cx,cy,cw,ch,ends

# ---- 悪い例：凡例はグラフの下、順番も線の並びと違う
cx,cy,cw,ch,ends=chart(L,True)
ly=cy+ch+66
lx=L+70
order=[3,1,0,2]  # 線の上下と合わない順
for k,j in enumerate(order):
    name,_,dk,c=ends[j]
    xx=lx+k*140
    d.line((s(xx),s(ly),s(xx+34),s(ly)),fill=c,width=s(5))
    d.text((s(xx+44),s(ly)),name,font=F(reg,20),fill=SUB,anchor='lm')
d.text((s(L+TW/2),s(TY+TH-112)),'色 → 凡例 → 線 と、目が往復する',font=F(bold,26),fill=BAD,anchor='mm')
d.text((s(L+TW/2),s(TY+TH-66)),'凡例の順も、線の上下と合っていない',font=F(reg,23),fill=SUB,anchor='mm')

# ---- 良い例：線の右端に、同じ色相の濃い色で名前
cx,cy,cw,ch,ends=chart(R,False)
for name,(px,py),dk,c in ends:
    d.text((px+s(16),py),name,font=F(bold,22),fill=dk,anchor='lm')
d.text((s(R+TW/2),s(TY+TH-112)),'名前は線の終わりに、線と同じ色で',font=F(bold,26),fill=ACC,anchor='mm')
d.text((s(R+TW/2),s(TY+TH-66)),'読む順＝線の上下。凡例はいらない',font=F(reg,23),fill=SUB,anchor='mm')

img.save('images/019.png',optimize=True)
