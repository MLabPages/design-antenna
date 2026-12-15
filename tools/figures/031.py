from PIL import Image, ImageDraw, ImageFont
# 第31回 ヤコブの法則（Jakob's Law） 図。PILで描画。
# 画面は説明用の架空の研究室サイト。
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'images/031.png'
S=1.5
BW,BH=1600,1000
W,H=int(BW*S),int(BH*S)
reg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,z): return ImageFont.truetype(p,int(z*S),index=0)
def s(v): return int(round(v*S))
BG='#F4F1EA'; INK='#1F2430'; MUTE='#6B6F78'; LINE='#D9D4CA'; ACC='#2E7D6B'; BAD='#C8553D'; GRAY='#DCD7CE'; LINK='#1F5FBF'; PALE='#EEEAE2'
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
def R(x0,y0,x1,y1,**k): d.rounded_rectangle((s(x0),s(y0),s(x1),s(y1)),**k)
def T(x,y,t,f,c,a='la'): d.text((s(x),s(y)),t,font=f,fill=c,anchor=a)
def card(x,y,w,h):
    R(x+3,y+5,x+w+3,y+h+5,radius=s(12),fill='#E3DED4')
    R(x,y,x+w,y+h,radius=s(12),fill='white',outline=LINE,width=s(2))
def badge(x,y,lab,col):
    tw=d.textlength(lab,font=F(bold,28))/S
    R(x,y-23,x+tw+40,y+23,radius=s(23),fill=col)
    T(x+20,y,lab,F(bold,28),'white','lm')
T(72,44,'ヤコブの法則',F(bold,52),INK)
tw=d.textlength('ヤコブの法則',font=F(bold,52))/S
T(72+tw+24,70,"Jakob's Law ─ 人は「よそで覚えた型」で使う",F(reg,27),MUTE)
L=72; GAP=40; PW=(1600-144-GAP)/2; TY=150; TH=790
for i,(lab,col) in enumerate([('× 独自の配置',BAD),('○ 見慣れた配置',ACC)]):
    x0=L+i*(PW+GAP); card(x0,TY,PW,TH); badge(x0+28,TY+48,lab,col)
    # browser frame
    bx0,by0,bx1,by1=x0+36,TY+100,x0+PW-36,TY+560
    R(bx0,by0,bx1,by1,radius=s(10),fill='white',outline='#C9C3B8',width=s(2))
    d.rectangle((s(bx0+2),s(by0+2),s(bx1-2),s(by0+40)),fill=PALE)
    for k,cc in enumerate(['#E0A39A','#E3C98F','#A9CFA0']):
        cx=bx0+26+k*24; d.ellipse((s(cx-7),s(by0+21-7),s(cx+7),s(by0+21+7)),fill=cc)
    R(bx0+110,by0+11,bx1-24,by0+31,radius=s(10),fill='white')
    hy=by0+90  # header center line
    d.line((s(bx0+2),s(by0+130),s(bx1-2),s(by0+130)),fill=LINE,width=s(2))
    def logo(cx,cy,anchor):
        w=150
        x=cx if anchor=='l' else cx-w/2
        R(x,cy-22,x+44,cy+22,radius=s(8),fill=INK)
        T(x+22,cy,'M',F(bold,26),'white','mm')
        T(x+56,cy,'M Lab',F(bold,30),INK,'lm')
    cw0,cw1=bx0+40,bx1-40
    if i==0:
        logo((bx0+bx1)/2,hy,'c')
        # body
        R(cw0,by0+165,cw0+300,by0+195,radius=s(6),fill=GRAY)
        T(cw0,by0+225,'最新の成果は',F(reg,26),INK)
        tw=d.textlength('最新の成果は',font=F(reg,26))/S
        T(cw0+tw,by0+225,'論文一覧',F(reg,26),INK)
        T(cw0+tw+d.textlength('論文一覧',font=F(reg,26))/S,by0+225,'へ',F(reg,26),INK)
        for k,wl in enumerate([1.0,0.92,0.7]):
            R(cw0,by0+290+k*34,cw0+(cw1-cw0)*wl,by0+304+k*34,radius=s(7),fill=PALE)
        # floating menu button bottom-right
        mx,my=bx1-62,by1-60
        d.ellipse((s(mx-34),s(my-34),s(mx+34),s(my+34)),fill=INK)
        for k in (-11,0,11): d.line((s(mx-15),s(my+k),s(mx+15),s(my+k)),fill='white',width=s(4))
        notes=[('ロゴが中央','トップへ戻る場所が見つからない'),('リンクが黒字','どこを押せるか分からない'),('メニューが右下','いつもの場所を探してしまう')]
        nc=BAD
    else:
        logo(bx0+30,hy,'l')
        nx=bx1-30
        for w_ in ['論文','メンバー','研究'][::1]:
            pass
        items=['研究','論文','メンバー']
        f=F(reg,25); xs=nx
        # search icon at far right
        d.ellipse((s(xs-26),s(hy-12),s(xs-6),s(hy+8)),outline=INK,width=s(3))
        d.line((s(xs-9),s(hy+5),s(xs),s(hy+14)),fill=INK,width=s(3))
        xs-=50
        for t in reversed(items):
            tw=d.textlength(t,font=f)/S
            T(xs-tw,hy,t,f,INK,'lm'); xs-=tw+28
        R(cw0,by0+165,cw0+300,by0+195,radius=s(6),fill=GRAY)
        T(cw0,by0+225,'最新の成果は',F(reg,26),INK)
        tw=d.textlength('最新の成果は',font=F(reg,26))/S
        lw=d.textlength('論文一覧',font=F(reg,26))/S
        T(cw0+tw,by0+225,'論文一覧',F(reg,26),LINK)
        d.line((s(cw0+tw),s(by0+262),s(cw0+tw+lw),s(by0+262)),fill=LINK,width=s(2))
        T(cw0+tw+lw,by0+225,'へ',F(reg,26),INK)
        for k,wl in enumerate([1.0,0.92,0.7]):
            R(cw0,by0+290+k*34,cw0+(cw1-cw0)*wl,by0+304+k*34,radius=s(7),fill=PALE)
        notes=[('ロゴは左上','押せばトップへ戻れる'),('リンクは色と下線','押せる場所がすぐ分かる'),('メニューは上部','探さずに見つかる')]
        nc=ACC
    # notes
    for k,(h_,sub) in enumerate(notes):
        ny=TY+605+k*60
        d.ellipse((s(x0+44),s(ny-15),s(x0+74),s(ny+15)),fill=nc)
        T(x0+59,ny,str(k+1),F(bold,20),'white','mm')
        T(x0+90,ny,h_,F(bold,27),INK,'lm')
        hw=d.textlength(h_,font=F(bold,27))/S
        T(x0+90+hw+18,ny,sub,F(reg,24),MUTE,'lm')
    # number markers on mock
    if i==0: marks=[((bx0+bx1)/2-100,hy-34),(cw0+d.textlength('最新の成果は',font=F(reg,26))/S-10,by0+212),(bx1-110,by1-100)]
    else: marks=[(bx0+20,hy-34),(cw0+d.textlength('最新の成果は',font=F(reg,26))/S-10,by0+212),(bx1-300,hy-34)]
    for k,(mx,my) in enumerate(marks):
        d.ellipse((s(mx-13),s(my-13),s(mx+13),s(my+13)),fill=nc,outline='white',width=s(2))
        T(mx,my,str(k+1),F(bold,18),'white','mm')
T(800,970,'個性は中身で出し、操作の「型」は慣習にそろえる',F(bold,28),INK,'mm')
img.save(OUT)
print(OUT,img.size)
