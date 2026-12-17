from PIL import Image, ImageDraw, ImageFont
# 第33回 オットー・ノイラートとアイソタイプ（Otto Neurath and Isotype） 図。PILで描画。
# 数値は説明用の架空の例。
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'images/033.png'
S=1.5
BW,BH=1600,1040
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'; PALE='#EEEAE2'
BADBG='#F6DCD4'; ACCBG='#D5EAE3'; GREY='#B9BCC4'; GREY_O='#9A9EA8'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
def R(x0,y0,x1,y1,**k): d.rounded_rectangle((s(x0),s(y0),s(x1),s(y1)),**k)
def T(x,y,t,f,c,a='la'): d.text((s(x),s(y)),t,font=f,fill=c,anchor=a)
def tl(t,f): return d.textlength(t,font=f)/S
def card(x,y,w,h):
    R(x+3,y+5,x+w+3,y+h+5,radius=s(12),fill='#E3DED4')
    R(x,y,x+w,y+h,radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=tl(lab,F(bold,28))
    R(x,y-23,x+tw+40,y+23,radius=s(23),fill=col)
    T(x+20,y,lab,F(bold,28),'white','lm')

def person(cx,base,h,fill):
    """単純な人型。cx=中心x, base=足元y, h=全高。4倍スーパーサンプリングで描く。"""
    SS=4
    pad=4
    bw=int(h*0.62)+pad*2; bh=int(h)+pad*2
    m=Image.new('L',(bw*SS,bh*SS),0); md=ImageDraw.Draw(m)
    def E(x0,y0,x1,y1): md.ellipse(tuple(v*SS for v in (x0+pad,y0+pad,x1+pad,y1+pad)),fill=255)
    def RR(x0,y0,x1,y1,r): md.rounded_rectangle(tuple(v*SS for v in (x0+pad,y0+pad,x1+pad,y1+pad)),radius=r*SS,fill=255)
    c=bw/2-pad
    # 頭
    hr=h*0.115
    E(c-hr,0,c+hr,2*hr)
    # 胴（肩から腰）
    top=h*0.27; sh=h*0.20
    RR(c-sh,top,c+sh,h*0.62,h*0.06)
    # 腕
    aw=h*0.065
    RR(c-sh-aw*1.15,top+h*0.02,c-sh-aw*0.15,h*0.58,aw*0.5)
    RR(c+sh+aw*0.15,top+h*0.02,c+sh+aw*1.15,h*0.58,aw*0.5)
    # 脚
    lw=h*0.085
    RR(c-lw*1.25,h*0.58,c-lw*0.12,h,lw*0.4)
    RR(c+lw*0.12,h*0.58,c+lw*1.25,h,lw*0.4)
    m=m.resize((s(bw),s(bh)),Image.LANCZOS)
    col=Image.new('RGB',m.size,fill)
    img.paste(col,(s(cx-bw/2),s(base-h-pad)),m)

def notes(x0,ny,items,col):
    for k,(h_,t_) in enumerate(items):
        yy=ny+k*92
        d.ellipse((s(x0+44),s(yy+4),s(x0+64),s(yy+24)),fill=col)
        T(x0+80,yy-2,h_,F(bold,30),INK)
        T(x0+80,yy+40,t_,F(reg,25),MUTE)

# 見出し
T(72,44,'アイソタイプ',F(bold,52),INK)
tw=tl('アイソタイプ',F(bold,52))
T(72+tw+24,70,'Isotype ─ 量は「記号の大きさ」ではなく「記号の数」で表す',F(reg,27),MUTE)

L=72; GAP=40; PW=(1600-144-GAP)/2; TY=150; TH=770
# データ（説明用の架空の例）：A校 20人、B校 40人。1記号＝10人。
A,Bn,UNIT=20,40,10

for i in range(2):
    x0=L+i*(PW+GAP); card(x0,TY,PW,TH)
    # 図の枠
    sx0,sy0=x0+36,TY+100; sx1=x0+PW-36; sy1=sy0+440
    R(sx0,sy0,sx1,sy1,radius=s(6),fill='#FBFAF7',outline='#C9C3B8',width=s(2))
    T((sx0+sx1)/2,sy0+26,'自転車で通学する生徒数（例）',F(bold,26),INK,'mm')
    if i==0:
        badge(x0+28,TY+48,'× 記号を大きくして量を示す',BAD)
        base=sy1-96
        cxA=(sx0+sx1)/2-150; cxB=(sx0+sx1)/2+150
        hA=110; hB=hA*2  # 高さ2倍 → 面積は4倍
        person(cxA,base,hA,GREY); person(cxB,base,hB,BAD)
        d.line((s(sx0+40),s(base),s(sx1-40),s(base)),fill=LINE,width=s(2))
        for cx,name,val in [(cxA,'A校',A),(cxB,'B校',Bn)]:
            T(cx,base+18,name,F(bold,28),INK,'ma')
            T(cx,base+54,'%d人'%val,F(reg,26),MUTE,'ma')
        # 高さ2倍の目安線
        for hh,lab in [(hA,'高さ 1'),(hB,'高さ 2')]:
            y=base-hh
            for xx in range(int(cxB+70),int(sx1-60),12):
                d.line((s(xx),s(y),s(xx+6),s(y)),fill=BAD,width=s(2))
            T(sx1-54,y,lab,F(reg,21),BAD,'lm')
        notes(x0,sy1+48,[('高さを2倍にすると、面積は4倍','何倍に見えるかが、高さか面積かで変わる'),
                         ('記号どうしを見比べても数えられない','大きさの違いを量に読み替えにくい')],BAD)
    else:
        badge(x0+28,TY+48,'○ 同じ大きさの記号を並べる',ACC)
        ph=74; step=84
        lx=sx0+44
        for r,(name,val) in enumerate([('A校',A),('B校',Bn)]):
            n=val//UNIT
            base=sy0+140+r*140+ph
            T(lx,base-ph/2,name,F(bold,28),INK,'lm')
            x1=lx+78
            for k in range(n):
                person(x1+ph*0.31+k*step,base,ph,ACC)
            xe=x1+ph*0.31+(n-1)*step+ph*0.31+26
            T(xe,base-ph/2,'%d人'%val,F(reg,26),MUTE,'lm')
        # 凡例
        ly=sy1-40
        R(sx0+36,ly-30,sx0+300,ly+30,radius=s(8),fill=ACCBG)
        person(sx0+70,ly+20,40,ACC)
        T(sx0+100,ly,'＝ %d人'%UNIT,F(bold,26),INK,'lm')
        T(sx1-36,ly,'説明用の架空の数値',F(reg,20),MUTE,'rm')
        notes(x0,sy1+48,[('1記号＝一定量を凡例で示す','記号の数 × 10人 で量が読める'),
                         ('記号の数がそのまま量の比','2個と4個で、B校はA校の2倍と分かる')],ACC)

msg='量は、記号を大きくせず、同じ大きさの記号を並べた数で表す'
T(800,TY+TH+58,msg,F(bold,32),INK,'mm')
img.save(OUT)
print('saved',OUT,img.size)
