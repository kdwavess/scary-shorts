from engine import *
TITLE="My new diary was already filled in"
DESCRIPTION="Happy New Year. Someone got to January before I did.\n\n#shorts #scarystories #newyear #horror"
TAGS=["scary stories","new year horror","horror shorts","creepy story","psychological horror"]
VOICE="bf_alice";SPEED=.95
RED=("My writing.","Don't answer.","I'm outside.","she still thinks I'm outside.")
LINES=[("cover","My new diary was already filled in.",.4),
("flick","It was still wrapped in plastic. But every page had writing on it.",.45),
("mine","My writing.",.6),
("first","January the first. Burn the toast. Miss a call from Mum.",.5),
("toast","I laughed. Then I smelled smoke.",.5),
("phone","And on my phone, one missed call. Mum.",.55),
("eleven","The next line said, eleven o'clock. Someone knocks. Don't answer.",.6),
("knock","At eleven, someone knocked.",.9),
("glass","I stood behind the door, and held my breath.",.7),
("leave","After a minute, they walked away.",.6),
("turn","I turned the page, to see what I had to do tomorrow.",.55),
("other","But that wasn't my writing.",.7),
("said","It said, she still thinks I'm outside.",3.6)]
HERE=os.path.dirname(os.path.abspath(__file__));CA={}
def memo(k,f):
    if k not in CA:CA[k]=f()
    return CA[k]
def layer(p):
    S,c=surf();p(c);return arr(S)
def ell(c,x,y,w,h):c.save();c.translate(x,y);c.scale(w,h);c.new_path();c.arc(0,0,1,0,7);c.restore()
def hand(a,s,x,y,size,col,font='hers',part=1.,rot=0.):
    """Handwriting, revealed from left to right by part."""
    ft=memo((font,size),lambda:ImageFont.truetype(f'{HERE}/{font}.ttf',int(size*Z)))
    m=Image.new('L',(BW,BH),0);d=ImageDraw.Draw(m);d.text((x*Z,y*Z),s,font=ft,fill=255,anchor='ls');w=d.textlength(s,font=ft)
    if part<1:d.rectangle((x*Z-20+(w+40)*part,0,BW,BH),fill=0)
    if rot:m=m.rotate(rot,center=(x*Z,y*Z),resample=Image.BICUBIC)
    k=np.array(m,np.float32)[...,None]/255*.93;return (a*(1-k)+np.array(col,np.float32)*k).astype(np.uint8)
def table(c):
    lin(c,0,0,1080,1920,[(0,(.36,.20,.13)),(.5,(.29,.155,.10)),(1,(.12,.06,.045))]);r=np.random.RandomState(2)
    for i in range(70):
        y=r.uniform(-50,1950);c.set_source_rgba(.08,.03,.02,r.uniform(.08,.3));c.set_line_width(r.uniform(1,5));c.move_to(-50,y);c.curve_to(300,y+r.uniform(-25,25),700,y+r.uniform(-25,25),1140,y+r.uniform(-15,15));c.stroke()
    for y in(430,1010,1590):c.set_source_rgba(0,0,0,.45);c.set_line_width(6);c.move_to(-50,y);c.line_to(1140,y);c.stroke()
def mug(c,x,y):
    c.new_path();c.arc(x+14,y+20,128,0,7);c.set_source_rgba(0,0,0,.35);c.fill()
    c.set_source_rgb(.80,.76,.68);c.set_line_width(30);c.new_path();c.arc(x-120,y+60,52,0,7);c.stroke()
    for r,k in((118,(.86,.82,.74)),(100,(.55,.51,.45)),(94,(.17,.08,.045))):c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(*k);c.fill()
    c.set_source_rgba(1,.8,.6,.25);c.set_line_width(6);c.new_path();c.arc(x,y,78,3.6,4.9);c.stroke()
def cover():
    def p(c):
        table(c);mug(c,900,290)
        c.save();c.translate(520,790);c.rotate(-.06)
        rr(c,-300,-410,640,880,20);c.set_source_rgba(0,0,0,.5);c.fill()
        rr(c,-318,-428,640,880,14);c.set_source_rgb(.88,.84,.74);c.fill()
        rr(c,-325,-435,632,880,18);lin(c,-325,-435,307,445,[(0,(.10,.33,.38)),(.5,(.065,.24,.29)),(1,(.035,.14,.18))],1)
        c.rectangle(-325,-425,54,860);c.set_source_rgba(0,0,0,.22);c.fill()
        g=(.93,.74,.36);c.set_source_rgb(*g);c.set_line_width(4);rr(c,-235,-370,500,750,8);c.stroke()
        text(c,'2027',15,-60,190,g,True,.5,'Gelasio');text(c,'DIARY',15,40,72,g,False,.5,'Gelasio')
        c.rectangle(-60,85,150,4);c.set_source_rgb(*g);c.fill();c.rectangle(215,440,26,90);c.set_source_rgb(.75,.22,.12);c.fill()
        c.restore()
    return vig(layer(p),.55)
def film(a,t):
    """Plastic wrap: creases and a moving sheen."""
    def m():
        def p(c):
            c.set_source_rgb(0,0,0);c.paint();c.translate(520,790);c.rotate(-.06);rr(c,-352,-462,690,940,10);c.clip();c.set_source_rgb(.09,.10,.11);c.paint();r=np.random.RandomState(8)
            for i in range(26):
                x,y=r.uniform(-350,340),r.choice([-462,478]);q=1 if y<0 else -1;c.set_source_rgba(1,1,1,r.uniform(.12,.45));c.set_line_width(r.uniform(2,6));c.move_to(x,y);c.curve_to(x+r.uniform(-40,40),y+q*60,x+r.uniform(-60,60),y+q*120,x+r.uniform(-90,90),y+q*r.uniform(110,260));c.stroke()
            c.set_source_rgba(1,1,1,.35);c.set_line_width(5);c.rectangle(-350,-440,686,896);c.stroke()
        return cv2.GaussianBlur(layer(p),(0,0),1.6)
    b=memo('wrap',m);y,x=memo('grid',lambda:tuple(np.mgrid[0:BH,0:BW].astype(np.float32)))
    s=np.exp(-((x+.5*y-(300+900*t)*Z)/(70*Z))**2)*85*(b[...,0]>8);return cv2.add(cv2.add(a,b),cv2.merge([s.astype(np.uint8)]*3))
def page(day,num):
    def p(c):
        table(c);c.save();c.translate(540,800);c.rotate(.025)
        c.rectangle(-560,-690,1090,1640);c.set_source_rgba(0,0,0,.5);c.fill()
        for i in range(5):c.rectangle(-600,-712+i*4,1112-i*5,1640);c.set_source_rgb(*[v*(.72+.05*i) for v in(.90,.85,.74)]);c.fill()
        c.rectangle(-600,-690,1082,1640);lin(c,-540,0,482,0,[(0,(.42,.37,.30)),(.10,(.80,.74,.62)),(.3,(.91,.86,.75)),(1,(.86,.80,.68))],1)
        text(c,num,-400,-520,150,(.09,.30,.35),True,0,'Gelasio');text(c,'JANUARY',-190,-575,46,(.09,.30,.35),False,0,'Gelasio');text(c,day,-190,-522,46,(.55,.20,.12),False,0,'Gelasio')
        c.set_source_rgba(.09,.30,.35,.35);c.set_line_width(3)
        for i in range(14):c.move_to(-410,-440+i*118);c.line_to(430,-440+i*118);c.stroke()
        c.restore()
    return vig(layer(p),.45)
INK=(28,38,92)
def flick(k,turn=True):
    def f():
        a=layer(lambda c:(table(c),[(c.rectangle(-60+j*4,100-j*5,1110-j*8,1700),c.set_source_rgb(*[v*(.6+.08*j) for v in(.90,.85,.74)]),c.fill()) for j in range(5)]));r=np.random.RandomState(k)
        W1=["Call the bank","Buy milk, bread","Dentist, 9.15","Lunch with Jo","Rain all day","Lose the blue glove","Bins out","Late for work","Dream about the stairs","Find the key","Don't sleep","Car won't start","Tell nobody","New shoes hurt","Listen at the wall"]
        for i,j in enumerate(r.permutation(len(W1))[:10]):
            if turn or i<8:a=hand(a,W1[j],150+r.uniform(-30,50),260+i*130,int(r.uniform(84,108)),INK,rot=r.uniform(-1,3))
        if not turn:return vig(a,.5)
        # the turning page
        S,c=surf();x=[1000,760,480,240][k%4]
        c.move_to(-60,60);c.curve_to(x*.4,20,x*.8,-10,x,60);c.line_to(x-30,1800);c.curve_to(x*.8,1740,x*.4,1760,-60,1800);c.close_path();lin(c,0,0,x,0,[(0,(.45,.40,.32)),(.6,(.86,.80,.68)),(1,(.97,.93,.83))],1)
        o=np.ndarray((BH,BW,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1));al=1-o[:,:,3:4]/255.
        return vig(cv2.GaussianBlur((a*al+o[:,:,2::-1]).clip(0,255).astype(np.uint8),(0,0),1.2),.5)
    return memo(('fl',k,turn),f)
def toaster():
    def p(c):
        lin(c,0,0,0,1920,[(0,(.42,.20,.13)),(.6,(.58,.30,.18)),(1,(.2,.1,.07))])
        for j in range(13):
            for i in range(-1,9):
                q=.9+.1*math.sin(i*7.1+j*3.7);rr(c,-20+i*140+(j%2)*70,-40+j*82,132,74,5);lin(c,0,-40+j*82,0,34+j*82,[(0,(.62*q,.33*q,.21*q)),(1,(.50*q,.25*q,.155*q))],1)
        lin(c,0,0,0,1000,[(0,(.05,.02,.02,.75)),(.5,(.05,.02,.02,.1)),(1,(0,0,0,0))])
        c.rectangle(-60,1020,1240,1000);lin(c,0,1020,0,1920,[(0,(.76,.68,.56)),(.06,(.50,.43,.35)),(1,(.16,.12,.10))],1)
        ell(c,540,1140,430,50);c.set_source_rgba(0,0,0,.45);c.fill()
        for x,y in((395,520),(560,505)):   # burnt toast
            c.move_to(x-75,840);c.line_to(x-80,y+70);c.curve_to(x-110,y-20,x+110,y-20,x+80,y+70);c.line_to(x+75,840);c.close_path();lin(c,0,y,0,800,[(0,(.035,.025,.02)),(1,(.13,.07,.04))],1)
            r=np.random.RandomState(x)
            for _ in range(24):rad(c,x+r.uniform(-60,60),y+r.uniform(40,200),r.uniform(5,16),(.45,.22,.10),.35)
        rr(c,190,700,700,430,70);lin(c,190,0,890,0,[(0,(.05,.17,.20)),(.18,(.30,.56,.58)),(.35,(.13,.36,.40)),(.8,(.09,.27,.31)),(1,(.03,.10,.13))],1)
        lin(c,0,700,0,1130,[(0,(1,1,1,.20)),(.12,(1,1,1,0)),(.7,(0,0,0,0)),(1,(0,0,0,.5))],rr(c,190,700,700,430,70) or 1)
        rr(c,270,712,440,26,13);c.set_source_rgb(.02,.02,.02);c.fill()
        c.rectangle(800,790,16,210);c.set_source_rgb(.02,.04,.05);c.fill();rr(c,768,820,82,36,12);c.set_source_rgb(.88,.84,.76);c.fill()
        c.new_path();c.arc(330,1010,46,0,7);c.set_source_rgb(.88,.84,.76);c.fill();c.set_source_rgb(.6,.15,.08);c.set_line_width(8);c.move_to(330,1010);c.line_to(356,982);c.stroke()
        for x in(270,770):rr(c,x,1125,60,24,8);c.set_source_rgb(.02,.03,.03);c.fill()
    return vig(layer(p),.6)
PUFF=[(rs.uniform(0,1),rs.uniform(-120,120),rs.uniform(60,150),rs.uniform(0,6)) for _ in range(26)]
def smoke(a,t):
    m=np.zeros((240,135),np.float32)
    for o,x,r,q in PUFF:
        u=(o+t*.28)%1;X=478+x*(.4+u)+90*math.sin(q+u*4)*u;Y=520-u*620;R=r*(.35+1.3*u);b=np.zeros_like(m);cv2.circle(b,(int(X/8),int(Y/8)),max(2,int(R/8)),1,-1);m+=cv2.GaussianBlur(b,(0,0),max(1,R/22))*.34*math.sin(math.pi*u)
    m=np.clip(cv2.resize(m,(W,H)),0,.8)[...,None];return (a*(1-m)+np.array((150,140,132),np.float32)*m).astype(np.uint8)
def phone():
    def p(c):
        lin(c,0,0,0,1920,[(0,(.62,.54,.44)),(1,(.24,.18,.14))]);r=np.random.RandomState(6)
        for _ in range(700):
            c.new_path();c.arc(r.uniform(-20,1100),r.uniform(-20,1940),r.uniform(1,4),0,7);v=r.choice([.15,.85]);c.set_source_rgba(v,v*.9,v*.75,.35);c.fill()
        for i in range(46):x,y=r.normal(200,110),r.normal(1090,70);c.new_path();c.arc(x,y,r.uniform(2,8),0,7);c.set_source_rgb(.09,.045,.03);c.fill()
        c.save();c.translate(560,700);c.rotate(.09);rr(c,-262,-470,560,990,70);c.set_source_rgba(0,0,0,.45);c.fill();rr(c,-280,-490,560,990,70);c.set_source_rgb(.02,.025,.03);c.fill()
        rr(c,-258,-468,516,946,52);lin(c,0,-468,0,478,[(0,(.05,.20,.26)),(.6,(.10,.33,.36)),(1,(.55,.32,.20))],1)
        text(c,'08:12',0,-250,150,(1,1,1),True,.5);text(c,'Friday 1 January',0,-185,40,(.9,.95,.95),False,.5)
        rr(c,-232,-90,464,170,34);c.set_source_rgba(1,1,1,.92);c.fill();c.new_path();c.arc(-165,-5,42,0,7);c.set_source_rgb(.80,.18,.12);c.fill();text(c,'1',-165,14,52,(1,1,1),True,.5)
        text(c,'Mum',-100,-15,50,(.08,.08,.08),True);text(c,'Missed call',-100,42,40,(.72,.15,.1))
        c.restore()
    return vig(layer(p),.5)
def visitor(c,k,b=(.05,.07,.08)):
    """Head and shoulders behind frosted glass, centred on 0,0 (chin)."""
    c.set_source_rgba(*b,k);ell(c,0,-85,72,98);c.fill();c.rectangle(-34,-20,68,70);c.fill()
    c.move_to(-50,30);c.curve_to(-190,60,-215,130,-220,300);c.line_to(-225,1200);c.line_to(225,1200);c.line_to(220,300);c.curve_to(215,130,190,60,50,30);c.close_path();c.fill()
def hallway(k,ajar=0.):
    def p(c):
        lin(c,0,0,0,1920,[(0,(.05,.13,.16)),(.35,(.105,.25,.29)),(.64,(.07,.17,.20)),(1,(.02,.05,.06))])
        for i in range(18):
            c.set_source_rgba(.6,.75,.7,.05);c.rectangle(i*64-20,0,30,1230);c.fill()
        rad(c,775,620,900,(.95,.85,.62),.30)
        c.rectangle(-60,1230,1240,900);c.set_source_rgb(.10,.085,.075);c.fill();c.save();c.rectangle(-60,1230,1240,900);c.clip()
        ys=[1230,1262,1304,1360,1436,1540,1690,1920,2200]
        for j in range(8):
            for i in range(-9,10):
                if (i+j)%2:continue
                f=lambda u,y:540+u*(95+(y-1230)*.42);poly(c,[(f(i,ys[j]),ys[j]),(f(i+1,ys[j]),ys[j]),(f(i+1,ys[j+1]),ys[j+1]),(f(i,ys[j+1]),ys[j+1])]);c.set_source_rgb(.44,.36,.27);c.fill()
        lin(c,0,1230,0,1920,[(0,(0,0,0,.15)),(.5,(0,0,0,.55)),(1,(0,0,0,.85))]);rad(c,775,1330,330,(1,.9,.65),.30);c.restore()
        # front door
        c.rectangle(568,300,414,932);c.set_source_rgb(.80,.75,.64);c.fill();c.rectangle(592,324,366,906);lin(c,592,0,958,0,[(0,(.62,.38,.08)),(.5,(.80,.53,.14)),(1,(.58,.35,.08))],1)
        c.save()
        for x in(622,788):c.rectangle(x,360,140,470)
        c.clip();lin(c,0,360,0,830,[(0,(.80,.88,.86)),(1,(.60,.70,.70))])
        if k:c.save();c.translate(775,640);c.push_group();visitor(c,1);c.pop_group_to_source();c.paint_with_alpha(k*.88);c.restore()
        c.restore();r=np.random.RandomState(1)
        for _ in range(260):x,y=r.uniform(626,924),r.uniform(364,826);\
            (x<758 or x>792) and (c.new_path(),c.arc(x,y,r.uniform(3,8),0,7),c.set_source_rgba(1,1,1,.10),c.fill())
        c.set_source_rgb(.45,.27,.05);c.set_line_width(7)
        for x in(622,788):c.rectangle(x,360,140,470);c.stroke();c.rectangle(x,950,140,220);c.stroke()
        rr(c,705,870,140,40,6);c.set_source_rgb(.90,.78,.45);c.fill();c.rectangle(720,886,110,7);c.set_source_rgb(.3,.2,.05);c.fill();c.new_path();c.arc(925,880,18,0,7);c.set_source_rgb(.92,.80,.48);c.fill()
        # clock at eleven
        c.new_path();c.arc(775,225,62,0,7);c.set_source_rgb(.32,.16,.09);c.fill();c.new_path();c.arc(775,225,50,0,7);c.set_source_rgb(.93,.89,.78);c.fill();c.set_source_rgb(.08,.07,.06);c.set_line_width(6)
        c.move_to(775,225);c.line_to(775,184);c.stroke();c.move_to(775,225);c.line_to(761,200);c.stroke()
        # staircase, with a cupboard under it
        n=9;sx=lambda i:556-i*68;sy=lambda i:1230-i*88
        c.move_to(556,1230)
        for i in range(n+1):c.line_to(sx(i),sy(i+1));c.line_to(sx(i+1),sy(i+1))
        c.line_to(-60,1230);c.close_path();lin(c,0,500,0,1230,[(0,(.70,.66,.56)),(1,(.52,.48,.40))],1)
        for i in range(n+1):c.rectangle(sx(i+1)-2,sy(i+1)-7,80,14);c.set_source_rgb(.40,.17,.10);c.fill()
        c.set_source_rgb(.80,.76,.66);c.set_line_width(11)
        for i in range(n):c.move_to(sx(i)-34,sy(i+1)-6);c.line_to(sx(i)-34,sy(i+1)-215);c.stroke()
        c.set_source_rgb(.36,.15,.09);c.set_line_width(24);c.move_to(560,970);c.line_to(-60,970-620*88/68);c.stroke();c.rectangle(535,945,40,285);c.fill();c.new_path();c.arc(555,935,30,0,7);c.fill()
        q=[(40,1222),(330,1222),(330,1015),(40,640)];poly(c,q);c.set_source_rgb(.004,.006,.008);c.fill()
        w=290*(1-.42*ajar);e=ajar*34;d=[(40,1222),(40+w,1222+e),(40+w,1015-e*.5),(40,640)];poly(c,d);lin(c,40,0,40+w,0,[(0,(.60,.56,.47)),(1,(.72-.3*ajar,.68-.3*ajar,.57-.25*ajar))],1)
        poly(c,d);c.set_source_rgb(.30,.27,.22);c.set_line_width(5);c.stroke();c.new_path();c.arc(40+w-26,1105,11,0,7);c.set_source_rgb(.85,.68,.32);c.fill()
    return vig(layer(p),.55)
def glass():
    def p(c):
        lin(c,0,0,0,1920,[(0,(.80,.87,.85)),(1,(.52,.62,.63))]);rad(c,250,350,700,(1,.97,.85),.6)
    return layer(p)
def bigdoor(k,dx=0,palm=1.):
    """Close to the frosted glass; k is how near the visitor is."""
    base=memo('gl',glass)
    if k>.01:
        s=.9+1.25*k
        S,c=surf(BW//4,BH//4,Z/4);c.translate(540+dx,760);c.scale(s,s);visitor(c,1);o=np.ndarray((BH//4,BW//4,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1))[:,:,3]
        m=cv2.resize(cv2.GaussianBlur(o,(0,0),3+9*(1-k)),(BW,BH)).astype(np.float32)[...,None]/255*min(1,k*1.5)*.9;a=base*(1-m)+np.array((18,26,30),np.float32)*m
    else:a=base.astype(np.float32)
    if palm>0:
        def ph():
            S,c=surf();c.translate(800,1010);c.rotate(.12);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(1,1,1);ell(c,0,40,74,82);c.fill()
            for i,(x,l,t) in enumerate(((-56,150,-.17),(-20,185,-.05),(18,180,.05),(54,145,.16))):c.set_line_width(37);c.move_to(x,0);c.line_to(x+l*math.sin(t),-l);c.stroke()
            c.set_line_width(40);c.move_to(-50,70);c.line_to(-138,-8);c.stroke();return cv2.GaussianBlur(arr(S)[...,:1],(0,0),5).astype(np.float32).reshape(BH,BW,1)/255
        m=memo('palm',ph)*palm;a=a*(1-m*.92)+np.array((196,160,140),np.float32)*m*.92
    def rip():
        r=np.random.RandomState(3);g=cv2.GaussianBlur(r.randn(BH//2,BW//2).astype(np.float32),(0,0),4.5);g/=g.std();g=cv2.resize(g,(BW,BH));y,x=np.mgrid[0:BH,0:BW].astype(np.float32);gx=cv2.GaussianBlur(cv2.Sobel(g,cv2.CV_32F,1,0),(0,0),1);gy=cv2.Sobel(g,cv2.CV_32F,0,1);return x+gx*46,y+gy*46,(gx+gy)[...,None]*55
    X,Y,L=memo('rip',rip);a=cv2.remap(a.astype(np.float32),X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)+L
    def fr():
        S,c=surf()
        for x,y,w,h in((-60,-60,170,2100),(970,-60,200,2100),(-60,-60,1240,190),(-60,1560,1240,500)):c.rectangle(x,y,w,h);lin(c,x,0,x+w,0,[(0,(.60,.37,.08)),(1,(.74,.48,.12))],1)
        c.rectangle(110,130,860,1430);c.set_source_rgb(.36,.21,.04);c.set_line_width(16);c.stroke()
        o=np.ndarray((BH,BW,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1));return o[:,:,2::-1].astype(np.float32),1-o[:,:,3:4]/np.float32(255)
    f,al=memo('fr',fr);return (a*al+f).clip(0,255)
VG=[None]
def cupboard(o):
    """The cupboard under the stairs, close up. o: 0 shut, 1 as far as it opens."""
    def p(c):
        lin(c,0,0,1080,0,[(0,(.20,.19,.165)),(1,(.30,.28,.24))])
        c.set_source_rgba(0,0,0,.25);c.set_line_width(4)
        for i in range(5):c.move_to(900+i*50,-50);c.line_to(900+i*50,2000);c.stroke()
        q=[(90,1980),(850,1980),(850,470),(90,-90)];poly(c,q);c.set_source_rgb(.004,.006,.007);c.fill_preserve();c.set_source_rgb(.10,.09,.08);c.set_line_width(22);c.stroke()
        X=850-430*o;v=min(1,max(0,(o-.35)/.4))
        if v:   # someone crouching just inside
            c.push_group();hx,hy=690,800
            rad(c,hx,hy+30,300,(.16,.24,.25),.5);ell(c,hx,hy,118,158);g=C.RadialGradient(hx-50,hy-20,10,hx,hy,165);g.add_color_stop_rgba(0,.42,.46,.43,1);g.add_color_stop_rgba(1,.05,.07,.07,1);c.set_source(g);c.fill()
            c.set_source_rgb(.008,.01,.012);c.move_to(hx-135,hy+330);c.curve_to(hx-175,hy-90,hx-120,hy-205,hx,hy-200);c.curve_to(hx+120,hy-205,hx+175,hy-90,hx+135,hy+330);c.line_to(hx+80,hy+330);c.curve_to(hx+105,hy+60,hx+90,hy-90,hx+8,hy-135);c.curve_to(hx-90,hy-90,hx-105,hy+60,hx-80,hy+330);c.close_path();c.fill()
            for d in(-1,1):
                c.save();c.translate(hx+d*40,hy-8);c.scale(1,.8);rad(c,0,0,62,(.004,.006,.008),1);rad(c,0,0,50,(.004,.006,.008),1);c.restore()
                c.new_path();c.arc(hx+d*40-3,hy-8,5.5,0,7);c.set_source_rgb(.92,.97,.94);c.fill();rad(c,hx+d*40-3,hy-8,22,(.7,.8,.78),.35)
            c.save();c.translate(hx,hy+92);c.scale(1,.42);rad(c,0,0,62,(.004,.006,.008),1);c.restore()
            c.save();c.translate(hx+8,hy+40);c.scale(.5,1);rad(c,0,0,46,(.01,.015,.017),.7);c.restore()
            lin(c,hx-20,0,hx+120,0,[(0,(.004,.006,.008,0)),(1,(.004,.006,.008,.95))],c.rectangle(hx-20,hy-210,166,560) or 1)
            c.pop_group_to_source();c.paint_with_alpha(v)
        yt=-90+560*(X-90)/760-70*o;d=[(90,1980),(X,2050),(X,yt),(90,-90)];poly(c,d);lin(c,90,0,X,0,[(0,(.40,.37,.31)),(1,(.56-.22*o,.52-.21*o,.43-.17*o))],1)
        poly(c,[(X,yt),(X+16,yt+8),(X+16,2050),(X,2050)]);c.set_source_rgb(.24,.22,.18);c.fill()
        w=X-90;poly(c,[(90+w*.16,1880),(90+w*.82,1900),(90+w*.82,560),(90+w*.16,190)]);c.set_source_rgba(0,0,0,.28);c.set_line_width(9);c.stroke()
        c.new_path();c.arc(X-52,1130,24,0,7);c.set_source_rgb(.72,.56,.26);c.fill()
        f=min(1,max(0,(o-.06)/.12))
        if f:   # fingers round the edge
            c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
            for i in range(4):
                y=880+i*47;l=(118,146,138,104)[i]*f;x0=X+18;s=(-10,-3,5,14)[i];P=[(x0,y),(x0-l*.42,y-9+s*.4),(x0-l,y+s+6)]
                for wd,k,o_ in((44,(.03,.03,.03),6),(36,(.30,.31,.28),2),(30,(.50,.51,.46),-1),(14,(.62,.63,.57),-6)):
                    c.set_source_rgb(*k);c.set_line_width(wd);c.move_to(P[0][0],P[0][1]+o_);c.line_to(P[1][0],P[1][1]+o_);c.line_to(P[2][0]+(8 if wd<20 else 0),P[2][1]+o_);c.stroke()
                ell(c,P[2][0]-4,P[2][1]-1,13,9);c.set_source_rgb(.16,.13,.12);c.fill()
                rad(c,P[1][0],P[1][1]-2,17,(.12,.09,.08),.55)
    return vig(layer(p),.8)
ONE=[("8.10  Burn the toast.",0),("8.12  Miss a call from Mum.",1),("11.00  Someone knocks.",3),("Don't answer.",4)]
def day1(ps):
    a=memo('p1',lambda:page('FRIDAY','1'))
    for (s,j),p in zip(ONE,ps):
        if p>0:a=memo(('w',j),lambda:hand(memo(('w',j,'in'),lambda a=a:a),s,(245 if j==4 else 150),466+j*118,88,INK,rot=-1.2)) if p>=1 else hand(a,s,(245 if j==4 else 150),466+j*118,88,INK,part=p,rot=-1.2)
    return a
def ez(x):x=min(1,max(0,x));return x*x*(3-2*x)
def frame(sc,i,t,d,T,f):
    u=t/d;sp=f.T[i]['speech']
    if sc=='cover':return move(film(memo('cov',cover),(t*.55)%1.4-.1),1.02+.10*u,.48,.42)
    if sc=='flick':
        if t<sp*.42:return move(film(memo('cov',cover),.2+t*.5),1.3+.15*u,.45,.40)
        return move(flick(int(t*9)%12),1.04+.05*u)
    if sc=='mine':return move(flick(5,False),1.10+.10*u,.3,.34)
    if sc=='first':return move(day1([ez((u-.30)*5),ez((u-.60)*5)]),1.04+.10*u,.4,.32)
    if sc=='toast':
        if t<sp*.36:return move(day1([1,1]),1.35+.1*u,.35,.26)
        return smoke(move(memo('to',toaster),1.04+.12*u,.45,.42),t+3)
    if sc=='phone':
        a=move(memo('ph',phone),1.05+.25*ez(u*1.2),.52,.36);return cv2.convertScaleAbs(a,alpha=1 if t>.25 else .6)
    if sc=='eleven':return move(day1([1,1,ez((u-.22)*3.2),ez((u-.72)*5)]),1.02+.08*u,.42,.36)
    if sc=='knock':
        s=0
        for q in KN:
            if 0<=t-sp-q<.16:s=9*math.exp(-(t-sp-q)*14)
        n=min(6,int(ez(t/.7)*6));return move(memo(('ha',n),lambda:hallway(n/6)),1.03+.12*u,.68,.38,dx=s*math.sin(t*90),dy=s*.5)
    if sc in('glass','leave'):
        if sc=='glass':k=.62+.38*ez(u*1.1);p=ez((u-.55)*6);dx=8*math.sin(t*1.3)
        else:k=1-ez(t/(d*.75))*1.0;p=1-ez(t*3);dx=8+200*ez(u)
        return move(vigf(bigdoor(k,dx,p)),1.02+.05*u)
    if sc=='turn':
        if u<.36:return move(memo('hj',lambda:hallway(0,.55)),1.04+.10*u,.45,.40)
        if u<.62:return move(memo(('tp',int((u-.36)*16)),lambda:turning(int((u-.36)*16)/4.2)),1.08,.4,.32)
        return move(memo('p2',lambda:page('SATURDAY','2')),1.08+.06*u,.4,.32)
    if sc=='other':return move(two(.0,.5*ez(u*1.3)),1.05+.06*u,.4,.34)
    if t<sp+.25:return move(two(ez((t-sp*.5)/(sp*.4)),.5+.5*ez(t/(sp*.45))),1.04+.05*t/sp,.42,.34)
    q=t-sp-.25
    if q>2.95:return None
    o=round(ez((q-.35)/2.2)*30)/30;return move(memo(('cu',o),lambda:cupboard(o)),1.04+.05*q,.62,.42)
KN=(.12,.36,.60)
def vigf(a):
    if VG[0] is None:y,x=np.mgrid[0:BH,0:BW].astype(np.float32);VG[0]=np.clip(1.05-.8*(((x/BW-.5)*1.4)**2+((y/BH-.42)*1.4)**2),.15,1)[...,None]
    return (a*VG[0]).astype(np.uint8)
SC=(74,14,12)
def two(b,a_):
    """Second page, in the other handwriting: first line by a_."""
    a=memo('p2',lambda:page('SATURDAY','2'));s=["She still thinks","I'm outside."]
    p1=min(1,a_*1.0);a=hand(a,s[0],140,480,150,SC,'other',p1 if p1<1 else 1,1.5)
    return hand(a,s[1],190,640,176,SC,'other',b,2.) if b>0 else a
def turning(u):
    a=day1([1,1,1,1]);b=memo('p2',lambda:page('SATURDAY','2'));x=int(BW*(1-u));o=b.copy();o[:,:max(x,0)]=a[:,:max(x,0)]
    S,c=surf();X=1080*(1-u);w=260*math.sin(math.pi*min(1,u+.12))
    c.move_to(X,60);c.curve_to(X-w*.3,20,X-w*.8,30,X-w,90);c.line_to(X-w,1920);c.line_to(X,1960);c.close_path();lin(c,X-w,0,X,0,[(0,(.95,.90,.80)),(.7,(.80,.74,.62)),(1,(.45,.40,.32))],1)
    q=np.ndarray((BH,BW,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1));return (o*(1-q[:,:,3:4]/255.)+q[:,:,2::-1]).clip(0,255).astype(np.uint8)
def sounds(m,f):
    T={r['scene']:r for r in f.T};at=lambda s,k=0.:T[s]['start']+T[s]['speech']*k;en=lambda s:at(s,1)
    m.drone(.085,49);m.noise(90,300,.02)
    for i in range(8):m.static(at('flick',.42)+i*.19,.035)
    m.noise(2500,7000,.012,at('cover'),at('flick',.4),wave=.9)
    for s,k in(('first',.4),('first',.7),('eleven',.35),('eleven',.8)):
        for j in range(5):m.static(at(s,k)+j*.1,.018)
    m.noise(1200,5000,.022,at('toast',.4),en('phone'),wave=.4)
    m.ping(at('phone')-.1,.09)
    q=at('eleven',1)
    while q<at('leave'):m.drip(q,.03);q+=1.
    for q in KN:m.thud(en('knock')+q,.75)
    m.heartbeat(at('glass'),at('leave'),.34)
    for j in range(5):m.thud(at('leave',.5)+j*.48,.20*(1-j*.17))
    m.creak(at('turn')+.15,.05,.8);m.static(at('turn',.42),.10)
    for j in range(9):m.static(at('other')+j*.13,.03)
    m.boom(at('other'),.35);m.swell(at('other'),en('said')+.2,.045)
    e=en('said');m.creak(e+.55,.13,1.0);m.creak(e+1.6,.15,1.1);m.boom(e+1.75,.7);m.swell(e+.4,e+3.15,.05);m.silence(e+3.18)
