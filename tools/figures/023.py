from PIL import Image, ImageDraw, ImageFont
# 第23回 共通領域（Common Region） 図。PILで描画。
# 上段＝Palmer (1992) 型のデモ（近接だけ／枠が近接に勝つ）、下段＝スライドの悪い例・良い例。
S=1.5
BW,BH=1600,1060
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'
TXT='#2B3040'; REG='#E7F1EE'; REGL='#9CCBBE'; FIG='#E6E9EE'; FIGL='#8A93A3'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'共通領域',font=F(bold,50),fill=INK)
tw=d.textlength('共通領域',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Common Region ─ 同じ枠・同じ背景の中にあるものは、ひと組に見える',font=F(reg,26),fill=MUTE)

def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')
    return x+tw+40

TW=713; GAP=30; L=72; R=72+TW+GAP
# ---------- 上段：ドットのデモ
TY1=140; TH1=250
card(L,TY1,TW,TH1); card(R,TY1,TW,TH1)
def dots(x0,y,xs,r=13):
    for xx in xs: d.ellipse((s(x0+xx-r),s(y-r),s(x0+xx+r),s(y+r)),fill=TXT)
# 近い2つずつ（間隔 54 と 120）
xs=[]; x=0
for i in range(4):
    xs+= [x, x+64]; x+=64+110
span=xs[-1]
x0L=L+(TW-span)/2; x0R=R+(TW-span)/2; yd=TY1+108
d.text((s(L+36),s(TY1+40)),'近接だけ',font=F(bold,28),fill=INK,anchor='lm')
d.text((s(R+36),s(TY1+40)),'枠を足すと',font=F(bold,28),fill=INK,anchor='lm')
dots(x0L,yd,xs)
# 右：離れた2つ（i番目の右と次の左）を枠で囲む＋両端
for a,b in [(1,2),(3,4),(5,6)]:
    xa=x0R+xs[a]-25; xb=x0R+xs[b]+25
    d.rounded_rectangle((s(xa),s(yd-30),s(xb),s(yd+30)),radius=s(30),fill=REG,outline=REGL,width=s(3))
dots(x0R,yd,xs)
d.text((s(L+TW/2),s(TY1+176)),'近い2つが、ひと組に見える',font=F(reg,25),fill=SUB,anchor='mm')
d.text((s(R+TW/2),s(TY1+176)),'離れていても、同じ枠の2つが組に見える',font=F(bold,25),fill=ACC,anchor='mm')
d.text((s(R+TW/2),s(TY1+218)),'並べ方は Palmer (1992) の図2C に倣った例',font=F(reg,19),fill=MUTE,anchor='mm')

# ---------- 下段：スライド
TY=470; TH=560
e1=badge(L,TY-30+0,'悪い例',BAD); e2=badge(R,TY-30,'良い例',ACC)
d.text((s(e1+18),s(TY-30)),'図と説明を、等間隔に並べただけ',font=F(reg,25),fill=SUB,anchor='lm')
d.text((s(e2+18),s(TY-30)),'図と説明を、薄い背景でひと組に',font=F(reg,25),fill=SUB,anchor='lm')
TY+=10
card(L,TY,TW,TH); card(R,TY,TW,TH)
def frame(x):
    sx=x+40; sy=TY+36; sw=TW-80; sh=sw*9/16
    d.rounded_rectangle((s(sx),s(sy),s(sx+sw),s(sy+sh)),radius=s(8),fill='white',outline='#B9BEC8',width=s(2))
    return sx,sy,sw,sh
def chart(x,y,w,h,vals):
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(6),fill=FIG)
    bw=w/7
    for i,v in enumerate(vals):
        bx=x+bw*(1+2*i); bh=(h-22)*v
        d.rectangle((s(bx),s(y+h-10-bh),s(bx+bw),s(y+h-10)),fill=FIGL)
V=[[.4,.7,.55],[.6,.45,.8],[.3,.5,.9],[.75,.6,.4],[.5,.85,.65],[.65,.35,.5]]
CAPS=['条件A','条件B','条件C','条件D','条件E','条件F']
def slide(x,good):
    sx,sy,sw,sh=frame(x)
    d.text((s(sx+28),s(sy+30)),'6つの条件の結果',font=F(bold,24),fill=TXT,anchor='lm')
    cw=170; gx=(sw-56-3*cw)/2
    for k in range(6):
        r,c=divmod(k,3)
        cx=sx+28+c*(cw+gx)
        if good:
            top=sy+60+r*144
            d.rounded_rectangle((s(cx-8),s(top),s(cx+cw+8),s(top+132)),radius=s(8),fill='#EEF2F1')
            chart(cx+8,top+10,cw-16,76,V[k])
            d.text((s(cx+cw/2),s(top+110)),CAPS[k],font=F(reg,20),fill=TXT,anchor='mm')
        else:
            top=sy+62+r*144
            chart(cx,top,cw,84,V[k])
            d.text((s(cx+cw/2),s(top+84+36)),CAPS[k],font=F(reg,20),fill=TXT,anchor='mm')
    return sx,sy,sw,sh
sx,sy,sw,sh=slide(L,False)
d.text((s(L+TW/2),s(sy+sh+52)),'「条件A」は、上の図？ 下の図？',font=F(bold,26),fill=BAD,anchor='mm')
d.text((s(L+TW/2),s(sy+sh+94)),'説明が上下の図の真ん中にあり、組が決まらない',font=F(reg,23),fill=SUB,anchor='mm')
sx,sy,sw,sh=slide(R,True)
d.text((s(R+TW/2),s(sy+sh+52)),'背景を共有する図と説明が、ひと組',font=F(bold,26),fill=ACC,anchor='mm')
d.text((s(R+TW/2),s(sy+sh+94)),'太い枠線より、ごく薄い背景色で十分',font=F(reg,23),fill=SUB,anchor='mm')
img.save('images/023.png',optimize=True)
