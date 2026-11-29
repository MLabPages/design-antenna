from PIL import Image, ImageDraw, ImageFont
import random
# 第15回 プレアテンティブ属性（Preattentive Attributes） 図。PILで描画。配色は Okabe–Ito を使用
S=1.5
BW,BH=1600,1110
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; BAD='#C8553D'; GOOD='#2E7D6B'; LINE='#D9D4CA'
OI=['#E69F00','#56B4E9','#009E73','#F0E442','#0072B2','#CC79A7']
ACC='#D55E00'; GRAY='#C9CDD3'; DGRAY='#8A9099'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img,'RGBA')
d.text((s(72),s(44)),'プレアテンティブ属性',font=F(bold,50),fill=INK)
tw=d.textlength('プレアテンティブ属性',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Preattentive Attributes ─ 違いが1つだけなら、ひと目で見つかる',font=F(reg,26),fill=MUTE)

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

TW=713; GAP=30
badge(72+20,176,False,'違いが形だけ／全部が目立つ','')
badge(72+TW+GAP+20,176,True,'違いを1つだけ','色で1か所を強調')

# ---- 上段：「5」はいくつ？
random.seed(15)
ROWS,COLS=4,12
digits=[[random.choice('012346789') for _ in range(COLS)] for _ in range(ROWS)]
fives=[(0,3),(1,8),(2,1),(2,10),(3,5),(0,10)]
for r,c in fives: digits[r][c]='5'
TY=226; TH=320
for k in range(2):
    good=(k==1); x=72+k*(TW+GAP)
    card(x,TY,TW,TH,outline=(GOOD if good else LINE),width=(3 if good else 2))
    d.text((s(x+32),s(TY+40)),'「5」はいくつ？',font=F(bold,26),fill=SUB,anchor='lm')
    f=F(bold,40); cw=(TW-96)/COLS; top=TY+80; rh=45
    for r in range(ROWS):
        for c in range(COLS):
            ch=digits[r][c]
            col=(ACC if (good and ch=='5') else INK)
            d.text((s(x+48+cw*(c+0.5)),s(top+rh*(r+0.5))),ch,font=f,fill=col,anchor='mm')
    note=('形の違いだけ。1つずつ数えるしかない' if not good else '5だけ色を変えると、すぐ数えられる')
    d.text((s(x+TW/2),s(TY+TH-34)),note,font=F(reg,23),fill=(GOOD if good else BAD),anchor='mm')

# ---- 下段：棒グラフ（例）
BY=TY+TH+36; BHh=H/S-BY-60
vals=[0.52,0.66,0.45,0.94,0.58,0.40]
labs=['A','B','C','D','E','F']
for k in range(2):
    good=(k==1); x=72+k*(TW+GAP)
    card(x,BY,TW,BHh,outline=(GOOD if good else LINE),width=(3 if good else 2))
    d.text((s(x+32),s(BY+40)),'棒グラフ（例）',font=F(bold,26),fill=SUB,anchor='lm')
    base=BY+BHh-104; topy=BY+92; n=len(vals)
    pl=x+60; pr=x+TW-60; bw=(pr-pl)/n*0.6
    d.line((s(pl-10),s(base),s(pr+10),s(base)),fill=DGRAY,width=s(2))
    for i,v in enumerate(vals):
        cx=pl+(pr-pl)/n*(i+0.5); y=base-(base-topy-40)*v
        if good: col=ACC if i==3 else GRAY
        else: col=OI[i]
        d.rectangle((s(cx-bw/2),s(y),s(cx+bw/2),s(base)),fill=col)
        d.text((s(cx),s(base+22)),labs[i],font=F(reg,22),fill=SUB,anchor='mm')
        if good and i==3:
            d.text((s(cx),s(y-22)),'ここを見て',font=F(bold,24),fill=ACC,anchor='mm')
    note=('6色すべてが目立ち、どこを見ればよいか分からない' if not good else '灰色＋1色。言いたい1本に目が行く')
    d.line((s(x+28),s(BY+BHh-62),s(x+TW-28),s(BY+BHh-62)),fill='#EEF0F2',width=s(1))
    d.text((s(x+TW/2),s(BY+BHh-32)),note,font=F(reg,24),fill=(GOOD if good else BAD),anchor='mm')

img=img.resize((BW,BH),Image.LANCZOS)
img.save('images/015.png',optimize=True)
