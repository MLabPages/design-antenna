from PIL import Image, ImageDraw, ImageFont
# 第24回 フォン・レストルフ効果（孤立効果） 図。PILで描画。
# 上段＝似たものの中で1つだけ違うものが目立つデモ、下段＝スライドの悪い例・良い例（架空の例）。
S=1.5
BW,BH=1600,1090
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'
TXT='#2B3040'; GREY='#B7BCC5'; HL='#E07A2F'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
d.text((s(72),s(44)),'フォン・レストルフ効果',font=F(bold,50),fill=INK)
tw=d.textlength('フォン・レストルフ効果',font=F(bold,50))
d.text((s(72)+tw+s(24),s(68)),'Von Restorff Effect ─ 似たものの中で、1つだけ違うものが残る',font=F(reg,26),fill=MUTE)
def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')
    return x+tw+40
TW=713; GAP=30; L=72; R=72+TW+GAP
# ---------- 上段
TY1=140; TH1=250
card(L,TY1,TW,TH1); card(R,TY1,TW,TH1)
d.text((s(L+36),s(TY1+40)),'全部ちがう',font=F(bold,28),fill=INK,anchor='lm')
d.text((s(R+36),s(TY1+40)),'1つだけちがう',font=F(bold,28),fill=INK,anchor='lm')
n=9; r=20; step=66; span=step*(n-1)
yd=TY1+112
MIX=['#D94F4F','#3B7DD8','#E3A62F','#3FA36B','#8B5BD1','#E07A2F','#2BA3B5','#D457A0','#6B8E23']
for i in range(n):
    cx=L+(TW-span)/2+i*step
    d.ellipse((s(cx-r),s(yd-r),s(cx+r),s(yd+r)),fill=MIX[i])
for i in range(n):
    cx=R+(TW-span)/2+i*step
    col=HL if i==5 else GREY
    d.ellipse((s(cx-r),s(yd-r),s(cx+r),s(yd+r)),fill=col)
d.text((s(L+TW/2),s(TY1+186)),'どれも目立とうとして、どれも残らない',font=F(reg,25),fill=SUB,anchor='mm')
d.text((s(R+TW/2),s(TY1+186)),'違う1つに目が行き、記憶にも残る',font=F(bold,25),fill=ACC,anchor='mm')
# ---------- 下段：スライド
TY=470; TH=560
e1=badge(L,TY-30,'悪い例',BAD); e2=badge(R,TY-30,'良い例',ACC)
d.text((s(e1+18),s(TY-30)),'強調を全部に付けた',font=F(reg,25),fill=SUB,anchor='lm')
d.text((s(e2+18),s(TY-30)),'強調は1か所だけ',font=F(reg,25),fill=SUB,anchor='lm')
TY+=10
card(L,TY,TW,TH); card(R,TY,TW,TH)
def frame(x):
    sx=x+40; sy=TY+36; sw=TW-80; sh=sw*9/16
    d.rounded_rectangle((s(sx),s(sy),s(sx+sw),s(sy+sh)),radius=s(8),fill='white',outline='#B9BEC8',width=s(2))
    return sx,sy,sw,sh
V=[.45,.55,.92,.5,.4]; LAB=['A','B','C','D','E']
def slide(x,good):
    sx,sy,sw,sh=frame(x)
    if good:
        d.text((s(sx+28),s(sy+34)),'条件Cで、反応がいちばん高い',font=F(bold,25),fill=TXT,anchor='lm')
    else:
        d.text((s(sx+28),s(sy+34)),'【重要】',font=F(bold,25),fill='#D94F4F',anchor='lm')
        t=d.textlength('【重要】',font=F(bold,25))/S
        d.text((s(sx+28+t),s(sy+34)),'条件別の結果！！',font=F(bold,25),fill='#3B7DD8',anchor='lm')
    bx0=sx+70; base=sy+sh-48; top=sy+80; bw=58; bstep=(sw-140)/5
    d.line((s(sx+50),s(base),s(sx+sw-40),s(base)),fill='#9AA1AD',width=s(2))
    for i,v in enumerate(V):
        bx=bx0+i*bstep; bh=(base-top)*v
        col=(HL if i==2 else GREY) if good else MIX[i]
        if not good and i in (0,3):
            d.rectangle((s(bx-4),s(base-bh-4),s(bx+bw+4),s(base)),fill='#1F2430')
        d.rectangle((s(bx),s(base-bh),s(bx+bw),s(base)),fill=col)
        d.text((s(bx+bw/2),s(base+22)),LAB[i],font=F(bold if (good and i==2) else reg,20),fill=TXT,anchor='mm')
    if good:
        bx=bx0+2*bstep
        d.text((s(bx+bw+14),s(base-(base-top)*V[2]+14)),'条件C',font=F(bold,22),fill=HL,anchor='lm')
    else:
        d.text((s(sx+sw-36),s(top+6)),'注目！',font=F(bold,22),fill='#E3A62F',anchor='rm')
        d.text((s(sx+sw-36),s(top+40)),'必見',font=F(bold,22),fill='#D457A0',anchor='rm')
    return sx,sy,sw,sh
sx,sy,sw,sh=slide(L,False)
d.text((s(L+TW/2),s(sy+sh+52)),'色も太字も「注目！」も、競い合う',font=F(bold,26),fill=BAD,anchor='mm')
d.text((s(L+TW/2),s(sy+sh+94)),'どこを見ればいいか、決まらない',font=F(reg,23),fill=SUB,anchor='mm')
sx,sy,sw,sh=slide(R,True)
d.text((s(R+TW/2),s(sy+sh+52)),'ほかをグレーにして、1本だけ色を付ける',font=F(bold,26),fill=ACC,anchor='mm')
d.text((s(R+TW/2),s(sy+sh+94)),'見出しの文と、色の付いた棒が一致する',font=F(reg,23),fill=SUB,anchor='mm')
d.text((s(BW-72),s(BH-14)),'※ グラフは説明用の架空の例',font=F(reg,18),fill=MUTE,anchor='rb')
img.save('images/024.png',optimize=True)
