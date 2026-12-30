"""Whyforia ep. 011 (BEDROOM 3): every shot. The house tells it. House rules: hands rest unless the scene needs them, objects are
held, every screen shows something, nothing floats, heads never cut, every cut is a new drawing, no shot over 5 s."""
import math, random
import home as _h
from home import *
from home import P, K, D, TAU, hx, line, circle, ellipse, outline
from scenes_ep008 import _STAMPS
SHOTS={}
def shot(lid,part=0):
    def deco(fn):
        def run(ctx,t,d):
            del _STAMPS[:]; untilt(); z=1+(0 if lid=='end' else .022*clamp(t/max(.1,d))); ctx.save(); ctx.translate(960,540); ctx.scale(z,z); ctx.translate(-960,-540); fn(ctx,t,d); ctx.restore()
            for a in _STAMPS: chapter(ctx,*a)
            del _STAMPS[:]; untilt()
        SHOTS[(lid,part)]=run; return fn
    return deco
def hd(key,feet,s): return feet+(-D[key]["h"]+135)*s
def face(c,key,t,mood,look=(0,0),y=1500,s=1.25,x=960,talk=False,pose="stand"): person(c,key,x,y,s,mood=mood,look=look,t=t,talk=talk,pose=pose)
def e(t,a,b): return ease_in_out(clamp((t-a)/max(.01,b-a)))
def holder(c,key,x,y,s_,lx,t,mood="flat",look=(0,0),talk=False):
    """somebody standing beside a ladder, both hands on its near rail"""
    q=1 if lx>x else -1; person(c,key,x,y,s_,mood=mood,look=look,t=t,talk=talk,arms=(False,False)); p=D[key]; col=hexc(p.get("coat") or p["shirt"]); sh=(126 if p.get("female") else 150)-14; top=y+(-p["h"]+319)*s_
    P_arm(c,x-q*sh*s_,top,lx,top+150*s_,col,SKIN[key],46*s_,-q); P_arm(c,x+q*sh*s_,top,lx,top+30*s_,col,SKIN[key],46*s_,-q)
BN=dict(face="Bebas Neue",bold=False)
# ------------------------------------------------------------------------------------------------ a
@shot("a0")
def _(c,t,d): front(c,t,"dusk","fall",wins=(0,0,.5,0),gut=.35,drip=True,s=1.02,blue=True)
@shot("a0",1)
def _(c,t,d):
    grad(c,hexc("6E5A9E"),hexc("F2A66B"),0,H); c.rectangle(0,420,1300,H); rgba(c,hexc("B5654A")); c.fill(); line(c,1300,420,1300,H,INK,14); [line(c,0,540+i*120,1296,540+i*120,hexc("944E38"),6) for i in range(5)]; c.new_path(); c.move_to(-20,150); c.line_to(1100,150); c.line_to(1480,400); c.line_to(-20,400); c.close_path(); fillstroke(c,hexc("5B4A5E"),14)
    c.save(); c.translate(1500,400); c.rotate(-.05); rrect(c,-1560,0,1560,66,28); fillstroke(c,hexc("DDE3EA"),13); c.restore(); u=(t*.9)%1; k=min(1,u*2.4); y=560+(0 if u<.42 else ((u-.42)/.58)**2*620); c.new_path(); c.move_to(300,y-34*k); c.curve_to(340*1,y+10,300+34*k,y+44*k,300,y+44*k); c.curve_to(300-34*k,y+44*k,268,y+10,300,y-34*k); fillstroke(c,hexc("9FD8FF"),8)
@shot("a1")
def _(c,t,d): living(c,t); frankchair(c,t,"sleep",1020,960,1.02)
@shot("a2")
def _(c,t,d): u=e(t,.2,d*.75); yard(c,t); tree(c,260,880,.9,"fall",t); tree(c,1690,880,.8,"fall",t); lamp(c,1420,880,620); auto(c,-420+1360*u,1010,.98,t=t,keys=(("danw",70),("mayaw",-110)),lights=1 if t<d*.8 else 0)
@shot("a3")
def _(c,t,d): carin(c,t,md="flat",mm="flat",ld=(-.3*math.sin(t),-.35),lm=(.1,-.4))
@shot("a4")
def _(c,t,d): wall(c,hexc("4E4A6E"),hexc("56527A")); floor(c,hexc("6A4E42")); rrect(c,430,90,1060,860,12); fillstroke(c,WOOD,16); c.save(); c.rectangle(462,122,996,796); c.clip(); c.translate(462,150); c.scale(.72,.72); yard(c,t); lamp(c,1180,880,620); auto(c,640,1010,.95,t=t,keys=(("danw",70),("mayaw",-110))); c.restore(); line(c,960,110,960,930,WOOD,18); [ (rrect(c,q,60,260,960,20),fillstroke(c,hexc("8E4A5A"),12),[line(c,q+50+i*54,80,q+50+i*54,1000,hexc("74394A"),8) for i in range(4)]) for q in(300,1360)]
@shot("a4",1)
def _(c,t,d): carin(c,t,md="smile",mm="smile",ld=(-.6,.3),lm=(.6,.3),warm=.4); c.save(); c.translate(960,860); rrect(c,-120,-170,240,190,18); fillstroke(c,hexc("F3EBDD"),10); [line(c,-80+i*40,-160,-80+i*40,10,CORAL,16) for i in range(5)]; [circle(c,-90+(i%7)*30,-178-(i//7)*22,20,hexc("FFF0C0"),INK,5) for i in range(14)]; c.restore()
@shot("a5")
def _(c,t,d): front(c,t,"night","fall",wins=(0,0,.5,0),gut=.35,blue=True,s=.98,x=1000); [ (c.new_path(),c.move_to(q,0),c.line_to(q+w,0),c.line_to(q+w2,H),c.line_to(q-40,H),c.close_path(),rgba(c,hexc("0B1024")),c.fill()) for q,w,w2 in((-60,150,90),(1830,200,240))]; c.rectangle(0,1000,W,80); rgba(c,hexc("0B1024")); c.fill(); glowc(c,1000,500,700,AMB2,.10)
@shot("a6")
def _(c,t,d): c.rectangle(0,0,W,H); rgba(c,hexc("8E4E3E")); c.fill(); [ (line(c,0,i*96,W,i*96,hexc("74392C"),7),[line(c,(q*240+(i%2)*120),i*96,(q*240+(i%2)*120),i*96+96,hexc("74392C"),7) for q in range(9)]) for i in range(12)]; rrect(c,460,250,1000,560,30); fillstroke(c,hexc("F3EBDD"),16); T(c,"14",960,560,340,INK,**BN); T(c,"ALDER STREET",960,730,150,hexc("3E7C74"),**BN); [circle(c,q,r,14,hexc("8A93A8"),INK,5) for q in(500,1420) for r in(290,770)]; glowc(c,960,120,700,AMB2,.25)
@shot("a6",1)
def _(c,t,d): u=e(t,0,d); wall(c,hexc("4A4868"),hexc("524F72")); floor(c,hexc("5A4640")); c.save(); c.translate(960,560); c.scale(1+.0*u,1); c.translate(-960,-560); frontdoor(c,t,x=960,code=False,col=hexc("8E8AA8")); c.restore(); pict(c,330,240,230,190,("mag5","ben3")); [circle(c,760+((i*97+t*16)%420),240+((i*61+t*22)%560),5,WHITE,None,a=.45) for i in range(16)]; chap(t,d,1,"BEDROOM 3",LUCK2)
# ------------------------------------------------------------------------------------------------ b
@shot("b0")
def _(c,t,d): u=e(t,.1,d*.8); yard(c,t,"day"); tree(c,330,880,.30,"small",t); casa(c,t,1000,880,.98,night=False); auto(c,-300+850*u,1010,.92,LUCK2,(("franky",60),("helen",-110)),t,night=False); chap(t,d,2,"1985",CORAL)
@shot("b0",1)
def _(c,t,d): wall(c,hexc("CFE0C8"),hexc("D9E8D2")); floor(c,hexc("B98A5A")); rrect(c,300,120,1100,520,10); fillstroke(c,hexc("2F5E4E"),20); T(c,"A  B  C  D  E",850,330,150,WHITE,**BN); T(c,"2 + 2 = 4",850,520,120,hexc("FFE9A8"),**BN); person(c,"helen",1560,1030,.84,mood="smile",look=(-.4,.2),t=t); [ (person(c,k,x,1130,.60,mood="smile",look=(.4,-.2),t=t+x)) for k,x in(("mag5",380),("leo7",760),("leo5",1130))]
@shot("b1")
def _(c,t,d): wall(c,hexc("C9A27A"),hexc("D1AC86")); floor(c,hexc("A9744A")); [ (rrect(c,1150+i*110,770-i*96,900,96*(i+1),2),fillstroke(c,hexc("8A5A3C"),8)) for i in range(7)]; walker(c,"franky",t,d,420,680,1020,.80,mood="oh",look=(.2,-.5)); walker(c,"helen",t+.3,d,650,960,1020,.80,mood="smile",look=(.3,-.3))
@shot("b1",1)
def _(c,t,d): grad(c,hexc("F6C28B"),hexc("E0906B"),0,H); circle(c,960,540,380,hexc("F3EBDD"),INK,18); [line(c,960+math.cos(i*TAU/12)*320,540+math.sin(i*TAU/12)*320,960+math.cos(i*TAU/12)*350,540+math.sin(i*TAU/12)*350,INK,14) for i in range(12)]; u=e(t,.1,d*.6); a=-math.pi/2+TAU*11/60*u; c.new_path(); c.move_to(960,540); c.arc(960,540,300,-math.pi/2,a); c.close_path(); rgba(c,LUCK2); c.fill(); line(c,960,540,960+280*math.cos(a),540+280*math.sin(a),INK,20); circle(c,960,540,26,CORAL,INK,8); T(c,"11 MIN",960,770,130,CORAL,**BN)
@shot("b2")
def _(c,t,d): kitchen(c,t,old=True); person(c,"helen",820,1040,.86,mood="worried",look=(-.3,-.2),t=t,talk=True); person(c,"franky",1160,1040,.86,mood="flat",look=(-.2,-.4),t=t)
@shot("b3")
def _(c,t,d): grad(c,hexc("A6BC62"),hexc("7E9440"),0,H); face(c,"franky",t,"worried",(.3,-.1),talk=True)
@shot("b4")
def _(c,t,d): grad(c,hexc("FFD9A0"),hexc("F0A46B"),0,H); glowc(c,960,520,800,WHITE,.35); person(c,"helen",690,1420,1.12,mood="smile",look=(.7,.0),t=t,talk=t<d*.5); person(c,"franky",1230,1470,1.12,mood="smile",look=(-.7,.05),t=t)
@shot("b5")
def _(c,t,d): j=-abs(math.sin(t*5))*46; front(c,t,"day","small",.34,s=.92,x=1130); person(c,"franky",300,1040+j,.80,mood="smile",look=(.3,0),t=t); person(c,"helen",570,1040-abs(math.sin(t*5+1))*40,.80,mood="smile",look=(-.3,0),t=t); rrect(c,1530,560,300,170,8); fillstroke(c,WHITE,9); line(c,1680,730,1680,1000,INK,20); T(c,"SOLD",1680,690,130,CORAL,**BN)
@shot("b5",1)
def _(c,t,d): grad(c,hexc("8FD0F5"),hexc("E4F5FB"),0,H); openhand(c,960,1010,1.7,SKIN["franky"],0,sleeve=hexc("C8553D")); c.save(); c.translate(985,820); c.rotate(-.5+.04*math.sin(t*2)); circle(c,-110,0,64,LUCK2,INK,11); circle(c,-110,0,26,SKIN["franky"],INK,8); rrect(c,-50,-15,230,30,6); fillstroke(c,LUCK2,10); [ (rrect(c,110+q*34,12,20,34,3),fillstroke(c,LUCK2,8)) for q in(0,1)]; c.restore()
@shot("b6")
def _(c,t,d):
    room3(c,t,"plain"); u=e(t,.2,d*.8); c.save(); c.rectangle(0,0,120+960*u,860); c.clip(); wall(c,YEL,mix(YEL,WHITE,.12)); c.restore(); person(c,"helen",420,1030,.84,mood="smile",look=(.5,-.2),t=t); X=120+960*u; Y=400+70*math.sin(t*5); person(c,"franky",X-150,1030,.84,mood="smile",look=(.5,-.3),t=t,arms=(True,False)); s=.84; sx,sy=X-150+136*s,1030-(1140-319)*s; line(c,X+6,Y+40,X-10,Y+190,hexc("8A5A3C"),16); P_arm(c,sx,sy,X-10,Y+200,hexc("C8553D"),SKIN["franky"],40); rrect(c,X-70,Y-30,150,70,30); fillstroke(c,YEL,9)
def P_arm(c,x0,y0,x1,y1,col,skin,w=44,bend=1):
    mx,my=(x0+x1)/2,(y0+y1)/2; L=max(1,math.hypot(x1-x0,y1-y0)); nx,ny=-(y1-y0)/L*bend,(x1-x0)/L*bend; k=max(0,(330-L))*.32+16; ex,ey=mx+nx*k,my+ny*k
    for lw,cc in((w+13,INK),(w,col)): K.line(c,[(x0,y0),(ex,ey),(x1,y1)],lw,cc)
    circle(c,x1,y1,w*.62,skin,INK,7)
@shot("b7")
def _(c,t,d): room3(c,t,"yellow"); person(c,"helen",720,1030,.86,pose="hold_baby",mood="smile",look=(.2,.6),t=t); person(c,"franky",1060,1030,.86,mood="smile",look=(-.5,.4),t=t)
@shot("b7",1)
def _(c,t,d): room3(c,t,"yellow"); person(c,"mag5",620,1030,1.0,mood="smile",look=(.4,0),t=t); person(c,"ben3",900,1030,1.02,mood="smile",look=(.4,0),t=t); bigdog(c,1330,1030,1.02,t,0,True)
@shot("b8")
def _(c,t,d): measured(c,t,"mag5",820,1010,1.0); person(c,"helen",1270,1030,.86,mood="smile",look=(-.5,.4),t=t)
@shot("b8",1)
def _(c,t,d): u=clamp(t/(d*.75)); marks(c,t,2,upto=u,shift=-430); penhand(c,690+240*min(1,u*2)+(300*clamp(u*2-1)),545+(0 if u<.5 else 14*math.sin(t*22)),SKIN["helen"],hexc("3E8E7E"),1.05)
@shot("b9")
def _(c,t,d):
    wall(c,hexc("C9A27A"),hexc("D1AC86")); floor(c,hexc("A9744A")); n=8
    for i in range(n): rrect(c,480+i*120,770-i*88,1500,92,2); fillstroke(c,mix(hexc("B97F52"),INK,.03*i),9)
    for i,(q,col) in enumerate(((0,"E0607E"),(1,"FFFFFF"),(3,"5B8DEF"),(4,"FFD27A"),(6,"7CC6A4"))): x,y=600+q*120+i*46,768-q*88; c.new_path(); c.move_to(x-20,y-86); c.line_to(x+24,y-86); c.line_to(x+24,y-34); c.line_to(x+84,y-26); c.curve_to(x+100,y,x+70,y,x+50,y); c.line_to(x-6,y); c.curve_to(x-24,y-10,x-20,y-40,x-20,y-86); c.close_path(); fillstroke(c,hexc(col),9)
@shot("b9",1)
def _(c,t,d):
    room3(c,t,"yellow","day"); u=clamp(t/.45); x,y=1390-560*u,340+(500*u*u); rrect(c,1330,280,130,130,6); fillstroke(c,hexc("8FD0F5"),4); [line(c,1395,345,1395+math.cos(a)*(90+30*(i%3)),345+math.sin(a)*(90+30*(i%2)),WHITE,9) for i,a in enumerate([k*TAU/9 for k in range(9)])]; [ (c.new_path(),c.move_to(1395+math.cos(i*2.1)*60-240*min(1,t*1.4)*((i%4)/4+.3),420+min(1,t*1.3)**2*430+i*6),c.rel_line_to(36,10),c.rel_line_to(-14,34),c.close_path(),fillstroke(c,hexc("CFEAF6"),5)) for i in range(9)]; circle(c,x,y+90*u,58,WHITE,INK,10); c.new_path(); c.arc(x-50,y+90*u,50,-.8,.8); outline(c,7,1,CORAL); c.stroke(); c.new_path(); c.arc(x+50,y+90*u,50,math.pi-.8,math.pi+.8); outline(c,7,1,CORAL); c.stroke()
@shot("b9",2)
def _(c,t,d): wall(c,hexc("A9CBD6"),hexc("B5D4DE")); floor(c,hexc("8FA8B4")); frontdoor(c,t,x=1560,code=False,col=hexc("6E9AA0")); T(c,"BATHROOM",1560,130,66,NAV,**BN); [person(c,k,x,1030,s,mood=m,look=(.6,-.1),t=t+x) for k,x,s,m in(("franky",300,.84,"flat"),("helen",620,.84,"worried"),("ben11",920,.86,"flat"),("mag20",1190,.84,"flat"))]
@shot("b10")
def _(c,t,d): front(c,t,"night","leaf",.7,wins=(1,1,1,1),sil=((0,-20,8),(1,16,7),(2,-26,6),(2,30,9),(3,0,10)),s=1.04)
@shot("b10",1)
def _(c,t,d): kitchen(c,t,old=True,night=True); glowc(c,960,360,800,WARM,.35); [seated(c,k,x,800,.60,mood="smile",look=(l,.1),t=t+x,talk=(int(t*1.6)%4==i)) for i,(k,x,l) in enumerate((("franky",420,.5),("mag5",760,.4),("ben3",1110,-.4),("helen",1480,-.5)))]; c.rectangle(170,770,1580,310); rgba(c,hexc("E0607E")); c.fill(); rrect(c,130,740,1660,60,16); fillstroke(c,hexc("A9744A"),11); [ (ellipse(c,x,742,96,20,WHITE,INK,8),ellipse(c,x,730,58,16,hexc("E08A3C"),INK,6)) for x in(420,760,1110,1480)]
# ------------------------------------------------------------------------------------------------ c
@shot("c0")
def _(c,t,d): k=clamp(t/d)*3.4; front(c,t,"night","fall",.95,wins=(1 if k<1 else 0,1 if k<2 else 0,1,1 if k<3 else 0),s=1.0); chap(t,d,3,"EMPTY",hexc("7E8FD6"))
@shot("c1")
def _(c,t,d): u=e(t,.2,d); yard(c,t,"dawn"); casa(c,t,1180,880,.9,night=False); X=900-560*u; rrect(c,X-20,600,190,240,46); fillstroke(c,hexc("E08A3C"),11); person(c,"ben18",X,1040,.80,mood="flat" if u<.5 else "smile",look=(-.5,0),t=t,pose="stand_walk")
@shot("c1",1)
def _(c,t,d): u=e(t,.1,d); yard(c,t,"grey"); casa(c,t,560,880,.9,night=False); X=760+900*u; rrect(c,X-640,560,600,410,16); fillstroke(c,WHITE,11); T(c,"MOVING",X-350,800,150,CORAL,**BN); [circle(c,X-520+q,974,60,hexc("22263A"),INK,8) for q in(0,)]; line(c,X-60,930,X,930,INK,24); auto(c,X+290,1010,.95,WHITE,(("mag20",70),),t,night=False)
@shot("c1",2)
def _(c,t,d): kitchen(c,t); c.rectangle(0,680,W,180); rgba(c,hexc("5E8A90")); c.fill(); ellipse(c,860,960,330,76,hexc("8A5230"),INK,12); ellipse(c,860,940,250,48,hexc("C99B66"),INK,8); c.save(); c.translate(1330,985); ellipse(c,0,0,110,34,hexc("5B8DEF"),INK,10); ellipse(c,0,-12,78,16,hexc("3A4468"),INK,5); c.restore(); c.new_path(); c.arc(860,905,64,.1,math.pi*1.95); outline(c,30); c.stroke(); c.new_path(); c.arc(860,905,64,.1,math.pi*1.95); rgba(c,hexc("E0607E")); c.set_line_width(16); c.stroke(); circle(c,860,972,18,LUCK2,INK,6)
@shot("c2")
def _(c,t,d): u=e(t,0,d); c.save(); marks(c,t,9,wallc=mix(YEL,hexc("8A93A8"),.45*u),shift=420*u); c.restore()
@shot("c3")
def _(c,t,d): room3(c,t,"yellow","grey"); treadmill(c,860,1010,1.15); c.rectangle(0,0,W,H); c.set_source_rgba(.15,.18,.3,.18); c.fill()
@shot("c3",1)
def _(c,t,d): room3(c,t,"dust","grey"); treadmill(c,860,1010,1.15); q=lambda i: (1-ease_out(clamp((t-.15-i*.35)/.35)))*-700; [carton(c,x,y+q(i),w,h,s) for i,(x,y,w,h,s) in enumerate(((560,926,280,200,"XMAS"),(850,926,240,170,"TAXES"),(600,726,220,150,"BEN"),(1260,1010,300,230,"MAGGIE"),(1300,780,220,150,"MISC")))]
@shot("c4")
def _(c,t,d): u=e(t,.5,d); yard(c,t,"grey",1); casa(c,t,960,880,1.0,night=False,snow=1); snowwin(c,t,50); person(c,"heleno",820-80*u,1040,.80,mood="smile",look=(.5,0),t=t); person(c,"frankw",1130-60*u,1040,.80,mood="worried",look=(-.5,.1),t=t); rrect(c,590-80*u,900,110,96,18); fillstroke(c,hexc("8E4A5A"),9); c.new_path(); c.arc(645-80*u,900,30,math.pi,TAU); outline(c,9); c.stroke()
@shot("c4",1)
def _(c,t,d): wall(c,hexc("6E7A9A"),hexc("7682A2")); floor(c,hexc("5A5668")); window(c,t,1180,170,360,330,sky="grey"); rrect(c,640,420,46,520,8); fillstroke(c,WOOD,10); rrect(c,640,700,420,50,10); fillstroke(c,WOOD,10); rrect(c,1010,740,40,220,6); fillstroke(c,WOOD,10); rrect(c,650,740,40,220,6); fillstroke(c,WOOD,10); rrect(c,740,520,250,184,34); fillstroke(c,hexc("8E4A5A"),12); c.new_path(); c.arc(865,520,66,math.pi,TAU); outline(c,18); c.stroke(); line(c,865,560,865,600,LUCK2,16); glowc(c,1360,330,700,hexc("DDE8F6"),.22)
@shot("c5")
def _(c,t,d): wall(c,hexc("8E8AA8"),hexc("9894B2")); floor(c,hexc("7A5E50")); u=e(t,.4,d*.7); frontdoor(c,t,x=820,op=1-u if u<.95 else 0,code=False,col=hexc("F3EBDD")); person(c,"frank",1230,1030,.84,mood="flat" if u<.8 else "sad",look=(-.6,.1),t=t); pict(c,1480,220,250,200,("franky","helen"))
@shot("c5",1)
def _(c,t,d): u=e(t,.3,d*.6); c.rectangle(0,0,W,H); rgba(c,mix(YD,hexc("3A4260"),.35)); c.fill(); rrect(c,240,260,1000,640,20); fillstroke(c,hexc("DADFE8"),14); [ (rrect(c,300+i*150,300,90,560,40),fillstroke(c,hexc("C2C9D6"),9)) for i in range(6)]; circle(c,1420,560,150,WHITE,INK,14); c.save(); c.translate(1420,560); c.rotate(2.1-4.2*u); line(c,0,0,0,-116,CORAL,26); c.restore(); [T(c,str(5-i),1420+math.sin(2.1-i*.84)*205,585-math.cos(2.1-i*.84)*205,64,NAV if i<5 else CORAL,**BN) for i in range(6)]
@shot("c6")
def _(c,t,d):
    def fr(c,x,y,w,h): seated(c,"frank",x+w*.52,y+h-120,.27,mood="flat",look=(0,.3),t=t); rrect(c,x+w*.52-74,y+h-128,148,24,8); fillstroke(c,hexc("7E8F5A"),6)
    cutaway(c,t,(0,0,1,.9),((2,fr),)); T(c,"OFF",550,430,110,hexc("6E7AA8"),**BN); T(c,"OFF",1195,430,110,hexc("6E7AA8"),**BN)
@shot("c6",1)
def _(c,t,d): kitchen(c,t,night=True); seated(c,"frank",960,790,.66,mood="flat",look=(0,.5),t=t); [ (rrect(c,x-70,560,140,230,14),fillstroke(c,hexc("8A5A3C"),9)) for x in(420,1500)]; bigtable(c,960,770,1400); mug(c,960,770,1.0,t=t)
@shot("c7")
def _(c,t,d):
    u=e(t,0,d); grad(c,hexc("10183A"),hexc("26335F"),0,H); z=1-.62*u; c.save(); c.translate(960,980); c.scale(z,z); c.translate(-960,-980); glowc(c,960,620,520,AMB2,.35); chair(c,960,980,.9); seated(c,"frank",960,786,.66,mood="flat",look=(0,.2),t=t); arms_(c,960,980,.9); c.restore()
    for i,k in enumerate((1.,.72,.5)): m=k+(1-k)*(1-u)*.8; line(c,960-900*m,980,960-900*m,980-900*m,hexc("5B6CA8"),10); line(c,960+900*m,980,960+900*m,980-900*m,hexc("5B6CA8"),10); line(c,960-900*m,980-900*m,960+900*m,980-900*m,hexc("5B6CA8"),10)
    line(c,0,980,W,980,hexc("5B6CA8"),10)
@shot("c7",1)
def _(c,t,d): front(c,t,"night","bare",.95,wins=(0,0,.45,0),gut=.3,blue=True,s=1.16,x=1020)
# ------------------------------------------------------------------------------------------------ d
@shot("d0")
def _(c,t,d): yard(c,t,"day"); [tree(c,x,880,.75,"fall",t) for x in(180,1760)]; auto(c,960,1010,1.18,t=t,night=False); preg(c,560,1040,.80,"mayaw",mood="smile",look=(.3,0),t=t); person(c,"danw",1400,1040,.80,mood="smile",look=(-.3,0),t=t); chap(t,d,4,"DAN AND MAYA",MINT)
def onebox(c,t,flip=0):
    wall(c,hexc("7E8FB8"),hexc("8897C0")); floor(c,hexc("8A6A52")); rrect(c,90,330,400,530,8); fillstroke(c,hexc("DADFE8"),11); [ (circle(c,170+i*120,372,34,hexc("3A4055"),INK,8)) for i in range(3)]; rrect(c,130,470,320,250,10); fillstroke(c,hexc("3A4055"),9); c.save(); c.translate(290,330); c.scale(.9,.9); rrect(c,-90,-110,180,110,14); fillstroke(c,CORAL,9); line(c,90,-80,170,-90,INK,20); c.restore(); _h._kitwin(c,t,620,130,300,260,sky="night" if flip else "day")
    rrect(c,560,610,1260,250,30); fillstroke(c,hexc("8A5A3C"),11); rrect(c,600,560,1190,170,50); fillstroke(c,WHITE,11); rrect(c,900,560,890,220,50); fillstroke(c,hexc("4F7CAC"),11); rrect(c,630,510,240,120,40); fillstroke(c,hexc("F3EBDD"),10)
@shot("d1")
def _(c,t,d): onebox(c,t); person(c,"dan",500,1040,.84,mood="smile",look=(-.4,.2),t=t); preg(c,1220,1040,.84,mood="flat",look=(-.4,.2),t=t)
@shot("d1",1)
def _(c,t,d): k=int(t/1.1)%2; grad(c,hexc("2A3358"),hexc("151C3A"),0,H); rrect(c,300,170,1320,740,40); fillstroke(c,hexc("F3EBDD"),14); T(c,"KITCHEN" if k==0 else "BEDROOM",960,420,220,CORAL if k==0 else hexc("4F7CAC"),**BN); T(c,"08:00" if k==0 else "23:00",960,800,300,NAV,**BN); line(c,360,500,1560,500,hexc("C9C2B0"),8)
@shot("d2")
def _(c,t,d): onebox(c,t); preg(c,960,1230,1.05,mood="smile",look=(.1,.6),t=t); rrect(c,1330,110,420,360,14); fillstroke(c,WHITE,11); rrect(c,1330,110,420,96,14); fillstroke(c,CORAL,11); T(c,"MARCH",1540,186,84,WHITE,**BN); [circle(c,1385+(i%7)*52,255+(i//7)*52,13,hexc("C9D1E0")) for i in range(28)]; circle(c,1541,307,34,None,CORAL,9) if False else (c.new_path(),c.arc(1541,307,32,0,TAU),outline(c,10,1,CORAL),c.stroke())
def closet(c,t,coats=True,op=1):
    wall(c,hexc("7E8FB8"),hexc("8897C0")); floor(c,hexc("8A6A52")); rrect(c,620,90,680,772,6); fillstroke(c,hexc("2A3358"),14); line(c,640,170,1280,170,hexc("C9D1E0"),16)
    if coats: [ (line(c,x,170,x,210,INK,9),rrect(c,x-52,206,104,400,30),fillstroke(c,hexc(q),9)) for x,q in((690,"C2453A"),(800,"2F4A66"),(1130,"3E8E7E"),(1235,"E08A3C"))]
def crib(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); [ (rrect(c,q-14,-330,28,330,8),fillstroke(c,WHITE,8)) for q in(-230,230)]; [ (rrect(c,-230,yy,460,24,8),fillstroke(c,WHITE,8)) for yy in(-300,-90)]; [line(c,-190+i*54,-280,-190+i*54,-88,INK,17) or line(c,-190+i*54,-280,-190+i*54,-88,WHITE,8) for i in range(8)]; c.restore()
@shot("d3")
def _(c,t,d): closet(c,t); person(c,"dan",960,1040,.86,mood="smile",look=(.3,.5),t=t,talk=True,pose="hold"); y=1040-(1150-485)*.86; w=240+60*math.sin(t*2); rrect(c,960-w/2-20,y-16,w+40,34,4); fillstroke(c,LUCK2,8); [line(c,960-w/2+i*26,y-14,960-w/2+i*26,y+2,INK,4) for i in range(int(w/26)+1)]
@shot("d4")
def _(c,t,d): grad(c,hexc("8897C0"),hexc("5B6CA8"),0,H); face(c,"mayap",t,"flat",(-.4,.0),y=1420,s=1.2,talk=True)
@shot("d5")
def _(c,t,d): closet(c,t,False); crib(c,960,845,1.12); person(c,"dan",1500,1040,.86,mood="smile",look=(-.5,.1),t=t,talk=True); k=.5+.5*math.sin(t*3); c.new_path(); c.move_to(620,90); c.line_to(620-250-40*k,150); c.line_to(620-250-40*k,930); c.line_to(620,862); c.close_path(); fillstroke(c,hexc("DADFE8"),12); circle(c,410-30*k,540,16,LUCK2,INK,6)
@shot("d6")
def _(c,t,d): u=clamp(t/d); onebox(c,t); c.rectangle(0,0,W,H); c.set_source_rgba(.1,.13,.28,.45); c.fill(); table(c,900,hexc("A9744A")); jar(c,960,900,1.35,fill=.2+.6*u,paper=False,front="",t=t); T(c,"HOUSE",960,740,96,INK,**BN)
@shot("d6",1)
def _(c,t,d): grad(c,hexc("8FD0F5"),hexc("E4F5FB"),0,H); T(c,"$",0,0,1); y=lambda i: 820-i*52; [ (rrect(c,240+i*230,y(i),150,960-y(i),6),fillstroke(c,hexc("7CC6A4"),10),T(c,str(2021+i),315+i*230,1040,60,NAV,**BN)) for i in range(6) if t>.12*i]; hicon(c,315+5*230,y(5)-250,2.2,CORAL); line(c,200,960,1720,960,INK,10); T(c,"ENOUGH",330+1*230,320,150,NAV,**BN) if t<d*.0 else None
@shot("d6",2)
def _(c,t,d):
    yard(c,t,"day"); u=e(t,.25,d); X=880+700*u; b=-abs(math.sin(t*11))*22*(1 if u>.02 else 0); [ (line(c,X+q*70,880+b,X+q*70+36*math.sin(t*11+(q>0)*math.pi),1000,INK,30),ellipse(c,X+q*70+36*math.sin(t*11+(q>0)*math.pi)+16,1004,40,18,CORAL,INK,7)) for q in(-1,1)]; casa(c,t,X,900+b,.62,night=False); preg(c,210,1040,.74,"mayap",mood="oh",look=(.7,0),t=t); person(c,"dan",430,1040,.74,mood="oh",look=(.7,0),t=t)
@shot("d7")
def _(c,t,d): front(c,t,"day","small",.4,s=.86,x=1330); person(c,"franky",330,1040,.80,mood="smile",look=(.4,0),t=t); person(c,"helen",600,1040,.80,mood="smile",look=(.4,0),t=t)
@shot("d7",1)
def _(c,t,d): grad(c,hexc("F6C28B"),hexc("E0906B"),0,H); T(c,"1980s",960,300,170,WHITE,**BN); T(c,"BEFORE 30",960,700,380,NAV,**BN); T(c,"first house",960,850,90,WHITE)
@shot("d8")
def _(c,t,d): u=e(t,.1,d*.6); grad(c,hexc("2A3358"),hexc("151C3A"),0,H); T(c,"TODAY",960,250,150,hexc("9FC6F0"),**BN); T(c,str(int(29+11*u)),960,800,620,LUCK2,**BN)
@shot("d8",1)
def _(c,t,d):
    kitchen(c,t,night=True); person(c,"dan40",960,1010,.80,mood="smile",look=(0,.3),t=t); bigtable(c,960,810,1300); rrect(c,640,610,640,200,26); fillstroke(c,hexc("F3A6A6"),12); rrect(c,640,600,640,66,30); fillstroke(c,WHITE,11); [ (line(c,664+(i%20)*31,604-(i//20)*26,664+(i%20)*31,548-(i//20)*26,INK,12),line(c,664+(i%20)*31,604-(i//20)*26,664+(i%20)*31,550-(i//20)*26,hexc("9FD8C8"),6),ellipse(c,664+(i%20)*31,536-(i//20)*26+2*math.sin(t*12+i),6,12,hexc("FF9F2E"))) for i in range(40)]; T(c,"40",960,770,120,CORAL,**BN)
@shot("d9")
def _(c,t,d): grad(c,hexc("0F1836"),hexc("2B3A66"),0,870); stars(c,t,40,4,340); [ (lambda X:(casa(c,t,X,880,.52,wins=(0,.9 if i%2 else 0,.9,0)),tree(c,X+330,880,.6,"fall",t)))((i*720-t*330)%2880-420) for i in range(4)]; c.rectangle(0,870,W,210); rgba(c,hexc("3A4560")); c.fill(); line(c,0,870,W,870,INK,8); auto(c,900,1010+3*math.sin(t*16),1.0,t=t,keys=(("danw",70),("mayaw",-110)),lights=1)
@shot("d9",1)
def _(c,t,d): carin(c,t,md="flat",mm="smile",ld=(0,-.3),lm=(-.1,-.3),warm=.5 if t<d*.4 else .12)
@shot("d9",2)
def _(c,t,d):
    grad(c,hexc("26335F"),hexc("10183A"),0,H); rrect(c,310,150,1300,800,10); fillstroke(c,hexc("F3EBDD"),12); [ (rrect(c,x,y,w,h,2),outline(c,10),c.stroke()) for x,y,w,h in((370,210,560,330),(930,210,620,330),(370,540,700,350),(1070,540,480,350))]; q=int(t/.45)
    [T(c,s,x,y,z,col,**BN) for i,(s,x,y,z,col) in enumerate((("BABY",650,410,150,CORAL),("US",1240,410,150,hexc("4F7CAC")),("TABLE",720,750,150,TEAL),("SOUP",1310,750,130,hexc("E08A3C")))) if q>=i]
@shot("d10")
def _(c,t,d): carin(c,t,md="smile",mm="smile",ld=(-.5,-.2),lm=(-.4,-.5),talk="m",warm=.45,point=False)
@shot("d10",1)
def _(c,t,d): front(c,t,"night","fall",wins=(0,0,.45,0),gut=.35,blue=True,s=1.3,x=1130,bed3=mix(hexc("22305A"),YEL,.25+.45*e(t,.2,d*.7))); z=1.3; x,y=1130-255*z,880-450*z; c.new_path(); c.arc(x,y,190+8*math.sin(t*4),0,TAU); outline(c,16,1,LUCK2); c.stroke()
# ------------------------------------------------------------------------------------------------ e
@shot("e0")
def _(c,t,d): k=18*math.sin(t*6); grad(c,hexc("C8553D"),hexc("8E3B2C"),0,H); c.rectangle(960,0,960,H); rgba(c,hexc("3E5C8A")); c.fill(); line(c,960,0,960,H,INK,14); [ (c.save(),c.translate(960+q*(150+k),540),c.scale(q,1),rrect(c,210,-150,620,300,70),fillstroke(c,hexc("F2C6A0") if q<0 else hexc("C68E62"),14),rrect(c,-60,-130,360,96,46),fillstroke(c,hexc("F2C6A0") if q<0 else hexc("C68E62"),12),[line(c,270,-30+i*56,400,-30+i*56,INK,9) for i in range(3)],c.restore()) for q in(-1,1)]; T(c,"YOU!",480,950,200,WHITE,**BN); T(c,"YOU!",1440,950,200,WHITE,**BN); chap(t,d,5,"WHOSE FAULT?",CORAL)
@shot("e1")
def _(c,t,d): living(c,t,tv=False); frankchair(c,t,"flat",960,960,1.02,(.1,.6),pose="sit_phone")
@shot("e1",1)
def _(c,t,d): news(c,t,("BOOMERS ARE","SITTING ON","ALL THE","HOUSES"),SKIN["frank"],u=0)
@shot("e2")
def _(c,t,d): grad(c,hexc("77739A"),hexc("4E4A6E"),0,H); k=e(t,d*.35,d*.6); face(c,"frank",t,"flat" if k<.5 else "worried",(.1*(1-k),.55-1.1*k))
@shot("e2",1)
def _(c,t,d): wc=hexc("D9D3E0"); c.rectangle(0,0,W,H); rgba(c,wc); c.fill(); [line(c,0,120+i*210,W,120+i*210,mix(wc,INK,.10),6) for i in range(5)]; K.line(c,[(200,0),(330,130),(300,240),(460,360),(440,470)],8,hexc("8A84A0")); circle(c,960,540,240,hexc("FFF3D0"),INK,14); circle(c,960,540,70,LUCK2,INK,10); glowc(c,960,540,800,hexc("FFE9B0"),.35+.05*math.sin(t*3))
@shot("e3")
def _(c,t,d): onebox(c,t,1); preg(c,960,1060,.88,mood="flat",look=(.2,.6),t=t,pose="phone"); phone(c,960+52*.88,1060-(1080-285-120)*.88,.62) if False else None
@shot("e3",1)
def _(c,t,d): news(c,t,("STOP BUYING","COFFEE AND","YOU'LL OWN","A HOUSE"),SKIN["mayap"],hexc("4F7CAC"),"ADVICE")
@shot("e4")
def _(c,t,d): onebox(c,t,1); c.rectangle(0,0,W,H); c.set_source_rgba(.1,.13,.28,.4); c.fill(); table(c,860,hexc("A9744A")); mug(c,900,860,3.6,hexc("E08A3C"),False,t,fill=hexc("BFE4FA")); T(c,"COFFEE",890,740,100,WHITE,**BN)
@shot("e4",1)
def _(c,t,d): grad(c,hexc("8897C0"),hexc("5B6CA8"),0,H); face(c,"mayap",t,"flat",(-.3,.6) if t<d*.6 else (0,0),y=1420,s=1.2)
def hundred(c,t,a,b,hi):
    grad(c,hexc("2A3358"),hexc("151C3A"),0,H)
    for i in range(100):
        x,y=150+(i%20)*85,430+(i//20)*118; col=hexc("4A5684")
        if i<a: col=hexc("FF9F4A")
        elif i<a+b: col=hexc("6FD0C0")
        hicon(c,x,y,.62,col)
@shot("e5")
def _(c,t,d): hundred(c,t,0,0,0); T(c,"AMERICA'S BIG HOUSES",960,260,170,WHITE,**BN)
@shot("e5",1)
def _(c,t,d): u=e(t,.1,1.2); hundred(c,t,int(28*u),0,0); T(c,"28%",430,290,250,hexc("FF9F4A"),**BN); T(c,"boomers, no children at home",1220,262,64,WHITE)
@shot("e5",2)
def _(c,t,d): u=e(t,.1,1.0); hundred(c,t,28,int(16*u),1); T(c,"16%",430,290,250,hexc("6FD0C0"),**BN); T(c,"millennials with children",1200,262,64,WHITE)
@shot("e6")
def _(c,t,d): u=e(t,.2,d*.8); cutaway(c,t,(1,1,1,1),((2,lambda c,x,y,w,h: person(c,"frank",x+w*.5,y+h-30,.29,mood="flat",t=t)),),night=False); [T(c,"EMPTY",x,430,110,CORAL,**BN) for x in(550,1195)]; T(c,"EMPTY",1285,800,110,CORAL,**BN)
@shot("e6",1)
def _(c,t,d): onebox(c,t); preg(c,800,1040,.84,mood="worried",look=(.3,.2),t=t); person(c,"dan",1130,1040,.84,mood="worried",look=(-.3,.2),t=t); crib(c,1560,1010,.8)
@shot("e6",2)
def _(c,t,d): u=e(t,.2,d*.7); yard(c,t,"day"); casa(c,t,960,880,.80,night=False); person(c,"frank",560-150*u,1040,.60,mood="flat",look=(-.4,0),t=t); person(c,"dan",1540-100*u,1040,.60,mood="smile",look=(-.4,0),t=t); preg(c,1730-100*u,1040,.60,mood="smile",look=(-.4,0),t=t); T(c,"OUT",330,170,150,CORAL,**BN); T(c,"IN",1590,170,150,hexc("2F6E62"),**BN); arr(c,480,250,180,CORAL); arr(c,1740,250,1440,hexc("2F6E62"))
def arr(c,x0,y,x1,col): q=1 if x1>x0 else -1; line(c,x0,y,x1-q*30,y,INK,34); line(c,x0,y,x1-q*30,y,col,20); c.new_path(); c.move_to(x1,y); c.line_to(x1-q*70,y-50); c.line_to(x1-q*70,y+50); c.close_path(); fillstroke(c,col,8)
@shot("e7")
def _(c,t,d): living(c,t,night=False,tv=False); person(c,"frankj",960,1040,.88,mood="flat",look=(0,-.1),t=t)
# ------------------------------------------------------------------------------------------------ f
def blocks(c,t):
    grad(c,hexc("B7C9D6"),hexc("E4ECF1"),0,870); [ (rrect(c,x,y,w,900-y,4),fillstroke(c,hexc(q),11),[ (rrect(c,x+34+a*96,y+40+b*110,58,66,3),fillstroke(c,hexc("8FB6CC"),6)) for a in range(int((w-50)//96)) for b in range(int((820-y)//110))]) for x,y,w,q in((120,220,430,"DADFE8"),(640,90,640,"EDEFF3"),(1370,280,430,"DADFE8"))]; c.rectangle(0,870,W,210); rgba(c,hexc("A9AEBC")); c.fill(); line(c,0,870,W,870,INK,8)
@shot("f0")
def _(c,t,d): blocks(c,t); rrect(c,850,620,220,250,6); fillstroke(c,hexc("3E5C8A"),11); (rrect(c,770,500,380,110,10),fillstroke(c,NAV,10),T(c,"CONDOS",960,588,96,WHITE,**BN)); walker(c,"frankj",t,d,420,730,1040,.80,mood="flat",look=(.4,-.3)); chap(t,d,6,"STUCK",hexc("8E6BBF"))
def box(c,t): wall(c,hexc("EDEFF3"),None,860,False); floor(c,hexc("D3D8E0")); rrect(c,1290,190,300,300,6); fillstroke(c,hexc("CFE0EA"),10); rrect(c,1330,230,220,260,2); fillstroke(c,hexc("B7C2CC"),6); line(c,340,0,340,860,hexc("C3C9D3"),8); line(c,1700,0,1700,860,hexc("C3C9D3"),8)
@shot("f1")
def _(c,t,d): box(c,t); person(c,"agent",720,1040,.88,mood="smile",look=(.4,0),t=t,talk=True); person(c,"frankj",1130,1040,.88,mood="flat",look=(.2,-.2),t=t)
@shot("f2")
def _(c,t,d): u=min(1,t/(d*.8)); grad(c,hexc("F3EBDD"),hexc("D9CBB0"),0,H); rrect(c,560,90,800,1100,10); fillstroke(c,WHITE,12); T(c,"14 ALDER STREET",960,220,110,NAV,**BN); rows=(("FEES",.25),("TAXES",.45)); line(c,620,270,1300,270,hexc("C9D1E0"),8); [ (T(c,s,640,430+i*170,130,INK,al="left",**BN),T(c,"- $$$",1280,430+i*170,130,CORAL,al="right",**BN)) for i,(s,k) in enumerate(rows) if u>k]
@shot("f2",1)
def _(c,t,d): u=e(t,.1,d*.6); grad(c,hexc("B7C9D6"),hexc("E4ECF1"),0,H); a=.02*math.sin(t*2); c.save(); c.translate(960,430); c.rotate(a); line(c,-600,0,600,0,INK,40); line(c,-600,0,600,0,hexc("8A5A3C"),24); [line(c,q*600,0,q*600,120,INK,10) for q in(-1,1)]; [ (rrect(c,q*600-250,120+0,500,34,10),fillstroke(c,hexc("C9D1E0"),10)) for q in(-1,1)]; casa(c,t,-600,120,.42,night=False); rrect(c,470,-60,260,180,6); fillstroke(c,hexc("EDEFF3"),10); [ (rrect(c,500+i*78,-20,50,60,3),fillstroke(c,hexc("8FB6CC"),6)) for i in range(3)]; c.restore(); c.new_path(); c.move_to(960,430); c.line_to(840,960); c.line_to(1080,960); c.close_path(); fillstroke(c,hexc("8A5A3C"),12); T(c,"SAME MONEY",960,1050,90,NAV,**BN); circle(c,960,430,34,LUCK2,INK,9)
@shot("f2",2)
def _(c,t,d): u=e(t,.1,d*.6); grad(c,hexc("2A3358"),hexc("151C3A"),0,H); [ (rrect(c,330+i*430,310,400,460,10),fillstroke(c,hexc("FFD27A") if i==0 else mix(hexc("FFD27A"),hexc("28325A"),u),13)) for i in range(3)]; T(c,"1/3",530,610,220,NAV,**BN); T(c,"of the space",960,930,90,WHITE)
@shot("f3")
def _(c,t,d): k=ease_out(clamp((t-.35)/.22)); grad(c,hexc("F3EBDD"),hexc("D9CBB0"),0,H); casa(c,t,960,960,.95,night=False); c.save(); c.translate(960,560); c.rotate(-.16); z=2.2-1.2*k; c.scale(z,z); k>0 and (rrect(c,-430,-150,860,270,20),rgba(c,hexc("F3EBDD"),.9),c.fill(),rrect(c,-430,-150,860,270,20),outline(c,20,1,hexc("2F8F63")),c.stroke(),T(c,"PAID OFF",0,62,250,hexc("2F8F63"),**BN)); c.restore()
@shot("f3",1)
def _(c,t,d): u=e(t,.2,d*.8); grad(c,hexc("8E6BBF"),hexc("4E3A7A"),0,H); line(c,200,820,1720,820,INK,30); line(c,200,820,1720,820,WHITE,14); X=1560-1240*u; [ (line(c,280+i*142,780,280+i*142,860,INK,12)) for i in range(11)]; T(c,"START",320,960,90,WHITE,**BN); T(c,"DONE",1600,960,90,hexc("9FE8C0"),**BN); person(c,"frankj",X,818,.52,mood="worried",look=(-.4,0),t=t); T(c,"71",960,290,240,LUCK2,**BN)
@shot("f4")
def _(c,t,d): box(c,t); person(c,"frankj",960,1040,.88,mood="worried",look=(-.3,.4),t=t,talk=t<d*.8); w=1100*e(t,.1,d*.5); c.set_dash([34,22]); rrect(c,960-w/2,905,w,120,8); outline(c,11,1,CORAL); c.stroke(); c.set_dash([])
@shot("f5")
def _(c,t,d): grad(c,hexc("EDEFF3"),hexc("C3CBD6"),0,H); face(c,"agent",t,"smile",(.3,.1),y=1440,s=1.2,talk=True)
@shot("f6")
def _(c,t,d): bus(c,t,[("coll3","E0607E"),("frankj","4B5563"),("guest2","6B8F5A"),("coll2","2F8F83")],sky=("8FA0B4","C9D3DC"))
@shot("f7")
def _(c,t,d): living(c,t,night=False,tv=False); [ (rrect(c,x,0,34,1100,4),rgba(c,hexc("3A3050"),.35),c.fill()) for x in(400,760,1120,1480)]; frankchair(c,t,"flat",960,960,1.0,(.4,-.1))
@shot("f7",1)
def _(c,t,d): front(c,t,"day","fall",s=1.0); T(c,"",0,0)
# ------------------------------------------------------------------------------------------------ g
@shot("g0")
def _(c,t,d): wall(c,hexc("8E8AA8"),hexc("9894B2")); floor(c,hexc("7A5E50")); frontdoor(c,t,x=700,op=1,code=False,col=TEAL); c.save(); c.rectangle(510,150,380,712); c.clip(); person(c,"buyer",720,905,.62,mood="smile",look=(.3,-.4),t=t); snowwin(c,t,30); c.restore(); person(c,"frank",1240,1040,.86,mood="flat",look=(-.6,0),t=t); chap(t,d,7,"THE LADDER",hexc("9FC6F0"))
@shot("g0",1)
def _(c,t,d): grad(c,hexc("9894B2"),hexc("5E5A80"),0,H); face(c,"buyer",t,"smile",(math.sin(t*1.6)*.8,-.4))
@shot("g1")
def _(c,t,d): wall(c,hexc("8E8AA8"),hexc("9894B2")); floor(c,hexc("7A5E50")); person(c,"buyer",960,1060,.84,mood="smile",look=(.2,0),t=t,talk=True,pose="hold"); y=1060-(1150-485)*.84; rrect(c,850,y-70,220,130,8); fillstroke(c,hexc("7CC6A4"),10); circle(c,960,y-5,36,hexc("CDEBD8"),INK,6); T(c,"$",960,y+18,64,hexc("2F6E62"),**BN); [circle(c,960+q*100,y+6,26,SKIN["buyer"],INK,7) for q in(-1,1)]
@shot("g2")
def _(c,t,d): grad(c,hexc("9894B2"),hexc("5E5A80"),0,H); face(c,"frank",t,"flat",(-.4,0),talk=True)
@shot("g3")
def _(c,t,d): yard(c,t,"grey",1); casa(c,t,1240,880,.98,night=False,snow=1,gut=.4); person(c,"buyer",470,1060,.86,mood="smile" if t<d*.4 else "flat",look=(.5,-.2),t=t,talk=True); c.save(); c.translate(1240,520); c.rotate(-.12); z=ease_out(clamp((t-d*.45)/.2)); z>0 and (rrect(c,-330,-90,660,180,14),rgba(c,WHITE,.92),c.fill(),rrect(c,-330,-90,660,180,14),outline(c,16,1,CORAL),c.stroke(),T(c,"DEMOLISH",0,56,160,CORAL,**BN)); c.restore()
@shot("g4")
def _(c,t,d): wall(c,hexc("8E8AA8"),hexc("9894B2")); floor(c,hexc("7A5E50")); frontdoor(c,t,x=700,code=False,col=TEAL); person(c,"frank",1130,1040,.86,mood="worried",look=(-.3,.4),t=t)
@shot("g4",1)
def _(c,t,d): j=7*math.sin(t*40)*(1-clamp(t/d)); grad(c,hexc("3A2E30"),hexc("1E1820"),0,H); c.save(); c.translate(j,0); [ (line(c,960,110,q*0+960+q*900,980,INK,74),line(c,960,110,960+q*900,980,hexc("9A6A44"),54)) for q in(-1,1)]; [ (line(c,960-y*1.03,110+y,960+y*1.03,110+y,INK,60),line(c,960-y*1.03,110+y,960+y*1.03,110+y,hexc("8A5A3C"),42)) for y in(260,520)]; line(c,960,110,960,980,INK,60); line(c,960,110,960,980,hexc("9A6A44"),42); c.restore(); [circle(c,300+i*150,(200+i*77+t*300)%1000,7,hexc("C9A27A"),None,a=.7) for i in range(10)]
@shot("g5")
def _(c,t,d): front(c,t,"night","bare",.95,snow=1,wins=(0,0,.45,0),gut=.35+.2*e(t,0,d),blue=True)
@shot("g5",1)
def _(c,t,d): eaves(c,t,.6+.5*e(t,d*.3,d*.5)+.04*math.sin(t*14))
@shot("g6")
def _(c,t,d): yard(c,t,"day"); casa(c,t,1000,880,1.06,night=False); ladder(c,760,990,250,130); holder(c,"helen4",420,1050,.82,695,t,"smile",(.4,-.7)); c.rectangle(0,0,W,H); c.set_source_rgba(1,.85,.55,.16); c.fill()
@shot("g6",1)
def _(c,t,d): front(c,t,"night","bare",.95,snow=1,wins=(0,0,.45,0),gut=.6,blue=True,s=1.06,x=1000); ladder(c,700,975,250,130); person(c,"frankw",430,1050,.80,mood="worried",look=(.5,-.6),t=t)
@shot("g7")
def _(c,t,d): yard(c,t,"night",1); [tree(c,x,880,.8,"bare",t) for x in(220,1720)]; lamp(c,1330,880,620); auto(c,860,1010,1.05,t=t,keys=(("danw",70),("mayaw",-110))); rrect(c,690,650,400,26,12); fillstroke(c,WHITE,7); snowwin(c,t,70); rrect(c,120,70,360,150,20); fillstroke(c,hexc("1A2140"),9); T(c,"23:30",300,180,120,LUCK2,**BN)
@shot("g8")
def _(c,t,d): carin(c,t,md="oh",mm="oh",ld=(-.3,-.6),lm=(.2,-.6),talk="m",snow=True,warm=.2)
@shot("g9")
def _(c,t,d): u=e(t,.35,.75); grad(c,hexc("141C3E"),hexc("2B3A66"),0,H); [ (line(c,q,0,q,H,INK,54),line(c,q,0,q,H,hexc("C9D1E0"),34)) for q in(620,1300)]; [ (line(c,620,y,1300,y,INK,50),line(c,620,y,1300,y,hexc("C9D1E0"),30),rrect(c,650,y-26,620,16,8),fillstroke(c,WHITE,5)) for y in(330,780)]; [ (c.save(),c.translate(x,y),c.rotate(r),rrect(c,-58,-560,130,520,40),fillstroke(c,hexc("4A5468"),12),c.new_path(),c.move_to(-64,-70),c.line_to(74,-70),c.line_to(74,-20),c.curve_to(150,-10,150,30,120,34),c.line_to(-64,34),c.close_path(),fillstroke(c,hexc("3A2E28"),12),c.restore()) for x,y,r in((840,726,0),(1080+190*u,726+180*u,-.5*u))]; snowwin(c,t,40)
@shot("g9",1)
def _(c,t,d): u=ease_in(clamp(t/d)); eaves(c,t,1.1); c.save(); c.translate(1080,1400); c.rotate(.20*u); c.translate(-1080,-1400); ladder(c,1080,1400,270,190); person(c,"frankw",1080,1130,.82,mood="oh",look=(.5,.6),t=t,pose="hold"); [circle(c,1080+q*64,1130-(1110-485)*.82,24,SKIN["frankw"],INK,6) for q in(-1,1)]; c.restore()
@shot("g10")
def _(c,t,d): k=max(0,1-t/.35); grad(c,hexc("141C3E"),hexc("2B3A66"),0,H); c.save(); c.translate(26*k*math.sin(t*50),0); [ (line(c,q,0,q,H,INK,64),line(c,q,0,q,H,hexc("C9D1E0"),42)) for q in(700,1220)]; [ (line(c,700,y,1220,y,INK,54),line(c,700,y,1220,y,hexc("C9D1E0"),32)) for y in(180,900)]; [ (c.save(),c.translate(960+q*260,540),c.scale(q,1),rrect(c,60,-80,900,170,70),fillstroke(c,hexc("2F4A66"),14),[ (rrect(c,-62,-92+i*48,150,46,22),fillstroke(c,SKIN["danw"],9)) for i in range(4)],c.restore()) for q in(-1,1)]; c.restore(); [line(c,960+math.cos(a)*470,540+math.sin(a)*430,960+math.cos(a)*(560+60*k),540+math.sin(a)*(510+60*k),LUCK2,14) for a in(-2.3,-1.9,-1.2,-.85)] if t<d*.7 else None
@shot("g11")
def _(c,t,d): front(c,t,"night","bare",.95,snow=1,wins=(0,0,.45,0),gut=1.,blue=True,s=1.12,x=1060); ladder(c,840,1000,180,140); holder(c,"danw",520,1060,.86,770,t,"oh",(.35,-.8),True); preg(c,190,1060,.82,"mayaw",mood="worried",look=(.4,-.7),t=t)
@shot("g12")
def _(c,t,d): eaves(c,t,1.1); ladder(c,1080,1400,250,190); person(c,"frankw",1080,1330,.98,mood="oh",look=(-.4,.8),t=t,talk=True,pose="hold"); [circle(c,1080+q*78,1330-(1110-485)*.98,28,SKIN["frankw"],INK,8) for q in(-1,1)]
@shot("g13")
def _(c,t,d): yard(c,t,"night",1); lamp(c,1560,880,620); person(c,"danw",800,1060,.86,mood="worried",look=(.3,-.7),t=t,talk=True); preg(c,1150,1060,.86,"mayaw",mood="smile",look=(-.1,-.7),t=t); snowwin(c,t,70)
# ------------------------------------------------------------------------------------------------ h
@shot("h0")
def _(c,t,d): kitchen(c,t,night=True); person(c,"frank",1300,1040,.86,mood="flat",look=(-.5,.2),t=t); c.save(); c.translate(760,620); c.new_path(); c.arc(0,-90,96,0,TAU); fillstroke(c,CORAL,12); c.new_path(); c.arc(0,-170,70,math.pi*1.1,math.pi*1.9); outline(c,22); c.stroke(); c.new_path(); c.move_to(84,-110); c.line_to(170,-170); c.line_to(186,-146); c.line_to(92,-60); c.close_path(); fillstroke(c,CORAL,11); [K.line(c,[(184+j*14+10*math.sin(t*6+j+i),-170-j*22-i*16) for j in range(8)],12,WHITE,.65) for i in range(2)]; rrect(c,-100,-4,200,14,4); fillstroke(c,INK,2); c.restore(); chap(t,d,8,"THREE CHAIRS",AMB2)
@shot("h0",1)
def _(c,t,d): kitchen(c,t,night=True); c.rectangle(0,0,W,H); c.set_source_rgba(.1,.1,.25,.35); c.fill(); table(c,760,hexc("A9744A")); [mug(c,x,900,2.0,hexc(q),True,t+i) for i,(x,q) in enumerate(((480,"E0607E"),(960,"6FD0C0"),(1440,"FFD27A")))]
@shot("h1")
def _(c,t,d): kitchen(c,t,night=True); glowc(c,960,330,800,WARM,.35); seated(c,"danw",470,800,.66,mood="smile",look=(.5,0),t=t); seated(c,"frank",960,800,.66,mood="flat" if t<d*.5 else "smile",look=(.2,.1),t=t); seated(c,"mayaw",1450,800,.66,mood="smile",look=(-.5,0),t=t); bigtable(c,960,770,1560); [mug(c,x,770,.9,hexc(q),True,t+x) for x,q in((560,"E0607E"),(1060,"6FD0C0"),(1360,"FFD27A"))]
@shot("h1",1)
def _(c,t,d): grad(c,hexc("6E5A9E"),hexc("3A2E58"),0,H); rrect(c,430,330,1060,480,50); fillstroke(c,hexc("A9744A"),16); [line(c,470,410+i*80,1450,410+i*80,hexc("8E5E3A"),6) for i in range(5)]; [ (circle(c,x,y,92,hexc("7E8F5A") if on else hexc("4A4468"),INK,12)) for x,y,on in((620,220,1),(960,220,1),(1300,220,1),(620,920,0),(960,920,0),(1300,920,0))]; [circle(c,x,440,46,hexc(q),INK,9) for x,q in((620,"E0607E"),(960,"6FD0C0"),(1300,"FFD27A"))]
@shot("h2")
def _(c,t,d): wall(c,hexc("4A4868"),hexc("524F72")); floor(c,hexc("5A4640")); frontdoor(c,t,x=560,code=False,col=hexc("8E8AA8")); frontdoor(c,t,x=1380,code=False,col=hexc("6E9AA0")); u=e(t,d*.3,d); preg(c,970-150*u,1040,.86,"mayap",mood="flat",look=(-.6*u,0),t=t)
@shot("h3")
def _(c,t,d): room3(c,t,"dust","night"); treadmill(c,1330,1010,1.0); [carton(c,x,y,w,h,s) for x,y,w,h,s in((1060,930,260,190,"XMAS"),(1330,930,230,170,"TAXES"),(1100,740,220,150,"BEN"),(1600,1010,280,230,"MAGGIE"))]; c.rectangle(0,0,W,H); c.set_source_rgba(.06,.08,.2,.42); c.fill(); c.new_path(); c.move_to(100,0); c.line_to(520,0); c.line_to(980,1080); c.line_to(-60,1080); c.close_path(); rgba(c,hexc("FFE1A0"),.30); c.fill(); preg(c,420,1040,.86,"mayap",mood="oh",look=(.6,0),t=t)
@shot("h3",1)
def _(c,t,d):
    u=e(t,.3,d*.85); dc=mix(YD,hexc("4A5068"),.5); c.rectangle(0,0,W,H); rgba(c,dc); c.fill(); pts=[(380+i*34,520+90*math.sin(i*.42)) for i in range(int(2+34*u))]; K.line(c,pts,230,YEL); [circle(c,(i*173)%W,(i*97)%H,4,mix(dc,WHITE,.3)) for i in range(60)]; x,y=pts[-1]; glowc(c,x,y,500,hexc("FFF0B8"),.25); strokehand(c,x+40,y+20,1.25,SKIN["mayap"],hexc("F2A33A"),.5)
@shot("h4")
def _(c,t,d): u=e(t,0,d); marks(c,t,9,wallc=mix(YEL,hexc("3A4260"),.25),shift=-60*u); x,y=1000-60*u,860-300*u; c.save(); c.rectangle(0,0,W,H); c.new_sub_path(); c.arc_negative(x,y,430,TAU,0); c.set_source_rgba(.05,.07,.18,.72); c.fill(); c.restore()
@shot("h4",1)
def _(c,t,d): measured(c,t,"ben11",880,1000,.92,mood="smile",look=(.7,.1),tip=34); person(c,"helen4",1310,1030,.86,mood="smile",look=(-.5,-.05),t=t); c.rectangle(0,0,W,H); c.set_source_rgba(1,.85,.55,.12); c.fill(); [line(c,880+q*60,1010,880+q*60,1026,CORAL,12) for q in(-1,1)]
@shot("h5")
def _(c,t,d): wall(c,hexc("4A4868"),hexc("524F72")); floor(c,hexc("5A4640")); frontdoor(c,t,x=960,op=1,code=False,col=hexc("F3EBDD")); person(c,"frank",970,985,.76,mood="smile" if t>d*.45 else "flat",look=(.1,.1),t=t,talk=True)
@shot("h6")
def _(c,t,d): u=e(t,.5,d*.7); c.rectangle(0,0,W,H); rgba(c,hexc("7A5E50")); c.fill(); [line(c,0,120+i*130,W,120+i*130,hexc("5E463C"),7) for i in range(8)]; c.rectangle(0,0,W,470); rgba(c,hexc("B98A5A")); c.fill(); [line(c,0,60+i*130,W,60+i*130,hexc("96693E"),7) for i in range(4)]; rrect(c,-20,440,1960,90,6); fillstroke(c,hexc("F3EBDD"),12); [ (c.save(),c.translate(x,y),rrect(c,-74,-30,148,330,66),fillstroke(c,hexc("5A4636"),13),rrect(c,-60,190,120,400,30),fillstroke(c,hexc("4A5468"),13),[line(c,-32,50+i*34,32,50+i*34,hexc("F3EBDD"),9) for i in range(3)],c.restore()) for x,y in((830,640),(1090,640-420*u))]
@shot("h6",1)
def _(c,t,d): u=e(t,.3,.9); room3(c,t,"yellow","night",.55+.45*u); u>.2 and glowc(c,960,120,900,hexc("FFE9B0"),.4*u); person(c,"frank",960,1040,.88,mood="sad" if t<d*.6 else "smile",look=(-.3+.6*clamp(t/d),-.1),t=t)
@shot("h7")
def _(c,t,d): room3(c,t,"yellow","night"); glowc(c,960,120,900,hexc("FFE9B0"),.35); person(c,"frank",560,1040,.84,mood="flat",look=(.4,.3),t=t); preg(c,960,1040,.84,"mayap",mood="flat",look=(.2,-.2),t=t); person(c,"danw",1300,1040,.84,mood="flat",look=(-.4,.3),t=t)
# ------------------------------------------------------------------------------------------------ i
@shot("i0")
def _(c,t,d): grad(c,hexc("F3EBDD"),hexc("D9CBB0"),0,H); rrect(c,560,120,800,860,40); fillstroke(c,hexc("3A4055"),14); rrect(c,620,190,680,190,14); fillstroke(c,hexc("CFE3C8"),10); T(c,"NOT ENOUGH",960,330,130,CORAL if int(t*2)%2 or t<.6 else NAV,**BN); [ (rrect(c,630+(i%4)*172,430+(i//4)*132,146,106,16),fillstroke(c,hexc("8A93A8") if i%4<3 else hexc("FF9F4A"),9)) for i in range(16)]
@shot("i0",1)
def _(c,t,d): front(c,t,"dawn","bare",.95,snow=1,s=1.0,gut=.0)
@shot("i1")
def _(c,t,d): wall(c,hexc("8FA3A8"),hexc("9BAFB4")); floor(c,hexc("7A5E50")); [ (rrect(c,120+i*130,130,100,420,4),fillstroke(c,hexc(q),8)) for i,q in enumerate(("8E4A5A","2F6E62","3E5C8A","C98A3E","8E4A5A"))]; seated(c,"frankj",520,810,.64,mood="flat",look=(.4,.1),t=t); seated(c,"lawyer",960,810,.64,mood="smile",look=(0,.5),t=t,talk=True); seated(c,"danw",1310,810,.64,mood="flat",look=(-.4,.2),t=t); seated(c,"mayaw",1610,810,.62,mood="flat",look=(-.4,.2),t=t); bigtable(c,960,780,1640); rrect(c,860,752,200,30,3); fillstroke(c,WHITE,7)
@shot("i1",1)
def _(c,t,d): k=int(t/.45)%2; c.rectangle(0,0,W,H); rgba(c,hexc("C9BBA0")); c.fill(); rrect(c,660,190,600,600,120); fillstroke(c,WHITE,16); T(c,("62°","74°")[k],970,600,300,hexc("4F7CAC") if k==0 else CORAL,**BN); T(c,"FRANK",400,300,110,hexc("4F7CAC"),a=1 if k==0 else .3,**BN); T(c,"MAYA",1540,300,110,CORAL,a=1 if k else .3,**BN); [ (c.save(),c.translate(960+q*(330 if (k==0)==(q<0) else 430),660),c.scale(q,1),c.rotate(.15),rrect(c,60,-60,700,130,50),fillstroke(c,hexc("A8483C") if q<0 else hexc("F2A33A"),12),rrect(c,-90,-30,200,60,28),fillstroke(c,SKIN["frank"] if q<0 else SKIN["mayap"],10),rrect(c,20,-62,120,130,44),fillstroke(c,SKIN["frank"] if q<0 else SKIN["mayap"],10),c.restore()) for q in(-1,1)]
@shot("i2")
def _(c,t,d): cutaway(c,t,(0,0,1,1),((2,lambda c,x,y,w,h: (chair(c,x+w*.5,y+h-20,.40),seated(c,"frank",x+w*.5,y+h-106,.29,mood="smile",t=t),arms_(c,x+w*.5,y+h-20,.40))),(3,lambda c,x,y,w,h: (bigtable(c,x+w*.5,y+h-190,440),mug(c,x+w*.5,y+h-190,.6,CORAL,True,t))))); T(c,"FRANK",160,830,100,WHITE,**BN)
@shot("i2",1)
def _(c,t,d): cutaway(c,t,(1,1,.55,.55),((0,lambda c,x,y,w,h: crib(c,x+w*.5,y+h-28,.55)),(1,lambda c,x,y,w,h: (preg(c,x+w*.36,y+h-26,.29,mood="smile",look=(.3,0),t=t),person(c,"dan",x+w*.58,y+h-26,.29,mood="smile",look=(-.3,0),t=t))))); T(c,"DAN",1790,390,100,WHITE,**BN); T(c,"MAYA",1790,500,100,WHITE,**BN)
@shot("i3")
def _(c,t,d): n=int(clamp(t/(d*.9))*11)+1; kitchen(c,t); c.rectangle(0,0,W,H); c.set_source_rgba(.1,.1,.25,.25); c.fill(); table(c,820,hexc("A9744A")); [ (rrect(c,640+(i%2)*14,900-i*44,600,70,6),fillstroke(c,hexc("F3EBDD"),9),line(c,650+(i%2)*14,904-i*44,940+(i%2)*14,936-i*44,hexc("B9B4A8"),6),line(c,1230+(i%2)*14,904-i*44,940+(i%2)*14,936-i*44,hexc("B9B4A8"),6)) for i in range(n)]; T(c,"JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()[min(11,n-1)],1480,640,170,WHITE,**BN)
@shot("i3",1)
def _(c,t,d): u=e(t,.2,d*.7); grad(c,hexc("F6C28B"),hexc("E0906B"),0,H); glowc(c,960,540,800,WHITE,.3); (c.save(),c.translate(700,600),c.scale(-1,1),strokehand(c,0,0,1.55,SKIN["frank"],hexc("A8483C"),.06),c.restore()); openhand(c,1300,1040,1.45,SKIN["mayap"],-.25,sleeve=hexc("F2A33A")); X=820+330*u; c.save(); c.translate(X,560+230*u); c.rotate(.5); circle(c,-110,0,60,LUCK2,INK,11); circle(c,-110,0,24,hexc("E0906B"),INK,8); rrect(c,-54,-15,230,30,6); fillstroke(c,LUCK2,10); [ (rrect(c,110+q*34,12,20,34,3),fillstroke(c,LUCK2,8)) for q in(0,1)]; c.restore()
@shot("i4")
def _(c,t,d): yard(c,t,"night"); [casa(c,t,x,880,.40,wins=(0,0,0,0),col=hexc(q)) for x,q in((190,"6E8FB0"),(570,"8E9A6A"),(1350,"9A7AA8"),(1730,"B58A5A"))]; casa(c,t,960,880,.46,wins=(1,1,1,1)); glowc(c,960,700,420,AMB2,.25); c.rectangle(0,870,W,8); rgba(c,INK); c.fill()
@shot("i5")
def _(c,t,d): cutaway(c,t,(.5,.5,.5,.5),()); [ (c.new_path(),c.arc(960,560,140+((t*150+i*190)%760),0,TAU),outline(c,9,.5*(1-((t*150+i*190)%760)/760),WHITE),c.stroke()) for i in range(4)]; T(c,"60 YEARS",960,620,230,WHITE,**BN)
@shot("i5",1)
def _(c,t,d): c.rectangle(0,0,960,H); rgba(c,hexc("6E6A8E")); c.fill(); c.rectangle(960,0,960,H); rgba(c,hexc("2B3A66")); c.fill(); floor(c,hexc("6A4E42")); person(c,"frank",520,1040,.88,mood="sad",look=(.5,0),t=t); person(c,"danw",1330,1040,.88,mood="sad",look=(-.5,0),t=t); preg(c,1660,1040,.84,"mayaw",mood="sad",look=(-.5,0),t=t); rrect(c,915,-20,90,1120,4); fillstroke(c,hexc("3E7C74"),14); snowwin(c,t,30,1010,W)
@shot("i5",2)
def _(c,t,d): u=e(t,.15,d*.6); c.rectangle(0,0,W,H); rgba(c,hexc("C9BBA0")); c.fill(); glowc(c,960,480,900,WARM,.35); floor(c,hexc("A9744A")); w=90*(1-u)+16; rrect(c,300-0*u,120,60+260*(1-u),742,4); fillstroke(c,hexc("3E7C74"),12); person(c,"frank",690,1040,.88,mood="flat" if u<.7 else "smile",look=(.5,0),t=t); person(c,"danw",1180,1040,.88,mood="flat" if u<.7 else "smile",look=(-.5,0),t=t); preg(c,1500,1040,.84,"mayaw",mood="smile",look=(-.5,0),t=t)
# ------------------------------------------------------------------------------------------------ j
@shot("j0")
def _(c,t,d): room3(c,t,"new","dawn"); crib(c,1330,1010,1.15); preg0(c,760,1040,.88,t); T(c,"",0,0); chap(t,d,9,"FULL",LUCK2)
def preg0(c,x,y,s,t): person(c,"mayap",x,y,s,pose="hold_baby",mood="smile",look=(.2,.6),t=t)
@shot("j0",1)
def _(c,t,d): j=5*math.sin(t*30); grad(c,hexc("1A2346"),hexc("33406E"),0,H); glowc(c,960,520,700,hexc("FFE1A0"),.35); ellipse(c,960,900,430,300,hexc("9FD8FF"),INK,13); P.swaddled_face(c,960+j,520,250,asleep=False); c.new_path(); c.arc(960+j,655,70,0,TAU); fillstroke(c,hexc("7A2E3A"),10); ellipse(c,960+j,690,38,20,hexc("F27A8A")); rrect(c,1420,120,360,150,20); fillstroke(c,hexc("1A2140"),9); T(c,"04:00",1600,230,120,LUCK2,**BN); [line(c,960+math.cos(a)*(390+20*math.sin(t*12)),520+math.sin(a)*330,960+math.cos(a)*470,520+math.sin(a)*400,WHITE,13) for a in(-2.6,-2.2,-.95,-.55)]
@shot("j1")
def _(c,t,d): yard(c,t,"day"); casa(c,t,1080,880,1.06,night=False,gut=.22); ladder(c,720,1000,230,140); person(c,"dan",720,800,.62,mood="smile",look=(.2,-.5),t=t,pose="hold"); [circle(c,720+q*52,800-(1150-485)*.62,20,SKIN["dan"],INK,6) for q in(-1,1)]; person(c,"frank",380,1050,.80,mood="worried",look=(.5,-.7),t=t)
@shot("j1",1)
def _(c,t,d): yard(c,t,"day"); casa(c,t,900,880,1.06,night=False,gut=0); ladder(c,1230,1000,230,136); person(c,"frank",1230,790,.58,mood="smile",look=(-.5,-.4),t=t,pose="hold"); [circle(c,1230+q*50,790-(1110-485)*.58,18,SKIN["frank"],INK,6) for q in(-1,1)]; holder(c,"dan",1590,1056,.84,1298,t,"flat",(-.35,-.8)); [line(c,820+i*70,196+4*math.sin(t*3+i),846+i*70,170,LUCK2,10) for i in range(4)]
def slippers(c,t,lift=0.):
    c.rectangle(0,0,W,H); rgba(c,hexc("8FB0B8")); c.fill(); [ (rrect(c,q,-20,120,860,4),fillstroke(c,hexc("F3EBDD"),14)) for q in(330,1470)]; c.rectangle(0,820,W,260); rgba(c,hexc("B98A5A")); c.fill(); line(c,0,820,W,820,INK,12); [line(c,0,900+i*80,W,900+i*80,hexc("96693E"),6) for i in range(3)]
    for q in(-1,1):
        c.save(); c.translate(960+q*170,930-lift); rrect(c,-82,-700,164,640,40); fillstroke(c,hexc("4A5468"),14); rrect(c,-56,-90,112,60,20); fillstroke(c,hexc("F3EBDD"),10); c.new_path(); c.move_to(-104,-46); c.curve_to(-104,-100,104,-100,104,-46); c.line_to(104,2); c.line_to(-104,2); c.close_path(); fillstroke(c,hexc("8E4A5A"),14); rrect(c,-112,-6,224,28,12); fillstroke(c,hexc("F3EBDD"),10); c.restore()
@shot("j2")
def _(c,t,d): slippers(c,t)
@shot("j2",1)
def _(c,t,d): measured(c,t,"frank",860,1030,.80,mood="flat",look=(.5,0)); preg0(c,1330,1040,.84,t)
@shot("j3")
def _(c,t,d): grad(c,YEL,hexc("E0B04A"),0,H); face(c,"mayap",t,"smile",(-.6,.1),y=1420,s=1.2,talk=True)
@shot("j4")
def _(c,t,d): k=16*e(t,.1,.6); grad(c,hexc("F3EBDD"),hexc("D9CBB0"),0,H); rrect(c,660,-20,600,1140,4); fillstroke(c,hexc("8FB0B8"),14); face(c,"frank",t,"flat",(.5,-.1),y=1500-k,s=1.2,talk=True); book(c,960,1500-k-(1110+4)*1.2,1.2)
@shot("j5")
def _(c,t,d): u=clamp((t-.2)/(d*.6)); marks(c,t,9,extra=(("FRANK, 71",112,2),),upto=u); T(c,"",0,0)
@shot("j5",1)
def _(c,t,d): marks(c,t,9,extra=(("FRANK, 71",112,2),)); k=e(t,.2,.7); line(c,640,112,640,26,CORAL,14); [line(c,615,y,665,y,CORAL,14) for y in(26,112)]; rrect(c,120,90,360,130,22); fillstroke(c,CORAL,10); T(c,"- 2 INCHES",300,182,82,WHITE,**BN)
@shot("j6")
def _(c,t,d): yard(c,t,"night"); lamp(c,1290,880,620); [tree(c,x,880,.8,"leaf",t) for x in(240,1700)]; c.save(); c.translate(900,1010); u=(t*.25)%1; c.restore(); X=300+t*70; c.save(); c.translate(X,1010); [ (line(c,q,-30,q+6*math.sin(t*9+q),0,INK,9)) for q in(-34,-18,22,38)]; ellipse(c,0,-52,60,28,hexc("3A3550"),INK,8); circle(c,62,-78,26,hexc("3A3550"),INK,8); [ (c.new_path(),c.move_to(62+q*16-9,-96),c.line_to(62+q*18,-122),c.line_to(62+q*16+9,-96),c.close_path(),fillstroke(c,hexc("3A3550"),6)) for q in(-1,1)]; K.line(c,[(-56-i*9,-60-i*11-8*math.sin(t*4+i*.4)) for i in range(7)],15,INK); circle(c,70,-80,4,LUCK2); c.restore()
@shot("j7")
def _(c,t,d): front(c,t,"day","blos",.95,s=1.04,sil=()); [circle(c,(i*157+t*50)%W,(i*83+t*70)%860,8,hexc("F3B6C6")) for i in range(16)]
@shot("j7",1)
def _(c,t,d):
    grad(c,hexc("8FD0F5"),hexc("E4F5FB"),0,H); c.rectangle(0,520,1300,H); rgba(c,hexc("C9775A")); c.fill(); line(c,1300,520,1300,H,INK,14); [line(c,0,640+i*120,1296,640+i*120,hexc("A85E44"),6) for i in range(4)]; c.new_path(); c.move_to(-20,250); c.line_to(1100,250); c.line_to(1480,500); c.line_to(-20,500); c.close_path(); fillstroke(c,hexc("5B4A5E"),14); rrect(c,-60,500,1560,66,28); fillstroke(c,hexc("DDE3EA"),13); b=-8*abs(math.sin(t*4)); c.save(); c.translate(760,498+b); ellipse(c,0,-60,74,54,hexc("5B8DEF"),INK,11); circle(c,62,-116,40,hexc("5B8DEF"),INK,11); c.new_path(); c.move_to(98,-124); c.line_to(142,-110); c.line_to(98,-96); c.close_path(); fillstroke(c,LUCK2,8); circle(c,74,-122,7,INK); ellipse(c,-14,-58,40,28,hexc("3E6BC8"),INK,7); c.restore()
@shot("j8")
def _(c,t,d): front(c,t,"night","blos",.95,wins=(1,1,1,1),s=1.08,sil=((0,-24,6),(0,26,5),(1,0,8),(2,0,5)),x=980); glowc(c,980,520,900,AMB2,.18)
@shot("end")
def _(c,t,d):
    grad(c,hexc("22304E"),hexc("14213D"),0,H); T(c,"WATCH THIS ONE NEXT",960,190,110,WHITE,face="Bebas Neue",bold=False); rrect(c,560,560,800,450,20); fillstroke(c,hexc("1B2338"),8); T(c,"SUBSCRIBE",300,850,64,LUCK2); circle(c,300,640,130,hexc("1B2338"),INK,8); b=10*math.sin(t*4); K.line(c,[(960,260+b),(960,470+b)],26,LUCK2); K.line(c,[(890,400+b),(960,480+b),(1030,400+b)],26,LUCK2)
@shot("j4",1)
def _(c,t,d): u=e(t,.15,.6); slippers(c,t,64*u+3*math.sin(t*12)*u); [ (line(c,960+q*170-70,960,960+q*170-70,960-46*u,CORAL,12),line(c,960+q*170+70,960,960+q*170+70,960-46*u,CORAL,12)) for q in(-1,1)] if u>.3 else None
@shot("f1",1)
def _(c,t,d): box(c,t); rrect(c,620,470,560,390,6); fillstroke(c,hexc("DDE2E9"),12); rrect(c,640,440,520,50,8); fillstroke(c,hexc("3A4055"),10); [circle(c,780+q*230,440,40,hexc("5A6075"),INK,8) for q in(0,1)]; rrect(c,880,800,120,60,8); c.save(); c.translate(960,440); rrect(c,-46,-90,92,90,14); fillstroke(c,CORAL,10); [ (c.new_path(),c.move_to(0,-86),c.curve_to(q*30,-150,q*80,-170,q*110,-230),c.curve_to(q*40,-210,q*4,-160,0,-86),fillstroke(c,hexc("5E9E5A"),8)) for q in(-1,-.3,.5,1.1)]; c.restore(); rrect(c,1070,330,150,54,8); fillstroke(c,WHITE,7); T(c,"PLASTIC",1145,372,46,NAV,**BN)
@shot("f5",1)
def _(c,t,d): grad(c,hexc("C9D1DC"),hexc("98A2B2"),0,H); face(c,"frankj",t,"sad",(-.2,.6),y=1470,s=1.2)
@shot("g7",1)
def _(c,t,d): front(c,t,"night","bare",.95,snow=1,wins=(0,0,.45,0),gut=.8,blue=True,s=1.0,x=1060); ladder(c,760,985,250,120); person(c,"frankw",760,640,.40,mood="worried",look=(.2,-.5),t=t,pose="hold"); [circle(c,760+q*34,640-(1110-485)*.40,12,SKIN["frankw"],INK,5) for q in(-1,1)]
@shot("g13",1)
def _(c,t,d): grad(c,hexc("141C3E"),hexc("2B3A66"),0,H); face(c,"frankw",t,"flat" if t<d*.5 else "smile",(-.2,.7),y=1480,s=1.22); snowwin(c,t,50)
@shot("c5b")
def _(c,t,d): c.rectangle(0,0,W,H); rgba(c,hexc("8E8AA8")); c.fill(); rrect(c,560,-30,800,1160,4); fillstroke(c,hexc("F3EBDD"),14); rrect(c,660,90,600,900,8); fillstroke(c,hexc("DDD3C2"),10); circle(c,1290,620,40,LUCK2,INK,11); u=.5+.5*math.sin(t*1.1); strokehand(c,860,520+14*u,1.6,SKIN["frank"],hexc("A8483C"),-.35)
@shot("c5b",1)
def _(c,t,d): grad(c,hexc("9894B2"),hexc("5E5A80"),0,H); face(c,"frank",t,"sad",(-.3,.4),y=1470,s=1.22)
@shot("g4b")
def _(c,t,d): kitchen(c,t,night=True); c.rectangle(0,0,W,H); c.set_source_rgba(.08,.08,.22,.42); c.fill(); table(c,700,hexc("A9744A")); mug(c,520,860,1.9,hexc("7E8F5A"),True,t); u=ease_out(clamp(t/.5)); c.save(); c.translate(1120+500*(1-u),880); c.rotate(-.10+.5*(1-u)); rrect(c,-250,-140,500,270,12); fillstroke(c,WHITE,11); T(c,"CASH FOR HOUSES",0,-30,72,NAV,**BN); T(c,"ANY CONDITION",0,56,58,CORAL,**BN); c.restore()
@shot("h1b")
def _(c,t,d): kitchen(c,t,night=True); glowc(c,960,330,900,WARM,.45); b=lambda q: 8*abs(math.sin(t*9+q)); seated(c,"danw",520,800-b(0),.70,mood="smile",look=(.4,-.1),t=t,talk=True); seated(c,"frank",960,800-b(1),.70,mood="smile",look=(-.2,-.1),t=t,talk=True); seated(c,"mayaw",1400,800-b(2),.70,mood="smile",look=(-.4,-.1),t=t,talk=True); bigtable(c,960,770,1560); [ (c.new_path(),c.arc(960,430,260+((t*320+i*230)%920),0,TAU),outline(c,9,.45*(1-((t*320+i*230)%920)/920),LUCK2),c.stroke()) for i in range(4)]
@shot("h1b",1)
def _(c,t,d): j=5*math.sin(t*34)*(1-clamp(t/d)); c.rectangle(0,0,W,H); rgba(c,hexc("D9C7A0")); c.fill(); [line(c,i*160,0,i*160,H,hexc("CDB98E"),40) for i in range(13)]; c.save(); c.translate(j,0); pict(c,560,230,800,560); c.restore(); [circle(c,520+i*110,(820+i*37+t*160)%1080,8,hexc("F3EBDD")) for i in range(9)]
@shot("i1b")
def _(c,t,d): living(c,t,night=False,tv=False); frankchair(c,t,"smile",960,960,1.0,(.2,0)); rrect(c,1560,120,230,110,18); fillstroke(c,hexc("4F7CAC"),9); T(c,"62°",1675,206,96,WHITE,**BN); [K.line(c,[(300+i*120+14*math.sin(t*3+i+q*.6),900-q*30) for q in range(6)],9,hexc("BFE4FA"),.8) for i in range(3)]
@shot("i1b",1)
def _(c,t,d): j=4*math.sin(t*38); room3(c,t,"yellow","grey"); preg(c,960+j,1040,.88,"mayaw",mood="worried",look=(-.3,0),t=t); y=1040-(1080-250)*.88; rrect(c,870+j,y-36,180,76,34); fillstroke(c,hexc("4F7CAC"),10); rrect(c,1000+j,y+10,56,190,22); fillstroke(c,hexc("4F7CAC"),10); c.new_path(); y2=1040-(1080+8)*.88; c.move_to(866+j,y2+86); c.curve_to(870+j,y2-40,1050+j,y2-40,1054+j,y2+86); c.close_path(); fillstroke(c,hexc("4F7CAC"),10); circle(c,960+j,y2-18,28,WHITE,INK,9)
@shot("j6b")
def _(c,t,d):
    c.rectangle(0,0,W,H); rgba(c,mix(hexc("C9775A"),hexc("1A2140"),.45)); c.fill(); [line(c,0,90+i*150,W,90+i*150,mix(mix(hexc("C9775A"),hexc("1A2140"),.45),INK,.18),7) for i in range(7)]; glowc(c,960,520,900,hexc("FFDF96"),.35); rrect(c,410,170,1100,720,8); fillstroke(c,hexc("A9AEC0"),18); c.save(); c.rectangle(440,200,1040,660); c.clip(); c.rectangle(0,0,W,H); rgba(c,hexc("F6DDA6")); c.fill(); [seated(c,k,x,800,.62,mood="smile",look=(l,.2),t=t+x,talk=int(t*1.4)%3==i) for i,(k,x,l) in enumerate((("dan",620,.4),("frank",960,-.2),("mayap",1300,-.4)))]; c.rectangle(400,770,1140,120); rgba(c,hexc("A9744A")); c.fill(); line(c,400,770,1540,770,INK,10); [ellipse(c,x,764,80,18,WHITE,INK,8) for x in(620,960,1300)]; c.restore(); line(c,960,200,960,860,hexc("A9AEC0"),20); rrect(c,380,880,1160,56,8); fillstroke(c,hexc("A9AEC0"),14)
