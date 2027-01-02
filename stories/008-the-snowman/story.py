from engine import *
TITLE="I didn't build the snowman in my garden"
DESCRIPTION="He was down by the fence on Monday. He isn't any more.\n\n#shorts #scarystories #snow #horror"
TAGS=["scary stories","snowman","winter horror","horror shorts","creepy story"]
VOICE="bf_emma";SPEED=.93
RED=("wearing my scarf.","Looking up.","He wasn't.")
LINES=[("hook","I didn't build the snowman in my garden.",.45),
("prints","And there were no footprints around him. Just clean, smooth snow.",.55),
("mon","On Monday, he was down by the fence.",.45),
("tue","On Tuesday, he was under the apple tree.",.5),
("wed","On Wednesday, he was wearing my scarf.",.65),
("hall","That scarf had been hanging in my hall.",.7),
("lock","So I locked every door, and watched him until it got dark.",.7),
("under","In the morning, he was right below my window. Looking up.",.9),
("rain","Then, at last, it began to rain.",.6),
("drip","I lay in bed, and listened to him melt.",1.),
("gone","By morning, all the snow was gone.",.8),
("still","He wasn't.",3.6)]
CA={}
def memo(k,f):
    if k not in CA:CA[k]=f()
    return CA[k]
def layer(p):
    S,c=surf();p(c);return arr(S)
def cut(p):
    """A see-through layer: colour and how much of the picture below still shows."""
    S,c=surf();p(c);o=np.ndarray((BH,BW,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1));return o[:,:,2::-1].copy(),1-o[:,:,3:4]/np.float32(255)
def over(a,l):return (a*l[1]+l[0]).clip(0,255).astype(np.uint8)
def ell(c,x,y,w,h):c.save();c.translate(x,y);c.scale(w,h);c.new_path();c.arc(0,0,1,0,7);c.restore()
def ez(x):x=min(1,max(0,x));return x*x*(3-2*x)
def tint(a,k):return (a*np.array(k,np.float32)).clip(0,255).astype(np.uint8)
OCH=(.72,.13,.13);DK=(.93,.88,.78)
# ---- the snowman: feet at 0,0, about 900 tall, arms hanging down like a person's
def lump(c,x,y,rx,ry,seed,wob=.03):
    r=np.random.RandomState(seed);p=[r.uniform(0,6) for _ in range(4)];c.new_path()
    for i in range(72):
        a=i*math.pi/36;k=1+wob*(math.sin(2*a+p[0])+.7*math.sin(3*a+p[1])+.5*math.sin(5*a+p[2])+.25*math.sin(11*a+p[3]));c.line_to(x+math.cos(a)*rx*k,y+math.sin(a)*ry*k)
    c.close_path()
def ball(c,x,y,rx,ry,seed,wob=.03):
    lump(c,x,y,rx,ry,seed,wob);c.save();c.clip()
    c.save();c.translate(x,y);c.scale(rx,ry);g=C.RadialGradient(-.35,-.45,.05,-.1,-.15,1.25)
    for o,k in((0,(1,1,1)),(.45,(.90,.94,.98)),(.78,(.63,.72,.83)),(1,(.40,.49,.63))):g.add_color_stop_rgba(o,*k,1)
    c.set_source(g);c.paint();c.restore();r=np.random.RandomState(seed+50)
    for _ in range(90):
        u,v=r.normal(0,.55),r.normal(0,.55);l=r.uniform(.02,.07)*rx;ell(c,x+u*rx,y+v*ry,l,l*.6);w=r.choice([0,1]);c.set_source_rgba(*((.45,.55,.70,.13) if w else (1,1,1,.30)));c.fill()
    c.restore()
def scarfy(c,x,y,w,s=1.):
    c.save();c.translate(x,y);c.scale(w*s,w*s)
    def bar(p,q):
        p();c.set_source_rgb(*OCH);c.fill_preserve();c.save();c.clip();c.set_source_rgb(*DK);c.set_line_width(.13);q();c.restore();p();c.set_source_rgba(.25,.10,0,.55);c.set_line_width(.025);c.stroke()
    def tail():poly(c,[(.28,.12),(.66,.08),(.74,1.28),(.34,1.34)])
    bar(tail,lambda:[(c.move_to(0,.42+i*.34),c.line_to(1,.36+i*.34),c.stroke()) for i in range(3)])
    c.set_source_rgb(*OCH);c.set_line_width(.035)
    for i in range(8):c.move_to(.36+i*.05,1.30);c.line_to(.35+i*.055,1.47);c.stroke()
    def band():c.new_path();c.move_to(-1.04,-.20);c.curve_to(-.6,.10,.6,.10,1.04,-.20);c.curve_to(1.14,0,1.10,.16,1.0,.24);c.curve_to(.5,.46,-.5,.46,-1.0,.24);c.curve_to(-1.10,.16,-1.14,0,-1.04,-.20);c.close_path()
    bar(band,lambda:[(c.move_to(u,-.4),c.line_to(u*.94,.6),c.stroke()) for u in(-.85,-.42,.02,.85)])
    c.new_path();rr(c,.24,-.06,.46,.44,.14);c.set_source_rgb(.56,.08,.09);c.fill();c.restore()
def face(c,x,y,r,melt=0.):
    for d in(-1,1):
        yy=y-.16*r+(melt*.55*r if d>0 else melt*.1*r);rad(c,x+d*.36*r,yy,.30*r,(.25,.33,.48),.55);lump(c,x+d*.36*r,yy,.125*r,.135*r,5+d,.06);c.set_source_rgb(.025,.025,.035);c.fill();ell(c,x+d*.36*r-.04*r,yy-.05*r,.03*r,.02*r);c.set_source_rgba(1,1,1,.55);c.fill()
    if melt<.5:
        c.set_source_rgba(.25,.33,.48,.4);ell(c,x+.14*r,y+.22*r,.26*r,.07*r);c.fill();poly(c,[(x-.10*r,y+.02*r),(x+.08*r,y+.18*r),(x+.44*r,y+.26*r)]);c.line_to(x-.07*r,y+.20*r);lin(c,0,y,0,y+.28*r,[(0,(.98,.55,.16)),(1,(.72,.27,.05))],1)
def arms(c):
    for d in(-1,1):
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(.16,.10,.08);c.set_line_width(15);c.move_to(d*150,-585);c.curve_to(d*232,-560,d*246,-440,d*252,-335);c.stroke();c.set_line_width(8)
        for a,l in((-.34,62),(-.10,84),(.12,80),(.36,58)):c.move_to(d*252,-340);c.line_to(d*252+math.sin(a)*l,-340+math.cos(a)*l);c.stroke()
def snowman(c,x,y,s,scarf=False):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,70,-12,330,46);c.set_source_rgba(.28,.38,.56,.42);c.fill()
    ball(c,0,-175,212,190,3);ball(c,0,-490,166,172,4);arms(c);ball(c,0,-745,122,132,9,.02);face(c,0,-745,122)
    for i in range(3):lump(c,2*i,-570+i*72,13,13,i,.07);c.set_source_rgb(.04,.04,.05);c.fill()
    if scarf:scarfy(c,0,-638,128)
    c.restore()
# ---- the garden from the kitchen window
def garden(pos=None,scarf=False,sky=((.62,.72,.84),(.90,.92,.94)),wet=False,zoom=None):
    Y,f,h=600,1100,1.6;q=lambda X,z,y=0:(540+X*f/z,Y+(h-y)*f/z)
    def p(c):
        if zoom:k,x,y=zoom;c.translate(540,800);c.scale(k,k);c.translate(-x,-y)
        lin(c,0,0,0,640,[(0,sky[0]),(1,sky[1])]);cap_=(.95,.97,1) if not wet else (.42,.43,.43)
        rs.seed(11);c.set_source_rgba(.33,.34,.42,.55)
        for x in(-30,190,660,1000):tree(c,x,560,-1.57,105,13)
        for x,w in((60,330),(560,400)):   # roofs beyond
            poly(c,[(x,560),(x,420),(x+w*.5,330),(x+w,420),(x+w,560)]);c.set_source_rgb(.50,.43,.43);c.fill();poly(c,[(x-20,432),(x+w*.5,322),(x+w+20,432),(x+w+20,414),(x+w*.5,296),(x-20,414)]);c.set_source_rgb(*cap_);c.fill()
            c.rectangle(x+w*.72,305,34,90);c.set_source_rgb(.45,.33,.31);c.fill();c.rectangle(x+w*.72-4,296,42,13);c.set_source_rgb(*cap_);c.fill()
            for k in(.25,.62):c.rectangle(x+w*k,435,42,50);c.set_source_rgb(.25,.29,.36);c.fill()
        # ground
        c.rectangle(-60,Y+100,1300,1400)
        if wet:lin(c,0,Y+100,0,1700,[(0,(.36,.40,.27)),(.5,(.27,.32,.18)),(1,(.13,.16,.09))],1)
        else:lin(c,0,Y+100,0,1700,[(0,(.86,.90,.95)),(.3,(.93,.95,.98)),(1,(.66,.75,.87))],1)
        # fences
        n=34
        for i in range(n):
            X=-4.6+i*9.2/n;a=q(X,14,1.85);b=q(X+9.2/n*.92,14,0);v=.9+.1*math.sin(i*5.1);c.rectangle(a[0],a[1],b[0]-a[0],b[1]-a[1]);c.set_source_rgb(.47*v,.30*v,.22*v);c.fill()
        a=q(-4.6,14,1.98);c.rectangle(a[0],a[1]-3,9.2*f/14,13);c.set_source_rgb(*cap_);c.fill()
        for d in(-1,1):
            z=14.
            while z>2.1:
                z2=z*.955;P=[q(d*4.6,z,1.85),q(d*4.6,z2*1.006,1.85),q(d*4.6,z2*1.006),q(d*4.6,z)];poly(c,P);v=.72+.1*math.sin(z*31);c.set_source_rgb(.44*v,.28*v,.22*v);c.fill();z=z2
            poly(c,[q(d*4.6,14,1.86),q(d*4.6,2,1.86),q(d*4.6,2,2.0),q(d*4.6,14,2.0)]);c.set_source_rgb(*cap_);c.fill()
        # shed
        A=lambda X,y,z=11.5:q(X,z,y);poly(c,[A(-4.2,0),A(-4.2,2.1),A(-3.15,2.75),A(-2.1,2.1),A(-2.1,0)]);c.set_source_rgb(.27,.40,.40);c.fill();c.set_source_rgba(.1,.16,.17,.5);c.set_line_width(2)
        for i in range(12):x0=A(-4.2+i*.19,0);c.move_to(*x0);c.line_to(x0[0],A(0,2.1)[1]);c.stroke()
        poly(c,[A(-3.6,0),A(-3.6,1.75),A(-2.75,1.75),A(-2.75,0)]);c.set_source_rgb(.19,.29,.30);c.fill()
        poly(c,[A(-4.4,2.0),A(-3.15,2.78),A(-1.9,2.0),A(-1.9,2.2),A(-3.15,3.02),A(-4.4,2.2)]);c.set_source_rgb(*cap_);c.fill()
        r=np.random.RandomState(4)
        if wet:
            for _ in range(1500):
                z=13*r.uniform(.14,1)**1.3+1.3;x,y=q(r.uniform(-4.4,4.4),z);l=70/z;c.move_to(x,y);c.line_to(x+r.uniform(-.3,.3)*l,y-l);v=r.uniform(.6,1.2);c.set_source_rgba(.34*v,.40*v,.20*v,.7);c.set_line_width(max(1,10/z));c.stroke()
            for X,z,w in((-3.6,12.5,.8),(2.9,13,1.2),(3.3,8,.7),(-2.6,6,.45)):x,y=q(X,z);lump(c,x,y,w*f/z,w*f/z*.16,int(z*7),.06);c.set_source_rgb(.86,.89,.92);c.fill()
            for X,z,w in((.3,4.4,.8),(-1.3,8.2,1.0)):x,y=q(X,z);lump(c,x,y,w*f/z,w*f/z*.16,int(z*5),.05);c.set_source_rgba(.66,.71,.74,.75);c.fill()
        else:
            for _ in range(46):z=12.5*r.uniform(.1,1)**1.4+1.6;x,y=q(r.uniform(-4,4),z);w=r.uniform(.5,1.5)*f/z;ell(c,x,y,w,w*.055);c.set_source_rgba(*((.55,.67,.84,.13) if r.rand()<.5 else (1,1,1,.35)));c.fill()
            for _ in range(260):x,y=q(r.uniform(-4,4),12*r.uniform(.1,1)**1.3+1.2);c.new_path();c.arc(x,y,r.uniform(.8,2.3),0,7);c.set_source_rgba(1,1,1,.9);c.fill()
        # apple tree
        def tr():
            x,y=q(1.45,8.2);ell(c,x+30,y,150,16);c.set_source_rgba(.28,.38,.56,.30);c.fill();c.set_line_cap(C.LINE_CAP_ROUND)
            for dy,k,w in((0,(.20,.14,.13),1),(-5,(.96,.98,1),.34)):
                if dy and wet:break
                rs.seed(23);c.save();c.translate(0,dy);c.set_source_rgb(*k);c.set_line_width(40*w);c.move_to(x,y);c.curve_to(x-10,y-60,x+8,y-110,x,y-150);c.stroke() if not dy else c.new_path()
                for a,l in((-2.35,108),(-1.72,126),(-1.05,116),(-.55,92)):tree(c,x,y-145,a,l,24*w)
                c.restore()
            for a,b in((-95,-245),(70,-285),(135,-190)):c.new_path();c.arc(x+a,y+b,9,0,7);c.set_source_rgb(.62,.13,.10);c.fill()
        if pos and pos[1]>8.2:x,y=q(*pos);snowman(c,x,y,1.78*f/pos[1]/880,scarf);tr()
        else:
            tr()
            if pos:x,y=q(*pos);snowman(c,x,y,1.78*f/pos[1]/880,scarf)
    return vig(layer(p),.28)
def window():
    def p(c):
        w=(.20,.27,.27)
        for x,y,a,b in((-60,-60,118,2100),(1022,-60,160,2100),(-60,-60,1300,150)):c.rectangle(x,y,a,b);c.set_source_rgb(*w);c.fill()
        c.rectangle(58,90,964,1470);c.set_source_rgba(0,0,0,.35);c.set_line_width(10);c.stroke()
        c.rectangle(-60,1560,1300,500);lin(c,0,1560,0,1920,[(0,(.42,.50,.48)),(.12,(.27,.35,.34)),(1,(.10,.14,.14))],1)
        ell(c,250,1640,120,22);c.set_source_rgba(0,0,0,.35);c.fill();poly(c,[(160,1490),(330,1490),(308,1640),(182,1640)]);lin(c,160,0,330,0,[(0,(.72,.34,.20)),(1,(.40,.17,.10))],1)
        r=np.random.RandomState(3);c.set_line_cap(C.LINE_CAP_ROUND)
        for i in range(20):a=r.uniform(-2.5,-.6);l=r.uniform(70,150);c.set_source_rgb(.10,r.uniform(.24,.38),.19);c.set_line_width(13);c.move_to(245,1492);c.curve_to(245+math.cos(a)*l*.5,1492+math.sin(a)*l*.8,245+math.cos(a)*l,1492+math.sin(a)*l,245+math.cos(a)*l*1.25,1500+math.sin(a)*l*.9);c.stroke()
    return cut(p)
FL=[(rs.uniform(0,W),rs.uniform(0,H),rs.uniform(1.6,6.5),rs.uniform(0,6)) for _ in range(150)]
def flakes(a,t,k=1.):
    m=np.zeros((H//2,W//2),np.uint8)
    for x,y,r,q in FL:cv2.circle(m,(int((x+34*math.sin(t*.9+q))%W/2),int((y+t*(55+r*34))%H/2)),max(1,int(r/2)),int(90+22*r),-1,cv2.LINE_AA)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),.9),(W,H));return cv2.add(a,cv2.merge([(m*k).astype(np.uint8)]*3))
def drops(a,t):return cv2.add(a,RAIN[int(t*15)%10])
SK=dict(mon=((.50,.62,.80),(.84,.89,.95)),tue=((.72,.66,.82),(1,.80,.72)),wed=((.66,.68,.66),(.93,.91,.80)),wet=((.50,.54,.56),(.72,.74,.73)))
# ---- close up in the snow
def close(scarf,sky):
    def p(c):
        lin(c,0,0,0,900,[(0,sky[0]),(1,sky[1])])
        for i in range(-1,13):v=.9+.1*math.sin(i*5.1);c.rectangle(i*92,540,86,420);c.set_source_rgb(.53*v,.38*v,.32*v);c.fill()
        c.rectangle(-60,518,1300,34);c.set_source_rgb(.95,.97,1);c.fill();rs.seed(5);c.set_source_rgba(.36,.34,.42,.6);tree(c,930,520,-1.6,150,22);tree(c,90,520,-1.5,120,16)
    def g(c):c.move_to(-60,930);c.curve_to(300,890,800,950,1200,900);c.line_to(1200,2100);c.line_to(-60,2100);c.close_path();lin(c,0,900,0,1900,[(0,(.90,.93,.97)),(.3,(.95,.97,.99)),(1,(.62,.72,.85))],1)
    a=cv2.GaussianBlur(layer(lambda c:(p(c),g(c))),(0,0),7);return vig(over(a,cut(lambda c:snowman(c,540,1330,1.22,scarf))),.30)
# ---- the coats in the hall
def hooks():
    def p(c):
        lin(c,0,0,1080,0,[(0,(.60,.40,.27)),(.5,(.80,.58,.38)),(1,(.52,.34,.23))])
        for i in range(-1,12):
            for j in range(-1,18):
                x,y=i*104+(j%2)*52,j*104;c.set_source_rgba(.45,.22,.14,.38);c.save();c.translate(x,y)
                for k in range(4):c.rotate(math.pi/2);ell(c,0,-17,8,15);c.fill()
                c.restore()
        c.rectangle(-60,1340,1300,800);c.set_source_rgb(.36,.20,.14);c.fill()
        for i in range(5):c.rectangle(-60,1400+i*120,1300,5);c.set_source_rgba(0,0,0,.35);c.fill()
        c.rectangle(-60,1270,1300,84);lin(c,0,1270,0,1354,[(0,(.90,.83,.72)),(1,(.60,.52,.43))],1)
        c.rectangle(-60,372,1300,96);lin(c,0,372,0,468,[(0,(.48,.25,.15)),(1,(.28,.13,.08))],1);c.rectangle(-60,466,1300,14);c.set_source_rgba(0,0,0,.3);c.fill()
        def coat(x,k,l,w):
            c.move_to(x-22,440);c.curve_to(x-w*.6,500,x-w*.75,600,x-w*.8,760);c.line_to(x-w,l);c.curve_to(x-w*.4,l+26,x+w*.4,l+26,x+w,l);c.line_to(x+w*.8,760);c.curve_to(x+w*.75,600,x+w*.6,500,x+22,440);c.close_path();lin(c,x-w,0,x+w,0,[(0,[v*.45 for v in k]),(.35,k),(.6,[v*.8 for v in k]),(1,[v*.35 for v in k])],1)
            c.set_source_rgba(0,0,0,.35);c.set_line_width(6)
            for d in(-.45,.03,.5):c.move_to(x+d*40,520);c.curve_to(x+d*w*.6,700,x+d*w*.8,900,x+d*w*1.1,l);c.stroke()
            for i in range(4):c.new_path();c.arc(x+18,640+i*96,10,0,7);c.set_source_rgb(.12,.07,.05);c.fill()
        coat(165,(.20,.34,.38),1130,165);coat(930,(.30,.20,.34),1060,160)
        for x in(165,548,930):
            c.set_source_rgb(.88,.70,.34);c.set_line_width(17);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(x,408);c.curve_to(x,500,x+56,500,x+52,446);c.stroke();rr(c,x-20,388,40,54,12);c.fill();c.new_path();c.arc(x+52,442,13,0,7);c.fill()
        # wool left on the hook, snow left on the floor
        c.set_source_rgb(*OCH);c.set_line_width(5);c.move_to(575,490);c.curve_to(560,560,610,590,580,668);c.stroke()
        ell(c,560,1480,250,38);c.set_source_rgba(.75,.85,.92,.38);c.fill()
        for x,y,r in((500,1452,62),(585,1462,80),(665,1478,40),(425,1482,30)):ball(c,x,y,r,r*.55,x,.05)
        rad(c,548,620,640,(1,.86,.6),.28)
    return vig(layer(p),.55)
# ---- from the bedroom: looking straight down on him
def down(melt=0.,man=None,lid=1.):
    wet=man is not None
    def p(c):
        r=np.random.RandomState(8)
        if wet:
            lin(c,0,0,0,1920,[(0,(.33,.37,.23)),(1,(.20,.24,.14))])
            for _ in range(5200):
                x,y=r.uniform(-20,1100),r.uniform(-20,1940);a=r.uniform(-2.3,-.8);l=r.uniform(12,34);v=r.uniform(.5,1.35);c.move_to(x,y);c.line_to(x+math.cos(a)*l,y+math.sin(a)*l);c.set_source_rgba(.32*v,.38*v,.19*v,.8);c.set_line_width(3);c.stroke()
            for x,y,w,h in((90,230,210,90),(1010,420,190,120),(60,1180,130,80)):lump(c,x,y,w,h,x,.07);c.set_source_rgb(.84,.88,.92);c.fill()
            for x,y,w,h in((560,1120,330,125),(250,760,110,40)):lump(c,x,y,w,h,y,.05);c.set_source_rgba(.56,.62,.65,.72);c.fill();lump(c,x-w*.2,y-h*.3,w*.5,h*.25,y,.05);c.set_source_rgba(.85,.9,.92,.35);c.fill()
        else:
            lin(c,0,0,0,1920,[(0,(.90,.93,.97)),(.6,(.84,.89,.95)),(1,(.62,.71,.83))])
            for _ in range(60):ell(c,r.uniform(0,1080),r.uniform(0,1800),r.uniform(60,230),r.uniform(14,46));c.set_source_rgba(*((.55,.67,.84,.12) if r.rand()<.5 else (1,1,1,.35)));c.fill()
            for _ in range(300):c.new_path();c.arc(r.uniform(0,1080),r.uniform(0,1900),r.uniform(1,2.6),0,7);c.set_source_rgba(1,1,1,.9);c.fill()
        if wet:person(c,man,lid)
        else:
            y=melt*120;ell(c,660,1130,330,110);c.set_source_rgba(.26,.36,.54,.42);c.fill();ball(c,540,1090,178+40*melt,120,3)
            ball(c,540,945+y*.4,212,165-20*melt,4);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(.16,.10,.08)
            for d in(-1,1):
                c.set_line_width(20);c.move_to(540+d*195,905+y*.5);c.curve_to(540+d*285,930+y*.5,540+d*262,1040,540+d*240,1105);c.stroke();c.set_line_width(9)
                for a in(-.4,-.1,.2,.5):c.move_to(540+d*240,1100);c.line_to(540+d*240+math.sin(a)*64,1100+math.cos(a)*64);c.stroke()
            ball(c,540,650+y,238-34*melt,232-20*melt,9,.02+.03*melt);scarfy(c,540,832+y*.8,212);face(c,540,620+y,225,melt)
        c.rectangle(-60,1640,1300,400);lin(c,0,1640,0,1920,[(0,(.62,.60,.57)),(1,(.28,.27,.27))],1);c.rectangle(-60,1620,1300,26 if wet else 70);c.set_source_rgb(*((.45,.44,.42) if wet else (.95,.97,1)));c.fill()
    return vig(layer(p),.45)
def person(c,smile,lid):
    """A man standing where the snowman was, head tipped right back. Seen from above, so he narrows towards the feet."""
    ell(c,640,1235,290,85);c.set_source_rgba(0,0,0,.45);c.fill()
    c.save();c.translate(540,770);c.scale(1.02,1.10);c.translate(-540,-770)
    for d in(-1,1):ell(c,540+d*56,1215,44,58);c.set_source_rgb(.03,.03,.035);c.fill()
    K=(.10,.12,.15)
    poly(c,[(430,960),(650,960),(615,1200),(465,1200)]);c.set_source_rgb(.05,.06,.075);c.fill()
    for d in(-1,1):   # sleeves and hands
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(.065,.08,.10);c.set_line_width(82);c.move_to(540+d*192,880);c.curve_to(540+d*226,960,540+d*205,1030,540+d*186,1075);c.stroke()
        ell(c,540+d*182,1135,27,40);c.set_source_rgb(.56,.63,.68);c.fill();c.set_line_width(12);c.set_source_rgb(.56,.63,.68)
        for a in(-.3,-.1,.12,.34):c.move_to(540+d*182,1150);c.line_to(540+d*182+math.sin(a)*52,1150+math.cos(a)*50);c.stroke()
    c.move_to(330,900);c.curve_to(330,790,420,770,540,770);c.curve_to(660,770,750,790,750,900);c.curve_to(735,1000,690,1080,660,1110);c.line_to(420,1110);c.curve_to(390,1080,345,1000,330,900);c.close_path();lin(c,330,0,750,0,[(0,(.05,.06,.08)),(.35,(.15,.18,.22)),(1,(.04,.05,.065))],1)
    c.set_source_rgba(0,0,0,.5);c.set_line_width(6);c.move_to(540,860);c.line_to(540,1110);c.stroke()
    c.restore()
    # neck, ears, then the face
    c.save();c.translate(540,830);c.scale(.80,.98);c.translate(-540,-830)
    c.rectangle(462,740,156,130);c.set_source_rgb(.24,.30,.36);c.fill()
    for d in(-1,1):ell(c,540+d*160,640,24,52);c.set_source_rgb(.42,.50,.57);c.fill();ell(c,540+d*163,642,11,32);c.set_source_rgb(.18,.22,.29);c.fill()
    def fc():
        c.new_path();c.move_to(540,845);c.curve_to(455,845,400,760,388,660);c.curve_to(372,520,430,440,540,440);c.curve_to(650,440,708,520,692,660);c.curve_to(680,760,625,845,540,845);c.close_path()
    fc();c.save();c.clip();g=C.RadialGradient(500,600,20,540,640,240)
    for o,k in((0,(.80,.86,.89)),(.55,(.66,.74,.79)),(1,(.34,.42,.49))):g.add_color_stop_rgba(o,*k,1)
    c.set_source(g);c.paint()
    lin(c,0,440,0,845,[(0,(.05,.07,.12,.55)),(.3,(.05,.07,.12,0)),(.75,(.05,.07,.12,0)),(1,(.05,.07,.12,.6))])
    for d in(-1,1):
        x=540+d*64;c.save();c.translate(x,622);c.scale(1,.86);rad(c,0,0,104,(.05,.06,.11),1);rad(c,0,0,70,(.05,.05,.09),.9);c.restore()
        c.save();c.translate(540+d*104,742);c.scale(.5,1);rad(c,0,0,96,(.08,.11,.18),.85);c.restore()
        ell(c,x,622,34,max(2,27*lid));c.set_source_rgb(.008,.008,.012);c.fill()
        if lid>.5:ell(c,x-9,612,5,4);c.set_source_rgb(.92,.97,1);c.fill();ell(c,x+10,634,9,3);c.set_source_rgba(.6,.7,.8,.35);c.fill()
        else:c.set_source_rgba(.5,.57,.63,1);ell(c,x,616,35,22);c.fill();c.set_source_rgb(.03,.03,.05);c.set_line_width(5);c.move_to(x-35,622);c.curve_to(x-14,640,x+14,640,x+35,622);c.stroke()
    # nose from slightly below
    c.save();c.translate(548,690);c.scale(.55,1);rad(c,0,-10,66,(.25,.32,.40),.55);c.restore();c.set_source_rgba(1,1,1,.16);c.set_line_width(13);c.move_to(537,610);c.line_to(535,684);c.stroke()
    for d in(-1,1):ell(c,540+d*15,708,8,5);c.set_source_rgba(.06,.06,.09,.85);c.fill()
    w=50+52*smile;u=17*smile;c.move_to(540-w,770-u);c.curve_to(540-w*.5,776+u*.6,540+w*.5,776+u*.6,540+w,770-u);c.set_source_rgb(.10,.07,.10);c.set_line_width(7+4*smile);c.stroke()
    c.restore();c.new_path()
    # cheek lines, stubble, then thin wet hair combed flat by the rain
    c.set_source_rgba(.08,.11,.17,.55);c.set_line_width(5)
    for d in(-1,1):c.move_to(540+d*34,704);c.curve_to(540+d*62,724,540+d*(84+30*smile),748,540+d*(80+36*smile),792);c.stroke()
    for y in(500,522):c.move_to(478,y+4);c.curve_to(510,y-5,570,y-5,602,y+4);c.set_source_rgba(.10,.14,.20,.38);c.set_line_width(4);c.stroke()
    r=np.random.RandomState(3)
    for _ in range(420):
        x,y=r.uniform(410,670),r.uniform(725,840)
        if ((x-540)/132)**2+((y-700)/140)**2<1 and abs(y-772)>12:c.new_path();c.arc(x,y,1.7,0,7);c.set_source_rgba(.05,.07,.10,.5);c.fill()
    c.move_to(384,622);c.curve_to(356,500,420,408,540,404);c.curve_to(660,408,724,500,696,622);c.curve_to(690,570,672,520,636,488);c.curve_to(600,470,575,486,548,478);c.curve_to(510,468,470,470,444,490);c.curve_to(408,520,392,570,384,622);c.close_path();c.set_source_rgb(.035,.035,.045);c.fill()
    c.set_line_width(7);c.set_source_rgb(.035,.035,.045)
    for x0,x1,y1 in((470,462,528),(492,486,512),(566,574,530),(590,602,516)):c.move_to(x0,470);c.curve_to(x0,490,x1,500,x1,y1);c.stroke()
    c.set_source_rgba(.5,.6,.7,.25);c.set_line_width(3)
    for x in range(430,660,22):c.move_to(500+(x-540)*.3,410);c.curve_to(x,424,x+(x-540)*.1,450,x+(x-540)*.14,476);c.stroke()
    c.set_source_rgba(.95,1,1,.7)
    for x,y in((452,690),(612,668),(590,800),(470,560),(655,640)):ell(c,x,y,4,8);c.fill()
    c.restore();scarfy(c,540,838,150)
    for x,y in((235,1215),(290,1250)):lump(c,x,y,20,18,x,.07);c.set_source_rgb(.03,.03,.04);c.fill()
    poly(c,[(800,1200),(905,1232),(806,1232)]);c.set_source_rgb(.92,.45,.10);c.fill()
def eaves():
    def p(c):
        lin(c,0,0,0,1920,[(0,(.05,.08,.15)),(1,(.13,.19,.29))]);rs.seed(4);c.set_source_rgba(.03,.05,.09,.9);tree(c,150,1900,-1.5,300,48);tree(c,960,1950,-1.65,280,44)
        c.rectangle(-60,-60,1300,330);lin(c,0,0,0,270,[(0,(.10,.12,.18)),(1,(.20,.24,.32))],1);lump(c,540,80,760,100,2,.03);c.set_source_rgb(.55,.64,.78);c.fill()
        c.rectangle(-60,250,1300,80);lin(c,0,250,0,330,[(0,(.38,.43,.52)),(.3,(.22,.26,.34)),(1,(.07,.09,.13))],1)
        for x,l,w in ICE:
            c.move_to(x-w,325);c.curve_to(x-w*.6,325+l*.4,x-w*.2,325+l*.8,x,325+l);c.curve_to(x+w*.2,325+l*.8,x+w*.6,325+l*.4,x+w,325);c.close_path();lin(c,x-w,0,x+w,0,[(0,(.45,.58,.76,.9)),(.4,(.90,.96,1,.95)),(1,(.30,.42,.60,.9))],1)
    return vig(layer(p),.5)
ICE=[(70,210,24),(165,340,30),(270,180,22),(372,470,36),(480,260,26),(590,390,32),(700,210,24),(806,520,38),(915,290,27),(1015,380,30)]
def icy(t):
    a=move(memo('ev',eaves),1.06+.02*t,.5,.3);k=(1.06+.02*t)
    for j,(x,l,w) in enumerate(ICE):
        u=(t*1.0+j*.37)%1.3
        px,py=540+(x-540)*k,576+(325+l-576)*k
        if u>.45:
            py+=1500*(u-.45)**2;cv2.ellipse(a,(int(px),int(py)),(5,11),0,0,360,(215,232,250),-1,cv2.LINE_AA)
        else:cv2.circle(a,(int(px),int(py)),int(3+9*u),(205,225,245),-1,cv2.LINE_AA)
    return drops(a,t)
def rainy(a,t):
    """Rain running down the glass, over a blurred view."""
    def m():
        r=np.random.RandomState(6);g=np.zeros((H*2,W),np.float32)
        for _ in range(420):x,y,q=r.randint(0,W),r.randint(0,H),r.uniform(3,11);[cv2.ellipse(g,(x,y+o),(int(q),int(q*1.25)),0,0,360,1,-1,cv2.LINE_AA) for o in(0,H)]
        for _ in range(16):
            x,y,l=r.randint(0,W),r.randint(0,H),r.randint(200,600)
            for o in(-H,0,H):
                for i in range(0,l,8):cv2.circle(g,(int(x+9*math.sin(i*.02+x)),y+i+o),int(3+5*i/l),1,-1)
        g=cv2.GaussianBlur(g,(0,0),2.2);return cv2.Sobel(g,cv2.CV_32F,1,0),cv2.Sobel(g,cv2.CV_32F,0,1),np.mgrid[0:H,0:W].astype(np.float32)
    gx,gy,(Y,X)=memo('rn',m);s=int(H-(t*70)%H);gx,gy=gx[s:s+H],gy[s:s+H];b=cv2.GaussianBlur(a,(0,0),5)
    o=cv2.remap(b,X+gx*130,Y+gy*130,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);return (o+((-gx-gy)*60)[...,None]).clip(0,255).astype(np.uint8)
def view(k,t,z,cx,cy,fl=1.,tn=None):
    a=move(k,z,cx,cy)
    if tn is not None:a=tint(a,tn)
    return flakes(a,t,fl) if fl else a
def glassy(z=1.02):return memo(('wa',z),lambda:move(np.repeat((memo('wn',window)[1]*255).astype(np.uint8),3,2),z).astype(np.float32)/255)
def frame_(a,z=1.02):return over_(a,move(memo('wn',window)[0],z),glassy(z))
def over_(a,f,al):return (a*al+f).clip(0,255).astype(np.uint8)
def frame(sc,i,t,d,T,f):
    u=t/d;sp=f.T[i]['speech']
    if sc=='hook':return view(memo('c0',lambda:close(False,SK['mon'])),T,1.02+.20*ez(u),.5,.26)
    if sc=='prints':
        z=memo('g0',lambda:garden((-.6,13.2),False,SK['mon'],False,(2.5,500,690)))
        return view(z,T,1.5-.48*ez(u*1.1),.5,.40)
    if sc=='mon':return frame_(view(memo('g1',lambda:garden((-.6,13.2),False,SK['mon'])),T,1.03+.55*ez(u),.455,.355))
    if sc=='tue':return frame_(view(memo('g2',lambda:garden((.62,7.3),False,SK['tue'])),T,1.03+.5*ez(u),.52,.38))
    if sc=='wed':
        if t<sp*.5:return frame_(view(memo('g3',lambda:garden((-.1,4.3),True,SK['wed'])),T,1.03+.06*u,.5,.4))
        return view(memo('c1',lambda:close(True,SK['wed'])),T,1.25+.22*u,.5,.29)
    if sc=='hall':return move(memo('hk',hooks),1.45-.40*ez(u*1.15),.52,.27+.14*ez(u))
    if sc=='lock':
        k=ez((u-.15)/.8);a=view(memo('g3',lambda:garden((-.1,4.3),True,SK['wed'])),T,1.06+.25*u,.5,.40,1-.6*k,(1-.80*k,1-.74*k,1-.55*k));return tintw(a,k)
    if sc=='under':
        a=memo('d0',lambda:down());z=1.0+.16*ez(u*1.2) if t<sp*.74 else 1.34+.10*(t-sp*.74);return view(a,T,z,.5,.34 if z>1.3 else .38,.8)
    if sc=='rain':return rainy(tint(move(memo('g3',lambda:garden((-.1,4.3),True,SK['wed'])),1.1+.1*u,.5,.40),(.62,.68,.80)),t)
    if sc=='drip':
        if t<sp*.5:return icy(t)
        m=round(ez((t-sp*.5)/(d-sp*.5))*20)/20;return drops(tint(move(memo(('dm',m),lambda:down(m)),1.05+.14*u,.5,.38),(.36,.44,.66)),T)
    if sc=='gone':return frame_(move(memo('g4',lambda:garden(None,False,SK['wet'],True)),1.05+.14*u,.5,.36+.04*u))
    q=t
    if q>sp+3.2:return None
    sm=round(ez((q-sp-1.25)/1.3)*20)/20;l=1. if not .75<q-sp<.93 else .05
    return tint(move(memo(('mn',sm,l),lambda:down(0,sm,l)),1.02+.75*ez(q/(sp+3.2)),.5,.325),(.66,.74,.86))
def tintw(a,k):
    w=memo('wt',lambda:move(memo('wn',window)[0],1.02).astype(np.float32)*.9);al=glassy();return (a*al+w*(1-.72*k)).clip(0,255).astype(np.uint8)
def sounds(m,f):
    T={r['scene']:r for r in f.T};at=lambda s,k=0.:T[s]['start']+T[s]['speech']*k;en=lambda s:at(s,1)
    m.drone(.08,46);m.noise(180,700,.055,0,at('hall')-.1,wave=.11);m.noise(180,700,.06,at('lock'),at('rain'),wave=.13);m.noise(90,300,.03,at('hall')-.1,at('lock'))
    def crunch(a,g=.2):
        for j in range(7):m.static(a+j*.035+.01*(j%3),g*(.5+.5*math.sin(j)))
    for s in('mon','tue','wed'):m.boom(at(s)-.1,.28);crunch(at(s)-.3,.12);crunch(at(s)-.12,.15)
    m.boom(at('wed',.5),.5);m.swell(at('wed'),en('wed')+.4,.035)
    m.drip(at('hall',.5),.07);m.drip(en('hall')+.2,.08)
    m.thud(at('lock',.10),.5);m.static(at('lock',.13),.12);m.thud(at('lock',.28),.45);m.heartbeat(at('lock',.45),at('under'),.26)
    m.boom(at('under')-.1,.4);m.boom(at('under',.74),.7);m.swell(at('under',.2),en('under')+.3,.04)
    m.noise(1800,7500,.05,at('rain')-.1,at('gone')-.15);m.noise(300,900,.04,at('rain')-.1,at('gone')-.15)
    q=at('drip')
    while q<at('gone')-.2:m.drip(q,.10);q+=.43
    crunch(en('drip')+.1,.22);m.thud(en('drip')+.35,.3)
    q=at('gone')
    while q<at('still'):m.drip(q,.06);q+=.9
    e=en('still');m.boom(at('still')-.1,.85);m.heartbeat(e+.5,e+3,.32,.8);m.swell(at('still'),e+3.15,.055);m.creak(e+1.5,.05,1.);m.silence(e+3.18)
