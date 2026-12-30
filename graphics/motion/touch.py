"""Props and places for ep. 011 (411 DAYS): the last train, the day counter, the video-call rectangles, the slow nerve,
the barber's basin, the airport. No real brand anywhere."""
import math, random
from lucky import *
from lucky import P, K, TAU, hx, line, circle, ellipse, outline
def ease_in(x): return x*x
AMB2=hexc("FFB95E"); COLD=hexc("7FA6D9"); WARM=hexc("FF9E6B"); NAV=hexc("1A2140")
P.CAST.update({
 "dan": dict(P.CAST["dan24"], age=27, shirt="4F7CAC", hood="3B5F86"), "danj": dict(P.CAST["dan24"], age=27, shirt="4F7CAC", hood=None, coat="39465F", stubble=True),
 "danp": dict(P.CAST["dan24"], age=27, shirt="A9B8CC", hood=None, pants="8794AB", shoes="E9E2D2"), "danb": dict(P.CAST["dan24"], age=27, shirt="F2C6A0", hood=None, pants="FFFFFF"),
 "danc2": dict(P.CAST["dan24"], age=27, shirt="F6F1E4", hood=None, coat="F6F1E4", stubble=False),
 "momh": dict(P.CAST["mom60"], shirt="E07A5F"), "ruth": dict(P.CAST["mom"], age=74, shirt="F3E3C2", coat="9C6BB8", pants="5B4A6E", shoes="4A3A3A"),
 "barber": dict(P.CAST["dad"], age=55, skin="D9A074", hair="2B2420", brow="2B2420", hair_style="mid", shirt="FFFFFF", coat="2F6E62"),
 "coll": dict(P.CAST["maya24"], age=30, skin="F3D2B8", hair="B5482A", brow="8A3A22", shirt="FFD27A", coat="2F8F83"),
 "coll2": dict(P.CAST["sam24"], age=35, skin="C98F64", hair="2A1C14", shirt="8E6BBF", hood=None), "coll3": dict(P.CAST["guest1"], age=44, shirt="E0607E"),
 "sam": dict(P.CAST["sam24"], age=27)})
for _k in ("dan","danj","danp","danb","danc2","momh","ruth","barber","coll","coll2","coll3","sam"): SKIN[_k]=hx(P.CAST[_k]["skin"])
TILT={}      # key -> (dx,dy,angle) in local units: the head leans
_head=P.head
def _h2(c,PP,**kw):
    k=next((k for k,v in P.CAST.items() if v is PP),None); q=TILT.get(k)
    if not q: return _head(c,PP,**kw)
    c.save(); c.translate(q[0],q[1]); c.rotate(q[2]); _head(c,PP,**kw); c.restore()
P.head=_h2
def tilt(k,dx=0,dy=0,a=0.): TILT[k]=(dx,dy,a)
def untilt(): TILT.clear()
# ---- the counter only he can see
def cnt(c,n,t=9.,x=None,y=54,s=1.,col=None):
    tx=f"{int(n)}"; w=170+66*len(tx); x=1850-w*s if x is None else x; c.save(); c.translate(x,y); c.scale(s,s); rrect(c,0,0,w,104,22); fillstroke(c,hexc("FFF6E5"),7); T(c,"DAY",76,69,46,hexc("6B6A86"),face="Bebas Neue",bold=False)
    for i,ch in enumerate(tx):
        xx=140+i*66; rrect(c,xx,14,58,76,10); fillstroke(c,col or hexc("1A2140"),4); T(c,ch,xx+29,75,66,LUCK2 if not col else WHITE,face="Bebas Neue",bold=False); line(c,xx+3,52,xx+55,52,INK,2,.5)
    c.restore()
def run(a,b,t,d,p=.15,q=.85): return a+(b-a)*ease_in_out(clamp((t/d-p)/(q-p)))
# ---- the train
def train(c,t,speed=1.,lit=1.,cold=True,stop=None,seat=True,ad=True):
    wa=hexc("8FA3B8") if cold else hexc("E9C79B"); wall(c,mix(wa,INK,.10*(2-lit)),None,940,False)
    for wx in(90,700,1310):
        rrect(c,wx,150,520,330,34); fillstroke(c,hexc("55657D"),8); c.save(); rrect(c,wx+20,168,480,294,24); c.clip()
        if stop is None:
            grad(c,hexc("0B1330"),hexc("1E2B55"),150,480); rnd=random.Random(wx)
            for i in range(9):
                z=rnd.uniform(.4,1.4); X=wx+560-((t*speed*620*z+rnd.random()*1400)%1500); circle(c,X,rnd.uniform(230,430),4+6*z,hexc("FFDFA0"),None,a=.8); line(c,X,rnd.uniform(200,430),X+80*speed*z,0+rnd.uniform(200,430),hexc("FFDFA0"),2,.0)
            for i in range(5): X=wx+700-((t*speed*900+i*430)%2150); line(c,X,150,X-20,480,hexc("060A1C"),14)
        else:
            grad(c,hexc("2B3A5E"),hexc("4A5A7E"),150,480); X=960+stop; rrect(c,X-250,235,500,96,8); fillstroke(c,hexc("1F6F78"),6); T(c,"YOUR STOP" if stop==0 else "NEXT STOP",X,304,68,WHITE,face="Bebas Neue",bold=False); [circle(c,X-700+i*350,190,18,hexc("FFF3C4")) for i in range(5)]; c.rectangle(0,410,W,80); rgba(c,hexc("6E7A92")); c.fill(); line(c,0,410,W,410,hexc("F2C94C"),8)
        c.restore()
    if ad: rrect(c,560,30,800,88,8); fillstroke(c,WHITE,6); T(c,"CAR INSURANCE. FEEL COVERED.",960,92,50,hexc("2F5FA8"),face="Bebas Neue",bold=False)
    for lx in(300,1620): rrect(c,lx-150,40,300,30,14); fillstroke(c,mix(hexc("FFF6D8"),INK,.5*(1-lit)),5); glowc(c,lx,60,420,hexc("FFF3D0"),.25*lit)
    floor(c,hexc("5C6478"),940)
    if seat:
        rrect(c,150,500,1620,260,40); fillstroke(c,hexc("2F6E86"),8); [line(c,150+i*270,512,150+i*270,752,hexc("1F4E60"),6) for i in range(1,6)]; rrect(c,130,730,1660,110,30); fillstroke(c,hexc("3A86A2"),8); c.rectangle(170,840,1580,60); rgba(c,hexc("27323F")); c.fill(); line(c,170,900,1750,900,INK,6)
def pole(c,x): line(c,x,0,x,980,INK,30); line(c,x,0,x,980,hexc("F2C94C"),18)
def jig(t,sp=1.): return 3*math.sin(t*9)*sp,2*math.sin(t*13)*sp
def ruthlean(c,t,k=1.,x=790,y=745,s=.66,mood="sleep",dan="danj",dm="flat",dl=(0,0),bag=True,talk=False,dk={},gap=236):
    dx,dy=jig(t,.6); g=gap*s/.66; seated(c,dan,x+g,y+dy,s,mood=dm,look=dl,t=t,talk=talk,**dk)
    tilt("ruth",96*k,70*k+2*math.sin(t*1.6),.44*k); seated(c,"ruth",x,y+dy,s,mood=mood if k>.3 else "flat",look=(0,.2),t=t); untilt()
    if bag: oranges(c,x-10,y+20+dy,.72)
def oranges(c,x,y,s=1.,n=5):
    c.save(); c.translate(x,y); c.scale(s,s)
    for i,(a,b) in enumerate(((-52,-60),(0,-72),(52,-60),(-26,-96),(30,-98))[:n]): circle(c,a,b,38,hexc("FF9F2E"),INK,6); circle(c,a+8,b-22,5,hexc("6E8F3A"))
    c.new_path(); c.move_to(-100,-52); c.line_to(100,-52); c.line_to(78,70); c.line_to(-78,70); c.close_path(); fillstroke(c,hexc("E9D3A8"),7); line(c,-60,-52,-40,-120,hexc("B99762"),7); line(c,60,-52,40,-120,hexc("B99762"),7); c.restore()
def suitcase(c,x,y,s=1.,col=hexc("E0607E")): c.save(); c.translate(x,y); c.scale(s,s); line(c,-34,-300,-34,-420,INK,10); line(c,34,-300,34,-420,INK,10); line(c,-40,-420,40,-420,INK,18); rrect(c,-110,-310,220,300,24); fillstroke(c,col,8); [line(c,-60+i*40,-280,-60+i*40,-40,mix(col,INK,.25),6) for i in range(4)]; circle(c,-70,-4,14,INK); circle(c,70,-4,14,INK); c.restore()
def airport(c,t):
    wall(c,hexc("BBD3E2"),None,860,False)
    for i in range(4): rrect(c,60+i*470,90,430,470,8); fillstroke(c,hexc("8FD3FF"),8)
    c.save(); c.rectangle(60,90,1840,470); c.clip(); X=(t*60)%2600-300; rrect(c,X,340,420,70,35); fillstroke(c,WHITE,6); c.new_path(); c.move_to(X+30,345); c.line_to(X-30,240); c.line_to(X+40,240); c.line_to(X+100,345); c.close_path(); fillstroke(c,CORAL,6); c.new_path(); c.move_to(X+190,385); c.line_to(X+110,470); c.line_to(X+180,470); c.line_to(X+290,385); c.close_path(); fillstroke(c,hexc("DDE6EE"),6); c.restore()
    floor(c,hexc("D9DEE6")); rrect(c,1300,20,520,110,10); fillstroke(c,INK,6); T(c,"DEPARTURES",1560,98,76,LUCK2,face="Bebas Neue",bold=False)
def flat10(c,t,sky="night",cold=False,box=True,heat=False,dark=0.):
    wall(c,hexc("4B5B86") if not cold else hexc("3E4E74"),hexc("55668F") if not cold else hexc("465680")); floor(c,hexc("8A6A52")); window(c,t,230,170,420,340,sky=sky)
    rrect(c,1370,560,300,220,14); fillstroke(c,hexc("DADFE8"),7); [line(c,1410+i*44,575,1410+i*44,765,hexc("9AA3B5"),12) for i in range(6)]
    if heat: [K.line(c,[(1420+i*70+12*math.sin(t*3+i+q*.6),540-q*22) for q in range(8)],7,WARM) for i in range(4)]
    if box: rrect(c,1000,690,240,170,6); fillstroke(c,hexc("C99B66"),7); line(c,1120,690,1120,860,hexc("A87C4B"),14); T(c,"BOOKS",1120,800,40,hexc("6B4A28"),face="Bebas Neue",bold=False)
def frontdoor(c,t,x=960,op=0.,code=True,outside=False,col=hexc("3E7C74")):
    rrect(c,x-190,150,380,712,8); fillstroke(c,hexc("1E2A44") if op>0 else WOOD,9)
    if op<.05: rrect(c,x-165,175,330,687,4); fillstroke(c,col,7); rrect(c,x-120,230,240,220,8); fillstroke(c,mix(col,INK,.18),6); rrect(c,x-120,510,240,260,8); fillstroke(c,mix(col,INK,.18),6); circle(c,x+125,540,17,LUCK2,INK,6)
    else: glowc(c,x,500,380,hexc("FFE3A8"),.4); wd=330*(1-op*.8); rrect(c,x-165,175,wd,687,4); fillstroke(c,col,7)
    if code: rrect(c,x+240,400,120,170,12); fillstroke(c,hexc("2B3350"),6); [circle(c,x+270+(i%3)*30,455+(i//3)*32,9,hexc("9FE8FF") if (int(t*4)%9)==i else hexc("6E7A9E")) for i in range(9)]
def rects(c,t,keys,x=330,y=170,w=1260,h=700,wave=False,talk=-1,mine=None):
    rrect(c,x-40,y-40,w+80,h+80,26); fillstroke(c,hexc("20263F"),9); n=len(keys); cols=3 if n>4 else 2; rows=math.ceil(n/cols); cw,ch=w/cols,h/rows; BG=["F6C28B","9FD8C8","B9B4F0","FFD27A","F3A6A6","A9CBEF"]
    for i,k in enumerate(keys):
        a,b=x+(i%cols)*cw+8,y+(i//cols)*ch+8; c.save(); rrect(c,a,b,cw-16,ch-16,14); c.clip(); c.rectangle(a,b,cw,ch); rgba(c,hexc(BG[i%6])); c.fill(); s=ch/690; P.person(c,k,a+cw/2-8,b+ch*.10+P.CAST[k]["h"]*s,s,pose="wave" if wave else "stand",mood="smile",look=(.05*math.sin(t+i),.05),t=t+i*.4,talk=i==talk); c.restore(); rrect(c,a,b,cw-16,ch-16,14); outline(c,8 if i!=mine else 14,1.,INK if i!=mine else LUCK2); c.stroke()
def laptop(c,t,draw,x=960,y=930,s=1.):
    c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-430,-600,860,560,22); fillstroke(c,hexc("2A3150"),9); c.save(); c.rectangle(-405,-575,810,510); c.clip(); draw(-405,-575,810,510); c.restore(); c.new_path(); c.move_to(-470,-40); c.line_to(470,-40); c.line_to(540,30); c.line_to(-540,30); c.close_path(); fillstroke(c,hexc("C9D1E0"),8); c.restore()
def openhand(c,x,y,s,skin,rot=0.,flat=True,sleeve=None):
    """an open right hand seen from the palm, wrist at (x,y), fingers up"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); sk=skin
    if sleeve is not None: rrect(c,-74,70,148,520,30); fillstroke(c,sleeve,9)
    rrect(c,-54,-40,108,170,40); fillstroke(c,sk,9)
    c.save(); c.translate(-72,-120); c.rotate(-.75); rrect(c,-26,-100,52,150,26); fillstroke(c,sk,8); c.restore()
    for i,(xx,l) in enumerate(((-66,170),(-23,200),(20,188),(62,150))): c.save(); c.translate(xx+4,-190); c.rotate((xx)*.0012); rrect(c,-21,-l,42,l+60,21); fillstroke(c,sk,8); c.restore()
    rrect(c,-92,-230,184,220,54); fillstroke(c,sk,9); c.rectangle(-70,-240,146,60); rgba(c,sk); c.fill(); K.line(c,[(-60,-130),(-20,-100),(20,-60),(34,-20)],5,mix(sk,INK,.25)); K.line(c,[(-70,-160),(0,-168),(70,-150)],5,mix(sk,INK,.25)); c.restore()
def forearm(c,x0,y0,x1,y1,skin,w=150,sleeve=None):
    a=math.atan2(y1-y0,x1-x0); L=math.hypot(x1-x0,y1-y0); c.save(); c.translate(x0,y0); c.rotate(a); rrect(c,0,-w/2,L,w,w*.45); fillstroke(c,skin,9)
    if sleeve is not None: rrect(c,-60,-w*.58,L*.30,w*1.16,30); fillstroke(c,sleeve,9)
    c.restore()
def strokehand(c,x,y,s,skin,sleeve,rot=0.):
    """a hand lying flat on something, fingers to the left, seen from above"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rrect(c,110,-70,420,140,40); fillstroke(c,sleeve,9); rrect(c,40,-58,130,116,44); fillstroke(c,skin,8)
    for i,(yy,l) in enumerate(((-54,150),(-18,176),(18,168),(52,136))): rrect(c,-l,yy-20,l+60,40,20); fillstroke(c,skin,7)
    rrect(c,-46,-78,150,156,48); fillstroke(c,skin,8); c.rectangle(-56,-62,60,124); rgba(c,skin); c.fill(); c.save(); c.translate(20,80); c.rotate(2.5); rrect(c,-14,-22,110,42,20); fillstroke(c,skin,7); c.restore(); c.restore()
def nerve(c,pts,col,lw,t=None,sp=1.,n=3):
    K.line(c,pts,lw+8,INK); K.line(c,pts,lw,col)
    if t is not None:
        for i in range(n):
            u=(t*sp+i/n)%1*(len(pts)-1); k=int(u); f=u-k; a,b=pts[k],pts[min(k+1,len(pts)-1)]; circle(c,a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,lw*1.0,WHITE,INK,5)
def skinbg(c,t):
    grad(c,hexc("F6CDA9"),hexc("D98E78"),0,H); K.line(c,[(i*60,250+22*math.sin(i*.6)) for i in range(34)],10,hexc("B96F5C")); [line(c,120+i*210,250+22*math.sin(i*2.1),150+i*210+12*math.sin(t*1.6+i),90,hexc("6B4030"),8) for i in range(9)]
def basin(c,t,hands=1.,mood="flat",dan=True):
    """the barber's wash: his head back in the basin, seen from above-front"""
    wall(c,hexc("3F8F83"),hexc("4A9A8E"),900); rrect(c,120,120,460,330,16); fillstroke(c,hexc("BFE9F2"),9); rrect(c,1340,150,420,60,10); fillstroke(c,WOOD,7); [ (rrect(c,1370+i*78,70,46,80,8),fillstroke(c,hexc(q),6)) for i,q in enumerate(("FF8F6B","FFD27A","B9B4F0","9FD8C8","E0607E"))]; floor(c,hexc("6A5A52"),900)
    c.new_path(); c.arc(960,560,330,0,TAU); fillstroke(c,hexc("F4F7FA"),10); c.new_path(); c.arc(960,560,272,0,TAU); fillstroke(c,hexc("CFE3EE"),8)
    rrect(c,700,760,520,420,70); fillstroke(c,hexc("F6F1E4"),9); rrect(c,860,700,200,130,50); fillstroke(c,SKIN["danj"],8)
    c.save(); c.translate(960,590); c.scale(1.18,1.18); P.head(c,P.CAST["danb"],mood=mood,look=(0,-.2),t=t); c.restore()
    for i in range(14): a=i*.9; circle(c,960+170*math.cos(a)*(.6+.4*((i*7)%5)/5),450+50*math.sin(a*1.7)+6*math.sin(t*3+i),24+(i*5)%16,WHITE,hexc("9CC3D6"),4)
    if hands>0:
        u=18*math.sin(t*2.6)
        for q in(-1,1): c.save(); c.translate(960+q*(205+(1-hands)*500)+u*q,500-(1-hands)*260); c.scale(q,1); c.rotate(-.30); strokehand(c,0,0,.92,SKIN["barber"],hexc("2F6E62"),0); c.restore()
def barbershop(c,t): wall(c,hexc("3F8F83"),hexc("4A9A8E")); floor(c,hexc("6A5A52")); rrect(c,700,110,520,430,16); fillstroke(c,hexc("BFE9F2"),10); line(c,760,500,900,150,WHITE,14,.5); rrect(c,640,570,640,40,8); fillstroke(c,WOOD,7); [circle(c,730+i*90,555,15,hexc(q),INK,5) for i,q in enumerate(("FF8F6B","FFD27A","B9B4F0"))]; c.save(); c.translate(1660,150); [ (rrect(c,0,(i*60+t*50)%300,90,30,2),fillstroke(c,CORAL if i%2 else hexc("4D7CFE"),4)) for i in range(5)]; rrect(c,-6,-20,102,360,30); outline(c,9); c.stroke(); c.restore()
def bus(c,t,people,sky=("8FD3FF","E8F7FF")):
    """inside a bus: pairs of seats, a bag on every second one"""
    wall(c,hexc("D7DCE6"),None,940,False)
    for wx in(80,560,1040,1520):
        rrect(c,wx,110,400,320,26); fillstroke(c,hexc("6B7690"),8); c.save(); rrect(c,wx+16,126,368,288,18); c.clip(); grad(c,hexc(sky[0]),hexc(sky[1]),110,430)
        for i in range(4): X=wx+520-((t*260+i*330)%1320); rrect(c,X,230+(i%2)*40,190,260,4); fillstroke(c,hexc(["E9C46A","E07A5F","81B29A","B9B4F0"][i]),5)
        c.restore()
    floor(c,hexc("5C6478"),940)
    for i,(k,bg) in enumerate(people):
        x=230+i*490; rrect(c,x-200,470,400,300,34); fillstroke(c,hexc("C8553D"),8); rrect(c,x-210,740,420,100,26); fillstroke(c,hexc("E07A5F"),8); seated(c,k,x-88,745,.56,mood="flat",look=(-.1 if i%2 else .1,.35),t=t+i); c.save(); c.translate(x+100,742); rrect(c,-62,-150,124,150,20); fillstroke(c,hexc(bg),7); c.new_path(); c.arc(0,-150,34,math.pi,TAU); outline(c,9); c.stroke(); c.restore()
def snowwin(c,t,n=70,x0=0,x1=W,y1=H):
    r=random.Random(5)
    for i in range(n): x=x0+(r.random()*(x1-x0)+30*math.sin(t+i))%(x1-x0); y=(r.random()*y1+t*(90+60*r.random()))%y1; circle(c,x,y,4+6*r.random(),WHITE,None,a=.9)
def gate(c,t,x=1330,lit=True):
    """Ruth's street: a small house, a gate, one lamp"""
    grad(c,hexc("141B3A"),hexc("33406E"),0,860); stars(c,t,50,4,420); rrect(c,x-300,330,620,540,4); fillstroke(c,hexc("8E6B5A"),8); c.new_path(); c.move_to(x-340,340); c.line_to(x+10,130); c.line_to(x+360,340); c.close_path(); fillstroke(c,hexc("5B3B3A"),8); rrect(c,x-60,560,160,310,6); fillstroke(c,hexc("4F7C6A"),7); rrect(c,x-240,480,130,150,6); fillstroke(c,hexc("FFE1A0") if lit else hexc("2A3358"),7); circle(c,x+20,500,16,hexc("FFF3C4"),INK,5); glowc(c,x+20,510,330,AMB2,.45)
    c.rectangle(0,860,W,220); rgba(c,hexc("3B4668")); c.fill(); line(c,0,860,W,860,INK,8)
    for i in range(7): X=60+i*110; rrect(c,X,700,54,170,14); fillstroke(c,hexc("E9E2D2"),6)
    line(c,30,760,790,760,INK,16); line(c,30,760,790,760,hexc("E9E2D2"),8)
def lamp(c,x,y=860,h=620): line(c,x,y,x,y-h,INK,20); line(c,x,y-h,x+90,y-h,INK,16); circle(c,x+90,y-h+22,26,hexc("FFF3C4"),INK,6); glowc(c,x+90,y-h+60,420,AMB2,.45)
def busstop(c,t): grad(c,hexc("141B3A"),hexc("33406E"),0,860); stars(c,t,40,7,380); skyline(c,t,860,seed=9,col=hexc("0E1430"),lit=.3); c.rectangle(0,860,W,220); rgba(c,hexc("3B4668")); c.fill(); line(c,0,860,W,860,INK,8); rrect(c,430,230,1060,40,10); fillstroke(c,hexc("2F6E86"),8); line(c,470,270,470,860,INK,18); line(c,1450,270,1450,860,INK,18); rrect(c,490,290,940,330,6); rgba(c,hexc("9FC6E8"),.16); c.fill(); rrect(c,520,740,880,40,12); fillstroke(c,WOOD,8); line(c,600,780,600,860,INK,14); line(c,1320,780,1320,860,INK,14); glowc(c,960,300,560,AMB2,.35)
def slice_(c,x,y,r=26): circle(c,x,y,r,hexc("FF9F2E"),INK,6); circle(c,x,y,r*.74,hexc("FFC56B"),None)
def backhug(c,ka,kb,x,y,s,t,ma="cry",mb="smile",sway=1.):
    """a real embrace: heads leaning on each other, the far arm of each goes behind the other's back, both hands visible on the far shoulder"""
    q=6*math.sin(t*1.3)*sway; xa,xb=x-109*s+q,x+109*s+q; A,B=P.CAST[ka],P.CAST[kb]; ta,tb=-A["h"]+285,-B["h"]+285; dx=(xb-xa)/s
    tilt(ka,56,24,.20); tilt(kb,-56,24,-.20)
    person(c,ka,xa,y,s,mood=ma if ma!="talk" else "smile",talk=ma=="talk",look=(.5,0),t=t,arms=(True,False)); person(c,kb,xb,y,s,mood=mb,look=(-.5,0),t=t,arms=(False,True)); untilt()
    sha=150 if not A.get("female") else 126; shb=150 if not B.get("female") else 126
    for xx,sh,tp,col,sk,q_ in((xa,sha,ta,B,SKIN[kb],-1),(xb,shb,tb,A,SKIN[ka],1)):
        c.save(); c.translate(xx,y); c.scale(s,s); yy=tp+(96 if q_>0 else 60); c.save(); c.translate(q_*(sh-6),yy); c.scale(-q_,1); c.rotate(.25)
        for i in range(4): rrect(c,-14,-38+i*21,74-abs(i-1.3)*7,23,11); fillstroke(c,sk,5)
        c.restore(); c.restore()
def hugtear(c,ka,x,y,s,t): tears_(c,x-109*s+56*s,y+(-P.CAST[ka]["h"]+135+34)*s,s,t)
def tears_(c,x,y,s,t):
    for q in(-1,): u=(t*.42+(.4 if q<0 else 0))%1; ellipse(c,x+q*46*s,y+(20+80*u)*s,8*s,12*s,hexc("9FD8FF"),INK,4)
def heartb(c,x,y,s,t): z=1+.08*abs(math.sin(t*4)); heart(c,x,y,s*z,CORAL)
def bigdog(c,x,y,s,t,lean=0.,happy=True):
    """Câine mare, șezând, din profil spre dreapta, cu botul ridicat; x,y = laba din față, pe sol. lean = cât se sprijină."""
    A,B,D=hexc("A9693A"),hexc("8A5230"),hexc("E6C39A"); c.save(); c.translate(x,y); c.scale(s,s)
    w=.5+.5*math.sin(t*11); c.new_path(); c.move_to(-262,-34); c.curve_to(-340,-40,-400,-70-50*w,-420,-120-70*w); outline(c,54); c.stroke_preserve(); c.set_source_rgb(*B[:3]) if not isinstance(B,str) else None; c.set_line_width(34); c.stroke()
    c.rotate(lean*.05)
    c.new_path(); c.move_to(-280,0); c.curve_to(-330,-120,-240,-230,-150,-300); c.curve_to(-110,-370,0,-380,30,-300); c.curve_to(50,-200,36,-90,30,0); c.close_path(); fillstroke(c,A,12)
    c.new_path(); c.move_to(24,-270); c.curve_to(44,-190,30,-120,-6,-90); c.curve_to(-30,-160,-20,-230,24,-270); c.close_path(); (c.set_source_rgb(230/255,195/255,154/255),c.fill())
    ellipse(c,-190,-86,96,92,A,INK,12); rrect(c,-236,-34,150,34,17); fillstroke(c,A,11)
    rrect(c,-30,-150,54,150,24); fillstroke(c,A,11); rrect(c,-34,-30,78,32,16); fillstroke(c,D,10)
    c.save(); c.translate(0,-372); c.rotate(-.22+.03*math.sin(t*2)); circle(c,0,-20,92,A,INK,12)
    rrect(c,46,-26,120,66,32); fillstroke(c,D,11); ellipse(c,160,-14,20,16,INK,None)
    if happy: c.new_path(); c.arc(98,30,30,.15,math.pi-.15); outline(c,9); c.stroke(); ellipse(c,104,66+4*math.sin(t*12),16,26+4*math.sin(t*12),hexc("F27A8A"),INK,7)
    c.new_path(); c.arc(38,-44,17,math.pi*1.08,math.pi*1.92); outline(c,10); c.stroke()
    c.new_path(); c.move_to(-66,-86); c.curve_to(-130,-70,-132,40,-84,66); c.curve_to(-46,50,-34,-30,-30,-84); c.close_path(); fillstroke(c,B,11); c.restore()
    c.save(); c.translate(6,-296); rrect(c,-74,-18,130,30,14); fillstroke(c,hexc("E0607E"),9); circle(c,34,22,17,hexc("F2C94C"),INK,7); c.restore(); c.restore()
