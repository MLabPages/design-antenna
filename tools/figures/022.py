from PIL import Image, ImageDraw, ImageFont
# 第22回 代替テキスト（Alt Text） 図。PILで描画。
# 上＝同じグラフに付けた alt の悪い例／良い例、下＝画像の役割ごとの書き方（W3C WAI alt Decision Tree を簡略化）。
S=1.5
BW,BH=1600,1060
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(round(z*S)),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'; CODE='#F1EEE7'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'代替テキスト',font=F(bold,50),fill=INK)
tw=d.textlength('代替テキスト',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Alt Text ─ 図が見えなくても、図の「言いたいこと」が伝わるように',font=F(reg,26),fill=MUTE)

def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')

TW=713; GAP=30; TY=210; TH=600
L=72; R=72+TW+GAP
badge(L,160,'悪い例',BAD); badge(R,160,'良い例',ACC)
d.text((s(L+150),s(160)),'何の画像かだけ',font=F(reg,26),fill=SUB,anchor='lm')
d.text((s(R+150),s(160)),'図の結論を短く',font=F(reg,26),fill=SUB,anchor='lm')
card(L,TY,TW,TH); card(R,TY,TW,TH)

vals=[100,115,140,185,230]; yrs=['2021','2022','2023','2024','2025']
def chart(x):
    x0,x1=x+90,x+TW-70; y0,y1=TY+70,TY+250
    d.text((s(x+48),s(TY+40)),'応援投稿の数',font=F(bold,22),fill=SUB,anchor='lm')
    d.text((s(x+TW-48),s(TY+40)),'例のデータ',font=F(reg,18),fill=MUTE,anchor='rm')
    for v in [0,100,200]:
        yy=y1-(y1-y0)*v/250
        d.line((s(x0),s(yy),s(x1),s(yy)),fill=LINE,width=s(1.5))
        d.text((s(x0-12),s(yy)),str(v),font=F(reg,18),fill=MUTE,anchor='rm')
    pts=[(x0+(x1-x0)*i/4, y1-(y1-y0)*v/250) for i,v in enumerate(vals)]
    d.line([(s(a),s(b)) for a,b in pts],fill=INK,width=s(4),joint='curve')
    for (a,b),yr in zip(pts,yrs):
        d.ellipse((s(a-7),s(b-7),s(a+7),s(b+7)),fill=INK)
        d.text((s(a),s(y1+24)),yr,font=F(reg,18),fill=MUTE,anchor='mm')
    d.line((s(x+48),s(TY+300),s(x+TW-48),s(TY+300)),fill=LINE,width=s(2))
def speaker(x,y,col):
    d.rectangle((s(x),s(y-7),s(x+10),s(y+7)),fill=col)
    d.polygon([(s(x+10),s(y-7)),(s(x+24),s(y-17)),(s(x+24),s(y+17)),(s(x+10),s(y+7))],fill=col)
    for r in (10,18):
        d.arc((s(x+24-r),s(y-r),s(x+24+r),s(y+r)),-45,45,fill=col,width=s(2.5))
def altbox(x,code,col,heard,v1,v2):
    d.rounded_rectangle((s(x+48),s(TY+326),s(x+TW-48),s(TY+382)),radius=s(8),fill=CODE)
    d.text((s(x+62),s(TY+354)),code,font=F(bold,19),fill=col,anchor='lm')
    speaker(x+52,TY+425,col)
    d.text((s(x+112),s(TY+425)),'読み上げで聞こえるのは',font=F(bold,22),fill=MUTE,anchor='lm')
    yy=TY+468
    for ln in heard:
        d.text((s(x+52),s(yy)),ln,font=F(bold,28),fill=INK,anchor='lm'); yy+=42
    d.text((s(x+TW/2),s(TY+TH-40)),v1,font=F(bold,24),fill=col,anchor='mm')
chart(L); chart(R)
altbox(L,'alt="グラフ"',BAD,['「グラフ」'],'何が言いたい図なのか、伝わらない','')
altbox(R,'alt="応援投稿は、5年で2倍以上に増えた（折れ線グラフ）"',ACC,['「応援投稿は、5年で2倍以上に','　増えた（折れ線グラフ）」'],'見えなくても、図の結論が伝わる','')

# 下段：役割ごとの書き方
by=860
d.text((s(72),s(by)),'画像の役割で、書き方を変える',font=F(bold,28),fill=INK,anchor='lm')
d.text((s(72+d.textlength('画像の役割で、書き方を変える',font=F(bold,28))/S+20),s(by+2)),'（W3C「alt 判断ツリー」を簡略化）',font=F(reg,20),fill=MUTE,anchor='lm')
items=[('情報を伝える図','要点を短く'),('ボタン・リンクの画像','働きを書く（例：印刷）'),('飾りだけの画像','alt="" と空にする'),('複雑なグラフ','短い説明＋本文に詳しく')]
cw=(1600-144-3*20)/4
for i,(a,b) in enumerate(items):
    x=72+i*(cw+20); y=by+36
    d.rounded_rectangle((s(x),s(y),s(x+cw),s(y+120)),radius=s(12),fill='white',outline=LINE,width=s(2))
    d.text((s(x+cw/2),s(y+40)),a,font=F(bold,24),fill=SUB,anchor='mm')
    d.text((s(x+cw/2),s(y+84)),b,font=F(bold,24),fill=ACC,anchor='mm')
img.save('images/022.png',optimize=True)
