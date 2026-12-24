from engine import *
TITLE="The mirror in my new flat is slow"
DESCRIPTION="Only by half a second. The landlord left one note about it.\n\n#shorts #scarystories #horror"
TAGS=["scary stories","horror shorts","creepy story","mirror","psychological horror"]
VOICE="bf_emma";SPEED=.94
RED=("catch up.","Now, it moves first.","I'm smiling.")
LINES=[("half","The mirror in my new flat is slow.",.35),
("wave","Only by half a second. I wave. Then it waves.",.45),
("note","The landlord had left a note. Don't let it catch up.",.55),
("test","So every night, I tested it. Half a second. Then a quarter.",.4),
("sync","Last night, we moved together. Perfectly.",.45),
("sync2","I was so relieved, I laughed.",.6),
("early","This morning, I reached for my toothbrush.",.45),
("early2","My reflection was already holding it.",.6),
("first","Now, it moves first.",.6),
("first2","And my body follows.",.6),
("close","I don't want to look at it any more. But it's still looking.",.6),
("smile","It just started to smile.",.8),
("dark","And now, I'm smiling.",1.9)]
def person(c,x,y,s,arm,face=True,smile=0,look=0,brush=False):
    """Head and shoulders. face=False is the narrator seen from behind."""
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND)
    skin=(.80,.72,.64) if face else (.02,.03,.032);shirt=(.36,.40,.41) if face else (.012,.02,.024);hair=(.10,.06,.045) if face else (.008,.012,.014)
    # long hair behind
    c.move_to(-128,20);c.curve_to(-150,-190,150,-190,128,20);c.curve_to(140,150,120,230,96,270);c.line_to(-96,270);c.curve_to(-120,230,-140,150,-128,20);c.set_source_rgb(*hair);c.fill()
    c.rectangle(-42,90,84,130);c.set_source_rgb(*[v*.8 for v in skin]);c.fill()
    c.move_to(-60,190);c.curve_to(-200,215,-250,260,-262,420);c.line_to(-275,900);c.line_to(275,900);c.line_to(262,420);c.curve_to(250,260,200,215,60,190);c.curve_to(30,235,-30,235,-60,190);c.close_path();c.set_source_rgb(*shirt);c.fill()
    # raised arm on the same screen side for both, as in a real mirror
    sx,sy=222,330;ex=sx+70+40*arm;ey=sy+300-230*arm;hx=ex+20-50*arm;hy=ey+280-560*arm
    c.set_line_width(92);c.set_source_rgb(*[v*.9 for v in shirt]);c.move_to(sx,sy);c.line_to(ex,ey);c.stroke()
    c.set_line_width(62);c.set_source_rgb(*[v*.93 for v in skin]);c.move_to(ex,ey);c.line_to(hx,hy);c.stroke()
    c.save();c.translate(hx,hy);c.rotate(math.atan2(hx-ex,-(hy-ey)) if arm>.4 else math.pi);c.scale(1,1)
    c.save();c.scale(46,54);c.arc(0,-.5,1,0,7);c.restore();c.fill();c.set_line_width(20)
    for i,a in enumerate((-.42,-.16,.10,.34)):c.move_to(20*math.sin(a)*2,-50);c.line_to(118*math.sin(a),-112*math.cos(a)-8);c.stroke()
    c.move_to(-30,-20);c.line_to(-70,-55);c.stroke()
    if brush:c.set_source_rgb(.8,.25,.22);c.set_line_width(13);c.move_to(-110,-60);c.line_to(120,-40);c.stroke();c.set_source_rgb(.95,.95,.92);c.set_line_width(26);c.move_to(-112,-74);c.line_to(-80,-70);c.stroke()
    c.restore()
    if face:
        c.save();c.scale(96,122);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*skin);c.fill()
        c.move_to(-104,30);c.curve_to(-126,-212,126,-212,104,30);c.curve_to(92,-70,40,-96,6,-92);c.curve_to(-40,-92,-92,-60,-104,30);c.set_source_rgb(*hair);c.fill()
        for d in(-1,1):
            c.save();c.translate(d*39,-6);c.scale(25,15);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.93,.92,.88);c.fill()
            c.arc(d*39+look*6,-6,12.5,0,7);c.set_source_rgb(.10,.07,.05);c.fill();c.arc(d*39+look*6+4,-10,3.4,0,7);c.set_source_rgb(1,1,1);c.fill()
            c.set_source_rgba(.25,.13,.12,.35);c.set_line_width(5);c.arc(d*39,6,24,.5,2.6);c.stroke()
            c.set_source_rgb(*hair);c.set_line_width(7);c.move_to(d*18,-38);c.line_to(d*62,-40);c.stroke()
        c.set_source_rgba(.45,.32,.27,.8);c.set_line_width(5);c.move_to(3,4);c.line_to(-7,36);c.line_to(8,38);c.stroke()
        w=24+36*smile
        if smile>.15:
            c.move_to(-w,62-8*smile);c.curve_to(-w*.5,70+10*smile,w*.5,70+10*smile,w,62-8*smile);c.curve_to(w*.5,72+44*smile,-w*.5,72+44*smile,-w,62-8*smile);c.set_source_rgb(.16,.03,.03);c.fill_preserve();c.save();c.clip()
            c.set_source_rgb(.92,.90,.82)
            for i in range(-6,7):c.rectangle(i*10-4.4,50,8.8,26+22*smile);c.fill()
            c.restore();c.new_path()
        else:c.set_source_rgb(.48,.22,.2);c.set_line_width(7);c.move_to(-w,66);c.curve_to(-8,69,8,69,w,66);c.stroke()
    else:
        c.save();c.scale(112,136);c.arc(0,-.05,1,0,7);c.restore();c.set_source_rgb(*hair);c.fill()
    c.restore()
def room(c):
    lin(c,0,0,0,1920,[(0,(.03,.055,.05)),(.4,(.12,.19,.17)),(1,(.03,.05,.048))])
    c.set_source_rgba(.01,.03,.03,.55);c.set_line_width(4)
    for i in range(16):c.move_to(-60,i*125);c.line_to(1140,i*125);c.stroke()
    for i in range(16):
        for j in range(8):x=j*170+(85 if i%2 else 0)-60;c.move_to(x,i*125);c.line_to(x,i*125+125);c.stroke()
def mirror(am,ay,smile=0,look=0,brush=False,you=True,dark=1.):
    S,c=surf();room(c)
    rr(c,190,60,700,60,30);c.set_source_rgb(.86,1,.93);c.fill();rad(c,540,100,900,(.6,1,.82),.42)
    rr(c,120,180,840,1080,18);c.set_source_rgb(.04,.05,.05);c.fill()
    rr(c,145,205,790,1030,8);c.save();c.clip();lin(c,0,205,0,1235,[(0,(.20,.30,.27)),(1,(.07,.11,.10))])
    c.set_source_rgb(.05,.075,.072);c.rectangle(230,360,220,900);c.fill();c.set_source_rgb(.10,.14,.13);c.set_line_width(6);c.rectangle(230,360,220,900);c.stroke()
    person(c,520,610,1.02,am,True,smile,look,brush)
    c.set_source_rgba(.8,1,.95,.05);poly(c,[(145,900),(600,205),(760,205),(145,1130)]);c.fill()
    c.restore()
    lin(c,0,1390,0,1920,[(0,(.42,.50,.47)),(1,(.10,.13,.12))],c.rectangle(-60,1420,1240,560) or 1);c.set_source_rgb(.05,.07,.07);c.rectangle(-60,1420,1240,10);c.fill()
    c.rectangle(770,1290,90,132);c.set_source_rgb(.55,.66,.62);c.fill()
    if not brush:c.set_source_rgb(.8,.25,.22);c.set_line_width(12);c.move_to(815,1300);c.line_to(850,1190);c.stroke()
    if you:person(c,470,1240,1.45,ay,False)
    a=vig(arr(S),.75);return a if dark==1 else cv2.convertScaleAbs(a,alpha=dark)
def note():
    S,c=surf();room(c);rr(c,-80,120,1240,1500,18);c.set_source_rgb(.04,.05,.05);c.fill();c.rectangle(-60,150,1200,1440);lin(c,0,150,0,1590,[(0,(.22,.32,.29)),(1,(.08,.12,.11))],1)
    rad(c,540,300,900,(.6,1,.82),.25)
    c.save();c.translate(540,680);c.rotate(-.05);c.set_source_rgba(0,0,0,.45);c.rectangle(-325,-330,680,700);c.fill();c.set_source_rgb(.86,.82,.68);c.rectangle(-340,-350,680,700);c.fill()
    c.set_source_rgba(.4,.5,.6,.35);c.set_line_width(3)
    for i in range(8):c.move_to(-340,-240+i*76);c.line_to(340,-240+i*76);c.stroke()
    text(c,"Heating's on a timer.",-290,-200,48,(.12,.13,.22),face='Lora');text(c,'Bins go out Tuesday.',-290,-124,48,(.12,.13,.22),face='Lora')
    text(c,"DON'T LET IT",0,60,88,(.55,.05,.04),True,.5,'Lora');text(c,'CATCH UP',0,170,108,(.55,.05,.04),True,.5,'Lora')
    c.set_source_rgb(.55,.05,.04);c.set_line_width(8);c.move_to(-190,196);c.curve_to(-60,186,80,206,200,190);c.stroke()
    c.set_source_rgba(.75,.85,.8,.55);c.rectangle(-90,-385,180,70);c.fill();c.restore()
    return vig(arr(S),.75)
P={}
def get(*k,**kw):
    q=(k,tuple(sorted(kw.items())))
    if q not in P:P[q]=mirror(*k,**kw)
    return P[q]
def ease(x):x=min(max(x,0),1);return x*x*(3-2*x)
def arm(t,a,b):  # up at a, down at b, with a small wave at the top
    return round((ease((t-a)/.35)-ease((t-b)/.35))*(1-.10*(.5+.5*math.cos((t-a)*11))*(t>a+.35))*14)/14
def label(f,s,red=False):
    im=Image.fromarray(f[165:285]);d=ImageDraw.Draw(im);d.text((540,60),s,font=ImageFont.truetype(FONT,92),fill=(255,92,78) if red else (240,250,245),anchor='mm',stroke_width=6,stroke_fill=(8,16,15));f[165:285]=np.array(im);return f
def frame(s,i,u,D,t,film):
    p=u/D;z=1+.05*p;lab=None
    if s=='half':a=get(0.,0.)
    elif s=='wave':a=get(arm(u-.5,1.7,3.),arm(u,1.7,3.));lab='0.5 s late'
    elif s=='note':
        if 'note' not in P:P['note']=note()
        a=P['note'];z=1+.14*p
    elif s=='test':
        g=.5 if u<3.2 else .25;a=get(arm(u-g,.5,1.7) if u<3 else arm(u-g,3.3,4.6),arm(u,.5,1.7) if u<3 else arm(u,3.3,4.6));lab=f'{g:g} s late'
    elif s=='sync':q=arm(u,.7,2.8);a=get(q,q);lab='0 s'
    elif s=='sync2':a=get(0.,0.,smile=round(ease((u-.6)/.5)*5)/5*.45)
    elif s=='early':a=get(0.,round(ease((u-1.1)/1.8)*.45*14)/14)
    elif s=='early2':a=get(.95,.43,brush=True);z=1.12+.12*p
    elif s=='first':q=arm(u+.45,.7,9);a=get(q,arm(u,.75,9),look=1);lab='-0.5 s'
    elif s=='first2':a=get(1.,arm(u-.1,.0,9),look=1);z=1.05+.05*p
    elif s=='close':a=get(0.,0.,you=False);z=1.45+.35*p
    elif s=='smile':a=get(0.,0.,you=False,smile=round(ease((u-.4)/1.6)*16)/16);z=1.8+.15*p
    else:
        if t>film.fall+1.25:return None
        if int(t*30)%23 in(3,4,9) :a=get(0.,0.,you=False,smile=1.,dark=.25)
        else:a=get(0.,0.,you=False,smile=1.)
        z=1.95+.7*p
    f=move(a,z,.485,.315 if z>1.3 else .44)
    if s in('half','first') and int(t*30)%41 in(2,3,8):f=cv2.convertScaleAbs(f,alpha=.72)
    return label(f,lab,lab.startswith('-')) if lab else f
def sounds(m,film):
    S={r['scene']:r['start'] for r in film.T}
    m.drone(.09,49);m.noise(100,260,.05);m.noise(3000,9000,.006)
    x=.9
    while x<S['close']:m.drip(x,.10);x+=2.35
    m.thud(S['note']-.1,.3);m.boom(S['early2']-.1,.6);m.boom(S['first']-.1,.45)
    m.swell(S['sync'],S['early2']-.1,.045);m.heartbeat(S['close'],S['smile'],.28);m.swell(S['close'],film.fall+1.2,.08);m.creak(S['smile']+.3,.07)
    m.boom(S['dark']-.1,.7);m.silence(film.fall+1.25)
