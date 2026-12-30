"""Props and places for ep. 009 (ALMOST): the invented betting app LuckyLine, the jar, the drawing with the
blue door, the goalposts, the lake. No real brand, league or team anywhere."""
import math, random
from scenes_ep008 import *
from scenes_ep008 import P, K, TAU, hx, line, circle, ellipse, outline
from engine import text_width
LUCK=hexc("19C37D"); LUCKD=hexc("0C1F1A"); LUCK2=hexc("FFC93C"); DOOR=hexc("2F7BFF"); LOSE=hexc("FF4D5E")
P.CAST.update({
 "kyle": dict(age=34, skin="F3CDAE", hair="C9912F", brow="8A5F1E", hair_style="young", shirt="FFFFFF", coat="1F2A52", pants="1F2A52", shoes="2B2F3A", h=1160),
 "dan26": dict(P.CAST["dan24"], age=26, stubble=True, shirt="4B6B7C", hood="3A5563"),
 "suitdan": dict(P.CAST["dan24"], shirt="FFFFFF", hood=None, coat="2E3A55", pants="2E3A55", shoes="2B2F3A"),
 "sams": dict(P.CAST["sam24"], shirt="FFFFFF", hood=None, coat="23262F", pants="23262F", shoes="1B1D24"),
 "bride": dict(P.CAST["maya24"], skin="8D5A3B", hair="1E1410", brow="1E1410", shirt="FFFFFF", coat="FFFFFF", pants="FFFFFF", shoes="F4F1E6", lips="C8576A", iris="3B2A20"),
 "guest1": dict(P.CAST["mom"], age=50, hair="8A5A3A", brow="6A4028", shirt="6C5CE7"), "guest2": dict(P.CAST["dad"], age=52, hair="4A3A30", brow="3A2A22", hair_style="thin", shirt="E07A5F"),
 "dadc": dict(P.CAST["dad"], shirt="B5523B", coat="4F6B4A"), "danc": dict(P.CAST["dan24"], age=26, stubble=True, shirt="4B6B7C", hood=None, coat="7A5230"),
 "dansh": dict(P.CAST["dan24"], shirt="F2C6A0", hood=None, pants="FFFFFF"), "maya26": dict(P.CAST["maya24"], age=26, shirt="8AB8D9", coat="33567A")})
for _k in ("kyle","dan26","suitdan","sams","bride","guest1","guest2","dadc","danc","dansh","maya26"): SKIN[_k]=hx(P.CAST[_k]["skin"])

def T(ctx,s,x,y,size=48,col=WHITE,al="center",face="Fredoka",bold=True,a=1.): text(ctx,s,x,y,col,a=a,align=al,face=face,size=size,bold=bold)
def clover(ctx,x,y,r,col=LUCK2):
    for k in range(4): a=math.pi/4+k*math.pi/2; circle(ctx,x+r*.55*math.cos(a),y+r*.55*math.sin(a),r*.5,col)
    line(ctx,x,y,x+r*.35,y+r*1.25,col,max(3,r*.16))
def tick(ctx,x,y,s,col=WHITE,k=1.):
    if k<=0: return
    K.line(ctx,[(x-s*.5,y),(x-s*.12,y+s*.4),(x-s*.12+s*.68*k,y+s*.4-s*.9*k)],max(4,s*.2),col)
def cross(ctx,x,y,s,col=WHITE): line(ctx,x-s*.4,y-s*.4,x+s*.4,y+s*.4,col,max(4,s*.2)); line(ctx,x+s*.4,y-s*.4,x-s*.4,y+s*.4,col,max(4,s*.2))
def appbg(ctx,x,y,w,h,title=True):
    rrect(ctx,x-18,y-18,w+36,h+36,56); fillstroke(ctx,hexc("111318"),8); rrect(ctx,x,y,w,h,42); rgba(ctx,LUCKD); ctx.fill()
    if title: clover(ctx,x+w/2-w*.30,y+h*.062,w*.045); T(ctx,"LuckyLine",x+w/2+w*.03,y+h*.082,w*.105)
def legs(ctx,t,x,y,w,h,st,at=.2,gap=.35,stake=None,win=None):
    """bet slip: st = list of 'w' (won) | 'l' (missed) | '?' (waiting)"""
    appbg(ctx,x,y,w,h); n=len(st); y0=y+h*.13; rh=min(h*.115,(h*.70)/n)
    for i,q in enumerate(st):
        yy=y0+i*rh; k=pop(t,at+i*gap,.25) if q!="?" else 1; rrect(ctx,x+w*.06,yy,w*.88,rh*.84,16); rgba(ctx,hexc("17352B")); ctx.fill(); rrect(ctx,x+w*.11,yy+rh*.24,w*(.34+.07*(i*37%4)),rh*.15,6); rgba(ctx,hexc("5C8C7C")); ctx.fill(); rrect(ctx,x+w*.11,yy+rh*.48,w*(.24+.06*(i*23%4)),rh*.12,5); rgba(ctx,hexc("36584D")); ctx.fill()
        cx,cy=x+w*.84,yy+rh*.42
        if q=="?": circle(ctx,cx,cy,rh*.24,LUCKD,LUCK2,5); a=t*4; line(ctx,cx,cy,cx+rh*.16*math.cos(a),cy+rh*.16*math.sin(a),LUCK2,5)
        elif t>at+i*gap: circle(ctx,cx,cy,rh*.28*k,LUCK if q=="w" else LOSE); (tick if q=="w" else cross)(ctx,cx,cy,rh*.28*k)
    if stake: T(ctx,stake,x+w*.07,y+h*.93,w*.075,hexc("9FC7B8"),"left"); T(ctx,win,x+w*.93,y+h*.93,w*.10,LUCK2,"right")
def balance(ctx,x,y,w,h,val,col=WHITE,sub="BALANCE",btn="WITHDRAW",press=0.,small=False):
    appbg(ctx,x,y,w,h); T(ctx,sub,x+w/2,y+h*.28,w*.07,hexc("7FB3A0")); z=min(w*.25,w*.82/max(1,len(val))*1.75); T(ctx,val,x+w/2,y+h*.43,z,col,face="Bebas Neue",bold=False)
    if btn: p=1-.06*press; bw,bh=w*.76*p,h*.11*p; rrect(ctx,x+w/2-bw/2,y+h*.62-bh/2,bw,bh,bh/2); fillstroke(ctx,mix(LUCK,INK,.25*press),6); T(ctx,btn,x+w/2,y+h*.62+w*.035,w*.10)
def finger(ctx,x,y,s,key,press=0.):
    """a hand from the bottom right, the index finger tip at (x,y)"""
    ctx.save(); ctx.translate(x,y+10*press); ctx.scale(s,s); ctx.rotate(-.38); sk=SKIN[key]
    rrect(ctx,-60,330,260,520,60); fillstroke(ctx,hx(P.CAST[key].get("coat") or P.CAST[key]["shirt"]),8); rrect(ctx,-46,170,230,210,80); fillstroke(ctx,sk,8)
    for i in range(3): rrect(ctx,30+i*48,130+i*16,54,120,26); fillstroke(ctx,sk,7)
    rrect(ctx,-32,0,64,260,32); fillstroke(ctx,sk,8); rrect(ctx,-16,8,32,34,14); rgba(ctx,mix(sk,WHITE,.55)); ctx.fill(); ctx.restore()
def held(ctx,x,y,w,h,key):
    """fingers over both edges of a big phone held in the left hand, sleeve from the bottom"""
    sk=SKIN[key]
    for k in range(4): rrect(ctx,x-52,y+h*.50+k*74,74,62,28); fillstroke(ctx,sk,7)
    rrect(ctx,x+w-22,y+h*.58,66,150,32); fillstroke(ctx,sk,7)
def palm(ctx,x,y,w,h,key):
    rrect(ctx,x+w*.16,y+h-60,w*.68,500,90); fillstroke(ctx,SKIN[key],8); rrect(ctx,x+w*.10,y+h+110,w*.80,500,50); fillstroke(ctx,hx(P.CAST[key].get("coat") or P.CAST[key]["shirt"]),8)
def bigphone(ctx,key,draw,w=470,h=900,x=None,y=110,t=0.):
    x=(W-w)/2 if x is None else x; dy=4*math.sin(t*1.7); palm(ctx,x,y+dy,w,h,key); draw(x,y+dy,w,h); held(ctx,x,y+dy,w,h,key)
def darkroom(ctx,t,col="1B1A33",gx=960,gy=520,g=GLOW,a=.35): grad(ctx,hexc(col),mix(hexc(col),INK,.6),0,H); glowc(ctx,gx,gy,900,g,a*(.9+.1*math.sin(t*5)))

def drawing(ctx,x,y,w,rot=0.,open_=0.,curl=False):
    """the child-like pencil drawing: a house with a small blue door"""
    h=w*.86; ctx.save(); ctx.translate(x,y); ctx.rotate(rot); rrect(ctx,-w/2,-h/2,w,h,4); fillstroke(ctx,hexc("FFFBEF"),max(3,w*.018)); u=w/100; 
    ctx.new_path(); ctx.arc(30*u,-26*u,8*u,0,TAU); rgba(ctx,hexc("FFC93C")); ctx.fill()
    K.line(ctx,[(-28*u,-8*u),(0,-32*u),(28*u,-8*u)],2.4*u,hexc("C8503C")); K.line(ctx,[(-24*u,-10*u),(-24*u,30*u),(24*u,30*u),(24*u,-10*u)],2.*u,hexc("6B5A4A"))
    ctx.rectangle(-7*u,8*u,14*u,22*u); rgba(ctx,DOOR); ctx.fill(); circle(ctx,4*u,20*u,1.2*u,WHITE); 
    for s in(-1,1): ctx.rectangle(s*16*u-4*u,-1*u,8*u,8*u); rgba(ctx,hexc("9FD8FF")); ctx.fill()
    line(ctx,-42*u,31*u,42*u,31*u,hexc("4FA65A"),2.4*u); ctx.restore()
def jar(ctx,x,y,s=1.,fill=.7,paper=False,front="drawing",t=0.,notes=0.):
    """glass jar, base at (x,y); fill 0..1 of coins; paper = crumpled receipts instead"""
    ctx.save(); ctx.translate(x,y); ctx.scale(s,s); rrect(ctx,-150,-400,300,400,54); rgba(ctx,hexc("CFE9F5"),.55); ctx.fill(); rnd=random.Random(4)
    ctx.save(); rrect(ctx,-143,-393,286,386,48); ctx.clip()
    if paper:
        for i in range(26): px,py=rnd.uniform(-120,120),-rnd.uniform(20,300); ctx.save(); ctx.translate(px,py); ctx.rotate(rnd.uniform(-1.2,1.2)); ctx.rectangle(-34,-24,68,48); fillstroke(ctx,hexc("F6F3EA"),3); [line(ctx,-24,-10+j*10,18,-10+j*10,GREY,2) for j in range(3)]; ctx.restore()
    elif fill>0:
        top=-370*fill; n=int(95*fill)+6
        for i in range(n): px,py=rnd.uniform(-130,130),-rnd.uniform(0,1)*(-top)-8; ellipse(ctx,px,py,27,17,mix(hexc("FFC93C"),hexc("D9942A"),rnd.random()),hexc("9A6418"),3)
        for i in range(int(5*fill)): px=rnd.uniform(-90,90); ctx.save(); ctx.translate(px,top+rnd.uniform(-14,30)); ctx.rotate(rnd.uniform(-.9,.9)); ctx.rectangle(-48,-22,96,44); fillstroke(ctx,hexc("8FCB8B"),3); circle(ctx,0,0,11,hexc("CDEBC8")); ctx.restore()
    ctx.restore(); rrect(ctx,-150,-400,300,400,54); outline(ctx,8); rrect(ctx,-124,-452,248,62,18); fillstroke(ctx,hexc("C9A27A"),8); line(ctx,-112,-330,-112,-120,WHITE,12,.65); ctx.restore()
    if front=="drawing": drawing(ctx,x,y-190*s,210*s,-.03)
def table(ctx,y=800,col=hexc("A9744A")): ctx.rectangle(0,y,W,H-y); rgba(ctx,col); ctx.fill(); line(ctx,0,y,W,y,INK,8); [line(ctx,0,y+60+k*70,W,y+60+k*70,mix(col,INK,.25),3) for k in range(4)]
def flowers(ctx,x,y,s=1.,vase=False,t=0.,wrap=True):
    ctx.save(); ctx.translate(x,y); ctx.scale(s,s); C=("FF6F91","FFC75F","FF9671","D65DB1","FFFFFF")
    for i in range(7): a=-math.pi/2+(i-3)*.24+.02*math.sin(t*2+i); L=190+(i%3)*22; px,py=L*math.cos(a),L*math.sin(a); line(ctx,0,0,px,py,hexc("3F8F4F"),7); [circle(ctx,px+17*math.cos(j*TAU/5),py+17*math.sin(j*TAU/5),14,hexc(C[i%5]),INK,3) for j in range(5)]; circle(ctx,px,py,10,hexc("FFD23F"),INK,3)
    if vase: rrect(ctx,-46,-90,92,130,20); fillstroke(ctx,hexc("6FB7D6"),7)
    elif wrap: ctx.new_path(); ctx.move_to(-82,-110); ctx.line_to(82,-110); ctx.line_to(20,60); ctx.line_to(-20,60); ctx.close_path(); fillstroke(ctx,hexc("F4E3C1"),7)
    ctx.restore()
def posts(ctx,x,y,s=1.,col=hexc("FFD23F")):
    """goalposts seen from the kicker; crossbar at y, uprights 2*150*s apart"""
    line(ctx,x,y+260*s,x,y,INK,34*s); line(ctx,x,y+260*s,x,y,col,22*s)
    for w_,c in((34*s,INK),(22*s,col)): K.line(ctx,[(x-150*s,y-430*s),(x-150*s,y),(x+150*s,y),(x+150*s,y-430*s)],w_,c)
def football(ctx,x,y,s,rot):
    ctx.save(); ctx.translate(x,y); ctx.rotate(rot); ctx.scale(s,s); ctx.new_path(); ctx.move_to(-62,0); ctx.curve_to(-30,-46,30,-46,62,0); ctx.curve_to(30,46,-30,46,-62,0); ctx.close_path(); fillstroke(ctx,hexc("9A5226"),7/max(s,.5)); line(ctx,-22,-4,22,-4,WHITE,6); [line(ctx,q,-13,q,5,WHITE,5) for q in(-14,0,14)]; ctx.restore()
def stadium(ctx,t,y=760):
    grad(ctx,hexc("0E1030"),hexc("2B2A5E"),0,y); rnd=random.Random(8)
    for r in range(7):
        for i in range(74): circle(ctx,i*27+(r%2)*13,y-190+r*27,9,mix(hexc(("5B4B8A","7A3B5E","3E6E8E","8A6D3B")[int(rnd.random()*4)]),INK,.45+.08*math.sin(t*3+i)))
    for x in(210,1710): line(ctx,x,y-150,x,150,hexc("3A3F55"),16); rrect(ctx,x-110,90,220,96,10); fillstroke(ctx,hexc("3A3F55"),6); [circle(ctx,x-80+i*40,120+j*36,13,hexc("FFF6D0")) for i in range(5) for j in(0,1)]; glowc(ctx,x,138,420,hexc("FFF1C0"),.34)
    ctx.rectangle(0,y,W,H-y); rgba(ctx,hexc("2F8F4E")); ctx.fill(); [line(ctx,W/2+(i-4)*120,y,W/2+(i-4)*330,H,WHITE,5,.45) for i in range(9)]; line(ctx,0,y,W,y,INK,7)
def kick(ctx,t,d,good=False,s=1.,x=960,y=640,start=0.,hit=.62):
    stadium(ctx,t); posts(ctx,x,y,s); u=clamp((t-start)/(d*hit)); X=x+(150*s)*(0 if good else 1); x0,y0=x-260,H+60; q=u
    if u<1: px=x0+(X-x0)*q; py=y0+(y-250*s-y0)*q-190*math.sin(math.pi*q); sc=1.5-1.05*q
    else:
        v=t-start-d*hit
        if good: px,py,sc=X+v*8,y-250*s+90*v*v,.45-.05*v
        else: px,py,sc=X+230*v,y-250*s-60*v+420*v*v,.45
    if not good and u>=1 and t-start-d*hit<.35: k=1-(t-start-d*hit)/.35; [line(ctx,X+30*math.cos(a),y-250*s+30*math.sin(a),X+(60+70*(1-k))*math.cos(a),y-250*s+(60+70*(1-k))*math.sin(a),WHITE,9,k) for a in [i*TAU/9 for i in range(9)]]
    football(ctx,px,py,sc,t*9)
def lake(ctx,t,y=560,fog=.5,sky=("9FB0BE","DDE4E6")):
    grad(ctx,hexc(sky[0]),hexc(sky[1]),0,y); 
    for sd,yy,c in((2,y-6,"7F93A0"),(5,y+2,"5F7684")): 
        ctx.new_path(); ctx.move_to(-20,yy); [ctx.line_to(i*60-20,yy-70-60*math.sin(i*.33+sd)-26*math.sin(i*.9+sd*2)) for i in range(34)]; ctx.line_to(W+40,yy); ctx.close_path(); rgba(ctx,hexc(c)); ctx.fill()
    grad(ctx,hexc("93A7B3"),hexc("5D7583"),y,H) if False else None; ctx.rectangle(0,y,W,H-y); rgba(ctx,hexc("8399A6")); ctx.fill()
    for i in range(26): yy=y+14+i*i*.9; xx=(i*347+t*(10+i))%(W+400)-200; line(ctx,xx,yy,xx+90+i*9,yy,WHITE,3+i*.08,.28)
    for i in range(5): glowc(ctx,(i*430+t*16)%(W+500)-250,y-6,330,WHITE,.22*fog*2)
def pier(ctx,y=850): ctx.rectangle(0,y,W,H-y); rgba(ctx,hexc("8A6A4B")); ctx.fill(); [line(ctx,W/2+(i-8)*150,y,W/2+(i-8)*260,H,hexc("5E4630"),6) for i in range(17)]; line(ctx,0,y,W,y,INK,8)
def rod(ctx,x,y,tx,ty,fx,fy,t,bend=0.):
    """rod from the hands (x,y) to the tip (tx,ty), the line down to the float (fx,fy)"""
    mx,my=(x+tx)/2-30*bend,(y+ty)/2-60*bend
    for w_,c in((15,INK),(8,hexc("C98B45"))): ctx.new_path(); ctx.move_to(x,y); ctx.curve_to(mx,my,mx,my,tx,ty); ctx.set_source_rgb(*c); ctx.set_line_width(w_); ctx.stroke()
    ctx.new_path(); ctx.move_to(tx,ty); ctx.curve_to(tx+20,(ty+fy)/2,fx,(ty+fy)/2+60,fx,fy); ctx.set_source_rgba(1,1,1,.85); ctx.set_line_width(3); ctx.stroke(); b=5*math.sin(t*2.2); circle(ctx,fx,fy+b,13,hexc("FF4D4D"),INK,4); ellipse(ctx,fx,fy+15,38+6*math.sin(t*3),7,WHITE,a=.35)
def receipt(ctx,x,y,w,h,rows,rot=0.,torn=True):
    ctx.save(); ctx.translate(x,y); ctx.rotate(rot); ctx.new_path(); ctx.move_to(-w/2,-h/2); ctx.line_to(w/2,-h/2); ctx.line_to(w/2,h/2); n=10
    [ctx.line_to(w/2-w*(i+.5)/n,h/2+(12 if i%2 else -4)) for i in range(n)]; ctx.line_to(-w/2,h/2); ctx.close_path(); fillstroke(ctx,PAPER,6)
    for i,(a_,b_) in enumerate(rows): T(ctx,a_,-w/2+24,-h/2+58+i*56,38,INK,"left",bold=False); T(ctx,b_,w/2-24,-h/2+58+i*56,38,INK,"right")
    ctx.restore()
def helpcard(ctx,t):
    grad(ctx,hexc("14213D"),hexc("0B1226"),0,H); k=pop(t,.15,.4); T(ctx,"1-800-GAMBLER",W/2,560,170*k,WHITE,face="Bebas Neue",bold=False); T(ctx,"free · confidential · 24/7 (US)",W/2,660,56,hexc("9FC7E8"),a=clamp((t-.6)/.4)); T(ctx,"Outside the US: see the description",W/2,745,44,hexc("7C93B8"),a=clamp((t-1.)/.4),bold=False)

def fists(ctx,key,x,feet,s,dx=60):
    """the two fists of pose "hold", drawn again over the object they hold"""
    y=feet+(-P.CAST[key]["h"]+485)*s
    for q in (-1,1): circle(ctx,x+q*dx*s,y,24*s,SKIN[key],INK,6*s)
    return y
def hy(key,feet,s): return feet+(-P.CAST[key]["h"]+485)*s
