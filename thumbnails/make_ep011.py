"""Miniaturile ep. 011: A „HE HAS 3. THEY HAVE 0.”, B „SAME DOOR.” (casa tăiată de ușă). python3 thumbnails/make_ep011.py"""
import sys,os,cairo; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","graphics","motion")); sys.path.insert(0,'.')
from home import *
import engine
def out(n,fn):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080); c=cairo.Context(s); fn(c); s.write_to_png("/tmp/th.png"); d=os.path.abspath("../../thumbnails/ep011"); os.makedirs(d,exist_ok=True); os.system(f"ffmpeg -v error -y -i /tmp/th.png -vf scale=1280:720:flags=lanczos -q:v 2 {d}/{n}.jpg")
def words(c,s,x,y,size,col=WHITE,al="left"):
    c.select_font_face("Anton" if False else "Bebas Neue"); c.set_font_size(size); e=c.text_extents(s); X=x if al=="left" else x-e.width/2 if al=="center" else x-e.width; c.move_to(X,y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(.04,.04,.10); c.set_line_width(size*.17); c.stroke_preserve(); c.set_source_rgb(*col[:3]); c.fill()
def A(c):
    grad(c,hexc("0A1030"),hexc("24346A"),0,H); c.rectangle(0,0,960,H); rgba(c,hexc("7A4A2E")); c.fill(); glowc(c,520,420,900,hexc("FFC56B"),.75); glowc(c,1450,300,700,hexc("8FB4FF"),.18)
    person(c,"frank",470,1960,1.55,mood="sad",look=(.55,.05),t=.2); snowwin(c,.5,50,980,W)
    person(c,"danw",1690,1760,1.22,mood="sad",look=(-.6,-.2),t=.2); person(c,"mayaw",1290,1740,1.26,mood="worried",look=(-.5,-.25),t=.2)
    rrect(c,925,-30,74,1150,4); fillstroke(c,hexc("3E7C74"),16)
    words(c,"3 ROOMS",470,985,290,LUCK2,"center"); words(c,"0 ROOMS",1440,985,290,WHITE,"center")
def B(c):
    yard(c,.2,"night",1); casa(c,.2,1330,880,1.16,wins=(0,0,1,0),snow=1,sil=((2,0,0),),bed3=mix(hexc("22305A"),YEL,.25)); snowwin(c,.4,60); person(c,"danw",300,1660,1.10,mood="worried",look=(.6,-.3),t=.2); person(c,"mayaw",690,1640,1.12,mood="sad",look=(.6,-.3),t=.2); None
out("A_rooms",A); out("B_house",B)
