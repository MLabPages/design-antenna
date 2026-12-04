from PIL import Image, ImageDraw, ImageFont
# 第20回 ヒックの法則（Hick's Law） 図。PILで描画。
# 左＝悪い例（12個の選択肢を同じ重さで並べる）、右＝良い例（同じ12個を、おすすめ1つ＋見出しつきのまとまりに）。
S=1.5
BW,BH=1600,940
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'
CHIP='#EEF0F3'; CHIPL='#C9CDD4'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'ヒックの法則',font=F(bold,50),fill=INK)
tw=d.textlength('ヒックの法則',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),"Hick's Law ─ 選択肢が多いほど、決めるのに時間がかかる",font=F(reg,26),fill=MUTE)

def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')
def chip(x,y,w,h,lab,z=24,fill=CHIP,outline=CHIPL,col=INK,f=reg):
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(10),fill=fill,outline=outline,width=s(2))
    d.text((s(x+w/2),s(y+h/2)),lab,font=F(f,z),fill=col,anchor='mm')

TW=713; GAP=30; TY=220; TH=660
L=72; R=72+TW+GAP
badge(L,170,'悪い例',BAD); badge(R,170,'良い例',ACC)
d.text((s(L+150),s(170)),'12個を同じ重さで並べる',font=F(reg,26),fill=SUB,anchor='lm')
d.text((s(R+150),s(170)),'おすすめを1つ、残りは見出しでまとめる',font=F(reg,26),fill=SUB,anchor='lm')
card(L,TY,TW,TH); card(R,TY,TW,TH)

items=['論文','学会発表','尺度','データ','授業','教材','ブログ','ニュース','共同研究','CV','写真','連絡先']
# ---- 悪い例：3列×4行、全部同じ見た目
d.text((s(L+48),s(TY+52)),'研究室サイトの入口',font=F(bold,24),fill=MUTE,anchor='lm')
cw,chh,gx,gy=190,72,24,24
x0=L+(TW-(3*cw+2*gx))/2; y0=TY+96
for i,t in enumerate(items):
    c,r=i%3,i//3
    chip(x0+c*(cw+gx),y0+r*(chh+gy),cw,chh,t)
d.text((s(L+TW/2),s(TY+TH-112)),'どれも同じ重さ。1つずつ見比べてしまう',font=F(bold,26),fill=BAD,anchor='mm')
d.text((s(L+TW/2),s(TY+TH-66)),'選択肢が増えるほど、決めるまでが長くなる',font=F(reg,23),fill=SUB,anchor='mm')

# ---- 良い例：同じ12個。おすすめ1つ＋4つのまとまり
d.text((s(R+48),s(TY+52)),'研究室サイトの入口',font=F(bold,24),fill=MUTE,anchor='lm')
px=R+48; pw=TW-96
chip(px,TY+84,pw,80,'論文を読む  →',z=30,fill=ACC,outline=ACC,col='white',f=bold)
groups=[('研究',['学会発表','尺度','データ','共同研究']),('教育',['授業','教材']),('近況',['ブログ','ニュース','写真']),('連絡',['CV','連絡先'])]
gy0=TY+192; rowh=70
for k,(head,its) in enumerate(groups):
    y=gy0+k*rowh
    d.text((s(px),s(y+24)),head,font=F(bold,24),fill=ACC,anchor='lm')
    x=px+82
    for t in its:
        w=d.textlength(t,font=F(reg,23))/S+34
        chip(x,y+2,w,48,t,z=23,fill='white',outline=CHIPL,col=SUB)
        x+=w+12
d.text((s(R+TW/2),s(TY+TH-112)),'まず1つが目に入る。迷ったら見出しで絞る',font=F(bold,26),fill=ACC,anchor='mm')
d.text((s(R+TW/2),s(TY+TH-66)),'数は同じ12個。減らさずに、選びやすくする',font=F(reg,23),fill=SUB,anchor='mm')

img.save('images/020.png',optimize=True)
