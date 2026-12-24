"""Shared drawing, caption, sound and render code for the Shorts.
Usage: python3 engine.py stories/NNN-name voice|preview|render   (run in that order)
A story is stories/NNN-name/story.py; see GUIDE.md."""
import json,sys,math,subprocess,os,importlib.util,numpy as np,cv2,cairocffi as C
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
ROOT=os.path.dirname(os.path.abspath(__file__))
W,H,F=1080,1920,30;Z=1.12;BW,BH=int(W*Z),int(H*Z)
rs=np.random.RandomState(7)
def surf(w=BW,h=BH,s=Z):
    S=C.ImageSurface(C.FORMAT_ARGB32,w,h);c=C.Context(S);c.scale(s,s);return S,c
def arr(S): return np.ndarray((S.get_height(),S.get_width(),4),np.uint8,bytearray(S.get_data()),strides=(S.get_stride(),4,1))[:,:,2::-1].copy()
def lin(c,x0,y0,x1,y1,st,shape=None):
    g=C.LinearGradient(x0,y0,x1,y1)
    for o,col in st:g.add_color_stop_rgba(o,*(list(col)+[1])[:4])
    c.set_source(g);(c.fill() if shape else c.paint())
def rad(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r)
    for o,k in((0,1),(.25,.55),(.55,.18),(1,0)):g.add_color_stop_rgba(o,*col,a*k)
    c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def poly(c,p):
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def text(c,s,x,y,size,col,bold=False,al=0,face='Inter'):
    c.select_font_face(face,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(size)
    w=c.text_extents(s)[4];c.move_to(x-al*w,y);c.set_source_rgba(*(list(col)+[1])[:4]);c.show_text(s);c.new_path();return w
def tree(c,x,y,a,l,w):
    if l<14:return
    x2,y2=x+math.cos(a)*l,y+math.sin(a)*l
    c.set_line_width(w);c.move_to(x,y);c.line_to(x2,y2);c.stroke()
    for d in(-1,1):tree(c,x2,y2,a+d*rs.uniform(.2,.6),l*rs.uniform(.66,.82),w*.66)
def vig(a,k=.75):
    h,w=a.shape[:2];y,x=np.mgrid[0:h:8,0:w:8].astype(np.float32);r=((x/w-.5)*1.5)**2+((y/h-.45)*1.5)**2
    m=cv2.resize(np.clip(1-k*r,.1,1),(w,h));return (a*m[...,None]).astype(np.uint8)
def figure(c,x,y,s,dark=False,stripe=(.36,.42,.40),base=(.50,.57,.54),skin=(.80,.87,.82)):
    # standing person, feet at x,y; total height 1000*s
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND)
    if dark:base=stripe=skin=(.008,.01,.014)
    # legs
    for d in(-1,1):
        poly(c,[(d*8,-470),(d*112,-470),(d*92,-30),(d*22,-30)]);c.set_source_rgb(*base);c.fill_preserve()
        c.save();c.clip();c.set_source_rgb(*stripe);c.set_line_width(7)
        for i in range(8):c.move_to(d*(14+i*15),-480);c.line_to(d*(22+i*11),-20);c.stroke()
        c.restore()
        c.save();c.translate(d*60,-14);c.scale(46,20);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*skin);c.fill()
    # arms hang slightly too long
    for d in(-1,1):
        c.set_source_rgb(*[v*.86 for v in base]);c.set_line_width(58);c.move_to(d*122,-770);c.curve_to(d*160,-660,d*158,-540,d*150,-440);c.stroke()
        c.set_source_rgb(*skin);c.save();c.translate(d*148,-392);c.scale(21,46);c.arc(0,0,1,0,7);c.restore();c.fill()
    # torso
    def tor():
        c.move_to(-52,-835);c.curve_to(-130,-822,-152,-790,-146,-720);c.line_to(-126,-425);c.line_to(126,-425);c.line_to(146,-720);c.curve_to(152,-790,130,-822,52,-835);c.close_path()
    tor();c.set_source_rgb(*base);c.fill();c.save();tor();c.clip();c.set_source_rgb(*stripe);c.set_line_width(8)
    for i in range(-8,9):c.move_to(i*20,-840);c.line_to(i*18,-420);c.stroke()
    if not dark:
        c.set_source_rgba(0,0,0,.35);c.set_line_width(4);c.move_to(0,-800);c.line_to(0,-425);c.stroke()
        for i in range(4):c.arc(0,-760+i*88,8,0,7);c.set_source_rgb(*skin);c.fill()
    c.restore()
    c.rectangle(-30,-870,60,60);c.set_source_rgb(*[v*.75 for v in skin]);c.fill()
    # head, tilted
    c.save();c.translate(0,-925);c.rotate(.13)
    c.save();c.scale(66,86);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*skin);c.fill()
    hair=(.05,.06,.06) if not dark else base
    c.move_to(-72,10);c.curve_to(-92,-120,92,-120,72,10);c.curve_to(58,-46,20,-52,-10,-44);c.curve_to(-40,-40,-60,-30,-72,10);c.set_source_rgb(*hair);c.fill()
    if not dark:
        for d in(-1,1):
            c.save();c.translate(d*26,2);c.scale(17,14);g=C.RadialGradient(0,0,0,0,0,1.3);g.add_color_stop_rgba(0,.02,.03,.03,1);g.add_color_stop_rgba(.6,.05,.07,.06,.9);g.add_color_stop_rgba(1,.1,.1,.1,0);c.new_path();c.set_source(g);c.arc(0,0,1.3,0,7);c.fill();c.restore()
            c.arc(d*26,2,3.4,0,7);c.set_source_rgb(.95,1,.96);c.fill()
        c.set_source_rgba(.12,.15,.14,.8);c.set_line_width(4);c.move_to(-17,46);c.line_to(17,46);c.stroke()
    c.restore();c.restore()
def hall(k):
    S,c=surf();lin(c,0,0,0,1920,[(0,(.01,.014,.02)),(1,(.018,.022,.03))])
    poly(c,[(0,0),(330,430),(330,1090),(0,1920)]);lin(c,0,0,330,0,[(0,(.012,.016,.022)),(1,(.07,.065,.06))],1)
    poly(c,[(1080,0),(750,430),(750,1090),(1080,1920)]);lin(c,1080,0,750,0,[(0,(.012,.016,.022)),(1,(.07,.065,.06))],1)
    c.rectangle(330,430,420,660);c.set_source_rgb(.055,.055,.06);c.fill()
    c.rectangle(420,530,240,560);lin(c,0,530,0,1090,[(0,(.28,.40,.46)),(1,(.55,.68,.70))],1)
    rad(c,540,800,520,(.6,.8,.85),.5)
    poly(c,[(420,530),(355,480),(355,1130),(420,1090)]);c.set_source_rgb(.13,.045,.03);c.fill()
    # stairs, coming up at us
    n=11
    for i in range(n):
        q=(i/n)**1.5;q2=((i+1)/n)**1.5;y=1090+830*q;y2=1090+830*q2;x=330-330*q;x2=330-330*q2;b=.30*(1-q)+.03
        poly(c,[(x,y),(1080-x,y),(1080-x2,y2),(x2,y2)]);lin(c,0,y,0,y2,[(0,(b*.75,b*.95,b)),(.35,(b*.4,b*.5,b*.55)),(1,(.01,.013,.018))],1)
    c.set_source_rgb(.01,.013,.018);c.set_line_width(26);c.move_to(1080,960);c.line_to(735,800);c.stroke();c.set_line_width(10)
    for i in range(7):x=745+i*52;c.move_to(x,805+i*24);c.line_to(x,1110+i*118);c.stroke()
    if k is not None:
        x,y,s=[(540,1092,.50),(545,1260,.72),(548,1700,1.2)][k];figure(c,x,y,s,True)
        for d in(-1,1):
            e=(x+d*26*s+925*0*s+.13*0*s,y-925*s);c.arc(e[0],e[1],3.6*s,0,7);c.set_source_rgba(.8,.95,1,.0 if k==0 else .9);c.fill()
    return vig(arr(S),.5)
FONT="/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FT=ImageFont.truetype(FONT,78)
def chunks(s):
    o=[];cur=''
    for w in s.split():
        n=(cur+' '+w).strip()
        if cur and FT.getlength(n)>780:o.append(cur);cur=w
        else:cur=n
        if w[-1] in '.,' and len(cur)>9:o.append(cur);cur=''
    if cur:o.append(cur)
    return o
def cap(s,red=False):
    im=Image.new('L',(1080,200),0);d=ImageDraw.Draw(im);d.text((540,100),s,font=FT,fill=255,anchor='mm');m=np.array(im)
    sh=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9),np.uint8)),(0,0),7);A=np.minimum(sh.astype(np.float32)*1.3/255,.92)[...,None];M=(m.astype(np.float32)/255)[...,None]
    col=np.array((255,92,78) if red else (250,250,246),np.float32);return A,M,col
GR=[cv2.resize(rs.randint(0,34,(H//2,W//2),np.uint8),(W,H),interpolation=cv2.INTER_NEAREST) for _ in range(8)];GR=[cv2.merge([g]*3) for g in GR]
RAIN=[]
for _ in range(10):
    m=np.zeros((H,W,3),np.uint8)
    for _ in range(170):
        x,y,l=rs.randint(0,W+60),rs.randint(-60,H),rs.randint(30,85);v=int(rs.randint(18,58));cv2.line(m,(x,y),(x-l//7,y+l),(v,v,v),1 if v<45 else 2,cv2.LINE_AA)
    RAIN.append(m)

def move(a,z,cx=.5,cy=.44,dx=0,dy=0):
    """Crop a BWxBH picture to the frame. z=1 shows all of it, larger zooms in on (cx,cy)."""
    k=z/Z;M=np.float32([[k,0,W*cx-k*BW*cx+dx],[0,k,H*cy-k*BH*cy+dy]])
    return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
class Mix:
    """Every sound is synthesised. Times are seconds from the start of the video."""
    SR=48000
    def __init__(m,end,seed=2):
        m.end=end;m.N=int(end*m.SR);m.r=np.random.RandomState(seed);m.t=np.arange(m.N)/m.SR;m.fx=np.zeros(m.N);m.bed=np.zeros(m.N);m.cut=None
    def bp(m,x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=m.SR,output='sos'),x)
    def put(m,x,at,g):
        i=max(0,int(at*m.SR));n=min(len(x),m.N-i)
        if n>0:m.fx[i:i+n]+=x[:n]*g
    def env(m,n,a,d):q=np.arange(int(n*m.SR))/m.SR;return q,np.minimum(q/a,1)*np.exp(-q/d)
    def drone(m,g=.10,root=55,points=None):
        grow=np.interp(m.t,*(points or ([0,m.end*.4,m.end*.85,m.end],[.5,.65,1.1,1.3])));b=0
        for k,a in((1,.5),(1.011,.45),(1.5,.22),(2.007,.2),(2.12,.1)):b=b+a*np.sin(2*np.pi*root*k*m.t+.6*np.sin(.44*m.t*k))
        m.bed+=b*g*grow*(.8+.2*np.sin(.69*m.t))
    def noise(m,lo,hi,g,a=0,b=None,wave=0):
        """Filtered noise between a and b: rain 1800-7500, wind 180-700, room hum 90-300."""
        w=((m.t>=a)&(m.t<(b or m.end))).astype(float);w=np.convolve(w,np.ones(480)/480,'same')
        m.bed+=m.bp(m.r.randn(m.N),lo,hi)*g*w*((.5+.5*np.sin(2*np.pi*wave*m.t))**2 if wave else 1)
    def ping(m,at,g=.16):
        for f,dt in((1318.5,0),(987.8,.16)):q,e=m.env(1.1,.004,.22);m.put(e*(np.sin(2*np.pi*f*q)+.25*np.sin(4*np.pi*f*q)),at+dt,g)
    def boom(m,at,g=.6):q,e=m.env(2.2,.004,.5);m.put(e*np.sin(2*np.pi*(38*q+22*(1-np.exp(-q*9))/3)),at,g)
    def static(m,at,g=.1):q,e=m.env(.22,.002,.07);m.put(m.bp(m.r.randn(len(q)),900,6000)*e,at,g)
    def thud(m,at,g=.4):q,e=m.env(.5,.002,.09);m.put(e*(np.sin(2*np.pi*62*q)+.5*m.bp(m.r.randn(len(q)),90,500)),at,g)
    def drip(m,at,g=.12):q,e=m.env(.35,.002,.05);m.put(e*np.sin(2*np.pi*(900*q+1500*q*q)),at,g)
    def bell(m,at,f=880,g=.06,d=.7):
        q,e=m.env(2.5,.003,d);m.put(e*(np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*2.76*f*q)*np.exp(-q*3)+.3*np.sin(2*np.pi*5.4*f*q)*np.exp(-q*7)),at,g)
    def creak(m,at,g=.10,n=.9):
        q=np.arange(int(n*m.SR))/m.SR;f=190+70*np.sin(5*q)+40*q;p=np.cumsum(f)/m.SR;m.put(m.bp(np.sign(np.sin(2*np.pi*p))*(1+.6*m.r.randn(len(q))),500,2600)*np.sin(np.pi*q/n)**.7,at,g)
    def swell(m,a,b,g=.06):
        q=np.arange(int((b-a)*m.SR))/m.SR;w=(q/(b-a))**2.2;m.put(w*(np.sin(2*np.pi*440*q)+np.sin(2*np.pi*466*q)+.7*np.sin(2*np.pi*623*q)),a,g)
    def heartbeat(m,a,b,g=.3,every=.85):
        while a<b:m.thud(a,g);m.thud(a+.2,g*.66);a+=every
    def silence(m,at,fade=.05):i=int(at*m.SR);m.cut=np.ones(m.N);m.cut[i:]=np.exp(-np.arange(m.N-i)/m.SR/fade)
    def finish(m,voice,path):
        import soundfile as sf
        v,sr=sf.read(voice);v=resample_poly(v,2,1)[:m.N];v=np.pad(v,(0,m.N-len(v)));v/=abs(v).max();c=1 if m.cut is None else m.cut
        n=int(1.3*m.SR);ir=m.bp(m.r.randn(n)*np.exp(-np.arange(n)/m.SR/.28),200,5000);ir/=np.sqrt((ir**2).sum())
        wet=fftconvolve(v,ir)[:m.N];wf=fftconvolve(m.fx,ir)[:m.N];duck=1-.35*np.clip(fftconvolve(abs(v),np.ones(9600)/9600,'same')*8,0,1)
        L=.78*v+.055*wet+(m.bed*duck+m.fx*.9+.16*wf)*c;R=.78*v+.055*np.roll(wet,700)+(np.roll(m.bed,900)*duck+m.fx*.9+.16*np.roll(wf,900))*c
        sf.write(path+'.raw.wav',np.tanh(np.stack([L,R],1)*1.05)*.9,m.SR)
        subprocess.run(['ffmpeg','-y','-v','error','-i',path+'.raw.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000',path],check=True)
def voice(st,out):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k=Kokoro(f'{ROOT}/build/kokoro.onnx',f'{ROOT}/build/voices.bin');parts=[np.zeros(6000,np.float32)];t=.25;m=[]
    for s,x,p in st.LINES:
        a,sr=k.create(x,voice=getattr(st,'VOICE','bm_george'),speed=getattr(st,'SPEED',.95),lang=getattr(st,'LANG','en-gb'))
        i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-600):i[-1]+1800];d=len(a)/sr
        m.append(dict(scene=s,text=x,start=t,speech=d,end=t+d+p));parts+=[a.astype(np.float32),np.zeros(int(p*sr),np.float32)];t=sum(map(len,parts))/sr
    sf.write(out+'/voice.wav',np.concatenate(parts),24000);json.dump(m,open(out+'/t.json','w'),indent=1)
    for r in m:print(f"{r['start']:6.2f} {r['scene']:10} {r['text']}")
    print('TOTAL',round(t,1),'s','(must stay under 58)')
class Film:
    def __init__(f,st,T):
        f.st,f.T,f.end=st,T,T[-1]['end'];f.fall=T[-1]['start']+T[-1]['speech'];f.caps=[]
        for r in T:
            cs=chunks(r['text']);n=[len(x)+3 for x in cs];t=r['start']
            for j,(x,k) in enumerate(zip(cs,n)):
                d=r['speech']*k/sum(n);f.caps.append((t-.04,t+d+(.12 if j==len(cs)-1 else -.04),cap(x,x in getattr(st,'RED',()))));t+=d
    def frame(f,n):
        t=n/F
        for i,r in enumerate(f.T):
            s=r['start']-(.25 if i==0 else .12);e=f.T[i+1]['start']-.12 if i+1<len(f.T) else f.end
            if t<e or i==len(f.T)-1:break
        a=f.st.frame(r['scene'],i,max(t-s,0),e-s,t,f)
        if a is None:return np.zeros((H,W,3),np.uint8)
        a=cv2.subtract(cv2.add(a,GR[n%8]),(16,16,16,0))
        if t<.3:a=cv2.convertScaleAbs(a,alpha=.45+.55*t/.3)
        for x,y,(A,Mk,col) in f.caps:
            if x<=t<y:g=a[1290:1490].astype(np.float32)*(1-A);a[1290:1490]=(g*(1-Mk)+col*Mk).astype(np.uint8);break
        return a
def main(d,cmd):
    sp=importlib.util.spec_from_file_location('story',os.path.join(d,'story.py'));st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
    out=os.path.join(ROOT,'build',os.path.basename(os.path.normpath(d)));os.makedirs(out,exist_ok=True)
    if cmd=='voice':return voice(st,out)
    T=json.load(open(out+'/t.json'));f=Film(st,T)
    if cmd=='preview':
        ts=[r['start']+r['speech']*.6 for r in T]+[f.fall+.6,f.fall+1.2,f.end-.3];ts=ts[:16]
        fs=[cv2.resize(f.frame(int(t*F)),(378,672),interpolation=cv2.INTER_AREA) for t in ts];fs+=[fs[0]*0]*(-len(fs)%8)
        cv2.imwrite(out+'/preview.jpg',np.vstack([np.hstack(fs[i:i+8]) for i in range(0,len(fs),8)])[:,:,::-1]);return print(out+'/preview.jpg')
    m=Mix(f.end);st.sounds(m,f);m.finish(out+'/voice.wav',out+'/mix.wav')
    v=out+'/video.mp4';tmp=out+'/tmp.mp4'
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -i {out}/mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -b:v 8M -maxrate 12M -bufsize 16M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {tmp}'.split(),stdin=subprocess.PIPE)
    for n in range(int(f.end*F)):p.stdin.write(f.frame(n).tobytes())
    p.stdin.close()
    if p.wait():sys.exit('render failed')
    os.replace(tmp,v);print(v,os.path.getsize(v)//10**6,'MB',round(f.end,1),'s')
if __name__=='__main__':
    sys.path.insert(0,ROOT);import engine;engine.main(sys.argv[1],sys.argv[2])
