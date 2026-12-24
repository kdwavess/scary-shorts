from engine import *
TITLE="My dad still dresses up as Santa"
DESCRIPTION="I'm twenty-six. I thought it was sweet that he never stopped.\n\n#shorts #scarystories #christmas #horror"
TAGS=["scary stories","christmas horror","santa","horror shorts","creepy story"]
VOICE="bf_isabella";SPEED=.95
RED=("since you were six.","Right behind us.")
LINES=[("door","My dad still dresses up as Santa.",.35),
("frames","I'm twenty-six. He does it every single year.",.4),
("boots","At midnight, I hear the boots. Then the bell.",.45),
("door2","He stands in my doorway, and he never says a word.",.5),
("bed","Last night, I whispered, goodnight, Dad.",.55),
("finger","He put one finger to his lips.",.7),
("dad","This morning, I thanked him for keeping it up.",.4),
("dad2","He stopped smiling.",.5),
("dad3","He said, I haven't worn that suit since you were six.",.7),
("loft","So we went up to the loft, to find the box.",.45),
("box","The suit was still inside. Folded. Covered in dust.",.65),
("bell","Then we heard the bell.",.8),
("behind","Right behind us.",2.1)]
def santa(c,x,y,s,finger=False,b=1.):
    """Standing figure, feet at x,y, about 1050 tall. b is how much light falls on the front."""
    def col(*v):c.set_source_rgb(*[k*b for k in v])
    red=(.56,.06,.05);fur=(.80,.77,.72);c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND)
    for d in(-1,1):
        c.set_line_width(108);col(.42,.045,.04);c.move_to(d*72,-430);c.line_to(d*76,-210);c.stroke()
        rr(c,d*76-60,-230,120,200,22);col(.05,.045,.045);c.fill();c.save();c.translate(d*88,-30);c.scale(80,34);c.arc(0,0,1,0,7);c.restore();c.fill()
        rr(c,d*76-68,-252,136,44,20);col(*fur);c.fill()
    def coat():c.move_to(-70,-800);c.curve_to(-190,-780,-215,-690,-212,-560);c.line_to(-206,-340);c.line_to(206,-340);c.line_to(212,-560);c.curve_to(215,-690,190,-780,70,-800);c.close_path()
    coat();col(*red);c.fill();c.save();coat();c.clip();lin(c,-215,0,215,0,[(0,(0,0,0,.55)),(.4,(0,0,0,0)),(1,(0,0,0,.6))],c.rectangle(-230,-810,460,480) or 1);c.restore();c.new_path()
    c.rectangle(-26,-790,52,450);col(*fur);c.fill();rr(c,-216,-372,432,56,26);c.fill()
    c.rectangle(-212,-545,424,54);col(.06,.05,.05);c.fill();c.rectangle(-44,-556,88,76);col(.62,.48,.18);c.fill();c.rectangle(-26,-540,52,44);col(.06,.05,.05);c.fill()
    def arm(d,ex,ey,hx,hy):
        c.set_line_width(98);col(red[0]*.86,red[1]*.86,red[2]*.86);c.move_to(d*172,-715);c.line_to(ex,ey);c.line_to(hx,hy);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
        a=math.atan2(hy-ey,hx-ex);c.set_line_width(112);c.set_line_cap(C.LINE_CAP_BUTT);col(*fur);c.move_to(hx-14*math.cos(a),hy-14*math.sin(a));c.line_to(hx+26*math.cos(a),hy+26*math.sin(a));c.stroke();c.set_line_cap(C.LINE_CAP_ROUND)
        gx,gy=hx+66*math.cos(a),hy+66*math.sin(a);c.arc(gx,gy,44,0,7);col(.075,.07,.07);c.fill();return gx,gy
    arm(-1,-232,-560,-226,-420)
    if not finger:arm(1,232,-560,226,-420)
    # head
    c.save();c.translate(0,-890);c.save();c.scale(88,100);c.arc(0,0,1,0,7);c.restore();col(.62,.44,.36);c.fill()
    lin(c,0,-60,0,20,[(0,(0,0,0,.55)),(1,(0,0,0,0))],c.rectangle(-84,-60,168,80) or 1)
    for d in(-1,1):
        c.save();c.translate(d*36,-14);c.scale(30,24);g=C.RadialGradient(0,0,0,0,0,1);g.add_color_stop_rgba(0,.02,.01,.01,1);g.add_color_stop_rgba(.62,.03,.015,.015,.95);g.add_color_stop_rgba(1,.1,.05,.04,0);c.set_source(g);c.arc(0,0,1,0,7);c.fill();c.restore()
    c.new_path()   # sunken eye sockets
    for d in(-1,1):c.arc(d*36,-14,4.6,0,7);c.set_source_rgb(.95,.93,.86);c.fill()
    c.move_to(-96,-8);c.curve_to(-122,120,-90,250,0,300);c.curve_to(90,250,122,120,96,-8);c.curve_to(70,42,40,34,0,34);c.curve_to(-40,34,-70,42,-96,-8);col(*fur);c.fill()
    c.set_source_rgba(.25*b,.23*b,.22*b,.4);c.set_line_width(5)
    for i in range(-4,5):c.move_to(i*18,75);c.curve_to(i*24,140,i*18,200,i*8,262);c.stroke()
    for d in(-1,1):c.move_to(0,40);c.curve_to(d*30,22,d*74,40,d*88,84);c.curve_to(d*54,82,d*22,80,0,60);c.close_path();col(.88,.85,.80);c.fill()
    c.arc(0,26,17,0,7);col(.62,.36,.30);c.fill()
    c.move_to(-98,-58);c.curve_to(-92,-190,-10,-232,64,-190);c.curve_to(140,-140,158,-60,150,10);c.curve_to(128,-40,110,-70,98,-58);c.close_path();col(*red);c.fill();c.arc(151,30,33,0,7);col(*fur);c.fill()
    rr(c,-110,-92,220,58,28);col(*fur);c.fill();c.restore()
    if finger:
        gx,gy=arm(1,272,-560,96,-700);c.set_line_width(27);col(.095,.09,.09);c.move_to(gx-10,gy-14);c.line_to(8,-838);c.stroke()
    c.restore()
def bedroom(who=True,finger=False,near=0,sleeper=False):
    S,c=surf();lin(c,0,0,0,1920,[(0,(.022,.03,.055)),(.6,(.05,.065,.11)),(1,(.015,.02,.035))])
    for i in range(12):c.set_source_rgba(1,1,1,.012);c.rectangle(i*110-30,0,44,1400);c.fill()
    # open doorway and landing light
    c.rectangle(270,330,540,1090);c.set_source_rgb(.10,.085,.075);c.fill();c.rectangle(300,360,480,1060);lin(c,0,360,0,1420,[(0,(.60,.34,.13)),(.6,(.88,.56,.24)),(1,(.50,.28,.12))],1)
    c.set_source_rgba(.25,.12,.05,.5);c.set_line_width(5);c.rectangle(350,470,130,170);c.stroke();c.rectangle(610,470,120,170);c.stroke()
    c.rectangle(-60,1420,1240,560);lin(c,0,1420,0,1920,[(0,(.06,.055,.07)),(1,(.015,.015,.025))],1)
    poly(c,[(300,1420),(780,1420),(1010,1920),(70,1920)]);lin(c,0,1420,0,1920,[(0,(.72,.42,.17,.75)),(1,(.3,.16,.07,0))],1)
    rad(c,540,850,760,(1,.55,.2),.32)
    # fairy lights around the frame
    for i in range(22):
        q=i/21;x,y=(255,1380-q*3*1060) if q<1/3 else (255+(q*3-1)*570,318+10*math.sin(i*2)) if q<2/3 else (825,320+(q*3-2)*1060);k=((1,.35,.2),(1,.8,.35),(.35,.85,.5),(.45,.65,1))[i%4];rad(c,x,y,44,k,.55);c.arc(x,y,6,0,7);c.set_source_rgb(*k);c.fill()
    if who:
        s=.86+.42*near;fy=1440+430*near;poly(c,[(540-150*s,fy),(540+150*s,fy),(540+300*s,1960),(540-300*s,1960)]);lin(c,0,fy,0,1960,[(0,(0,0,0,.7)),(1,(0,0,0,.2))],1);santa(c,540,fy,s,finger,.50+.18*near)
    if sleeper:
        c.move_to(-60,1960);c.line_to(-60,1500);c.curve_to(200,1380,420,1430,560,1520);c.curve_to(760,1500,960,1540,1140,1640);c.line_to(1140,1960);c.close_path();lin(c,0,1400,0,1920,[(0,(.17,.21,.33)),(1,(.05,.065,.11))],1)
        c.set_source_rgba(0,0,0,.25);c.set_line_width(14)
        for i in range(6):c.move_to(80+i*170,1950);c.curve_to(120+i*160,1800,70+i*160,1680,140+i*150,1540);c.stroke()
    return vig(arr(S),.6)
def frames():
    S,c=surf();lin(c,0,0,0,1920,[(0,(.10,.13,.10)),(1,(.045,.06,.05))])
    for i in range(24):
        for j in range(14):c.set_source_rgba(.5,.6,.4,.05);c.arc(j*90+(45 if i%2 else 0),i*84,15,0,7);c.fill()
    rad(c,540,640,1000,(1,.75,.4),.28)
    for k,(x,y,yr) in enumerate(((90,190,'2005'),(570,190,'2012'),(90,730,'2019'),(570,730,'2025'))):
        w,h=420,490;c.set_source_rgba(0,0,0,.45);c.rectangle(x+14,y+18,w,h);c.fill();c.rectangle(x,y,w,h);c.set_source_rgb(.33,.21,.10);c.fill();c.rectangle(x+24,y+24,w-48,h-48);c.set_source_rgb(.80,.75,.65);c.fill()
        c.save();c.rectangle(x+50,y+46,w-100,h-128);c.clip();c.set_source_rgb(.06,.06,.08);c.paint();c.rectangle(x+118,y+66,w-236,400);c.set_source_rgb(.62,.38,.17);c.fill();santa(c,x+w/2,y+412,.325,False,.72);c.restore();c.new_path()
        text(c,yr,x+w/2,y+h-42,38,(.2,.13,.08),False,.5,'Lora')
    return vig(arr(S),.6)
def boots(step):
    S,c=surf();lin(c,0,0,0,1920,[(0,(.30,.17,.075)),(.45,(.62,.36,.15)),(.5,(.12,.07,.045)),(1,(.03,.02,.02))])
    c.rectangle(-60,1000,1240,960);lin(c,0,1000,0,1920,[(0,(.36,.21,.11)),(1,(.045,.03,.025))],1)
    c.set_source_rgba(0,0,0,.5);c.set_line_width(5)
    for i in range(-7,8):c.move_to(540+i*85,1000);c.line_to(540+i*230,1960);c.stroke()
    rad(c,540,860,820,(1,.6,.25),.42)
    for d,o in((-1,0),(1,step)):
        x=540+d*200;y=1010+130*o;k=1+.16*o;c.save();c.translate(x,y);c.scale(k,k)
        poly(c,[(-120,0),(130,0),(190,520),(-160,520)]);lin(c,0,0,0,520,[(0,(0,0,0,.7)),(1,(0,0,0,0))],1)
        c.rectangle(-135,-1200,270,860);c.set_source_rgb(.30,.035,.03);c.fill();lin(c,-135,0,135,0,[(0,(0,0,0,.6)),(.5,(0,0,0,.1)),(1,(0,0,0,.6))],c.rectangle(-135,-1200,270,860) or 1)
        c.move_to(-120,-360);c.line_to(120,-360);c.line_to(128,-90);c.curve_to(220,-70,230,10,190,40);c.line_to(-130,40);c.close_path();lin(c,-130,0,200,0,[(0,(.03,.03,.03)),(.35,(.15,.12,.10)),(1,(.03,.028,.028))],1)
        c.rectangle(-136,30,334,24);c.set_source_rgb(.015,.013,.013);c.fill();rr(c,-150,-430,300,100,46);c.set_source_rgb(.60,.55,.49);c.fill()
        c.set_source_rgb(.72,.75,.80)
        for a,b,q in((-60,34,26),(20,40,34),(110,36,30),(170,22,20),(-110,40,20)):c.save();c.translate(a,b);c.scale(q*1.7,q*.6);c.arc(0,0,1,0,7);c.restore();c.fill()
        c.restore()
    return vig(arr(S),.65)
def kitchen(smile,shock=0):
    S,c=surf();lin(c,0,0,0,1920,[(0,(.40,.46,.46)),(.6,(.56,.58,.54)),(1,(.26,.25,.23))])
    c.rectangle(110,180,360,520);c.set_source_rgb(.78,.80,.78);c.fill();c.rectangle(134,204,312,472);lin(c,0,204,0,676,[(0,(.74,.84,.92)),(1,(.92,.95,.97))],1);c.save();c.rectangle(134,204,312,472);c.clip();c.set_source_rgb(.88,.92,.95);c.arc(230,790,190,0,7);c.fill();c.arc(420,810,190,0,7);c.fill();c.restore();c.new_path();c.set_source_rgb(.78,.80,.78);c.rectangle(281,204,18,472);c.fill();c.rectangle(134,430,312,16);c.fill()
    c.rectangle(640,200,400,330);c.set_source_rgb(.30,.38,.36);c.fill();c.set_source_rgba(0,0,0,.35);c.set_line_width(5);c.rectangle(656,216,176,298);c.stroke();c.rectangle(848,216,176,298);c.stroke()
    for i in range(9):  # paper chain
        q=i/8;c.set_line_width(13);c.set_source_rgb(*((.66,.15,.12) if i%2 else (.16,.42,.26)));c.save();c.translate(40+q*1000,90+110*math.sin(q*math.pi));c.scale(66,30);c.arc(0,0,1,0,7);c.restore();c.stroke()
    x,y=560,760
    c.move_to(x-90,y+170);c.curve_to(x-300,y+210,x-350,y+330,x-365,y+720);c.line_to(x+365,y+720);c.curve_to(x+350,y+330,x+300,y+210,x+90,y+170);c.close_path();c.set_source_rgb(.14,.28,.21);c.fill()
    for r,yy in enumerate((330,400,470)):
        for i in range(-4,5):c.save();c.translate(x+i*66,y+yy);c.rotate(.785);q=11 if r%2 else 15;c.rectangle(-q/2,-q/2,q,q);c.restore();c.set_source_rgb(.82,.78,.68);c.fill()
    sk=(.76,.57,.47) if not shock else (.70,.58,.51);c.rectangle(x-52,y+90,104,120);c.set_source_rgb(*[v*.82 for v in sk]);c.fill()
    for d in(-1,1):c.save();c.translate(x+d*128,y+8);c.scale(24,38);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*[v*.9 for v in sk]);c.fill()
    c.save();c.translate(x,y);c.scale(128,158);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*sk);c.fill()
    for d in(-1,1):c.move_to(x+d*132,y-70);c.curve_to(x+d*146,y-10,x+d*134,y+30,x+d*116,y+36);c.line_to(x+d*110,y-60);c.close_path();c.set_source_rgb(.55,.54,.52);c.fill()
    # paper crown
    c.move_to(x-140,y-70)
    for i in range(6):c.line_to(x-140+i*56,y-190+8*abs(i-2.5));c.line_to(x-112+i*56 if i<5 else x+140,y-130 if i<5 else y-70)
    c.line_to(x+140,y-70);c.curve_to(x+70,y-96,x-70,y-96,x-140,y-70);c.close_path();c.set_source_rgb(.72,.20,.16);c.fill()
    for d in(-1,1):
        e=1+.28*shock;c.save();c.translate(x+d*50,y-14);c.scale(25*e,17*e);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.95,.94,.91);c.fill();c.arc(x+d*50,y-13,11-1.5*shock,0,7);c.set_source_rgb(.13,.10,.08);c.fill();c.arc(x+d*50+4,y-17,3.2,0,7);c.set_source_rgb(1,1,1);c.fill()
        c.set_source_rgb(.45,.43,.41);c.set_line_width(10);c.move_to(x+d*24,y-52-14*shock);c.curve_to(x+d*44,y-64-16*shock,x+d*62,y-62-8*shock,x+d*78,y-50);c.stroke()
        c.set_source_rgb(.16,.14,.13);c.set_line_width(5);rr(c,x+d*50-41,y-46,82,64,24);c.stroke()
    c.set_source_rgb(.16,.14,.13);c.move_to(x-9,y-20);c.line_to(x+9,y-20);c.stroke()
    c.set_source_rgba(.42,.27,.21,.8);c.set_line_width(6);c.move_to(x+4,y+4);c.line_to(x-12,y+46);c.line_to(x+10,y+48);c.stroke()
    c.set_source_rgb(.45,.20,.17);c.set_line_width(8);w=30+26*smile;c.move_to(x-w,y+92-16*smile+4*shock);c.curve_to(x-w*.5,y+92+22*smile,x+w*.5,y+92+22*smile,x+w,y+92-16*smile+4*shock);c.stroke()
    # table, mug
    c.rectangle(-60,1400,1240,600);lin(c,0,1400,0,1920,[(0,(.46,.30,.18)),(1,(.18,.11,.07))],1);c.rectangle(-60,1400,1240,9);c.set_source_rgb(.62,.44,.28);c.fill()
    rr(c,770,1270,130,150,14);c.set_source_rgb(.70,.16,.13);c.fill();c.set_line_width(18);c.arc(908,1340,36,-1.4,1.4);c.set_source_rgb(.70,.16,.13);c.stroke()
    return vig(arr(S),.5+.25*shock)
def loft(figure_=False,finger=False):
    S,c=surf();lin(c,0,0,0,1920,[(0,(.10,.082,.07)),(1,(.15,.115,.09))])
    for i in range(18):c.set_source_rgba(0,0,0,.35);c.set_line_width(5);c.move_to(-60,i*70);c.line_to(1140,i*70);c.stroke()
    c.set_source_rgb(.23,.16,.105);c.set_line_width(58)
    for d in(-1,1):
        for k in(0,1,2):c.move_to(540,-140+k*150);c.line_to(540+d*(560+k*60),1050+k*230);c.stroke()
    c.rectangle(-60,1300,1240,700);lin(c,0,1300,0,1920,[(0,(.25,.18,.12)),(1,(.13,.09,.065))],1);c.set_source_rgba(0,0,0,.4);c.set_line_width(5)
    for i in range(-6,7):c.move_to(540+i*100,1300);c.line_to(540+i*250,1960);c.stroke()
    for x,y,w,h in((70,1130,230,210),(110,980,170,155),(800,1090,250,250)):c.rectangle(x,y,w,h);c.set_source_rgb(.38,.27,.17);c.fill();c.rectangle(x+w*.42,y,w*.16,h);c.set_source_rgb(.48,.38,.25);c.fill()
    if figure_:santa(c,540,1640,1.22,finger,.95)
    else:
        rr(c,350,1060,380,310,6);c.set_source_rgb(.45,.32,.20);c.fill();c.rectangle(338,1040,404,54);c.set_source_rgb(.53,.39,.25);c.fill();text(c,'XMAS',540,1250,92,(.14,.09,.06),True,.5)
        c.set_source_rgba(.75,.7,.62,.18);c.rectangle(338,1036,404,14);c.fill()
    return arr(S)
def box():
    S,c=surf();c.set_source_rgb(.12,.085,.06);c.paint();rr(c,70,230,940,1010,10);c.set_source_rgb(.44,.31,.19);c.fill();rr(c,112,272,856,926,6);c.set_source_rgb(.17,.115,.075);c.fill()
    rr(c,190,370,700,760,46);c.set_source_rgb(.42,.06,.05);c.fill();c.rectangle(505,370,70,760);c.set_source_rgb(.63,.60,.54);c.fill()
    rr(c,170,1010,740,120,54);c.set_source_rgb(.60,.57,.51);c.fill()
    c.set_source_rgba(0,0,0,.35);c.set_line_width(12)
    for x in(300,400,680,790):c.move_to(x,400);c.curve_to(x+26,600,x-26,800,x+10,1000);c.stroke()
    c.rectangle(190,740,700,72);c.set_source_rgb(.06,.05,.05);c.fill();c.rectangle(474,722,132,108);c.set_source_rgb(.45,.36,.18);c.fill();c.rectangle(500,744,80,64);c.set_source_rgb(.06,.05,.05);c.fill()
    c.save();c.translate(690,560);c.rotate(.16);rad(c,10,10,330,(0,0,0),.8);c.move_to(-170,60);c.curve_to(-150,-130,60,-190,230,-60);c.line_to(170,60);c.close_path();c.set_source_rgb(.62,.10,.08);c.fill();rr(c,-196,40,388,76,36);c.set_source_rgb(.66,.63,.57);c.fill();c.arc(240,-50,46,0,7);c.fill();c.restore()
    r=np.random.RandomState(3)
    for _ in range(26):rad(c,r.uniform(170,910),r.uniform(340,1150),r.uniform(70,190),(.62,.57,.50),.26)
    c.set_source_rgba(.85,.82,.76,.45);c.set_line_width(2)
    for i in range(7):a=i*.26;c.move_to(112,272);c.line_to(112+260*math.cos(a),272+260*math.sin(a));c.stroke()
    for q in(90,160,230):c.arc(112,272,q,0,1.56);c.stroke()
    return arr(S)
P={}
def get(k,fn,*a):
    if k not in P:P[k]=fn(*a)
    return P[k]
YY,XX=np.mgrid[0:H//8,0:W//8].astype(np.float32)
def torch(f,x,y,r,amb=.07,g=1.25):
    d=np.sqrt((XX*8-x)**2+(YY*8-y)**2)/r;m=amb+g*np.clip(1.25-d,0,1)**1.3;m=np.minimum(m,1.5);m=cv2.resize(m,(W,H))
    w=cv2.merge([m*1.06,m,m*.86]);return cv2.multiply(f,w,dtype=cv2.CV_8U)
DU=np.random.RandomState(8).uniform(0,1,(70,4))
def motes(f,t,x,y,r):
    for a,b,q,d in DU:
        X=int((a*W+t*18*(q-.5)+20*math.sin(t*.5+d*9))%W);Y=int((b*H-t*14*q)%H);k=max(0,1-math.hypot(X-x,Y-y)/r)
        if k>0:cv2.circle(f,(X,Y),1+int(3*d),[int(120+110*k)]*3 if k>.4 else (92,84,70),-1,cv2.LINE_AA)
    return f
def frame(s,i,u,D,t,film):
    p=u/D
    if s=='door':return move(get('d',bedroom),1.12+.10*p,.5,.42)
    if s=='frames':return move(get('f',frames),1+.10*p,.5,.4)
    if s=='boots':
        k=0 if u<1.0 else 1;f=move(get('b%d'%k,boots,k),1.02+.05*p,.5,.5,0,10*math.exp(-(u-1.)*9)*math.sin((u-1.)*50) if k else 0);return f
    if s=='door2':return move(get('d',bedroom),1.45+.35*p,.5,.40)
    if s=='bed':return move(get('s',bedroom,True,False,0,True),1+.08*p,.5,.5)
    if s=='finger':
        k=u>.75;return move(get('g%d'%k,bedroom,True,bool(k),.55),1.3+.22*p,.5,.36)
    if s in('dad','dad2','dad3'):
        if s=='dad':q=0
        elif s=='dad2':q=min(4,int(max(u-.1,0)/.12)+1)
        else:q=4
        a=get('k%d'%q,kitchen,1-q*.29,q/4);f=move(a,(1.02+.05*p) if s=='dad' else 1.12+.06*p if s=='dad2' else 1.25+.25*p,.52,.40);return cv2.convertScaleAbs(f,alpha=1 if s!='dad3' else 1-.25*p)
    if s=='loft':
        x=140+800*min(p*1.5,1)-400*max(0,p*1.5-1)/.5;x=x if p*1.5<1 else 940-400*min((p*1.5-1)/.35,1);y=1000+150*min(p*1.5,1);return motes(torch(move(get('l',loft),1.02+.08*p,.5,.55),x,y,470),t,x,y,470)
    if s=='box':
        x,y=540+90*math.sin(u*1.1),700+60*math.sin(u*1.7);return motes(torch(move(get('x',box),1.02+.16*p,.5,.4),x,y,680),t,x,y,680)
    if s=='bell':
        f=move(get('l',loft),1.12,.5,.55);j=12*math.sin(u*31)*math.exp(-abs(u-.5)*3);g=1.25 if not(int(u*30)%19 in(2,3,9) and u>.6) else .25;return motes(torch(f,540+j,1160,430,.03,g),t,540,1160,430)
    v=t-film.fall
    if v>1.75:return None
    if u<.42:q=u/.42;return torch(move(get('e',loft),1.1,.5,.5),540-900*q,1160-300*q,420,.02)
    on=not(1.05<v<1.2 or 1.3<v<1.38);k=v>.35
    f=move(get('z%d'%k,loft,True,bool(k)),1.12+.12*min(u/2,1)+(.5 if v>1.38 else 0),.5,.30)
    return torch(f,540,640,560,.02,1.02 if on else 0)
def sounds(m,film):
    S={r['scene']:r['start'] for r in film.T}
    def jingle(at,g=.05):
        for j in range(9):m.bell(at+j*.075+m.r.uniform(0,.02),m.r.choice([2637,2960,3322,3520]),g*(1-j*.07),.12)
    m.drone(.08,46);m.noise(200,600,.05,0,S['dad']-.1,.07);m.noise(100,300,.035,S['loft'],None)
    jingle(.15,.03);m.thud(S['boots']+.1,.6);m.creak(S['boots']+.35,.05,.5);m.thud(S['boots']+.9,.8);jingle(S['boots']+1.9,.06)
    m.creak(S['door2']+.4,.05);m.boom(S['finger']+.6,.5);m.swell(S['bed'],S['finger']+.7,.05)
    for j,f in enumerate((784,988,1175,988)):m.bell(S['dad']+j*.4,f,.03,.5)
    m.boom(S['dad3']-.1,.5);m.creak(S['loft']-.1,.09,1.1);m.thud(S['loft']+1.6,.2);m.thud(S['box']-.15,.3)
    jingle(S['bell']+.35-.8 if 0 else S['bell']-.55,.05);m.heartbeat(S['bell']+.4,S['behind'],.32,.7);jingle(S['behind']-.55,.08)
    m.swell(S['box'],S['behind']+.3,.07);m.boom(S['behind']+.28,.9);m.boom(film.fall+1.38,.8);m.swell(S['behind']+.3,film.fall+1.75,.1);m.silence(film.fall+1.75)
