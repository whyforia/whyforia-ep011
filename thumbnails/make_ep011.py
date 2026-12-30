"""Miniaturile ep. 011: A „DON'T MOVE.” (trenul), B „411 DAYS” cu numărătoarea. python3 thumbnails/make_ep011.py"""
import sys,os,cairo; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","graphics","motion")); sys.path.insert(0,'.')
from touch import *
import engine
def out(n,fn):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080); c=cairo.Context(s); fn(c); s.write_to_png("/tmp/th.png"); d=os.path.abspath("../../thumbnails/ep011"); os.makedirs(d,exist_ok=True); os.system(f"ffmpeg -v error -y -i /tmp/th.png -vf scale=1280:720:flags=lanczos -q:v 2 {d}/{n}.jpg")
def words(c,s,x,y,size,col=WHITE,al="left"):
    c.select_font_face("Anton" if False else "Bebas Neue"); c.set_font_size(size); e=c.text_extents(s); X=x if al=="left" else x-e.width/2 if al=="center" else x-e.width; c.move_to(X,y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(.04,.04,.10); c.set_line_width(size*.17); c.stroke_preserve(); c.set_source_rgb(*col[:3]); c.fill()
def A(c):
    grad(c,hexc("0A1030"),hexc("24346A"),0,H)
    rrect(c,-60,60,1100,560,60); fillstroke(c,hexc("0B1330"),14); [circle(c,80+i*150,180+((i*97)%330),12+(i%3)*8,hexc("FFDFA0"),None,a=.7) for i in range(6)]
    glowc(c,1330,430,900,AMB2,.50); ruthlean(c,.2,1,x=1060,y=1365,s=1.62,dm="oh",dl=(-.55,.25),bag=False,gap=262); feet=1375+P.CAST["danj"]["h"]*.30*1.62; tears_(c,1060+262*1.62/.66,1365+(.30-1)*P.CAST["danj"]["h"]*1.62+275*1.62,1.62,.7)
    words(c,"DON'T",70,560,430); words(c,"MOVE.",70,960,430,LUCK2)
def B(c):
    grad(c,hexc("0A1030"),hexc("3A2A5E"),0,H); glowc(c,1380,520,900,AMB2,.45); person(c,"danj",1400,1760,1.40,mood="sad",look=(-.3,.25),t=.2); tears_(c,1400,1760+(-P.CAST["danj"]["h"]+145)*1.40,1.40,.8); words(c,"LAST HUG:",80,270,230); words(c,"411",70,700,470,LUCK2); words(c,"DAYS AGO",80,960,230)
out("A_dont_move",A); out("B_411",B)
