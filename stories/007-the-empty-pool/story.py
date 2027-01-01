from engine import *
TITLE="The pool is empty. The footprints are wet."
DESCRIPTION="I've been the night guard here for years. Nobody ever says hello.\n\n#shorts #scarystories #ghoststory #horror"
TAGS=["scary stories","ghost story","horror shorts","creepy story","night guard"]
VOICE="bm_fable";SPEED=.94
RED=("wet footprints?","it's happening again.","And so did they.")
LINES=[("hook","The pool where I work has been empty since October.",.35),
("wet","So why are there wet footprints?",.55),
("guard","I'm the night guard. It's just me, and forty empty lockers.",.45),
("deep","They come up out of the deep end, and cross the tiles.",.5),
("look","I look for whoever makes them. I never find anyone.",.5),
("chair","They always stop at my chair.",.75),
("new","Last night, a new guard started. I was glad of the company.",.5),
("tell","I told him about the footprints. He didn't answer.",.6),
("stare","He just stared at the floor, and went pale.",.6),
("call","Then he got out his phone. He said, it's happening again.",.6),
("toward","They're coming towards me.",.75),
("stop","I stopped walking.",1.),
("so","And so did they.",3.1)]
CA={}
def memo(k,f):
    if k not in CA:CA[k]=f()
    return CA[k]
def layer(p):
    S,c=surf();p(c);return arr(S)
def ell(c,x,y,w,h):c.save();c.translate(x,y);c.scale(w,h);c.new_path();c.arc(0,0,1,0,7);c.restore()
def ez(x):x=min(1,max(0,x));return x*x*(3-2*x)
# ---- footprints: metres, heel at 0,0, toes towards +y
def foot(d):
    o=[(-.030,.012),(0,-.004),(.030,.012),(.036,.05),(.030,.09),(.034,.13),(.046,.165),(.044,.195),(.01,.207),(-.030,.200),(-.046,.175),(-.040,.14),(-.014,.10),(-.022,.05)]
    o=[(x*d,y) for x,y in o];n=len(o);P=[]
    for i in range(n):   # smooth closed curve
        a,b,e,g=[np.array(o[(i+j)%n]) for j in(-1,0,1,2)]
        for u in(0,.25,.5,.75):P.append(tuple(.5*((2*b)+(-a+e)*u+(2*a-5*b+4*e-g)*u*u+(-a+3*b-3*e+g)*u**3)))
    T=[]
    for x,y,r in((-.034,.228,.0165),(-.008,.236,.0115),(.013,.230,.0105),(.031,.220,.0095),(.046,.205,.0085)):T.append([(d*x+r*math.cos(k*.5236),y+r*1.15*math.sin(k*.5236)) for k in range(12)])
    return [P]+T
def prints(c,q,pts,wet=(.03,.13,.15),a=.72,shine=True):
    """pts: (x, z, direction angle, side, alpha); q maps floor metres to the picture."""
    for X,Zz,an,d,al in pts:
        ca,sa=math.cos(an),math.sin(an)
        for j,s in enumerate(foot(d)):
            p=[q(X+x*ca+y*sa,Zz-x*sa+y*ca) for x,y in s];poly(c,p);c.set_source_rgba(*wet,a*al);c.fill()
            if shine:
                mx=sum(v[0] for v in p)/len(p);my=sum(v[1] for v in p)/len(p)
                poly(c,[(mx+(x-mx)*.5-abs(p[0][0]-mx)*.12,my+(y-my)*.5-1) for x,y in p]);c.set_source_rgba(.75,1,.97,.28*al);c.fill()
        r=np.random.RandomState(int(abs(X*991+Zz*733))%9999)
        for _ in range(5):
            x,y=q(X+r.uniform(-.13,.13),Zz+r.uniform(-.1,.3));z=abs(q(X+.01,Zz)[0]-q(X,Zz)[0]);ell(c,x,y,z*r.uniform(.3,.9),z*r.uniform(.2,.5));c.set_source_rgba(*wet,a*al*.8);c.fill()
# ---- the pool hall
def hall(pts=()):
    Y,f,h=560,900,2.3;q=lambda X,z,y=0:(540+X*f/z,Y+(h-y)*f/z)
    def p(c):
        lin(c,0,0,0,1920,[(0,(.05,.15,.17)),(1,(.06,.17,.18))])
        # roof beams, far wall, side walls
        poly(c,[q(-5,19,6),q(5,19,6),q(5,1,6),q(-5,1,6)]);lin(c,0,0,0,400,[(0,(.05,.11,.13)),(1,(.14,.27,.28))],1)
        for z in(16,12,9,7,5.4,4.2):
            a,b=q(-5,z,6),q(5,z,6);l=q(0,z,5.6)[1]-a[1];c.rectangle(a[0],a[1],b[0]-a[0],l);c.set_source_rgb(.10,.20,.215);c.fill()
        for d in(-1,1):
            poly(c,[q(d*5,19,6),q(d*5,1,6),q(d*5,1),q(d*5,19)]);x0,x1=q(d*5,19)[0],540+d*560;lin(c,x0,0,x1,0,[(0,(.34,.54,.52)),(1,(.13,.26,.27))],1)
            for z in(17,13.5,10.3,7.9):   # tall windows
                w=[q(d*5,z,5),q(d*5,z-2,5),q(d*5,z-2,1.4),q(d*5,z,1.4)];poly(c,w);lin(c,0,w[1][1],0,w[2][1],[(0,(.55,.78,.84)),(1,(.80,.93,.92))] if d<0 else [(0,(.16,.27,.34)),(1,(.24,.38,.43))],1)
                poly(c,w);c.set_source_rgb(.10,.19,.20);c.set_line_width(5);c.stroke();a,b=q(d*5,z-1,5),q(d*5,z-1,1.4);c.move_to(*a);c.line_to(*b);c.stroke()
        a,b=q(-5,19,6),q(5,19,0);c.rectangle(a[0],a[1],b[0]-a[0],b[1]-a[1]);lin(c,0,a[1],0,b[1],[(0,(.28,.47,.46)),(1,(.45,.66,.62))],1)
        text(c,'DEEP END',540,505,46,(.80,.24,.16),True,.5)
        c.new_path();c.arc(690,595,22,0,7);c.set_source_rgb(.90,.34,.20);c.set_line_width(11);c.stroke()
        # deck
        poly(c,[q(-5,19),q(5,19),q(5,.9),q(-5,.9)]);lin(c,0,660,0,1920,[(0,(.55,.72,.66)),(.25,(.50,.68,.62)),(.6,(.30,.46,.43)),(1,(.10,.18,.18))],1)
        c.save();poly(c,[q(-5,19),q(5,19),q(5,.9),q(-5,.9)]);c.clip();c.set_source_rgba(.08,.22,.22,.45)
        zz=.9
        while zz<19:c.set_line_width(max(1,7/zz));c.move_to(*q(-5,zz));c.line_to(*q(5,zz));c.stroke();zz+=.3 if zz<8 else .6
        for i in range(-17,18):c.set_line_width(1.6);poly(c,[q(i*.3-.006,19),q(i*.3+.006,19),q(i*.3+.006,.9),q(i*.3-.006,.9)]);c.fill()
        for z in(15,11.5,8.5,6.2,4.5):   # moonlight on the floor
            poly(c,[q(-5,z),q(-5,z-1.3),q(-1,z-2.3),q(-1,z-1)]);c.set_source_rgba(.85,1,.97,.14);c.fill()
        c.restore()
        # the empty basin
        A,B,N,Fz,D=-2.7,2.7,5.1,16.5,-2.3
        rim=[q(A,Fz),q(B,Fz),q(B,N),q(A,N)];c.save();poly(c,rim);c.clip()
        poly(c,[q(A,Fz,D),q(B,Fz,D),q(B,N,D),q(A,N,D)]);lin(c,0,q(0,Fz,D)[1],0,q(0,N)[1],[(0,(.12,.40,.45)),(1,(.07,.27,.32))],1)
        for d,k in((A,.9),(B,.65)):poly(c,[q(d,Fz),q(d,N),q(d,N,D),q(d,Fz,D)]);lin(c,0,rim[0][1],0,rim[2][1]+50,[(0,(.22*k,.60*k,.63*k)),(1,(.10*k,.36*k,.41*k))],1)
        a,b=q(A,Fz),q(B,Fz,D);c.rectangle(a[0],a[1],b[0]-a[0],b[1]-a[1]);lin(c,0,a[1],0,b[1],[(0,(.30,.68,.69)),(1,(.13,.42,.47))],1)
        c.set_source_rgba(.75,1,1,.20);c.set_line_width(1.5)
        for i in range(1,18):x=A+i*.3;c.move_to(*q(x,Fz));c.line_to(*q(x,Fz,D));c.stroke()
        for i in range(1,8):
            c.move_to(*q(A,N,-i*.3));c.line_to(*q(A,Fz,-i*.3));c.line_to(*q(B,Fz,-i*.3));c.line_to(*q(B,N,-i*.3));c.stroke()
        zz=N
        while zz<Fz:
            for d in(A,B):c.move_to(*q(d,zz));c.line_to(*q(d,zz,D));c.stroke()
            zz+=.6
        for X in(-1.35,0,1.35):poly(c,[q(X-.12,Fz,D),q(X+.12,Fz,D),q(X+.12,N,D),q(X-.12,N,D)]);c.set_source_rgba(.02,.10,.14,.8);c.fill()
        c.restore();poly(c,rim);c.set_source_rgb(.84,.94,.89);c.set_line_width(10);c.stroke()
        x=q(0,N)[1];c.rectangle(q(A,N)[0],x-4,q(B,N)[0]-q(A,N)[0],22);c.set_source_rgb(.86,.94,.89);c.fill()
        # ladder rails at the near edge
        for X in(.35,.95):
            a=q(X,N);c.set_line_cap(C.LINE_CAP_ROUND)
            for w,k in((17,(.10,.18,.19)),(12,(.72,.82,.82)),(4,(1,1,1))):c.set_source_rgb(*k);c.set_line_width(w);c.move_to(a[0],a[1]+34);c.curve_to(a[0],a[1]-165,a[0]-6,a[1]-175,a[0]-8,a[1]-20);c.stroke()
        c.set_line_cap(C.LINE_CAP_BUTT);prints(c,lambda X,z:q(X,z),pts,a=.78)
    return vig(layer(p),.55)
PATH=[(.65-.045*i+(.11 if i%2 else -.11),4.75-.36*i,math.pi+.10,(1 if i%2 else -1),1) for i in range(8)]
# ---- lockers
def lockers(op=0):
    def p(c):
        lin(c,0,0,0,1920,[(0,(.10,.19,.20)),(1,(.05,.10,.11))]);r=np.random.RandomState(5)
        for row in range(2):
            for i in range(5):
                x,y=40+i*202,150+row*520;n=row*5+i+1;o=n in(4,8);w=194;h=505
                c.rectangle(x,y,w,h);c.set_source_rgb(.015,.04,.045);c.fill()
                if o:
                    lin(c,0,y,0,y+h,[(0,(.01,.03,.035)),(1,(.06,.13,.13))],c.rectangle(x+8,y+8,w-16,h-16) or 1);c.rectangle(x+10,y+95,w-20,8);c.set_source_rgb(.16,.28,.28);c.fill()
                    poly(c,[(x+4,y+6),(x-58,y+36),(x-58,y+h+22),(x+4,y+h-6)]);lin(c,x-58,0,x,0,[(0,(.62,.27,.18)),(1,(.34,.14,.10))],1)
                else:
                    q=r.uniform(.88,1.05);rr(c,x+5,y+5,w-10,h-10,6);lin(c,x,0,x+w,0,[(0,(.70*q,.30*q,.20*q)),(.5,(.86*q,.40*q,.27*q)),(1,(.60*q,.25*q,.17*q))],1)
                    for j in range(5):rr(c,x+50,y+55+j*19,w-100,8,4);c.set_source_rgba(.10,.02,.01,.75);c.fill()
                    c.new_path();c.arc(x+w-36,y+260,13,0,7);c.set_source_rgb(.80,.84,.80);c.fill();c.rectangle(x+w-38,y+252,4,16);c.set_source_rgb(.1,.1,.1);c.fill()
                    rr(c,x+w/2-34,y+175,68,44,6);c.set_source_rgb(.93,.92,.84);c.fill();text(c,str(20+n),x+w/2,y+209,34,(.12,.16,.16),True,.5)
        c.rectangle(-60,1190,1240,800);lin(c,0,1190,0,1920,[(0,(.36,.54,.50)),(1,(.08,.14,.14))],1)
        c.set_source_rgba(.05,.15,.15,.5);c.set_line_width(4)
        for i in range(-8,9):c.move_to(540+i*110,1190);c.line_to(540+i*260,1980);c.stroke()
        for y in(1235,1300,1390,1520,1700):c.move_to(-50,y);c.line_to(1140,y);c.stroke()
        for x in(190,830):c.rectangle(x,1190,28,150);c.set_source_rgb(.12,.18,.19);c.fill()
        rr(c,90,1140,900,56,8);lin(c,0,1140,0,1196,[(0,(.78,.62,.40)),(1,(.42,.30,.18))],1)
    return vig(layer(p),.5)
GY,GX=np.mgrid[0:H,0:W].astype(np.float32)
def torch(a,x,y,r=330,dark=.30,warm=(1.18,1.12,.92)):
    d=np.sqrt((GX-x)**2+((GY-y)*1.05)**2)/r;m=np.clip(1.25-d**2.2*.9,0,1)[...,None];m=m*m*(3-2*m)
    return np.clip(a*(dark+(np.array(warm,np.float32)*1.12-dark)*m),0,255).astype(np.uint8)
# ---- the top of the ladder, seen from the deck
def ladder(n):
    PX=1150;q=lambda X,z:(540+X*PX,1180-z*PX)
    def p(c):
        lin(c,0,0,0,1920,[(0,(.03,.13,.16)),(.35,(.08,.33,.38)),(1,(.1,.2,.2))])
        c.set_source_rgba(.65,1,1,.16);c.set_line_width(3)     # far side of the basin, going down
        for i in range(12):c.move_to(i*100-20,0);c.line_to(i*100-20,760);c.stroke()
        for i in range(8):c.move_to(-60,i*100+20);c.line_to(1140,i*100+20);c.stroke()
        lin(c,0,0,0,800,[(0,(.01,.05,.07,.25)),(.6,(.01,.04,.06,.65)),(1,(.0,.02,.03,.97))],c.rectangle(-60,-60,1240,840) or 1)
        c.rectangle(-60,770,1240,1300);lin(c,0,770,0,1920,[(0,(.66,.82,.75)),(.4,(.50,.68,.62)),(1,(.20,.33,.31))],1)
        c.set_source_rgba(.08,.24,.24,.5);c.set_line_width(6)
        for i in range(-1,7):c.move_to(i*200-60,860);c.line_to(i*200-60,2000);c.stroke()
        for y in(1060,1260,1460,1660,1860):c.move_to(-60,y);c.line_to(1140,y);c.stroke()
        c.rectangle(-60,765,1240,95);lin(c,0,765,0,860,[(0,(.97,1,.96)),(.3,(.85,.94,.89)),(1,(.62,.76,.71))],1);c.rectangle(-60,858,1240,8);c.set_source_rgba(.03,.14,.15,.6);c.fill()
        rr(c,60,785,150,58,6);c.set_source_rgb(.95,.96,.92);c.fill();text(c,'3.0 m',135,829,44,(.75,.18,.12),True,.5)
        for x in(330,750):
            c.set_line_cap(C.LINE_CAP_ROUND)
            for w,k in((62,(.03,.10,.11)),(52,(.48,.60,.61)),(30,(.78,.87,.87)),(9,(1,1,1))):c.set_source_rgb(*k);c.set_line_width(w);c.move_to(x,905);c.curve_to(x,360,x,300,x,330);c.line_to(x,720);c.stroke()
            ell(c,x,912,54,22);c.set_source_rgb(.35,.46,.47);c.fill()
        for y in(560,690):rr(c,330,y,420,34,10);c.set_source_rgba(.42,.56,.58,.75);c.fill()
        c.set_line_cap(C.LINE_CAP_BUTT)
        prints(c,q,[(x,z,a,d,1) for x,z,a,d in((.085,.235,math.pi,1),(-.10,.07,math.pi+.05,-1),(.07,-.16,math.pi,1))][:n],a=.66)
        r=np.random.RandomState(3)
        for x in(330,750):
            for _ in range(5):ell(c,x+r.uniform(-16,16),r.uniform(380,700),4,r.uniform(6,12));c.set_source_rgba(.9,1,1,.9);c.fill()
    return vig(layer(p),.5)
# ---- tiles from straight above
def tiles(n,k=0):
    PX=900;q=lambda X,z:(540+X*PX,1560-z*PX)
    def b():
        def p(c):
            lin(c,0,0,0,1920,[(0,(.14,.30,.30)),(1,(.14,.30,.30))]);r=np.random.RandomState(9)
            for j in range(-1,11):
                for i in range(-1,7):v=r.uniform(.92,1.04);rr(c,i*184-40,j*184-40,176,176,7);lin(c,0,j*184-40,0,j*184+136,[(0,(.60*v,.79*v,.72*v)),(1,(.50*v,.69*v,.63*v))],1)
        return layer(p)
    S,c=surf();base=memo('tb',b);o=[(-.10+.20*(i%2),.06+.34*i,.03,(1 if i%2 else -1),1) for i in range(n)];prints(c,q,o,a=.62)
    u=np.ndarray((BH,BW,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1));return (base*(1-u[:,:,3:4]/255.)+u[:,:,2::-1]).clip(0,255).astype(np.uint8)
# ---- his chair
def chair():
    Y,f,h=520,1000,1.6;q=lambda X,z:(540+X*f/z,Y+h*f/z)
    def p(c):
        lin(c,0,0,0,1020,[(0,(.20,.38,.38)),(1,(.50,.71,.66))]);c.set_source_rgba(.07,.24,.24,.35);c.set_line_width(4)
        for i in range(9):c.move_to(i*140-20,0);c.line_to(i*140-20,1020);c.stroke()
        for i in range(9):c.move_to(-60,i*120);c.line_to(1140,i*120);c.stroke()
        c.rectangle(-60,500,1240,56);c.set_source_rgb(.78,.27,.17);c.fill()
        c.rectangle(-60,1000,1240,1000);lin(c,0,1000,0,1920,[(0,(.52,.70,.64)),(1,(.13,.22,.21))],1)
        c.set_source_rgba(.07,.24,.24,.45)
        for i in range(-12,13):c.move_to(*q(i*.3,3.33));c.line_to(*q(i*.3,1));c.stroke()
        for z in(3,2.7,2.4,2.1,1.8,1.5,1.2):c.move_to(-60,q(0,z)[1]);c.line_to(1140,q(0,z)[1]);c.stroke()
        rad(c,540,330,760,(1,.95,.75),.30)
        ell(c,545,1120,330,62);c.set_source_rgba(.02,.10,.11,.60);c.fill();ell(c,480,1112,170,18);c.set_source_rgba(.8,1,.97,.28);c.fill()
        for x0,x1 in((385,360),(695,720)):   # back legs, front legs
            c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(.18,.25,.26);c.set_line_width(20);c.move_to(x0+(20 if x0<540 else -20),800);c.line_to(x0+(25 if x0<540 else -25),1060);c.stroke()
            c.set_source_rgb(.62,.70,.70);c.set_line_width(24);c.move_to(x0,830);c.line_to(x1,1115);c.stroke()
        for x in(400,680):c.set_source_rgb(.55,.63,.63);c.set_line_width(22);c.move_to(x,810);c.line_to(x,430);c.stroke()
        rr(c,375,395,330,230,40);lin(c,0,395,0,625,[(0,(.94,.62,.20)),(1,(.68,.38,.10))],1)
        poly(c,[(385,765),(695,765),(735,850),(345,850)]);lin(c,0,765,0,850,[(0,(.70,.40,.11)),(1,(.95,.64,.22))],1);rr(c,343,846,394,26,10);c.set_source_rgb(.50,.27,.07);c.fill()
        # his jacket over the back, his cap on the seat
        c.move_to(360,410);c.curve_to(420,365,660,365,720,410);c.curve_to(765,520,770,650,750,735);c.line_to(640,715);c.line_to(560,745);c.line_to(520,745);c.line_to(440,715);c.line_to(330,735);c.curve_to(310,650,315,520,360,410);c.close_path();lin(c,320,0,760,0,[(0,(.05,.09,.17)),(.3,(.12,.19,.32)),(.7,(.10,.16,.28)),(1,(.04,.07,.14))],1)
        c.set_source_rgba(0,0,0,.5);c.set_line_width(5);c.move_to(540,395);c.line_to(540,742);c.stroke()
        for d in(-1,1):c.move_to(540+d*130,425);c.curve_to(540+d*165,520,540+d*160,640,540+d*140,722);c.stroke()
        for d in(-1,1):poly(c,[(540,400),(540+d*70,388),(540+d*52,470)]);c.set_source_rgb(.17,.25,.40);c.fill()
        rr(c,585,500,100,34,5);c.set_source_rgb(.90,.92,.88);c.fill();text(c,'GUARD',635,527,25,(.05,.09,.16),True,.5)
        ell(c,520,792,100,42);c.set_source_rgb(.06,.10,.19);c.fill();ell(c,520,768,86,44);c.set_source_rgb(.12,.19,.32);c.fill();c.new_path();c.arc(520,778,15,0,7);c.set_source_rgb(.88,.80,.48);c.fill();c.move_to(425,800);c.curve_to(460,845,580,845,615,800);c.curve_to(570,822,470,822,425,800);c.set_source_rgb(.02,.03,.06);c.fill()
        # flowers somebody left
        c.save();c.translate(850,1120);c.rotate(-.28);poly(c,[(-62,-170),(62,-170),(14,40),(-14,40)]);lin(c,-60,0,60,0,[(0,(.95,.95,.90)),(1,(.68,.72,.68))],1)
        for x,y in((-46,-182),(0,-212),(44,-184),(-20,-160),(26,-156)):
            for i in range(7):ell(c,x+17*math.cos(i*.9),y+17*math.sin(i*.9),15,15);c.set_source_rgb(.97,.95,.90) if (x+i)%3 else c.set_source_rgb(.86,.84,.80);c.fill()
            c.new_path();c.arc(x,y,9,0,7);c.set_source_rgb(.92,.70,.20);c.fill()
        c.restore();c.save();c.translate(795,1135);c.rotate(-.1);c.rectangle(-52,-32,104,64);c.set_source_rgb(1,1,.96);c.fill();c.set_source_rgba(.2,.25,.3,.8);c.set_line_width(4)
        for j in range(3):c.move_to(-36,-14+j*15);c.line_to(36-j*12,-14+j*15);c.stroke()
        c.restore();c.set_line_cap(C.LINE_CAP_BUTT)
        prints(c,q,[(-.16,1.75,.05,-1,1),(.05,2.02,.05,1,1),(-.13,2.28,.03,-1,1),(.05,2.33,.0,1,1)],a=.75)
    return vig(layer(p),.5)
# ---- the new guard, head and shoulders
def man(look=(0,0),mouth=0,pale=0.,phone=False,wide=0.):
    mix=lambda a,b:tuple(x+(y-x)*pale for x,y in zip(a,b));sk=mix((.56,.37,.27),(.55,.47,.42));sd=tuple(v*.70 for v in sk);li=tuple(min(1,v*1.16) for v in sk)
    def bg():
        def p(c):
            lin(c,0,0,0,1920,[(0,(.16,.35,.36)),(.6,(.36,.60,.57)),(1,(.12,.22,.22))]);c.set_source_rgba(.85,1,.97,.14);c.set_line_width(6)
            for i in range(9):c.move_to(i*140-20,0);c.line_to(i*140-20,1920);c.stroke()
            for i in range(16):c.move_to(-60,i*130);c.line_to(1140,i*130);c.stroke()
            for x in(90,820):c.rectangle(x,120,190,620);lin(c,0,120,0,740,[(0,(.55,.80,.86)),(1,(.82,.95,.94))],1);c.rectangle(x+90,120,9,620);c.set_source_rgb(.10,.22,.23);c.fill()
            c.rectangle(-60,980,1240,80);c.set_source_rgb(.76,.27,.17);c.fill()
        return cv2.GaussianBlur(layer(p),(0,0),11)
    b=memo('mbg',bg)
    def p(c):
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.translate(540,0)
        # body
        c.move_to(-120,900);c.curve_to(-330,960,-440,1010,-470,1240);c.line_to(-500,2000);c.line_to(500,2000);c.line_to(470,1240);c.curve_to(440,1010,330,960,120,900);c.close_path();lin(c,-470,0,470,0,[(0,(.05,.08,.15)),(.35,(.13,.19,.31)),(1,(.05,.075,.14))],1)
        for d in(-1,1):
            poly(c,[(d*135,915),(d*330,985),(d*330,2000),(d*12,2000),(d*12,1210)]);lin(c,0,920,0,1900,[(0,(.90,.93,.22)),(.5,(.72,.78,.14)),(1,(.36,.40,.07))],1)
            poly(c,[(d*12,1380),(d*330,1380),(d*330,1450),(d*12,1450)]);c.set_source_rgb(.80,.85,.85);c.fill();poly(c,[(d*200,938),(d*262,960),(d*262,1380),(d*200,1380)]);c.fill()
        c.rectangle(-78,720,156,230);lin(c,0,780,0,930,[(0,[v*.62 for v in sk]),(1,sd)],1);poly(c,[(-80,900),(0,1030),(80,900),(100,960),(0,1130),(-100,960)]);c.set_source_rgb(.90,.92,.90);c.fill();poly(c,[(-26,1010),(26,1010),(36,1210),(0,1260),(-36,1210)]);c.set_source_rgb(.06,.08,.13);c.fill()
        # head
        for d in(-1,1):ell(c,d*168,610,28,50);c.set_source_rgb(*sd);c.fill()
        def face():c.move_to(-165,540);c.curve_to(-172,700,-120,850,0,856);c.curve_to(120,850,172,700,165,540);c.curve_to(160,360,-160,360,-165,540);c.close_path()
        face();lin(c,-165,0,165,0,[(0,sd),(.3,sk),(.6,li),(1,sd)],1)
        face();c.save();c.clip();lin(c,0,480,0,590,[(0,(.05,.03,.03,.75)),(1,(.05,.03,.03,0))],c.rectangle(-180,440,360,150) or 1)
        r=np.random.RandomState(1);c.set_source_rgba(.06,.04,.04,.20)
        for _ in range(420):
            x,y=r.uniform(-160,160),r.uniform(700,860)
            if (x/150)**2+((y-620)/225)**2>.62 and not(abs(x)<62 and y<775):c.new_path();c.arc(x,y,2.6,0,7);c.fill()
        c.restore()
        # cap
        c.move_to(-178,535);c.curve_to(-205,300,-110,262,0,258);c.curve_to(110,262,205,300,178,535);c.curve_to(90,490,-90,490,-178,535);c.close_path();lin(c,-180,0,180,0,[(0,(.05,.08,.15)),(.4,(.16,.23,.37)),(1,(.05,.08,.15))],1)
        c.move_to(-186,528);c.curve_to(-120,455,120,455,186,528);c.curve_to(120,560,60,548,0,548);c.curve_to(-60,548,-120,560,-186,528);c.close_path();lin(c,0,470,0,555,[(0,(.10,.14,.24)),(1,(.02,.03,.06))],1)
        rr(c,-82,368,164,58,8);c.set_source_rgb(.90,.92,.88);c.fill();text(c,'SECURITY',0,408,31,(.05,.09,.16),True,.5)
        # eyes
        dx,dy=look;op=21+9*wide
        for d in(-1,1):
            x=d*68;y=628
            def eye():c.move_to(x-37,y+3);c.curve_to(x-18,y-op,x+18,y-op,x+37,y+3);c.curve_to(x+18,y+op*.85,x-18,y+op*.85,x-37,y+3);c.close_path()
            eye();c.set_source_rgb(.93,.93,.90);c.fill();c.save();eye();c.clip()
            ix,iy=x+dx*15,y+dy*10;c.new_path();c.arc(ix,iy,15,0,7);c.set_source_rgb(.20,.11,.06);c.fill();c.arc(ix,iy,7.5,0,7);c.set_source_rgb(.01,.01,.01);c.fill();c.arc(ix+5,iy-6,3.6,0,7);c.set_source_rgb(1,1,1);c.fill()
            lin(c,0,y-op,0,y,[(0,(0,0,0,.45)),(1,(0,0,0,0))],c.rectangle(x-40,y-op,80,op) or 1);c.restore();c.new_path()
            if dy>.4:c.move_to(x-38,y+3);c.curve_to(x-18,y-op-2,x+18,y-op-2,x+38,y+3);c.curve_to(x+18,y-op*.30,x-18,y-op*.30,x-38,y+3);c.set_source_rgb(*sd);c.fill()
            c.set_source_rgb(.07,.04,.04);c.set_line_width(5);c.move_to(x-38,y+3);c.curve_to(x-18,y-op,x+18,y-op,x+38,y+3);c.stroke()
            br=9*wide;c.set_line_width(13);c.set_source_rgb(.06,.04,.04);c.move_to(x-d*26,y-43-br*1.6);c.curve_to(x,y-51-br,x+d*22,y-49-br,x+d*42,y-37-br*.3);c.stroke()
        c.set_source_rgba(*[v*.5 for v in sk],.75);c.set_line_width(6);c.move_to(-16,650);c.curve_to(-20,690,-36,718,-26,730);c.curve_to(-12,742,12,742,26,730);c.stroke()
        if mouth:ell(c,0,785,38,7+15*mouth);c.set_source_rgb(.14,.04,.04);c.fill();c.set_source_rgb(*[v*w for v,w in zip(sk,(.85,.68,.66))]);c.set_line_width(9);ell(c,0,785,40,8+15*mouth);c.stroke()
        else:c.set_source_rgb(*[v*w for v,w in zip(sk,(.62,.45,.45))]);c.set_line_width(8);c.move_to(-42,788);c.curve_to(-15,781,15,781,42,788+3*wide);c.stroke()
        if phone:   # at his ear, on our right
            for w,k in((176,(.03,.05,.10)),(160,(.10,.15,.26))):c.set_source_rgb(*k);c.set_line_width(w);c.move_to(262,880);c.line_to(385,1290);c.line_to(430,1130);c.stroke()
            c.set_source_rgba(.3,.4,.6,.25);c.set_line_width(20);c.move_to(222,900);c.line_to(330,1270);c.stroke()
            c.save();c.translate(196,690);c.rotate(-.14);rr(c,-30,-165,58,330,16);c.set_source_rgb(.015,.02,.025);c.fill();c.rectangle(-32,-140,5,280);c.set_source_rgb(.65,.95,1);c.fill()
            rr(c,8,-30,96,190,42);c.set_source_rgb(*sk);c.fill()
            for i in range(4):
                for w,k in((45,sd),(36,sk),(14,li)):c.set_source_rgb(*k);c.set_line_width(w);c.move_to(72,-28+i*45);c.line_to(-8,-36+i*45);c.stroke()
            c.restore()
    def al():
        S,c=surf();p(c);return np.ndarray((BH,BW,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1)).copy()
    u=al();return vig((b*(1-u[:,:,3:4]/255.)+u[:,:,2::-1]).clip(0,255).astype(np.uint8),.5)
# ---- the last scene: looking along the deck at him
def deck(n,lit=0):
    Y,f,h=640,1250,1.6;q=lambda X,z,y=0:(540+X*f/z,Y+(h-y)*f/z)
    def b():
        def p(c):
            B=8.5;lin(c,0,0,0,1920,[(0,(.05,.12,.13)),(1,(.05,.12,.13))])
            a,e=q(-4,B,4.2),q(4,B);c.rectangle(-60,a[1],1240,e[1]-a[1]);lin(c,0,a[1],0,e[1],[(0,(.17,.33,.33)),(1,(.44,.65,.60))],1)
            c.set_source_rgba(.06,.22,.22,.35);c.set_line_width(3)
            for i in range(-14,15):x=q(i*.3,B)[0];c.move_to(x,a[1]);c.line_to(x,e[1]);c.stroke()
            for i in range(14):y=q(0,B,i*.3)[1];c.move_to(-60,y);c.line_to(1140,y);c.stroke()
            c.rectangle(-60,-60,1240,a[1]+62);lin(c,0,0,0,a[1],[(0,(.03,.07,.08)),(1,(.10,.19,.20))],1)
            y=q(0,B,1.5)[1];c.rectangle(-60,y,1240,16);c.set_source_rgb(.76,.27,.17);c.fill()
            x0,y0=q(.95,B,2.15);x1,y1=q(2.25,B);c.rectangle(x0-10,y0-10,x1-x0+20,y1-y0+10);c.set_source_rgb(.80,.90,.85);c.fill();c.rectangle(x0,y0,x1-x0,y1-y0);c.set_source_rgb(.02,.06,.065);c.fill()
            rr(c,x0+20,y0-82,150,56,6);c.set_source_rgb(.08,.62,.34);c.fill();text(c,'EXIT',x0+95,y0-40,42,(1,1,1),True,.5);rad(c,x0+95,y0-50,260,(.2,1,.6),.30)
            poly(c,[q(-9,B),q(9,B),q(9,1),q(-9,1)]);lin(c,0,e[1],0,1920,[(0,(.58,.77,.70)),(.45,(.40,.58,.53)),(1,(.10,.17,.17))],1)
            c.set_source_rgba(.06,.22,.22,.45)
            zz=B
            while zz>1:c.set_line_width(7/zz);c.move_to(-60,q(0,zz)[1]);c.line_to(1140,q(0,zz)[1]);c.stroke();zz-=.3
            for i in range(-20,21):poly(c,[q(i*.3-.006,B),q(i*.3+.006,B),q(i*.3+.006,1),q(i*.3-.006,1)]);c.fill()
            # pool edge on the left
            poly(c,[q(-.95,B),q(-.95,1),(-900,1920),(-900,q(0,B)[1])]);c.set_source_rgb(.82,.92,.87);c.fill()
            poly(c,[q(-1.15,B-.3),q(-1.15,1),(-900,1920),(-900,q(0,B-.3)[1])]);lin(c,0,e[1],0,1700,[(0,(.10,.38,.43)),(1,(.01,.07,.09))],1)
        return layer(p)
    def p(c):
        for m in range(n):   # narrator's own steps: toes point away from us
            z=2.55+m*.27;prints(c,lambda X,zz:q(X,zz),[(.04+(.10 if m%2 else -.10),z,0,(1 if m%2 else -1),1)],a=.80)
        x,y=q(.06,5.1);s=(y-q(0,5.1,1.8)[1])/1000;standing(c,x,y,s,lit)
    S,c=surf();bg=memo('db',b);p(c);u=np.ndarray((BH,BW,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1));return vig((bg*(1-u[:,:,3:4]/255.)+u[:,:,2::-1]).clip(0,255).astype(np.uint8),.6)
def standing(c,x,y,s,lit):
    """The new guard, full length, phone at his ear, torch in the other hand. 1000 units tall."""
    N=(.10,.15,.26);N2=(.05,.08,.15);sk=(.54,.45,.40)
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    ell(c,0,0,200,26);c.set_source_rgba(0,.06,.07,.5);c.fill()
    for d in(-1,1):
        poly(c,[(d*4,-500),(d*108,-500),(d*100,-30),(d*26,-30)]);lin(c,-110,0,110,0,[(0,N2),(.5,(.08,.12,.20)),(1,N2)],1)
        rr(c,d*66-42,-50,84,52,18);c.set_source_rgb(.02,.025,.03);c.fill()
    # arm with phone (our right): upper arm down, forearm back up to the ear
    c.set_source_rgb(*N2);c.set_line_width(58);c.move_to(128,-770);c.line_to(192,-610);c.line_to(106,-845);c.stroke()
    c.move_to(-60,-832);c.curve_to(-135,-815,-150,-780,-146,-700);c.line_to(-120,-470);c.line_to(120,-470);c.line_to(146,-700);c.curve_to(150,-780,135,-815,60,-832);c.close_path();c.set_source_rgb(*N);c.fill()
    for d in(-1,1):
        poly(c,[(d*58,-830),(d*118,-808),(d*122,-480),(d*5,-480),(d*5,-720)]);c.set_source_rgb(.84,.88,.20);c.fill();poly(c,[(d*5,-585),(d*121,-585),(d*122,-555),(d*5,-555)]);c.set_source_rgb(.90,.95,.95);c.fill()
    # torch arm
    c.set_source_rgb(*N);c.set_line_width(58);c.move_to(-130,-770);c.line_to(-172,-620);c.line_to(-128,-560);c.stroke();c.new_path();c.arc(-112,-548,27,0,7);c.set_source_rgb(*sk);c.fill()
    c.save();c.translate(-104,-548);c.rotate(.5 if not lit else 0);rr(c,-26,-26,52,80,12);c.set_source_rgb(.05,.05,.06);c.fill();c.restore()
    c.rectangle(-28,-860,56,50);c.set_source_rgb(*[v*.65 for v in sk]);c.fill()
    ell(c,0,-905,58,76);c.set_source_rgb(*sk);c.fill()
    c.move_to(-66,-918);c.curve_to(-76,-1015,76,-1015,66,-918);c.curve_to(30,-936,-30,-936,-66,-918);c.set_source_rgb(*N);c.fill();c.move_to(-70,-915);c.curve_to(-40,-948,40,-948,70,-915);c.curve_to(30,-905,-30,-905,-70,-915);c.set_source_rgb(*N2);c.fill()
    for d in(-1,1):ell(c,d*22,-895,11,8.5);c.set_source_rgb(.96,.96,.94);c.fill();ell(c,d*22,-894 if lit else -891,5,5);c.set_source_rgb(.03,.02,.02);c.fill()
    ell(c,0,-854,12,8);c.set_source_rgb(.16,.05,.05);c.fill()
    c.save();c.translate(66,-880);c.rotate(-.1);rr(c,-10,-52,20,106,6);c.set_source_rgb(.02,.02,.025);c.fill();c.restore();rr(c,58,-900,48,62,20);c.set_source_rgb(*sk);c.fill()
    c.restore()
def beam(a,x,y,k):
    """Torch pointed straight at us."""
    d=np.sqrt((GX-x)**2+(GY-y)**2);g=(np.exp(-(d/60)**2)*1.3+np.exp(-d/190)*.75+np.exp(-((GY-y)/10)**2-((GX-x)/420)**2)*.5)*k;return np.clip(a+g[...,None]*np.array((255,246,215),np.float32),0,255).astype(np.uint8)
Yt=640+1250*(1.6-.53*1.8)/5.1
def steps(f):
    """Times at which the footsteps land in the last scenes."""
    T={r['scene']:r for r in f.T};a=T['toward']['start'];b=T['stop']['start'];return [a+.1+i*(b-a-.15)/4 for i in range(5)]
def frame(sc,i,t,d,T,f):
    u=t/d
    if sc=='hook':
        a=move(memo(('h',8),lambda:hall(PATH)),1.03+.13*u,.55,.50);return a
    if sc=='wet':n=2+min(3,int(u*5));return torch(move(memo(('t',n),lambda:tiles(n)),1.04+.08*u,.5,.45),540+30*math.sin(t*2),1130-620*ez(u*1.1),430,.42)
    if sc=='guard':return torch(move(memo('lo',lockers),1.16+.06*u,.3+.4*ez(u),.36),250+620*ez(u),640+50*math.sin(t*2.2),400,.42)
    if sc=='deep':
        if u<.56:n=min(3,int(u*6.5));return move(memo(('la',n),lambda:ladder(n)),1.03+.16*u,.5,.50)
        n=min(8,3+int((u-.56)*15));return move(memo(('h',n),lambda:hall(PATH[:n])),1.28+.1*u,.56,.60)
    if sc=='look':
        if u<.52:return torch(move(memo(('h',0),hall),1.25,.25+.5*u,.38),240+900*u,560+40*math.sin(t*3),330,.45)
        return torch(move(memo('lo',lockers),1.30,.75-.3*u,.5),860-560*(u-.52)/.48,800,360,.34)
    if sc=='chair':return move(memo('ch',chair),1.05+.16*ez(u),.52,.46,dy=-90)
    if sc=='new':
        return move(memo('m0',lambda:man((.5,0))),1.05+.10*u,.5,.34)
    if sc=='tell':
        if u<.5:return torch(move(memo(('h',8),lambda:hall(PATH)),1.62+.15*u,.60,.62),600-60*u,900+60*math.sin(t*2),430,.42)
        return move(memo('m1',lambda:man((-.7,.1))),1.19+.08*u,.5,.34)
    if sc=='stare':
        if u<.36:return torch(move(memo(('t',4),lambda:tiles(4)),1.2+.2*u,.5,.45),540+30*math.sin(t*3),800,430,.42)
        k=round(ez((u-.42)*2.4)*8)/8;return move(memo(('ms',k),lambda:man((-.1,1),0,k,False,k)),1.06+.26*u,.5,.33)
    if sc=='call':
        sp=f.T[i]['speech'];m=round(abs(math.sin(t*9))*3)/3 if t>sp*.58 and t<sp+.1 else 0
        return move(memo(('mc',m),lambda:man((-.1,.8 if t<sp*.5 else 1),m,1,True,1)),1.07+.10*u,.52,.36)
    n=sum(T>=x for x in steps(f));v=T-f.fall
    if sc=='toward':return move(memo(('d',n),lambda:deck(n)),1.34+.14*u,.52,.50,dy=-150)
    if sc=='stop':
        if u<.45:return move(memo(('d',5),lambda:deck(5)),1.50+.06*u,.52,.50,dy=-165)
        return move(memo(('t',5),lambda:tiles(5)),1.16+.10*u,.5,.30)
    if v<1.75:
        k=ez((v-.55)*2.5);z=1.52+.10*u;a=move(memo(('d',5,k>0),lambda:deck(5,k>0)),z,.52,.50,dy=-170)
        return beam(a,540*1.04+(510-561.6)*z,960-170+(Yt-960)*z,k*(.8+.2*math.sin(T*31)*(1 if int(T*12)%5==0 else 0))) if k>0 else a
    if v<2.5:   # one more step, much closer to him
        return cv2.convertScaleAbs(move(memo(('d',7,1),lambda:deck(7,1)),1.75+.25*(v-1.75),.52,.50,dy=-170),alpha=1. if int(T*15)%4 else .35)
    return None
def sounds(m,f):
    T={r['scene']:r for r in f.T};at=lambda s,k=0.:T[s]['start']+T[s]['speech']*k;en=lambda s:at(s,1)
    m.drone(.07,52);m.noise(90,260,.03);m.noise(300,900,.008,wave=.13)
    def step(x,g=.3):m.thud(x,g*.7);m.static(x+.01,g*.32);m.drip(x+.07,g*.16)
    q=.15
    while q<at('stop')-.1:m.drip(q,.07);m.drip(q+.31,.03);q+=1.9
    for j in range(3):step(at('wet')+.15+j*.5,.34)
    m.creak(at('guard',.45),.05,.7);m.boom(at('deep'),.4)
    for j in range(5):step(at('deep',.15)+j*.52,.28)
    m.bell(en('chair')+.05,392,.04);m.boom(at('chair',.5),.45)
    m.swell(at('stare'),en('call'),.035);m.heartbeat(at('stare',.5),at('toward'),.26)
    m.boom(at('call',.62),.5)
    for x in steps(f):step(x,.62)
    m.swell(at('toward'),at('stop',.9),.07);m.boom(f.fall+.1,.55);m.static(f.fall+.58,.16);m.swell(f.fall+.6,f.fall+2.5,.09)
    step(f.fall+1.75,.95);step(f.fall+2.05,.95);m.boom(f.fall+1.75,.8);m.silence(f.fall+2.5)
