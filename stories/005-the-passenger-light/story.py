from engine import *
TITLE="My car thinks someone is sitting next to me"
DESCRIPTION="The seatbelt light only comes on along one road. I always drive alone.\n\n#shorts #scarystories #horror"
TAGS=["scary stories","horror shorts","creepy story","ghost story","haunted car"]
VOICE="bm_lewis";SPEED=.97
RED=("I heard a click.","The seat behind mine.")
LINES=[("light","My car thinks someone is sitting next to me.",.4),
("seat","The seatbelt warning comes on for the passenger seat. But I drive alone.",.45),
("stop","It only happens on the road through the woods, just past the old bus stop.",.5),
("garage","The garage found nothing wrong.",.4),
("belt","So I buckled the belt across the empty seat, and the beeping stopped.",.5),
("drive","For a week, it was quiet.",.5),
("stop2","Then last night, just past the bus stop, I heard a click.",.6),
("undone","The belt had been undone.",.7),
("plead","I kept my eyes on the road. I said, please, just get out.",.7),
("off","And the light went off.",.5),
("thanks","I actually said thank you.",.7),
("back","Then another light came on.",.7),
("back2","The seat behind mine.",2.9)]
NIGHT=(.055,.045,.12)
def layer(paint):
    S,c=surf();paint(c);return arr(S)
def sky(c):lin(c,0,0,0,1920,[(0,(.018,.016,.05)),(.3,(.085,.065,.17)),(.5,(.04,.03,.08)),(1,(.02,.018,.04))])
def shelter(c,x,y,s,who):
    """Old bus shelter, ground at x,y."""
    c.save();c.translate(x,y);c.scale(s,s)
    c.rectangle(-230,-470,460,470);lin(c,-230,0,230,0,[(0,(.20,.17,.23)),(1,(.10,.085,.14))],1)
    c.set_source_rgba(0,0,0,.35);c.set_line_width(5)
    for i in range(9):c.move_to(-230+i*57,-470);c.line_to(-230+i*57,0);c.stroke()
    lin(c,0,-470,0,-250,[(0,(0,0,0,.75)),(1,(0,0,0,0))],c.rectangle(-230,-470,460,220) or 1)
    c.rectangle(-200,-120,400,22);c.set_source_rgb(.30,.21,.14);c.fill()
    for d in(-170,150):c.rectangle(d,-100,20,100);c.set_source_rgb(.12,.09,.09);c.fill()
    if who:figure(c,45,0,.40,True)
    for d in(-240,222):c.rectangle(d,-480,20,480);c.set_source_rgb(.33,.29,.33);c.fill()
    poly(c,[(-290,-480),(290,-480),(250,-540),(-250,-540)]);c.set_source_rgb(.26,.21,.28);c.fill()
    c.rectangle(318,-560,14,560);c.set_source_rgb(.45,.42,.45);c.fill();rr(c,280,-640,90,90,8);c.set_source_rgb(.80,.52,.16);c.fill();text(c,'BUS',325,-584,34,(.08,.05,.05),True,.5)
    c.restore()
def stopscene(who):
    def p(c):
        sky(c);r=np.random.RandomState(4)
        for d in range(3):
            c.set_source_rgb(*[v*(.75-.2*d) for v in(.10,.08,.19)])
            for i in range(9):
                rs.seed(d*20+i);x=-80+i*150+r.uniform(-50,50);tree(c,x,1130,-math.pi/2+r.uniform(-.05,.05),r.uniform(250,330),16+9*d)
        rad(c,540,860,760,(1,.80,.50),.38)
        c.rectangle(-60,1110,1240,900);lin(c,0,1110,0,1920,[(0,(.17,.14,.13)),(.25,(.10,.085,.12)),(1,(.03,.026,.05))],1)
        shelter(c,500,1140,1.25,who)
        poly(c,[(-60,1235),(1140,1200),(1140,1250),(-60,1290)]);c.set_source_rgb(.21,.19,.23);c.fill()
        poly(c,[(-60,1290),(1140,1250),(1140,2000),(-60,2000)]);lin(c,0,1250,0,1920,[(0,(.10,.09,.13)),(1,(.03,.026,.05))],1)
        poly(c,[(-60,1650),(1140,1590),(1140,1615),(-60,1680)]);c.set_source_rgba(.75,.70,.62,.35);c.fill()
    return vig(layer(p),.7)
N=24;PER=8.
def road(k):
    """View through the windscreen; k of N steps through one repeat of the road."""
    o=k/N*PER
    def p(c):
        sky(c);Y=560;q=lambda X,z:(540+X*500/z,Y+500/z)
        c.rectangle(-60,Y,1240,1500);lin(c,0,Y,0,1100,[(0,(.05,.04,.10)),(.3,(.09,.08,.10)),(1,(.05,.045,.06))],1)
        poly(c,[q(-1.35,60),q(3.2,60),q(3.2,.7),q(-1.35,.7)]);lin(c,0,Y,0,1100,[(0,(.05,.045,.10)),(.12,(.20,.18,.20)),(.5,(.17,.155,.19)),(1,(.07,.065,.10))],1)
        for X in(-1.2,3.05):poly(c,[q(X,60),q(X+.09,60),q(X+.09,.7),q(X,.7)]);c.set_source_rgba(.85,.82,.72,.35);c.fill()
        for i in range(-1,8):
            a=max(i*4-o%4,.7);b=i*4-o%4+1.7
            if b>.75:poly(c,[q(.9,b),q(1.02,b),q(1.02,a),q(.9,a)]);c.set_source_rgba(.95,.92,.80,min(.85,5/a));c.fill()
        ts=sorted([(i*PER+dz-o,X,j) for i in range(0,5) for j,(X,dz) in enumerate(((-2.6,1),(-4.2,3),(-2.9,5.4),(4.6,2),(6,4.2),(4.9,6.6),(-6,7),(8,7.4)))],reverse=True)
        for z,X,j in ts:
            if z<1.0 or z>32:continue
            x,y=q(X,z);l=min(max(1-z/24,0),1);w=.35+.65*l;rs.seed(j+3);c.set_source_rgb(.055+.21*l*w,.045+.165*l*w,.11+.085*l*w)
            if -900<x<2000:tree(c,x,y+5,-math.pi/2+(.03 if X<0 else -.03),max(1150/z,17),max(130/z,2))
        rad(c,540,640,560,(1,.86,.58),.26)
    return layer(p)
def seats(c,x,y,s,lit=None):
    """The warning screen's car from above, front at the top. Right-hand drive."""
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(.62,.66,.86);c.set_line_width(7)
    c.move_to(-120,-200);c.curve_to(-110,-300,110,-300,120,-200);c.line_to(128,230);c.curve_to(110,290,-110,290,-128,230);c.close_path();c.stroke()
    c.set_line_width(5);c.move_to(-98,-120);c.curve_to(-60,-165,60,-165,98,-120);c.stroke();c.move_to(-98,215);c.curve_to(-60,240,60,240,98,215);c.stroke()
    for d in(-1,1):rr(c,d*142-14,-128,28,40,8);c.fill()
    for i,(a,b) in enumerate(((-52,-45),(52,-45),(-62,120),(62,120))):
        k=(1,.16,.10) if lit==i else ((.36,.80,.62) if i==1 else (.25,.27,.42))
        if lit==i:rad(c,a,b+10,130,k,.75)
        c.set_source_rgb(*k);rr(c,a-36,b-42,72,74,16);c.fill();rr(c,a-38,b+38,76,24,11);c.fill()
    c.restore()
def beltman(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(*col);c.new_path();c.arc(0,-46,22,0,7);c.fill();rr(c,-34,-18,68,84,20);c.fill();c.set_source_rgb(.02,.02,.04);c.set_line_width(10);c.move_to(-32,-14);c.line_to(34,58);c.stroke();c.restore()
def screen(lit):
    def p(c):
        lin(c,0,0,0,1920,[(0,(.025,.022,.05)),(.5,(.06,.05,.10)),(1,(.02,.018,.035))])
        for i in range(24):c.set_source_rgba(1,1,1,.012);c.rectangle(-60,i*90,1240,3);c.fill()
        rr(c,110,190,860,1070,60);c.set_source_rgb(.10,.09,.14);c.fill();rr(c,135,215,810,1020,44);lin(c,0,215,0,1235,[(0,(.022,.024,.055)),(1,(.012,.012,.03))],1)
        seats(c,540,800,1.22,lit)
        if lit is not None:
            beltman(c,250,350,.95,(1,.16,.10));text(c,'Seatbelt',330,332,60,(1,.90,.86),True);text(c,'not fastened',330,400,60,(1,.90,.86),True)
        else:text(c,'23:47',540,370,84,(.62,.66,.86),True,.5)
        c.set_source_rgba(.8,.8,1,.03);poly(c,[(135,900),(620,215),(800,215),(135,1150)]);c.fill()
    return vig(layer(p),.6)
def cabin(lit=None):
    """Dashboard drawn over the road, with alpha."""
    S,c=surf();k=(.035,.03,.06)
    for a in([(-60,-60),(60,-60),(-10,900),(-60,1000)],[(1140,-60),(1020,-60),(1090,900),(1140,1000)]):poly(c,a);c.set_source_rgb(*k);c.fill()
    c.rectangle(-60,-60,1240,225);c.set_source_rgb(*k);c.fill()
    c.rectangle(530,150,20,70);c.fill();rr(c,365,205,350,120,34);c.set_source_rgb(.02,.018,.035);c.fill();rr(c,380,218,320,94,26);lin(c,380,0,700,0,[(0,(.10,.085,.18)),(1,(.05,.045,.10))],1)
    c.move_to(-60,1010);c.curve_to(250,930,500,960,600,965);c.curve_to(720,900,980,900,1140,960);c.line_to(1140,2200);c.line_to(-60,2200);c.close_path();lin(c,0,930,0,1920,[(0,(.10,.085,.15)),(.12,(.05,.042,.08)),(1,(.018,.016,.03))],1)
    rr(c,120,1030,370,225,24);c.set_source_rgb(.008,.008,.02);c.fill();seats(c,305,1142,.36,lit)
    rad(c,800,1080,240,(1,.55,.15),.30)
    for d in(-85,85):
        c.new_path();c.set_source_rgb(1,.62,.22);c.set_line_width(4);c.arc(800+d,1090,62,2.4,7.0);c.stroke();c.set_line_width(6);c.move_to(800+d,1090);c.line_to(800+d-36,1060);c.stroke()
    c.new_path();c.set_source_rgb(.014,.012,.024);c.set_line_width(62);c.arc(800,1400,370,0,7);c.stroke();c.arc(800,1410,120,0,7);c.fill();c.rectangle(440,1385,720,60);c.fill()
    c.set_source_rgba(.6,.5,.9,.16);c.set_line_width(5);c.arc(800,1400,398,3.6,5.9);c.stroke()
    for a in(3.85,5.55):   # hands
        x,y=800+370*math.cos(a),1400+370*math.sin(a);d=-1 if a<4.7 else 1
        c.save();c.translate(x,y);c.rotate(a+math.pi/2);c.set_line_cap(C.LINE_CAP_ROUND)
        c.set_source_rgb(.50,.34,.30);rr(c,-56,-36,112,92,34);c.fill()
        for i in range(4):c.set_source_rgb(.56-.02*i,.39,.34);c.set_line_width(24);c.move_to(-40+i*27,-28);c.line_to(-40+i*27,18);c.stroke()
        c.restore()
    o=np.ndarray((BH,BW,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1));return o[:,:,2::-1].copy(),1-o[:,:,3:4].astype(np.float32)/255
def seat(state):
    """Passenger seat seen from the dashboard."""
    def p(c):
        lin(c,0,0,0,1920,[(0,(.03,.026,.06)),(.5,(.055,.045,.10)),(1,(.015,.013,.03))])
        rr(c,-40,250,250,420,30);lin(c,0,250,0,670,[(0,(.13,.10,.25)),(1,(.07,.055,.14))],1)
        poly(c,[(880,190),(1140,150),(1140,800),(900,770)]);lin(c,0,190,0,800,[(0,(.17,.13,.32)),(1,(.08,.06,.16))],1)
        for i in range(5):c.set_source_rgb(.045,.035,.09);rs.seed(i);tree(c,900+i*52,790,-math.pi/2,130,13)
        poly(c,[(825,-60),(925,-60),(905,1100),(850,1100)]);c.set_source_rgb(.035,.03,.06);c.fill()
        c.rectangle(-60,1250,1240,800);c.set_source_rgb(.02,.018,.035);c.fill()
        F1=(.27,.22,.35);F2=(.17,.135,.24)
        for x in(455,585):c.rectangle(x,395,18,90);c.set_source_rgb(.4,.38,.45);c.fill()
        rr(c,390,225,270,195,60);lin(c,390,0,660,0,[(0,F2),(.45,F1),(1,F2)],1)
        def bk():c.move_to(330,470);c.curve_to(400,440,650,440,720,470);c.curve_to(790,540,800,900,790,1090);c.line_to(260,1090);c.curve_to(250,900,260,540,330,470);c.close_path()
        bk();lin(c,250,0,800,0,[(0,[v*.6 for v in F2]),(.2,F1),(.5,(.23,.185,.30)),(.8,F1),(1,[v*.6 for v in F2])],1)
        c.set_source_rgba(0,0,0,.4);c.set_line_width(5)
        for d in(-1,1):c.move_to(525+d*170,475);c.curve_to(525+d*150,650,525+d*150,900,525+d*165,1080);c.stroke()
        for y in(600,740,880):c.move_to(372,y);c.curve_to(450,y+16,600,y+16,678,y);c.stroke()
        c.move_to(235,1080);c.curve_to(350,1050,700,1050,815,1080);c.curve_to(880,1180,880,1290,850,1390);c.line_to(200,1390);c.curve_to(170,1290,170,1180,235,1080);c.close_path();lin(c,0,1060,0,1390,[(0,F1),(.6,F2),(1,(.05,.04,.08))],1)
        if state=='undone':   # damp shape of someone who sat here
            for x,y,w,h,k in((525,570,165,110,.55),(525,680,150,210,.6),(525,860,135,210,.6),(455,1170,100,105,.6),(595,1170,100,105,.6)):
                c.save();c.translate(x,y);c.scale(w,h);g=C.RadialGradient(0,0,0,0,0,1);[g.add_color_stop_rgba(o,.03,.02,.07,k*q) for o,q in((0,1),(.45,.8),(.75,.35),(1,0))];c.new_path();c.set_source(g);c.arc(0,0,1,0,7);c.fill();c.restore()
            r=np.random.RandomState(3)
            for _ in range(34):x,y=r.uniform(420,630),r.uniform(520,1220);c.new_path();c.arc(x,y,r.uniform(1.5,3.4),0,7);c.set_source_rgba(.75,.75,1,.4);c.fill()
        c.save();c.translate(238,1130);c.rotate(.12);rr(c,-30,-50,60,130,10);c.set_source_rgb(.03,.03,.04);c.fill();c.rectangle(-22,-42,44,24);c.set_source_rgb(.85,.12,.08);c.fill();c.restore()
        c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_join(C.LINE_JOIN_ROUND);B=(.58,.52,.60)
        def strap(pts):
            for w,k in((60,(.02,.018,.03)),(52,B)):
                c.set_source_rgb(*k);c.set_line_width(w);c.move_to(*pts[0]);[c.line_to(*q) for q in pts[1:]];c.stroke()
            c.set_source_rgba(0,0,0,.25);c.set_line_width(3)
            for d in(-14,14):c.move_to(pts[0][0]+d,pts[0][1]);[c.line_to(q[0]+d,q[1]) for q in pts[1:]];c.stroke()
        if state=='on':strap([(862,330),(700,560),(262,1085)]);strap([(262,1100),(520,1150),(835,1130)]);c.save();c.translate(258,1090);c.rotate(.65);rr(c,-40,-30,80,60,8);c.set_source_rgb(.72,.72,.78);c.fill();c.restore()
        else:strap([(866,330),(868,1090)]);rr(c,832,905,72,92,8);c.set_source_rgb(.72,.72,.78);c.fill();c.rectangle(850,965,36,16);c.set_source_rgb(.05,.05,.07);c.fill()
        rr(c,816,282,100,84,20);c.set_source_rgb(.16,.14,.21);c.fill();rr(c,830,340,72,12,6);c.set_source_rgb(.03,.03,.05);c.fill()
    return vig(layer(p),.7)
def garage():
    def p(c):
        lin(c,0,0,0,1920,[(0,(.10,.10,.13)),(.55,(.25,.24,.27)),(1,(.10,.09,.12))])
        c.set_source_rgba(0,0,0,.18);c.set_line_width(4)
        for i in range(18):c.move_to(i*70,0);c.line_to(i*70,1200);c.stroke()
        for x in(300,780):rr(c,x-130,205,260,24,8);c.set_source_rgb(1,.96,.85);c.fill();rad(c,x,220,480,(1,.92,.72),.45)
        for i in range(9):rr(c,150+i*48,330,16,90+(i*37)%60,5);c.set_source_rgb(.10,.10,.13);c.fill()
        c.rectangle(-60,1200,1240,900);lin(c,0,1200,0,1920,[(0,(.23,.21,.23)),(1,(.06,.055,.08))],1)
        for x in(150,870):c.rectangle(x,430,62,790);c.set_source_rgb(.80,.50,.10);c.fill();c.rectangle(x+42,430,20,790);c.set_source_rgba(0,0,0,.3);c.fill();c.rectangle(x-30,1195,122,34);c.set_source_rgb(.2,.17,.17);c.fill()
        c.rectangle(170,868,740,30);c.set_source_rgb(.45,.28,.07);c.fill()
        # hatchback from the side
        c.move_to(165,800);c.curve_to(150,730,175,690,300,672);c.curve_to(370,600,430,560,540,556);c.curve_to(700,552,790,580,850,672);c.curve_to(915,690,915,760,905,815);c.line_to(880,840);c.line_to(180,840);c.close_path();lin(c,0,556,0,840,[(0,(.42,.36,.62)),(.5,(.27,.22,.44)),(1,(.13,.10,.22))],1)
        for w in([(338,668),(425,596),(545,584),(545,668)],[(568,584),(700,590),(780,640),(800,668),(568,668)]):poly(c,w);c.set_source_rgb(.07,.07,.12);c.fill()
        c.set_source_rgba(0,0,0,.4);c.set_line_width(4);c.move_to(556,584);c.line_to(556,826);c.stroke();c.move_to(330,680);c.line_to(345,826);c.stroke();c.rectangle(500,706,36,8);c.fill();c.rectangle(740,706,36,8);c.fill()
        rr(c,170,712,52,28,10);c.set_source_rgb(1,.93,.75);c.fill();rr(c,872,700,30,46,8);c.set_source_rgb(.65,.08,.07);c.fill()
        for x in(305,765):
            for r,k in((78,(.03,.03,.04)),(48,(.45,.45,.50)),(16,(.12,.12,.15))):c.new_path();c.arc(x,850,r,0,7);c.set_source_rgb(*k);c.fill()
            for i in range(5):a=i*1.2566;c.set_source_rgb(.18,.18,.22);c.set_line_width(9);c.move_to(x,850);c.line_to(x+46*math.cos(a),850+46*math.sin(a));c.stroke()
        # tester on a stand
        c.rectangle(530,1150,20,140);c.set_source_rgb(.1,.1,.12);c.fill();rr(c,300,970,480,200,20);c.set_source_rgb(.05,.05,.07);c.fill();rr(c,316,986,448,168,10);c.set_source_rgb(.02,.09,.08);c.fill()
        text(c,'SEAT SENSOR',540,1050,44,(.45,.85,.70),False,.5);text(c,'NO FAULTS',540,1120,62,(.45,1,.75),True,.5)
        c.set_source_rgb(.04,.04,.05);c.set_line_width(7);c.move_to(540,975);c.curve_to(540,930,610,950,600,835);c.stroke()
    return vig(layer(p),.5)
def front(look=0,mouth=0,ghost=0.,relief=False):
    """Driver through the windscreen. He is on the viewer's left in a right-hand-drive car."""
    def p(c):
        sky(c)
        for i in range(8):rs.seed(i+40);c.set_source_rgb(.045,.035,.09);tree(c,-40+i*170,560,-math.pi/2,190,20)
        c.move_to(-60,1000);c.curve_to(20,600,90,330,150,290);c.curve_to(380,235,700,235,930,290);c.curve_to(990,330,1060,600,1140,1000);c.close_path();c.set_source_rgb(.13,.10,.22);c.fill()
        def ws():c.move_to(20,985);c.curve_to(70,640,140,370,185,335);c.curve_to(390,290,690,290,895,335);c.curve_to(940,370,1010,640,1060,985);c.close_path()
        ws();c.save();c.clip();lin(c,0,300,0,985,[(0,(.045,.036,.085)),(1,(.02,.017,.04))])
        rr(c,330,420,420,170,50);c.set_source_rgb(.075,.06,.14);c.fill()      # rear window
        for x in(405,765):   # seats: driver's, empty passenger's
            rr(c,x-150,640,300,460,60);lin(c,x-150,0,x+150,0,[(0,(.05,.042,.085)),(.5,(.12,.10,.18)),(1,(.05,.042,.085))],1)
            if x>600 or 1:rr(c,x-75,490,150,130,40);c.set_source_rgb(.10,.082,.155);c.fill()
        if ghost:
            g=ghost;c.save();c.translate(585,650+120*(1-g));c.push_group()
            c.move_to(-105,330);c.curve_to(-120,60,-105,-140,0,-150);c.curve_to(105,-140,120,60,105,330);c.close_path();c.set_source_rgb(.004,.003,.01);c.fill()
            c.save();c.scale(66,86);c.new_path();c.arc(0,-.15,1,0,7);c.restore();c.set_source_rgb(.40,.40,.50);c.fill()
            c.set_source_rgb(.006,.005,.014)
            for d in(-1,1):c.move_to(0,-112);c.curve_to(d*22,-84,d*44,-50,d*42,10);c.curve_to(d*44,70,d*30,120,d*40,200);c.line_to(d*96,200);c.line_to(d*78,-60);c.line_to(d*40,-128);c.line_to(0,-140);c.close_path();c.fill()
            c.set_line_width(4)
            for d,x in((-1,30),(1,24),(1,36)):c.move_to(d*12,-96);c.curve_to(d*x,-60,d*(x+4),0,d*(x-6),70);c.stroke()
            for d in(-1,1):
                c.save();c.translate(d*22,-24);c.scale(17,15);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.01,.01,.02);c.fill()
                c.new_path();c.arc(d*22,-24,4.6,0,7);c.set_source_rgb(1,1,1);c.fill()
            c.set_source_rgb(.03,.02,.04);c.set_line_width(5);c.move_to(-15,28);c.line_to(15,28);c.stroke()
            c.pop_group_to_source();c.paint_with_alpha(min(1,g*1.1));c.restore()
        # driver
        sk=(.70,.52,.44);h=(.09,.06,.06);j=(.23,.27,.40);c.save();c.translate(395,625);c.scale(1.08,1.08)
        c.move_to(-50,120);c.curve_to(-190,150,-215,230,-225,430);c.line_to(225,430);c.curve_to(215,230,190,150,50,120);c.close_path();c.set_source_rgb(*j);c.fill()
        c.rectangle(-38,70,76,80);c.set_source_rgb(*[v*.72 for v in sk]);c.fill();poly(c,[(-50,118),(0,190),(50,118),(70,140),(0,235),(-70,140)]);c.set_source_rgb(*[v*.65 for v in j]);c.fill()
        c.set_source_rgb(.05,.05,.07);c.set_line_width(34);c.move_to(-165,165);c.line_to(120,430);c.stroke()
        for d in(-1,1):c.save();c.translate(d*88,8);c.scale(15,26);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*[v*.85 for v in sk]);c.fill()
        c.move_to(-86,-20);c.curve_to(-90,60,-55,118,0,120);c.curve_to(55,118,90,60,86,-20);c.curve_to(80,-120,-80,-120,-86,-20);c.set_source_rgb(*sk);c.fill()
        c.move_to(-92,-6);c.curve_to(-112,-150,-40,-165,10,-156);c.curve_to(90,-150,106,-80,92,-6);c.curve_to(84,-60,60,-78,20,-76);c.curve_to(-30,-72,-76,-70,-92,-6);c.set_source_rgb(*h);c.fill()
        dx,dy=look if look else (0,0)
        for d in(-1,1):
            c.save();c.translate(d*36,-4);c.scale(20,13 if not relief else 9);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.92,.90,.90);c.fill_preserve();c.save();c.clip()
            c.arc(d*36+dx*9,-4+dy*5,9.5,0,7);c.set_source_rgb(.07,.05,.06);c.fill();c.arc(d*36+dx*9+3,-7+dy*5,2.6,0,7);c.set_source_rgb(1,1,1);c.fill();c.restore();c.new_path()
            c.set_source_rgb(*h);c.set_line_width(8);c.move_to(d*18,-31 if not relief else -27);c.line_to(d*58,-27);c.stroke()
        c.set_source_rgba(.42,.27,.24,.9);c.set_line_width(5);c.move_to(2,2);c.line_to(-8,36);c.line_to(8,39);c.stroke()
        if mouth:c.save();c.translate(0,72);c.scale(20,3+10*mouth);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.20,.05,.06);c.fill()
        else:c.set_source_rgb(.42,.20,.19);c.set_line_width(6);c.move_to(-22,72);c.curve_to(-8,78 if relief else 71,8,78 if relief else 71,22,72);c.stroke()
        c.restore()
        c.new_path();c.set_source_rgb(.012,.01,.02);c.set_line_width(34);c.save();c.translate(395,1010);c.scale(1,.72);c.arc(0,0,205,0,7);c.restore();c.stroke()
        for d in(-1,1):rr(c,395+d*165-38,905,76,70,30);c.set_source_rgb(.60,.44,.37);c.fill()
        lin(c,0,560,0,985,[(0,(1,.55,.2,0)),(1,(1,.5,.18,.13))]) # dash glow from below
        c.rectangle(532,290,16,60);c.set_source_rgb(.02,.02,.03);c.fill();rr(c,455,342,170,62,18);c.fill()
        poly(c,[(690,300),(790,300),(560,985),(400,985)]);c.set_source_rgba(.6,.6,1,.035);c.fill();c.restore();c.new_path()
        ws();c.set_source_rgb(.02,.018,.035);c.set_line_width(14);c.stroke()
        c.set_source_rgb(.015,.013,.025);c.set_line_width(12)
        for a in((330,985,40,900),(800,985,480,930)):c.move_to(*a[:2]);c.line_to(*a[2:]);c.stroke()
        c.move_to(-60,985);c.curve_to(300,960,780,960,1140,985);c.line_to(1140,1540);c.line_to(-60,1540);c.close_path();lin(c,0,970,0,1540,[(0,(.24,.19,.38)),(.35,(.14,.11,.24)),(1,(.05,.04,.09))],1)
        c.set_source_rgba(0,0,0,.35);c.set_line_width(5)
        for d in(-1,1):c.move_to(540+d*330,985);c.curve_to(540+d*350,1200,540+d*330,1400,540+d*290,1540);c.stroke()
        c.rectangle(-60,1540,1240,500);c.set_source_rgb(.02,.017,.035);c.fill()
        for x in(90,990):rad(c,x,1600,520,(1,.90,.66),.8);c.new_path();c.arc(x,1600,70,0,7);c.set_source_rgb(1,.97,.85);c.fill()
    return vig(layer(p),.55)
P={}
def get(k,fn,*a,**kw):
    if k not in P:P[k]=fn(*a,**kw)
    return P[k]
def ease(x):x=min(max(x,0),1);return x*x*(3-2*x)
def rain(f,t,g=1.):return cv2.add(f,RAIN[int(t*18)%10] if g==1 else cv2.convertScaleAbs(RAIN[int(t*18)%10],alpha=g))
GX=np.arange(W,dtype=np.float32)
def sweep(f,t,every=2.6,g=.55):
    """Light from outside sliding across the cabin."""
    x=(t%every)/every*2000-460;m=1+g*np.exp(-((GX-x)/170)**2);return np.clip(f*m[None,:,None],0,255).astype(np.uint8)
BLINK=lambda t:(t%.9)<.55
def drive(t,z,lit=None):
    a=get('r%d'%(int(t*30)%N),road,int(t*30)%N);q=get(('cab',lit),cabin,lit)
    k='rc%d%s'%(int(t*30)%N,lit)
    if k not in P:P[k]=vig((a*q[1]+q[0]).astype(np.uint8),.45)
    f=move(P[k],z,.5,.4,dy=2.5*math.sin(t*9)+1.5*math.sin(t*23));r=rain(f,t);r[int(960*1):]=f[960:];r[:190]=f[:190];return r
LUT=np.clip(((np.arange(256)/255.)**.80)*262,0,255).astype(np.uint8)
def frame(*a):
    f=scene(*a);return None if f is None else cv2.LUT(f,LUT)
def scene(s,i,u,D,t,film):
    p=u/D;z=1+.06*p
    if s=='light':return move(get('s0',screen,0) if BLINK(u) else get('sn',screen,None),1.05+.12*p,.5,.42)
    if s=='seat':
        if p<.52:return sweep(move(get('none',seat,'none'),1.03+.12*p,.5,.4),t)
        return drive(t,1+.05*p,0 if BLINK(u) else None)
    if s in('stop','stop2'):
        if p<(.42 if s=='stop' else .30):return drive(t,1.02+.05*p)
        if s=='stop2' and p>.80:return move(get('s0',screen,0) if BLINK(u-.80*D) else get('sn',screen,None),1.15+.3*(p-.8),.48,.42)
        q=(p-.3)/.7;w=s=='stop';f=move(get('b%d'%w,stopscene,w),1.1+.16*q,.5,.44,dx=60*(.5-q));return rain(f,t)
    if s=='garage':return move(get('g',garage),1.02+.10*p,.5,.42)
    if s=='belt':
        if p<.34:return move(get('none',seat,'none'),1.15,.5,.45)
        if p<.72:return sweep(move(get('on',seat,'on'),1.04+.12*p,.45,.44),t)
        return move(get('sn',screen,None),1.05+.08*p,.5,.42)
    if s=='drive':return drive(t,1.05+.06*p)
    if s=='undone':
        return sweep(move(get('undone',seat,'undone'),1.04+.22*p,.55,.42),t,2.2,.75)
    if s=='plead':
        talk=u>1.9*D/4.9 and p<.90;m=round(abs(math.sin(u*9))*3)/3 if talk else 0
        return rain(move(get(('pl',m),front,(0,0),m),1.12+.2*p,.40,.36),t,.6)
    if s=='off':return move(get('s0',screen,0) if u<.55 else get('sn',screen,None),1.08+.06*p,.5,.42)
    if s=='thanks':
        m=round(abs(math.sin(u*9))*3)/3 if .7<u<D-.85 else 0
        return rain(move(get(('th',m),front,(0,0),m,0,True),1.22+.05*p,.40,.36),t,.6)
    if s=='back':
        if p<.5:return rain(move(get('f1',front,(.8,.6)),1.25+.1*p,.40,.36),t,.6)
        return move(get('s3',screen,3) if BLINK(u-.5*D) else get('sn',screen,None),1.12+.12*p,.55,.46)
    v=t-film.fall
    if v<.35:return move(get('s3',screen,3),1.35+.28*p*2,.57,.49)
    if v>2.35:return None
    g=round(ease((v-.75)/.8)*12)/12;f=move(get(('gh',g),front,(.55,-1) if v>.6 else (0,0),0,g),1.25+.2*v+(.9*max(v-1.7,0)**2),.47,.345)
    if int(t*30)%19 in(4,5,11):f=cv2.convertScaleAbs(f,alpha=.55)
    return rain(f,t,.6)
def chime(m,a,b,g=.09):
    while a<b:
        q,e=m.env(.42,.004,.13);m.put(e*(np.sin(2*np.pi*740*q)+.35*np.sin(2*np.pi*1480*q)),a,g);a+=.9
def click(m,at,g=.5):m.static(at,g*.5);m.thud(at+.01,g*.7);m.static(at+.06,g*.35)
def sounds(m,film):
    S={r['scene']:r['start']-.12 for r in film.T};E={r['scene']:r['end']-.12 for r in film.T};d=lambda s:E[s]-S[s]
    m.drone(.075,46);m.noise(1800,7000,.016);m.noise(60,190,.10,0,S['garage']);m.noise(60,190,.10,E['garage'])
    chime(m,.05,E['light']);chime(m,S['stop']+.42*d('stop'),E['stop'],.05)
    click(m,S['belt']+.34*d('belt'),.4);m.boom(S['stop']+.42*d('stop'),.3)
    c=S['stop2']+.80*d('stop2');click(m,c,.7);chime(m,c+.25,E['plead'],.05);m.boom(S['undone'],.6)
    m.swell(S['plead'],E['plead'],.045);m.heartbeat(S['undone']+.6,S['off'],.26)
    m.bell(S['off']+.55,520,.03);b=S['back']+.5*d('back');chime(m,b,film.fall+.35,.10);m.boom(b,.6)
    click(m,film.fall+.35,.7);m.heartbeat(film.fall+.5,film.fall+2.2,.34,.6);m.swell(b,film.fall+2.35,.09);m.boom(film.fall+.8,.8);m.silence(film.fall+2.35)
