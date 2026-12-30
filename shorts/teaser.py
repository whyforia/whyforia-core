"""Announcement Shorts, 1080x1920: the film's own cold open, reframed shot by shot from the 4K master, word-by-word captions, spoken call to subscribe.
python3 shorts/teaser.py <ep> <opening4k.mp4> <timeline.json> <cta.wav> <thumb.jpg> <out.mp4> [still seconds…]"""
import sys,json,re,subprocess,numpy as np,cv2,cairo
EP,SRC,TL,CTA,TH,OUT=sys.argv[1:7]; W,H,FPS,SR=1080,1920,30,44100
# head: the hook, readable in the first frame; end: last second used; cuts: (start, centre x 0..1, width 0..1 of the 16:9 frame)
P={
"009":dict(top=.095,head=("ONE KICK AWAY","FROM $340"),end=38.2,cuts=[(0,.47,.5),(4.37,.5,.4),(8.33,.5,.5),(12.77,.52,.5),(16.3,.5,.42),(18.53,.5,.4),(19.93,.5,.5),(22.67,.5,.5),(23.53,.5,.6),(25.53,.5,.66),(28.77,.5,.4),(31.07,.5,.5),(32.47,.5,.56),(34.6,.5,.4),(36.53,.5,.42)]),
"010":dict(top=.118,head=("411 DAYS","WITHOUT ONE TOUCH"),end=34.7,cuts=[(0,.475,.42),(3,.5,.62),(5.47,.5,.54),(9.2,.475,.42),(11.03,.47,.62),(13.33,.405,.64),(15.9,.545,.46),(18.37,.5,.56),(21.13,.5,.54),(23.43,.5,.5),(26.13,.5,.5),(28.43,.50,.62),(30.83,.5,.86),(33.4,.5,.42)]),
"011":dict(head=("NOBODY OPENS","BEDROOM 3"),end=29.4,cuts=[(0,.5,.56),(2.93,.42,.6),(6.03,.53,.42),(9.43,.5,.62),(14.07,.5,.62),(16.93,.5,.72),(18.3,.5,.62),(22.0,.52,.56),(24.7,.5,.58),(26.77,.45,.5)]),
"012":dict(head=("10 DAYS TO TRAIN","HER REPLACEMENT"),end=36.6,cuts=[(0,.49,.6),(3.77,.45,.52),(5.6,.47,.44),(9.03,.43,.76),(11.6,.5,.44),(13.3,.45,.52),(15.73,.5,.4),(18.4,.5,.44),(20.8,.5,.62),(23.0,.5,.66),(27.1,.5,.8),(31.57,.5,.7),(33.5,.5,.5)]),
"013":dict(head=("HE HAD 3 SECONDS","TO LIE TO HIS MOM"),end=28.4,cuts=[(0,.5,.86),(2.6,.5,.62),(5.47,.5,.88),(8.6,.5,.72),(11.93,.5,.5),(15.4,.53,.86),(20.17,.5,.4),(23.87,.52,.62),(26.3,.57,.64)]),
}[EP]
D=json.load(open(TL)); LN=[l for l in D["lines"] if l["start"]<P["end"]]
def wav(p,ss=0,t=None): a=["ffmpeg","-v","error"]+(["-ss",str(ss)] if ss else [])+["-i",p]+(["-t",str(t)] if t else [])+["-ac","2","-ar",str(SR),"-f","f32le","-"]; return np.frombuffer(subprocess.check_output(a),np.float32).reshape(-1,2).astype(np.float64)
T0=1.25; BODY=P["end"]-T0; cta=wav(CTA); e=np.abs(cta).max(1); i=np.flatnonzero(e>e.max()*.02); cta=cta[max(0,i[0]-900):i[-1]+4000]; CD=len(cta)/SR; TOT=BODY+.35+CD+1.0; NF=int(TOT*FPS); N=int(TOT*SR)
# ---- sound: the film's mix, then the call, on a soft pad with one low hit
import pyloudnorm as pyln
me=pyln.Meter(SR); a=wav(SRC,T0,BODY); a[:400]*=np.linspace(0,1,400)[:,None]; k=int(.35*SR); a[-k:]*=np.linspace(1,0,k)[:,None]; st=np.zeros((N,2)); st[:len(a)]+=a*10**((-15-me.integrated_loudness(a))/20)
c0=int((BODY+.35)*SR); st[c0:c0+len(cta)]+=cta*10**((-14.5-me.integrated_loudness(cta))/20); n=N-int(BODY*SR); q=np.arange(n)/SR; pad=sum(np.sin(2*np.pi*f*q+j)*g for j,(f,g) in enumerate(((110,.5),(164.8,.35),(220,.3),(277.2,.22),(329.6,.16))))*np.minimum(1,q/.5)*np.minimum(1,(n/SR-q)/.8); hit=np.sin(2*np.pi*np.cumsum(34+38*np.exp(-q*8))/SR)*np.exp(-q*2.6)*np.minimum(1,q/.006); st[-n:]+=(pad*.035+hit*.28)[:,None]
st*=10**((-14-me.integrated_loudness(st))/20); lim=10**(-1.8/20); pk=np.abs(st).max(1); from scipy.ndimage import minimum_filter1d,uniform_filter1d; st*=uniform_filter1d(minimum_filter1d(np.minimum(1,lim/np.maximum(pk,1e-9)),441),441)[:,None]; st=np.clip(st,-lim,lim)
from scipy.io import wavfile; wavfile.write(f"/tmp/t_{EP}.wav",SR,(st*32767).astype(np.int16)); print(EP,"duration",round(TOT,2),"LUFS",round(me.integrated_loudness(st),2))
# ---- captions: spoken words, matched to the written text (numbers stay as in the script)
G=[]
for l in LN:
    w=[x for x in l["words"] if x[0].strip()]; cur=[]; tk=l["text"].split(); nz=lambda q:re.sub(r"[^a-z0-9]","",q.lower()); import difflib; T=[None]*(len(tk)+1); T[0]=l["start"]; T[-1]=max(l["end"]-.05,w[-1][2] if w else 0)   # written words, timed by the recognised ones
    for g in difflib.SequenceMatcher(None,[nz(x[0]) for x in w],[nz(x) for x in tk],False).get_matching_blocks():
        for k in range(g.size): T[g.b+k]=w[g.a+k][1]
    k=1
    while k<len(T):
        if T[k] is None:
            j=k
            while T[j] is None: j+=1
            n=[len(x)+1 for x in tk[k-1:j]]; c=np.cumsum(n)/sum(n)
            for q in range(k,j): T[q]=T[k-1]+(T[j]-T[k-1])*c[q-k]
        k+=1
    w=[[x,T[i],T[i+1]] for i,x in enumerate(tk)]
    for x in w:
        cur.append(x); s=" ".join(y[0] for y in cur)
        if len(cur)==3 or len(s)>13 or x[0][-1] in ".,!?": G.append(cur); cur=[]
    if cur: G.append(cur)
S=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); C=cairo.Context(S); BUF=np.ndarray((H,W,4),np.uint8,S.get_data()); INK=(.08,.07,.13); YEL=(1,.82,.25); WH=(1,1,1); COR=(1,.42,.42)
def wd(s,z): C.select_font_face("Bebas Neue"); C.set_font_size(z); return C.text_extents(s).x_advance
def tx(s,x,y,z,col,al="c"):
    w=wd(s,z); C.move_to(x-(w/2 if al=="c" else 0),y); C.text_path(s); C.set_line_join(1); C.set_source_rgb(*INK); C.set_line_width(z*.17); C.stroke_preserve(); C.set_source_rgb(*col); C.fill(); C.new_path()
def fit(s,z,m=960): return min(z,z*m/wd(s,z))
def ease(u): u=min(1,max(0,u)); return 1-(1-u)**3
th=cv2.imread(TH); cap=cv2.VideoCapture(SRC); pos=-1; fr=None
def get(t):
    global pos,fr
    k=int(t*30+.5)
    if k<pos or k>pos+400: cap.set(1,k); pos=k-1
    while pos<k:
        ok,f=cap.read(); pos+=1
        if ok: fr=f
    return fr
def soft(f,s=1.):
    b=cv2.resize(f,(27,48),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(b,(0,0),2.2); return cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC),alpha=s)
def frame(i):
    t=i/FPS+T0; C.save(); C.set_operator(cairo.OPERATOR_CLEAR); C.paint(); C.restore(); C.set_operator(cairo.OPERATOR_OVER)
    if t<P["end"]:
        f=get(t); j=max(n for n,c in enumerate(P["cuts"]) if t>=c[0]-.02); s,cx,w=P["cuts"][j]; u=t-s; w*=1-.012*u; w*=1+.05*np.exp(-u*14)*(j>0); h_,w_=f.shape[:2]; cw=min(1,w)*w_; x=min(max(cx*w_-cw/2,0),w_-cw); k=W/cw; ph=int(h_*k); p=cv2.resize(f[:,int(x):int(x+cw)],(W,ph),interpolation=cv2.INTER_AREA)
        if ph>1500: y=(ph-1500)//2; p=p[y:y+1500]; ph=1500
        o=soft(p,.62); y0=900-ph//2+(130 if s<T0+3.0 and ph<1400 else 0); m=np.ones(ph,np.float32); r=min(70,ph//5); g=np.linspace(0,1,r)**1.3; q0=int(ph*P.get("top",0)) if j==0 else 0; m[:q0]=0; m[q0:q0+r]=g; m[-r:]=g[::-1]; m=m[:,None,None]; o[y0:y0+ph]=(p*m+o[y0:y0+ph]*(1-m)).astype(np.uint8)
        if t<T0+3.0:
            z=fit(P["head"][0],190); a=ease((t-T0)/.01); tx(P["head"][0],W/2,330,z,YEL); z2=fit(P["head"][1],150); tx(P["head"][1],W/2,330+z2*1.05,z2,WH)
        for n,g in enumerate(G):
            a=g[0][1]; b=G[n+1][0][1] if n+1<len(G) else P["end"]; b=min(b,g[-1][2]+.5)
            if a-.04<=t<b-.04:
                ws=[x[0].upper() for x in g]; full=" ".join(ws); z=fit(full,132); xx=W/2-wd(full,z)/2; kk=1+.09*np.exp(-(t-a+.04)*17); C.save(); C.translate(W/2,1600); C.scale(kk,kk); C.translate(-W/2,-1600)
                for q_,(x_,wrd) in enumerate(zip(g,ws)): on=t>=x_[1]-.04 and (q_+1==len(g) or t<g[q_+1][1]-.04); tx(wrd,xx,1640,z,YEL if on else WH,"l"); xx+=wd(wrd+" ",z)
                C.restore(); break
    else:
        u=t-P["end"]; w=1080; h=int(th.shape[0]*w/th.shape[1]); z=1.0+.03*u/6; o=soft(cv2.resize(th,(320,180)),.45); p=cv2.resize(th,(int(980*z),int(h*980/w*z)),interpolation=cv2.INTER_AREA); y=760-p.shape[0]//2; x=(W-p.shape[1])//2; k=ease(u/.3); y+=int((1-k)*120); cv2.rectangle(o,(x-8,y-8),(x+p.shape[1]+8,y+p.shape[0]+8),(33,18,20),-1); o[y:y+p.shape[0],x:x+p.shape[1]]=p
        tx("FULL FILM",W/2,300,200,WH); tx("COMING SOON",W/2,440,fit("COMING SOON",150),YEL)
        if u>1.1: k=1+.12*np.exp(-(u-1.1)*10)+.02*np.sin(u*6); C.save(); C.translate(W/2,1290); C.scale(k,k); C.set_source_rgb(*INK); rr(-392,-92,784,184,92); C.fill(); C.set_source_rgb(.93,.16,.18); rr(-380,-80,760,160,80); C.fill(); C.translate(-W/2,0); C.select_font_face("Bebas Neue"); C.set_font_size(128); w_=C.text_extents("SUBSCRIBE").x_advance; C.move_to(W/2-w_/2,46); C.set_source_rgb(1,1,1); C.show_text("SUBSCRIBE"); C.restore()
        if u>1.5: tx("AND KNOW THE MOMENT IT'S OUT",W/2,1490,72,WH)
    S.flush(); A=BUF[...,3:4].astype(np.uint16); return (o*(255-A)//255+cv2.cvtColor(BUF,cv2.COLOR_BGRA2BGR)).clip(0,255).astype(np.uint8)
def rr(x,y,w,h,r): C.new_path(); C.arc(x+w-r,y+r,r,-1.5708,0); C.arc(x+w-r,y+h-r,r,0,1.5708); C.arc(x+r,y+h-r,r,1.5708,3.14159); C.arc(x+r,y+r,r,3.14159,4.71239); C.close_path()
if len(sys.argv)>7:
    for v in sys.argv[7:]: cv2.imwrite(f"/tmp/ws/p_{EP}_{float(v):04.1f}.jpg",frame(int(float(v)*FPS)))
    sys.exit()
w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",f"/tmp/t_{EP}.wav","-vf","scale=out_color_matrix=bt709:out_range=tv","-c:v","libx264","-preset","medium","-crf","16","-maxrate","16M","-bufsize","32M","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","256k","-movflags","+faststart","-shortest",OUT],stdin=subprocess.PIPE)
for i in range(NF): w.stdin.write(frame(i).tobytes())
w.stdin.close(); sys.exit(w.wait())
