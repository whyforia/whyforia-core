"""Props and places for ep. 011 (BEDROOM 3): the house that tells the story, its rooms through forty years, the parked car."""
import math, random
from touch import *
from touch import P, K, TAU, hx, line, circle, ellipse, outline
from face08 import mix as _m
D=P.CAST
D.update({
 "frank": dict(D["dad"], age=71, hair="D9D9DC", brow="C4C4C8", hair_style="old", shirt="A8483C", pants="4A5468", shoes="5A4636", stubble=True),
 "frankj": dict(D["dad"], age=71, hair="D9D9DC", brow="C4C4C8", hair_style="old", shirt="F3EBDD", coat="4B5563", pants="3A4150", shoes="3A2E28"),
 "frankw": dict(D["dad"], age=71, hair="D9D9DC", brow="C4C4C8", hair_style="old", shirt="6B7A3E", coat="5B6B3A", pants="4A5468", shoes="3A2E28", stubble=True),
 "franky": dict(D["dan24"], age=28, hair="6E4A2A", brow="4E3420", hair_style="young", shirt="C8553D", hood=None, pants="3E5C8A", shoes="7A5A3A", h=1140),
 "helen": dict(D["maya24"], age=27, skin="F3D2B8", hair="C98A3E", brow="8A5A26", shirt="F6F1E4", coat="3E8E7E", pants="7A5A8A", shoes="5A4636", lips="C4586A", h=1070),
 "helen4": dict(D["maya40"], age=42, skin="F0CDB2", hair="B87E3E", brow="8A5A26", shirt="F6F1E4", coat="7A5A8A", pants="3E5C6A", shoes="5A4636", h=1070),
 "heleno": dict(D["mom"], age=69, hair="DAD6D0", shirt="3E8E7E", pants="5A4E6E"),
 "mayap": dict(D["maya24"], age=27, shirt="F2A33A", coat=None, pants="2E3A55"),
 "mayaw": dict(D["maya24"], age=27, shirt="F2A33A", coat="C2453A", pants="2E3A55"),
 "danw": dict(D["dan24"], age=28, shirt="4F7CAC", hood=None, coat="2F4A66", stubble=True),
 "mag5": dict(D["leo5"], hair="B5703A", brow="8A5A26", shirt="FFD27A", pants="E0607E"),
 "ben3": dict(D["leo5"], age=4, hair="6E4A2A", shirt="7CC6A4", pants="3E5C8A", h=560),
 "ben11": dict(D["leo7"], age=11, hair="6E4A2A", shirt="5B8DEF", pants="4A5468", h=900),
 "ben18": dict(D["leo18"], hair="6E4A2A", brow="4E3420", shirt="5B8DEF", hood="3E6BC8"),
 "mag20": dict(D["maya24"], age=20, skin="F3D2B8", hair="B5703A", brow="8A5A26", shirt="FFD27A", coat="E0607E"),
 "agent": dict(D["maya40"], age=38, skin="F0C8AC", hair="2B2420", brow="2B2420", shirt="FFFFFF", coat="2F3A66", pants="2F3A66", shoes="1E2230"),
 "buyer": dict(D["dan40"], age=44, hair="2B2420", brow="2B2420", hair_style="mid", shirt="FFFFFF", hood=None, coat="1F2433", pants="1F2433", shoes="111318", stubble=False),
 "lawyer": dict(D["mom"], age=58, hair="8A8F98", shirt="FFFFFF", coat="5B6473", pants="5B6473")})
for _k in ("frank","frankj","frankw","franky","helen","helen4","heleno","mayap","mayaw","danw","mag5","ben3","ben11","ben18","mag20","agent","buyer","lawyer"): SKIN[_k]=hx(D[_k]["skin"])
_kitwin=window
def window(c,t,x,y,w,h,sky="day",curtains=0.,**kw):
    """a suburban window: sky, a hedge, one tree across the street"""
    S_=dict(day=("8FD0F5","E4F5FB","7DB56A","5E9E5A"),night=("0F1836","2B3A66","1B2A34","16222C"),dawn=("8FA6DC","FBD3A4","6E9A5E","55804E"),grey=("9FB0BE","D5DDE4","8A9A84","75866F"))[sky]
    rrect(c,x-12,y-12,w+24,h+24,6); fillstroke(c,WOOD,9); c.save(); c.rectangle(x,y,w,h); c.clip(); grad(c,hexc(S_[0]),hexc(S_[1]),y,y+h); sky=="night" and [circle(c,x+(i*71)%w,y+(i*43)%(h*.5),3,WHITE,None,a=.8) for i in range(9)]
    line(c,x+w*.72,y+h,x+w*.72,y+h*.6,hexc("3A2E2A"),14); [circle(c,x+w*.72+a,y+h*.5+b,w*.13,hexc(S_[3])) for a,b in((-w*.09,0),(w*.09,0),(0,-h*.13))]; c.rectangle(x,y+h*.80,w,h*.2); rgba(c,hexc(S_[2])); c.fill(); c.restore()
    c.rectangle(x,y,w,h); outline(c,7); c.stroke(); line(c,x+w/2,y,x+w/2,y+h,WOOD,11); line(c,x,y+h/2,x+w,y+h/2,WOOD,11)
    if curtains>0:
        cw=w*curtains*.62
        for q in(x-34,x+w+34-cw): rrect(c,q,y-34,cw,h+80,12); fillstroke(c,hexc("8E4A5A"),8); [line(c,q+cw*(i+1)/4,y-24,q+cw*(i+1)/4,y+h+36,hexc("74394A"),5) for i in range(3)]
        line(c,x-60,y-36,x+w+60,y-36,INK,16)
YEL=hexc("F6D77A"); YD=hexc("B9A46A"); BRICK=hexc("B5654A"); TEAL=hexc("3E7C74"); NIGHT=("0F1836","2B3A66")
def belly(c,key,x,y,s):
    p=D[key]; col=hexc(p["shirt"]); c.save(); c.translate(x,y); c.scale(s,s); ellipse(c,0,-p["h"]*.545,98,104,col,INK,7); c.rectangle(-84,-p["h"]*.545-120,168,96); rgba(c,col); c.fill()
    if p.get("coat"): [(line(c,q*86,-p["h"]*.545-118,q*98,-p["h"]*.545+66,hexc(p["coat"]),22)) for q in(-1,1)]
    c.restore()
def preg(c,x,y,s,key="mayap",pose="stand",**kw): person(c,key,x,y,s,pose=pose,**kw); belly(c,key,x,y,s)
# ---- the house from the street
def tree(c,x,y,s,kind="leaf",t=0.):
    c.save(); c.translate(x,y); c.scale(s,s); line(c,0,0,0,-300,INK,54); line(c,0,0,0,-300,hexc("6B4A34"),38)
    if kind=="bare": [ (line(c,0,-190-i*46,q*(150-i*18),-330-i*52,INK,24),line(c,0,-190-i*46,q*(150-i*18),-330-i*52,hexc("6B4A34"),12)) for i in range(4) for q in(-1,1)]; line(c,0,-290,0,-560,INK,30); line(c,0,-290,0,-560,hexc("6B4A34"),16)
    else:
        col={"leaf":"5E9E5A","fall":"E08A3C","small":"7CBF6A","blos":"F3B6C6"}[kind]; q=5*math.sin(t*1.1)
        for a,b,r in((-120,-350,110),(110,-360,115),(0,-300,120),(-60,-470,120),(80,-480,110),(0,-420,140)): circle(c,a+q,b,r,hexc(col),INK,10)
        for a,b,r in((-120,-350,100),(110,-360,105),(0,-300,110),(-60,-470,110),(80,-480,100),(0,-420,130)): circle(c,a+q,b,r,hexc(col))
    c.restore()
def casa(c,t,x=960,y=880,s=1.,wins=(0,0,0,0),night=True,snow=0.,gut=0.,lids=0.,col=None,door=None,sil=(),blue=False,drip=False,bed3=None):
    """wins: upper left (Bedroom 3), upper right, lower left, lower right: 0 dark .. 1 lit. gut 0..1: the gutter hanging. lids: blinds."""
    w=mix(col or hexc("C9775A"),hexc("1A2140"),.42 if night else 0); trim=mix(hexc("F3EBDD"),hexc("2B3A66"),.35 if night else 0); roof=mix(hexc("5B4A5E"),hexc("10162E"),.35 if night else 0)
    c.save(); c.translate(x,y); c.scale(s,s)
    rrect(c,250,-800,90,190,4); fillstroke(c,mix(w,INK,.2),9)
    rrect(c,-400,-600,800,600,4); fillstroke(c,w,11)
    for i in range(6): line(c,-392,-520+i*92,392,-520+i*92,mix(w,INK,.14),4)
    c.new_path(); c.move_to(-460,-590); c.line_to(-250,-800); c.line_to(250,-800); c.line_to(460,-590); c.close_path(); fillstroke(c,roof,11)
    if snow>0: c.new_path(); c.move_to(-470,-596); c.line_to(-256,-812); c.line_to(256,-812); c.line_to(470,-596); c.curve_to(300,-640,150,-600,0,-640); c.curve_to(-150,-600,-300,-640,-470,-596); c.close_path(); fillstroke(c,hexc("EEF4FB"),9)
    for i,(a,b) in enumerate(((-255,-450),(255,-450),(-255,-170),(255,-170))):
        k=wins[i]; lit=(hexc("9FC6F0") if blue and i==2 else hexc("FFDf96".upper())); dark=hexc("22305A") if night else hexc("9CC3D6"); g=mix(dark,lit,k); g=bed3 if (bed3 and i==0) else g
        if k>.1: glowc(c,a,b,300,lit,.30*k)
        rrect(c,a-88,b-92,176,184,6); fillstroke(c,g,10)
        c.save(); c.rectangle(a-82,b-86,164,172); c.clip()
        for z in sil:
            if z[0]==i: q=z[2]*math.sin(t*1.3+i); circle(c,a+z[1]+q,b+2,26,mix(lit,INK,.72)); rrect(c,a+z[1]-38+q,b+28,76,100,30); rgba(c,mix(lit,INK,.72)); c.fill()
        if lids>0: c.rectangle(a-82,b-86,164,172*lids); rgba(c,mix(trim,INK,.15)); c.fill(); [line(c,a-82,b-86+172*lids*j/5,a+82,b-86+172*lids*j/5,mix(trim,INK,.4),3) for j in range(1,6)]
        c.restore(); line(c,a,b-88,a,b+88,trim,9); line(c,a-84,b,a+84,b,trim,9); rrect(c,a-104,b+88,208,24,4); fillstroke(c,trim,7)
        if snow>0: rrect(c,a-102,b+74,204,20,10); fillstroke(c,WHITE,5)
    rrect(c,-72,-250,144,250,4); fillstroke(c,door or mix(TEAL,INK,.25 if night else 0),10); circle(c,46,-120,10,LUCK2,INK,4); rrect(c,-98,-20,196,26,4); fillstroke(c,hexc("8A8FA0"),7); T(c,"14",0,-190,50,LUCK2,face="Bebas Neue",bold=False)
    # gutter
    c.save(); c.translate(440,-588); c.rotate(-.065*gut); rrect(c,-900,-10,900,28,12); fillstroke(c,mix(hexc("DDE3EA"),INK,.25 if night else .05),7)
    if snow>.5: [ (c.new_path(),c.move_to(-880+i*62,16),c.line_to(-846+i*62,16),c.line_to(-863+i*62,60+(i*37)%46),c.close_path(),fillstroke(c,hexc("CDE6F6"),4)) for i in range(14)]
    c.restore()
    if drip: u=(t*.8)%1; ellipse(c,-430,-560+u*520,8,14,hexc("9FD8FF"),INK,4)
    c.restore()
def yard(c,t,when="night",snow=0,fence=True):
    G=dict(night=("0F1836","2B3A66","2E4038","3A4560"),dusk=("6E5A9E","F2A66B","5A6A4A","6E6A80"),day=("8FD0F5","E4F5FB","7DB56A","A9AEBC"),grey=("8FA0B4","C9D3DC","7A8A70","8E94A2"),dawn=("8FA6DC","FBD3A4","6E9A5E","A09AAE"))[when]
    grad(c,hexc(G[0]),hexc(G[1]),0,880); when in("night",) and stars(c,t,40,4,360); c.rectangle(0,870,W,90); rgba(c,hexc("DCE6F2") if snow else hexc(G[2])); c.fill(); line(c,0,870,W,870,INK,8); c.rectangle(0,955,W,125); rgba(c,hexc(G[3])); c.fill(); line(c,0,955,W,955,INK,6)
def front(c,t,when="night",tr="leaf",ts=1.,snow=0.,x=960,s=1.,**kw):
    yard(c,t,when,snow); tree(c,x-690*s,880,.95*ts,tr,t); casa(c,t,x,880,s,night=when=="night",snow=snow,**kw); snow and snowwin(c,t,60)
def auto(c,x,y,s,col=hexc("6E8FB0"),keys=(),t=0.,lights=0.,dirn=1,night=True):
    """a small hatchback seen from the side, driving to the right (dirn=1)"""
    c.save(); c.translate(x,y); c.scale(s*dirn,s)
    if lights>0: c.new_path(); c.move_to(330,-120); c.line_to(1100,-200); c.line_to(1100,20); c.close_path(); rgba(c,hexc("FFF0B8"),.28*lights); c.fill()
    c.new_path(); c.move_to(-340,-60); c.curve_to(-345,-150,-320,-180,-270,-190); c.line_to(-190,-310); c.curve_to(-180,-325,-160,-330,-140,-330); c.line_to(60,-330); c.curve_to(90,-330,110,-320,125,-305); c.line_to(215,-196); c.line_to(315,-170); c.curve_to(345,-160,350,-110,345,-60); c.close_path(); fillstroke(c,col,11)
    for a,b in((-176,-46),(-22,150)):
        c.save(); c.new_path(); c.move_to(a+(24 if a<-100 else 0),-306); c.line_to(b-(66 if a>-100 else 0),-306); c.line_to(b+(26 if a>-100 else 0),-200); c.line_to(a-(34 if a<-100 else 0),-200); c.close_path(); fillstroke(c,hexc("1B2547") if night else hexc("CFEAF6"),8); c.new_path(); c.move_to(a+(24 if a<-100 else 0),-306); c.line_to(b-(66 if a>-100 else 0),-306); c.line_to(b+(26 if a>-100 else 0),-200); c.line_to(a-(34 if a<-100 else 0),-200); c.close_path(); c.clip()
        for k,kx in keys:
            if a<=kx<=b: c.save(); c.translate(kx,-240); c.scale(.34*dirn,.34); P.head(c,D[k],mood="flat",look=(.3,-.2),t=t); c.restore()
        c.restore()
    line(c,-34,-196,-34,-70,mix(col,INK,.35),5); rrect(c,-24,-168,44,12,6); fillstroke(c,mix(col,INK,.3),4); rrect(c,310,-150,34,40,10); fillstroke(c,hexc("FFF0B8") if lights>0 else hexc("C9D1E0"),6); rrect(c,-346,-140,26,44,8); fillstroke(c,CORAL,6)
    for q in(-205,205): circle(c,q,-40,66,hexc("22263A"),INK,8); circle(c,q,-40,30,hexc("C9D1E0"),INK,6); c.save(); c.translate(q,-40); c.restore()
    c.restore()
def carin(c,t,when="night",md="flat",mm="flat",ld=(.0,-.2),lm=(.0,-.2),talk=None,snow=False,warm=.3,point=False):
    """through the windscreen: Dan at the wheel (screen right), Maya beside him"""
    grad(c,hexc("10183A"),hexc("26335F"),0,H); [ (rrect(c,(i*520+60)%W,250+(i%2)*60,30,420,6),rgba(c,hexc("0A1026")),c.fill()) for i in range(5)]
    rrect(c,150,90,1620,900,150); fillstroke(c,hexc("2A3350"),18); c.save(); rrect(c,176,116,1568,848,130); c.clip(); grad(c,hexc("33406A"),hexc("1B2446"),100,980); glowc(c,960,120,900,hexc("FFD08A"),warm)
    for q in(620,1300): rrect(c,q-170,380,340,700,90); fillstroke(c,hexc("202844"),10)
    preg(c,620,1590,1.02,"mayaw",mood=mm,look=lm,t=t,talk=talk=="m",pose="point" if point else "stand"); person(c,"danw",1300,1650,1.02,mood=md,look=ld,t=t,talk=talk=="d"); snow and snowwin(c,t,26); c.restore()
    c.rectangle(0,900,W,180); rgba(c,hexc("161C36")); c.fill(); line(c,0,900,W,900,INK,10); c.new_path(); c.arc(1300,1010,170,math.pi*1.03,math.pi*1.97); outline(c,54); c.stroke(); c.new_path(); c.arc(1300,1010,170,math.pi*1.03,math.pi*1.97); rgba(c,hexc("3A4468")); c.set_line_width(34); c.stroke(); circle(c,960,180,16,hexc("22263A"),INK,6); rrect(c,860,196,200,56,20); fillstroke(c,hexc("22263A"),8)
# ---- rooms
def pict(c,x,y,w,h,keys=("franky","helen")):
    rrect(c,x,y,w,h,6); fillstroke(c,WOOD,9); c.save(); c.rectangle(x+16,y+16,w-32,h-32); c.clip(); c.rectangle(x,y,w,h); rgba(c,hexc("CFE6EE")); c.fill(); n=len(keys)
    for i,k in enumerate(keys): z=h/760; person(c,k,x+w*(i+.5)/n,y+h*.24+D[k]["h"]*z,z,mood="smile",t=0)
    c.restore(); rrect(c,x+16,y+16,w-32,h-32,2); outline(c,5); c.stroke()
def living(c,t,night=True,tv=True,lamp_=False):
    wall(c,hexc("6E6A8E") if night else hexc("C9BBA0"),hexc("77739A") if night else hexc("D3C6AC")); floor(c,hexc("6A4E42") if night else hexc("A9744A")); window(c,t,1330,170,360,330,sky="night" if night else "day",curtains=.35); pict(c,300,190,260,220)
    if tv: glowc(c,260,760,620,hexc("8FC4FF"),.26+.07*math.sin(t*9)+.05*math.sin(t*23)); rrect(c,-60,600,240,250,16); fillstroke(c,hexc("22263A"),9); c.new_path(); c.move_to(180,612); c.line_to(214,640); c.line_to(214,820); c.line_to(180,838); c.close_path(); fillstroke(c,hexc("CFE6FF"),6)
def chair(c,x,y,s=1.,col=hexc("7E8F5A")): c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-190,-560,380,480,80); fillstroke(c,col,11); rrect(c,-215,-250,430,170,40); fillstroke(c,mix(col,WHITE,.12),10); c.restore()
def arms_(c,x,y,s=1.,col=hexc("7E8F5A")): c.save(); c.translate(x,y); c.scale(s,s); [ (rrect(c,q-46,-330,92,290,42),fillstroke(c,mix(col,INK,.12),10)) for q in(-218,218)]; [rrect(c,q-14,-46,28,46,4) or fillstroke(c,hexc("4A3428"),6) for q in(-180,180)]; c.restore()
def frankchair(c,t,mood="sleep",x=960,y=940,s=1.,look=(0,.2),pose="sit",**kw): chair(c,x,y,s); seated(c,"frank",x,y-215*s,.74*s,mood=mood,look=look,t=t,**(dict(pose=pose) if pose!="sit" else {}),**kw); arms_(c,x,y,s)
def kitchen(c,t,old=False,night=False):
    a=hexc("8FA84A") if old else hexc("D9C7A0"); wall(c,mix(a,hexc("1A2140"),.35 if night else 0),mix(mix(a,WHITE,.10),hexc("1A2140"),.35 if night else 0)); floor(c,hexc("B98A5A")); [ (rrect(c,x,120,250,230,6),fillstroke(c,hexc("C98A3E") if old else hexc("6E9AA0"),8),circle(c,x+215,300,10,LUCK2,INK,4)) for x in(80,350,1320,1590)]; window(c,t,700,140,520,300,sky="night" if night else "day",curtains=.3)
    c.rectangle(0,620,W,60); rgba(c,hexc("EFE6D6")); c.fill(); line(c,0,620,W,620,INK,8); line(c,0,680,W,680,INK,8); c.rectangle(0,680,W,180); rgba(c,hexc("B5783A") if old else hexc("5E8A90")); c.fill(); [line(c,i*240,684,i*240,860,INK,6) for i in range(9)]; line(c,0,860,W,860,INK,8)
    if old: [ (c.save(),c.translate(620+i*70,540),c.rotate(.2),rrect(c,-20,-20,40,40,4),rgba(c,hexc("7A8E3A")),c.fill(),c.restore()) for i in range(0)]
def bigtable(c,x=960,y=800,w=1300,col=hexc("A9744A")): rrect(c,x-w/2,y,w,54,14); fillstroke(c,col,10); [ (rrect(c,x+q*(w/2-90)-28,y+54,56,250,6),fillstroke(c,mix(col,INK,.15),9)) for q in(-1,1)]
def mug(c,x,y,s=1.,col=WHITE,steam=True,t=0.,fill=None): c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.arc(48,-48,26,-1.5,1.5); outline(c,20); c.stroke(); c.new_path(); c.arc(48,-48,26,-1.5,1.5); rgba(c,col); c.set_line_width(9); c.stroke(); rrect(c,-46,-96,92,96,14); fillstroke(c,col,8); ellipse(c,0,-94,42,11,fill or hexc("8A5230"),INK,5); steam and [K.line(c,[(q*18+8*math.sin(t*3+q+j*.7),-116-j*16) for j in range(6)],6,WHITE,.6) for q in(-1,1)]; c.restore()
def room3(c,t,state="yellow",win="day",light=1.,door=False):
    col={"yellow":YEL,"dust":mix(YD,hexc("3A4260"),.35),"plain":hexc("C9CBD6"),"new":YEL}[state]; wall(c,col,mix(col,WHITE,.12)); floor(c,hexc("B98A5A") if state!="dust" else hexc("6A5A50")); window(c,t,1180,160,420,360,sky=win,curtains=.25 if state!="plain" else 0)
    if light<1: c.rectangle(0,0,W,H); c.set_source_rgba(.07,.09,.2,1-light); c.fill()
def carton(c,x,y,w=230,h=180,s="XMAS",dust=True): rrect(c,x,y-h,w,h,5); fillstroke(c,hexc("B98A58"),8); line(c,x+w/2,y-h,x+w/2,y,hexc("9A7044"),14); T(c,s,x+w/2,y-h*.38,min(58,w*.26),hexc("5E4228"),face="Bebas Neue",bold=False); dust and rrect(c,x+8,y-h+5,w-16,12,6) or (dust and (rgba(c,hexc("D9D6CC"),.8),c.fill()))
def treadmill(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-330,-70,620,60,20); fillstroke(c,hexc("3A4055"),10); c.rectangle(-300,-64,520,16); rgba(c,hexc("1E2230")); c.fill(); line(c,240,-60,300,-440,INK,40); line(c,240,-60,300,-440,hexc("8A93A8"),24); rrect(c,200,-520,210,100,18); fillstroke(c,hexc("3A4055"),10); rrect(c,226,-500,120,50,6); fillstroke(c,hexc("7FA8A0"),5); line(c,290,-400,150,-400,INK,34); line(c,290,-400,150,-400,hexc("8A93A8"),18); c.restore()
# ---- the door frame with the family's heights
MK=[("MAGGIE, 5",905,0),("BEN, 3",990,1),("BEN, 7",820,1),("MAGGIE, 8",740,0),("MAGGIE, 11",640,0),("BEN, 11",555,1),("MAGGIE, 14",450,0),("BEN, 14",350,1),("BEN, 17",200,1)]
def marks(c,t,n=9,frame=hexc("F3EBDD"),wallc=YEL,upto=1.,extra=(),shift=0):
    c.rectangle(0,0,W,H); rgba(c,wallc); c.fill(); rrect(c,520,-40,900,1200,4); fillstroke(c,frame,14); line(c,600,0,600,H,mix(frame,INK,.18),8); line(c,1340,0,1340,H,mix(frame,INK,.18),8)
    for i,(s,y,who) in enumerate(list(MK[:n])+list(extra)):
        k=upto if i==n+len(extra)-1 else 1; y+=shift; col=hexc("4A5A8A") if who==1 else hexc("A8483C") if who==0 else hexc("2F6E62"); line(c,680,y,680+240*min(1,k*2),y+3,col,11); k>.4 and T(c,s[:max(1,int(len(s)*clamp((k-.4)/.6)))],950,y+20,64,col,al="left")
def pencil(c,x,y,rot=0.,s=1.): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rrect(c,40,-15,240,30,4); fillstroke(c,LUCK2,7); c.new_path(); c.move_to(42,-15); c.line_to(0,0); c.line_to(42,15); c.close_path(); fillstroke(c,hexc("F2D7B0"),7); circle(c,6,0,5,INK); rrect(c,270,-15,30,30,6); fillstroke(c,hexc("E0607E"),7); c.restore()
def penhand(c,x,y,skin,sleeve,s=1.): c.save(); c.translate(x,y); c.scale(s,s); pencil(c,0,0,.5); c.translate(150,90); c.rotate(.55); rrect(c,90,-56,520,122,40); fillstroke(c,sleeve,9); rrect(c,-30,-58,160,120,46); fillstroke(c,skin,9); [ (rrect(c,-62,-50+i*30,100,34,16),fillstroke(c,skin,7)) for i in range(3)]; c.restore()
def book(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-120,-34,240,36,6); fillstroke(c,hexc("2F6E86"),8); rrect(c,-108,-26,230,20,3); fillstroke(c,WHITE,4); c.restore()
def measured(c,t,key,x,y,s,mood="smile",look=(0,-.4),tip=0.,talk=False,wallc=YEL):
    """somebody standing with their back to the frame, the book on their head"""
    wall(c,wallc,mix(wallc,WHITE,.12)); floor(c,hexc("B98A5A")); rrect(c,x-210,40,420,824,4); fillstroke(c,hexc("F3EBDD"),12); rrect(c,x-160,90,320,774,3); fillstroke(c,hexc("8FB0B8"),9); circle(c,x+120,500,15,LUCK2,INK,6); person(c,key,x,y-tip,s,mood=mood,look=look,t=t,talk=talk); book(c,x,y-tip-(D[key]["h"]+4)*s,.78)
# ---- the tall ladder at the eaves
def ladder(c,x,y0,y1,w=150,col=hexc("C9D1E0")):
    for q in(-1,1): line(c,x+q*w/2,y0,x+q*w/2,y1,INK,30); line(c,x+q*w/2,y0,x+q*w/2,y1,col,18)
    n=int(abs(y1-y0)/86)
    for i in range(1,n): y=y0+(y1-y0)*i/n; line(c,x-w/2,y,x+w/2,y,INK,24); line(c,x-w/2,y,x+w/2,y,col,13)
def eaves(c,t,gut=.5,night=True):
    """the top of the house, close: snowy roof, hanging gutter, the dark window of Bedroom 3"""
    grad(c,hexc("0F1836"),hexc("2B3A66"),0,H); wc=mix(hexc("C9775A"),hexc("1A2140"),.42); c.rectangle(0,360,1500,H); rgba(c,wc); c.fill(); line(c,1500,360,1500,H,INK,12); [line(c,0,470+i*110,1496,470+i*110,mix(wc,INK,.16),5) for i in range(6)]
    c.new_path(); c.move_to(-20,120); c.line_to(1180,120); c.line_to(1620,370); c.line_to(-20,370); c.close_path(); fillstroke(c,hexc("EEF4FB"),12); rrect(c,170,540,400,440,8); fillstroke(c,hexc("22305A"),14); tr=hexc("A9AEC0"); line(c,370,545,370,975,tr,16); line(c,176,760,564,760,tr,16)
    c.save(); c.translate(1600,372); c.rotate(-.10*gut); rrect(c,-1620,0,1620,46,20); fillstroke(c,hexc("A7B2C4"),10); [ (c.new_path(),c.move_to(-1560+i*98,44),c.line_to(-1500+i*98,44),c.line_to(-1530+i*98,110+(i*53)%80),c.close_path(),fillstroke(c,hexc("CDE6F6"),6)) for i in range(16)]; c.restore(); snowwin(c,t,70)
# ---- small icons and phones
def hicon(c,x,y,s,col): c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-50,-10); c.line_to(0,-58); c.line_to(50,-10); c.line_to(38,-10); c.line_to(38,44); c.line_to(-38,44); c.line_to(-38,-10); c.close_path(); fillstroke(c,col,7); c.restore()
def news(c,t,lines,skin,col=CORAL,tag="NEWS",u=0.):
    grad(c,hexc("2A3358"),hexc("151C3A"),0,H); c.save(); c.translate(960,560+6*math.sin(t*1.4)); rrect(c,-330,-500,660,1300,70); fillstroke(c,hexc("20263F"),14); rrect(c,-296,-462,592,1260,44); fillstroke(c,hexc("F6F1E4"),6); rrect(c,-250,-410,180,62,14); fillstroke(c,col,6); T(c,tag,-160,-362,46,WHITE,face="Bebas Neue",bold=False)
    for i,l in enumerate(lines): T(c,l,0,-250+i*112-u*40,min(104,2*560/max(6,len(l))*1.05),NAV,face="Bebas Neue",bold=False)
    [ (rrect(c,-250,-250+len(lines)*112+i*44-u*40,500-(i%3)*90,18,9),rgba(c,hexc("B9B4A8")),c.fill()) for i in range(7)]; c.restore()
    for q in(-1,1): c.save(); c.translate(960+q*330,900); c.scale(q,1); [ (rrect(c,-70,-150+i*78,170,70,34),fillstroke(c,skin,9)) for i in range(4)]; rrect(c,40,-120,260,520,90); fillstroke(c,skin,10); c.restore()
def cutaway(c,t,lit=(0,0,0,0),who=(),night=True,labels=True,col=None):
    """the house as a doll's house: upstairs Bedroom 3 / two rooms, downstairs chair / kitchen"""
    grad(c,hexc("0F1836") if night else hexc("8FD0F5"),hexc("2B3A66") if night else hexc("E4F5FB"),0,H); night and stars(c,t,40,4,260); c.rectangle(0,985,W,95); rgba(c,hexc("2E4038") if night else hexc("7DB56A")); c.fill(); line(c,0,985,W,985,INK,8)
    c.new_path(); c.move_to(250,230); c.line_to(560,40); c.line_to(1360,40); c.line_to(1670,230); c.close_path(); fillstroke(c,hexc("5B4A5E"),12); R=((320,235,460,360),(790,235,810,360),(320,605,640,380),(970,605,630,380)); C_=(YEL,hexc("B7C4DC"),hexc("C9BBA0"),hexc("9FC2BE"))
    for i,(x,y,w,h) in enumerate(R):
        k=lit[i]; b=mix(mix(C_[i],hexc("141B38"),.78),C_[i],k); c.rectangle(x,y,w,h); rgba(c,b); c.fill(); c.save(); c.rectangle(x,y,w,h); c.clip(); k>.1 and glowc(c,x+w/2,y+40,w*.7,hexc("FFE1A0"),.35*k); c.rectangle(x,y+h-34,w,34); rgba(c,mix(b,INK,.4)); c.fill(); [f(c,x,y,w,h) for j,f in who if j==i]; c.restore(); c.rectangle(x,y,w,h); outline(c,16); c.stroke()
def gears(c): pass
