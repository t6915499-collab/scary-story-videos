"""Drawing helpers. Canvas is BW x BH (a bit larger than the 1080x1920 frame, so the camera can move)."""
import math,random,numpy as np,cv2,cairocffi as C
W,H,F=1080,1920,30;BW,BH=1188,2112
def surf(w=BW,h=BH,f=C.FORMAT_RGB24):
    s=C.ImageSurface(f,w,h);return s,C.Context(s)
def arr(s):return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4).copy()
def lin(c,x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for p,r in st:g.add_color_stop_rgb(p,*r)
    c.set_source(g)
def rad(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.4,*col,a*.35);g.add_color_stop_rgba(1,*col,0)
    c.set_source(g);c.rectangle(x-r,y-r,2*r,2*r);c.fill()
def poly(c,p):
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path()
def bgr(s):
    """cairo surface -> BGR picture, what scenes() must return"""
    return cv2.cvtColor(arr(s),cv2.COLOR_BGRA2BGR)
MX,MY=np.meshgrid(np.arange(BW,dtype=np.float32),np.arange(BH,dtype=np.float32))
