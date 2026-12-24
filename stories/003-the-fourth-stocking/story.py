from engine import *
TITLE="We hang three stockings. Every year I find four."
DESCRIPTION="Every Christmas Eve, someone in our house hangs one more.\n\n#shorts #scarystories #christmas #horror"
TAGS=["scary stories","christmas horror","christmas eve","horror shorts","creepy story"]
VOICE="bm_george";SPEED=.95
RED=("It was empty.","the soot began to fall.","to fall.")
LINES=[("three","We hang three stockings at Christmas.",.35),
("three","Mine, my wife's, and our son's.",.4),
("four","And every Christmas Eve, I find a fourth.",.55),
("old","It's old. The wool is stiff, and it smells of smoke.",.45),
("four2","My wife thinks I put it there. I always thought she did.",.5),
("clock","So this year, I stayed up to catch her.",.45),
("stairs","At two in the morning, I heard feet on the stairs. Small ones.",.5),
("hang","It was our son. He hung it up, so carefully.",.45),
("boy","I asked him who it was for.",.4),
("boy2","He said, it's for the boy in the chimney.",.5),
("boy2","If his is empty, he takes one of ours.",.65),
("look","I looked inside.",.5),
("look2","It was empty.",.7),
("soot","And behind me, the soot began to fall.",2.6)]
R=(.55,.07,.06);G=(.10,.30,.17);B=(.13,.22,.42);OLD=(.17,.12,.10)
def stocking(c,x,y,s,col,name=None,old=False):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(.5,.4,.25);c.set_line_width(6);c.move_to(0,-40);c.line_to(0,6);c.stroke()
    def sh():c.move_to(-46,0);c.line_to(-46,170);c.curve_to(-46,205,-52,215,-86,236);c.curve_to(-140,262,-128,322,-78,320);c.curve_to(-20,318,46,280,48,200);c.line_to(48,0);c.close_path()
    sh();c.set_source_rgb(*col);c.fill();c.save();sh();c.clip()
    c.set_source_rgba(0,0,0,.28);c.set_line_width(3)
    for i in range(14):c.move_to(-140,60+i*22);c.curve_to(-60,68+i*22,0,52+i*22,60,60+i*22);c.stroke()
    lin(c,-60,0,60,0,[(0,(0,0,0,.05)),(1,(0,0,0,.5))],c.rectangle(-150,0,300,340) or 1)
    if old:
        r=np.random.RandomState(5)
        for _ in range(16):rad(c,r.uniform(-90,50),r.uniform(20,310),r.uniform(12,46),(0,0,0),.75)
    c.restore();c.new_path()
    rr(c,-58,-8,118,56,12);c.set_source_rgb(*((.82,.78,.70) if not old else (.29,.24,.20)));c.fill()
    if name:text(c,name,1,31,28,(.3,.1,.08),True,.5,'Lora')
    if old:
        c.set_source_rgb(.45,.38,.3);c.set_line_width(4);c.move_to(-20,120);c.line_to(24,150);c.stroke()
        for i in range(4):c.move_to(-18+i*12,112+i*8);c.line_to(-24+i*12,130+i*8);c.stroke()
    c.restore()
def child(c,x,y,s,back=False,reach=0):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND);sk=(.80,.62,.50);pj=(.16,.24,.36)
    for d in(-1,1):
        c.set_source_rgb(*[v*.85 for v in pj]);c.set_line_width(62);c.move_to(d*36,-240);c.line_to(d*38,-40);c.stroke()
        c.save();c.translate(d*42,-10);c.scale(34,16);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*sk);c.fill()
    for d in(-1,1):
        ex,ey=(d*(95-35*reach),-300-520*reach);c.set_source_rgb(*[v*.92 for v in pj]);c.set_line_width(46);c.move_to(d*72,-405);c.line_to(ex,ey);c.stroke();c.arc(ex,ey+(16 if reach<.5 else -16),23,0,7);c.set_source_rgb(*sk);c.fill()
    c.move_to(-34,-455);c.curve_to(-100,-450,-100,-400,-92,-220);c.line_to(92,-220);c.curve_to(100,-400,100,-450,34,-455);c.close_path();c.set_source_rgb(*pj);c.fill()
    for i in range(18):a=(i*53)%150-75;b=-430+(i*37)%200;c.arc(a,b,6,0,7);c.set_source_rgb(.62,.68,.75);c.fill()
    c.rectangle(-22,-490,44,50);c.set_source_rgb(*[v*.8 for v in sk]);c.fill()
    c.save();c.translate(0,-560);c.save();c.scale(78,88);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*sk);c.fill();h=(.20,.11,.06)
    if back:c.save();c.scale(86,94);c.arc(0,-.06,1,0,7);c.restore();c.set_source_rgb(*h);c.fill()
    else:
        c.move_to(-86,14);c.curve_to(-104,-140,104,-140,86,14);c.curve_to(70,-34,40,-44,0,-40);c.curve_to(-44,-44,-70,-30,-86,14);c.set_source_rgb(*h);c.fill()
        for d in(-1,1):
            c.save();c.translate(d*30,6);c.scale(15,13);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.95,.92,.86);c.fill();c.arc(d*30,7,9.5,0,7);c.set_source_rgb(.06,.04,.03);c.fill();c.arc(d*30+3,3,3,0,7);c.set_source_rgb(1,1,1);c.fill()
        c.set_source_rgb(.45,.22,.18);c.set_line_width(5);c.move_to(-13,48);c.line_to(13,48);c.stroke()
    c.restore();c.restore()
LIGHTS=[(150+math.sin(i*2.4)*(18+i*5.2),560+i*22,i%4) for i in range(30)]
LC=((1,.35,.2),(1,.8,.35),(.35,.8,.5),(.45,.65,1))
def living(n=4,fire=True,kid=None,eyes=0,cold=False):
    S,c=surf();w=(.26,.10,.075) if not cold else (.07,.085,.12)
    lin(c,0,0,0,1920,[(0,[v*.4 for v in w]),(.55,w),(1,[v*.5 for v in w])])
    c.set_source_rgba(0,0,0,.13)
    for i in range(12):c.rectangle(i*100-40,0,50,1500);c.fill()
    c.rectangle(-60,1480,1240,500);lin(c,0,1480,0,1920,[(0,(.17,.09,.05)),(1,(.05,.03,.02))] if not cold else [(0,(.06,.06,.075)),(1,(.02,.02,.028))],1)
    # fireplace: breast, mantel, opening
    c.rectangle(300,-60,640,1540);c.set_source_rgb(*((.21,.13,.105) if not cold else (.075,.08,.10)));c.fill();c.set_source_rgba(0,0,0,.33);c.set_line_width(5)
    for i in range(26):
        y=20+i*58;c.move_to(300,y);c.line_to(940,y);c.stroke()
        for j in range(7):x=300+j*106+(53 if i%2 else 0);(c.move_to(x,y),c.line_to(x,y+58),c.stroke()) if x<940 else 0
    c.rectangle(405,1000,430,480);lin(c,0,1000,0,1480,[(0,(0,0,0)),(1,(.02,.013,.01))],1)
    c.rectangle(380,1470,480,34);c.set_source_rgb(.09,.075,.07);c.fill()
    if fire:
        rad(c,620,1400,330,(1,.42,.10),.75)
        for i,(x,h) in enumerate(((500,130),(560,215),(620,270),(680,200),(742,120))):
            c.move_to(x-44,1462);c.curve_to(x-56,1462-h*.5,x-8,1462-h*.6,x+6,1462-h);c.curve_to(x+16,1462-h*.6,x+58,1462-h*.5,x+44,1462);c.close_path();lin(c,0,1462-h,0,1462,[(0,(1,.30,.05,.75)),(1,(1,.80,.35,.95))],1)
        rad(c,620,1240,900,(1,.45,.15),.33)
    else:
        rad(c,620,1445,120,(.9,.2,.05),.3)
    c.set_source_rgb(.10,.055,.04)
    for a in(-.12,.12):c.save();c.translate(620,1452);c.rotate(a);rr(c,-150,-18,300,36,16);c.fill();c.restore()
    if eyes:
        for d in(-1,1):rad(c,620+d*32,1090,30,(1,.9,.7),.35*eyes);c.arc(620+d*32,1090,7,0,7);c.set_source_rgba(1,.95,.82,eyes);c.fill()
    c.rectangle(262,560,716,58);c.set_source_rgb(*((.30,.17,.10) if not cold else (.10,.10,.125)));c.fill();c.rectangle(262,610,716,10);c.set_source_rgba(0,0,0,.4);c.fill()
    # tree
    for i in range(6):
        y=520+i*150;q=70+i*34;poly(c,[(150,y-170),(150+q,y+90),(150-q,y+90)]);c.set_source_rgb(*((.03+.006*i,.11+.012*i,.065) if not cold else (.02,.05+.005*i,.05)));c.fill()
    c.rectangle(128,1360,44,140);c.set_source_rgb(.09,.05,.03);c.fill();rad(c,150,345,90,(1,.8,.35),.5 if not cold else .12)
    # mantel dressing
    for x in(330,910):c.rectangle(x-13,470,26,90);c.set_source_rgb(.75,.68,.55);c.fill();(rad(c,x,452,110,(1,.7,.3),.65),c.arc(x,454,8,0,7),c.set_source_rgb(1,.92,.7),c.fill()) if fire else 0
    names=[(370,R,'DAD'),(535,G,'MUM'),(700,B,'SAM')]
    for x,k,nm in names:stocking(c,x+8,650,.98,k if not cold else [v*.45+.02 for v in k],nm)
    if n>=4:stocking(c,870,650,1.02,OLD,None,True)
    if kid:child(c,*kid)
    return vig(arr(S),.7)
def closeup(inside=False):
    S,c=surf();lin(c,0,0,0,1920,[(0,(.09,.05,.04)),(.5,(.19,.09,.06)),(1,(.04,.02,.018))])
    c.set_source_rgba(0,0,0,.35);c.set_line_width(9)
    for i in range(14):
        y=i*150;c.move_to(-60,y);c.line_to(1140,y);c.stroke()
        for j in range(5):x=j*280+(140 if i%2 else 0);c.move_to(x,y);c.line_to(x,y+150);c.stroke()
    c.rectangle(-60,-60,1240,250);c.set_source_rgb(.22,.12,.07);c.fill()
    if not inside:rad(c,250,1700,1200,(1,.45,.15),.4);stocking(c,570,300,3.0,OLD,None,True)
    else:
        rad(c,540,700,900,(1,.5,.2),.25);c.save();c.translate(540,740);c.scale(1,.93)
        c.arc(0,0,470,0,7);c.set_source_rgb(.30,.24,.20);c.fill()
        for i in range(90):a=i*math.pi/45;c.set_source_rgba(0,0,0,.35);c.set_line_width(7);c.move_to(470*math.cos(a),470*math.sin(a));c.line_to(350*math.cos(a+.05),350*math.sin(a+.05));c.stroke()
        for i in range(10):q=355-i*34;c.arc(0,i*7,max(q,10),0,7);v=.085*(1-i/9)**1.6;c.set_source_rgb(v*1.2,v*.85,v*.7);c.fill()
        c.restore()
    return vig(arr(S),.85)
def clock():
    S,c=surf();lin(c,0,0,0,1920,[(0,(.03,.03,.05)),(1,(.05,.035,.035))]);rad(c,540,1900,1100,(1,.4,.12),.35)
    c.arc(540,690,330,0,7);c.set_source_rgb(.16,.09,.055);c.fill();c.arc(540,690,290,0,7);c.set_source_rgb(.74,.68,.55);c.fill()
    for i in range(60):a=i*math.pi/30;q=250 if i%5==0 else 268;c.set_source_rgb(.12,.09,.07);c.set_line_width(9 if i%5==0 else 3);c.move_to(540+280*math.cos(a),690+280*math.sin(a));c.line_to(540+q*math.cos(a),690+q*math.sin(a));c.stroke()
    return vig(arr(S),.7)
def stairs(k):
    a=hall(None);S=C.ImageSurface(C.FORMAT_ARGB32,BW,BH);c=C.Context(S);c.scale(Z,Z);x,y,s=((540,1105,.36),(542,1215,.46),(545,1370,.62))[k];child(c,x,y,s*1.05);o=np.ndarray((BH,BW,4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1))
    m=(255-o[:,:,3:4]).astype(np.float32)/255;return (a*m).astype(np.uint8)
P={}
def get(k,fn,*a,**kw):
    if k not in P:P[k]=fn(*a,**kw)
    return P[k]
r0=np.random.RandomState(9);SOOT=r0.uniform(0,1,(700,4));LAY=None
def twinkle(f,z,t,cy=.44,cx=.5):
    for x,y,k in LIGHTS:
        b=.35+.65*(math.sin(t*2.2+k*1.57+y)>.0);X=int((x-1080*cx)*z+1080*cx);Y=int((y-1920*cy)*z+1920*cy);col=LC[k]
        if 0<=X<W and 0<=Y<H:
            g=np.zeros((44,44,3),np.uint8);cv2.circle(g,(22,22),15,[int(v*70*b) for v in col],-1,cv2.LINE_AA);cv2.circle(g,(22,22),6,[int(v*235*b) for v in col],-1,cv2.LINE_AA)
            x0,y0=max(X-22,0),max(Y-22,0);q=f[y0:min(Y+22,H),x0:min(X+22,W)];q[:]=cv2.add(q.copy(),g[y0-Y+22:y0-Y+22+q.shape[0],x0-X+22:x0-X+22+q.shape[1]].copy())
    return f
def soot(f,u,x0,x1,y0,y1,n):
    for a,b,q,d in SOOT[:n]:
        s=u*(.35+.9*q)-b*1.3
        if 0<s<1:cv2.circle(f,(int(x0+a*(x1-x0)+18*math.sin(s*6+d*9)),int(y0+s*(y1-y0))),int(2+5*d),(9,8,8) if d<.6 else (74,60,52),-1,cv2.LINE_AA)
    return f
def frame(s,i,u,D,t,film):
    p=u/D;fl=1-.05*(.5+.5*math.sin(t*13)*math.sin(t*7.3));z=1+.06*p
    if s=='clock':
        f=move(get('c',clock),z,.5,.36);h=[23.3,26][0]+2.7*min(p*1.15,1)
        cx,cy=540,int(690+(690-691)*(z-1));
        for a,l,w in((h/12*2*math.pi,150*z,16),(h*2*math.pi,235*z,9)):cv2.line(f,(cx,cy),(int(cx+l*math.sin(a)),int(cy-l*math.cos(a))),(28,20,16),w,cv2.LINE_AA)
        cv2.circle(f,(cx,cy),15,(28,20,16),-1,cv2.LINE_AA);return f
    if s=='old':return cv2.convertScaleAbs(move(get('o',closeup),1+.16*p,.5,.4),alpha=fl)
    if s=='stairs':return move(get('s%d'%min(int(p*3.2),2),stairs,min(int(p*3.2),2)),1.05+.08*p)
    if s=='look':return move(get('o',closeup),1.25+.35*p,.52,.2)
    if s=='look2':return move(get('i',closeup,True),1+.3*p,.5,.4)
    if s=='soot':
        v=t-film.fall
        if v>2.05:return None
        e=0 if v<.75 else 1;f=move(get('e%d'%e,living,4,False,None,e,True),1.02+.22*p+(.55*max(v-1.25,0)**2),.55,.56);return soot(f,u*.8,470,800,1010 if p<.5 else 1000,1480,260+int(420*p))
    kid={'hang':(880,1720,1.0,True,1),'boy':(560,1690,1.30),'boy2':(560,1690,1.30)}.get(s)
    n=3 if s=='three' else 4
    a=get((s if kid else n),living,n,True,kid)
    cx,cy=.5,.44
    if s=='three':z=1+.05*p+(.05 if i else 0)
    if s in('four','four2'):cx,cy=.78,.40;z=(1.05+.45*p) if s=='four' else 1.5-.4*p
    if s=='hang':cx,cy=.75,.45;z=1.05+.1*p
    if s=='boy':cx,cy=.52,.5;z=1.1+.08*p
    if s=='boy2':cx,cy=.52,.5;z=1.25+.25*p+(.25 if film.T[i-1]['scene']=='boy2' else 0)
    return cv2.convertScaleAbs(twinkle(move(a,z,cx,cy),z,t,cy,cx),alpha=fl)
def sounds(m,film):
    S={}
    for r in film.T:S.setdefault(r['scene'],r['start'])
    m.drone(.075,52);m.noise(180,620,.07,wave=.08)
    q=0.                                       # fire crackle until the fire is out
    while q<S['look']:
        q+=m.r.exponential(.16);e=m.env(.03,.001,.006)[1];m.put(m.bp(m.r.randn(len(e)),1200,7000)*e,q,m.r.uniform(.05,.22))
    for j,f in enumerate((1318,1175,1047,1175,988,880)):m.bell(.2+j*.62,f*.5*(1-.012*j),.05)   # a music box winding down
    m.boom(S['four']+1.6,.5);x=S['clock']
    while x<S['stairs']-.2:m.thud(x,.10);x+=.5
    for j in range(5):m.thud(S['stairs']+.9+j*.62,.34+.05*j)
    m.creak(S['stairs']+3.2,.08);m.boom(S['boy2']-.1,.4);m.swell(S['boy2']+1,S['look2']-.15,.06);m.boom(S['look2']-.1,.6)
    m.noise(900,4200,.035,S['soot']+.8,film.fall+2.05);m.heartbeat(S['look2']+.5,film.fall+.6,.3);m.boom(film.fall+.72,.8);m.swell(S['soot'],film.fall+2.05,.09);m.silence(film.fall+2.05)
