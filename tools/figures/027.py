from PIL import Image, ImageDraw, ImageFont
# 第27回 閉合（Closure） 図。PILで描画。
# 上段＝欠けていても全体が見える（閉合の基本）、下段＝横に並ぶ一覧の悪い例・良い例。内容は説明用の架空のもの。
S=1.5
BW,BH=1600,1300
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; SUB='#4A4F59'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'
NAVY='#2F4A7A'; GHOST='#E6E1D6'; SOFT='#F1EEE7'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)

def card(x,y,w,h):
    d.rounded_rectangle((s(x)+s(3),s(y)+s(5),s(x+w)+s(3),s(y+h)+s(5)),radius=s(12),fill='#E3DED4')
    d.rounded_rectangle((s(x),s(y),s(x+w),s(y+h)),radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    d.rounded_rectangle((s(x),s(y-22),s(x+tw+40),s(y+22)),radius=s(22),fill=col)
    d.text((s(x+20),s(y)),lab,font=F(bold,28),fill='white',anchor='lm')

# 見出し
d.text((s(72),s(44)),'閉合',font=F(bold,52),fill=INK)
tw=d.textlength('閉合',font=F(bold,52))
d.text((s(72)+tw+s(24),s(70)),'Closure ─ 欠けていても、頭の中で補って「全体」が見える',font=F(reg,27),fill=MUTE)

CW=1600-144; L=72
# ---------- 上段：閉合の基本
TY=136; TH=440
card(L,TY,CW,TH)
d.text((s(L+36),s(TY+44)),'線が途切れていても、円や四角として見える',font=F(bold,30),fill=INK,anchor='lm')

def dashed_circle(cx,cy,r,col,w,gaps):
    # gaps: [(start,end)] 度。PIL は3時方向が0度、時計回り
    segs=[]; a=0
    cuts=sorted(gaps)
    pts=[0]
    for g0,g1 in cuts: pts += [g0,g1]
    pts.append(360)
    for i in range(0,len(pts),2):
        a0,a1=pts[i],pts[i+1]
        if a1>a0:
            d.arc((s(cx-r),s(cy-r),s(cx+r),s(cy+r)),a0,a1,fill=col,width=s(w))

cy=TY+215; R=92
xs=[L+250, L+700, L+1150]
# 1 完全な円
d.ellipse((s(xs[0]-R),s(cy-R),s(xs[0]+R),s(cy+R)),outline=NAVY,width=s(14))
# 2 4か所が欠けた円
dashed_circle(xs[1],cy,R,NAVY,14,[(20,70),(110,160),(200,250),(290,340)])
# 3 4隅だけの四角（角括弧）
half=R+4; arm=46; x0,y0,x1,y1=xs[2]-half,cy-half,xs[2]+half,cy+half
W2=s(14)
for (cx_,cy_,dx,dy) in [(x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)]:
    d.line((s(cx_),s(cy_),s(cx_+dx*arm),s(cy_)),fill=NAVY,width=W2)
    d.line((s(cx_),s(cy_),s(cx_),s(cy_+dy*arm)),fill=NAVY,width=W2)
    # 端を丸める
    for (ex,ey) in [(cx_,cy_),(cx_+dx*arm,cy_),(cx_,cy_+dy*arm)]:
        d.ellipse((s(ex)-W2//2,s(ey)-W2//2,s(ex)+W2//2,s(ey)+W2//2),fill=NAVY)
labels=['すべて描いた円','4か所が欠けた円','4つの角だけの四角']
subs=['','それでも「円」に見える','それでも「四角」に見える']
for x,lab,sub in zip(xs,labels,subs):
    d.text((s(x),s(cy+R+52)),lab,font=F(bold,27),fill=INK,anchor='mm')
    if sub: d.text((s(x),s(cy+R+92)),sub,font=F(reg,24),fill=ACC,anchor='mm')

# ---------- 下段：悪い例・良い例
BY=TY+TH+36; BH2=BH-BY-96
GAP=32; PW=(CW-GAP)//2
card(L,BY,PW,BH2)
card(L+PW+GAP,BY,PW,BH2)
badge(L+32,BY+46,'悪い例：最後まで収まっている',BAD)
badge(L+PW+GAP+32,BY+46,'良い例：次の1枚を途中まで見せる',ACC)

def phone_list(px,py,pw,ph,good):
    # スマホ画面。横スクロールの「最近の論文」一覧
    d.rounded_rectangle((s(px),s(py),s(px+pw),s(py+ph)),radius=s(26),fill='#FFFFFF',outline='#B9B3A7',width=s(3))
    d.rounded_rectangle((s(px+pw/2-40),s(py+14),s(px+pw/2+40),s(py+22)),radius=s(4),fill='#D9D4CA')
    d.text((s(px+28),s(py+58)),'最近の論文',font=F(bold,26),fill=INK,anchor='lm')
    # クリップ用に別レイヤー
    top=py+92; ch=190
    layer=Image.new('RGB',(s(pw-6),s(ch+20)),'white'); ld=ImageDraw.Draw(layer)
    titles=['知覚と行動','ブランド経験','デザイン思考','体験の測定']
    cols=['#DCE6F2','#F6E3D3','#DDEBE6','#E9E2F2']
    gap=18
    if good:
        cw=215; x=26
    else:
        # 3枚が画面の内側にぴったり収まる幅
        cw=(pw-6-26*2-gap*2)/3; x=26
    n=0
    while (n < 3) if not good else (x < pw):
        idx=n%4
        ld.rounded_rectangle((s(x),s(8),s(x+cw),s(8+ch)),radius=s(12),fill=cols[idx],outline='#CFC9BD',width=s(2))
        # 図の代わりの図形
        ld.rounded_rectangle((s(x+16),s(24),s(x+cw-16),s(104)),radius=s(8),fill='white')
        for k in range(3):
            bh_=[28,48,38][k]
            bx=x+34+k*40
            ld.rectangle((s(bx),s(94-bh_),s(bx+24),s(94)),fill=['#8FA6C9','#E0A36B','#7FB3A3'][k])
        ld.text((s(x+16),s(132)),titles[idx],font=F(bold,23 if not good else 24),fill=INK,anchor='lm')
        ld.text((s(x+16),s(166)),'2026',font=F(reg,20),fill=MUTE,anchor='lm')
        x+=cw+gap; n+=1
    # 画面の内側（左右3px）にだけ貼る
    img.paste(layer,(s(px+3),s(top)))
    # 角丸の外にはみ出さないよう、左右の枠を描き直す
    d.line((s(px),s(py+30),s(px),s(py+ph-30)),fill='#B9B3A7',width=s(3))
    d.line((s(px+pw),s(py+30),s(px+pw),s(py+ph-30)),fill='#B9B3A7',width=s(3))
    return top,ch,n

PW_IN=PW-96
for i,good in enumerate([False,True]):
    px=L+48+i*(PW+GAP); py=BY+92
    ph=BH2-92-120
    top,ch,n=phone_list(px,py,PW_IN,ph,good)
    # 下の注記
    ny=py+ph+44
    if good:
        d.text((s(px+PW_IN/2),s(ny)),'右端で途中まで見えたカードが',font=F(bold,26),fill=ACC,anchor='mm')
        d.text((s(px+PW_IN/2),s(ny+40)),'「横に続きがある」と伝える',font=F(bold,26),fill=ACC,anchor='mm')
    else:
        d.text((s(px+PW_IN/2),s(ny)),'きれいに収まって見えるので、',font=F(bold,26),fill=BAD,anchor='mm')
        d.text((s(px+PW_IN/2),s(ny+40)),'続きがあることに気づきにくい',font=F(bold,26),fill=BAD,anchor='mm')

# まとめ
d.text((s(800),s(BH-46)),'足りない部分は、読み手の頭が補ってくれる。切れ端は「続きがある」合図にもなる',font=F(bold,28),fill=INK,anchor='mm')
img.save('/workspace/design-antenna/images/027.png')
print(img.size)
