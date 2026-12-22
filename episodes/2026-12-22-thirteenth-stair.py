"""The Thirteenth Stair (first episode, also the worked example)."""
from draw import *
# (scene number, narration line, pause after it in seconds, speed)
LINES=[(0,"My grandmother counted the stairs out loud, every night.",.25,.92),(0,"Thirteen.",.3,.85),(0,"Always thirteen.",.55,.85),
(1,"After her funeral, I moved into her house.",.5,.92),
(2,"The first night, I counted them myself.",.3,.92),(2,"Twelve.",.5,.85),(2,"I counted again in the morning.",.25,.92),(2,"Still twelve.",.6,.85),
(3,"Then I found her diary. Every page said the same thing.",.45,.92),
(3,"Thirteen tonight. It's on the stairs again.",.35,.84),(3,"Never step on the warm one.",.8,.82),
(4,"I went up to bed barefoot, in the dark, counting.",.5,.9),(4,"Ten.",.65,.85),(4,"Eleven.",.65,.85),(4,"Twelve.",1.3,.85),
(5,"Thirteen.",1.1,.75),(5,"It was warm.",.8,.8),(5,"And it was breathing.",3.0,.78)]
# (sound, line index, 'a' = line start / 'b' = line end, offset in seconds)
CUES=[('thud',12,'a',-.12),('thud',13,'a',-.12),('thud',14,'a',-.12),('heartbeat',14,'b',0),('thud',15,'a',-.12),('breath',16,'a',-.6),('sting',17,'b',.9)]
ZOOM=[(.91,1),(.91,.98),(1,.92),(.91,1.07),(.91,1.01),(.92,1.05)]   # camera scale at the start and end of each scene, never below .91
random.seed(4)
def step(i,n):   # geometry: centre x, half width, y of tread front edge
    p=1-(1-i/n)**1.25; return BW/2, 470-300*p, 1950-1180*p
def stairs(n,wall,wood,glow,ga):
    s,c=surf();lin(c,0,0,0,BH,(0,[v*.35 for v in wall]),(.45,wall),(1,[v*.4 for v in wall]));c.paint()
    for x in range(0,BW,66):          # wallpaper stripes
        c.set_source_rgba(0,0,0,.13);c.rectangle(x,0,30,BH);c.fill()
    cx,hw,ty=step(n,n)
    rad(c,cx,ty-170,620,glow,ga)
    c.set_source_rgb(.02,.02,.03);c.rectangle(cx-112,ty-350,224,350);c.fill()     # door frame
    lin(c,0,ty-335,0,ty,(0,[v*.5 for v in glow]),(1,glow));c.rectangle(cx-96,ty-335,192,335);c.fill()
    c.set_source_rgb(.09,.07,.07);c.rectangle(cx-96,ty-335,150,335);c.fill()      # door ajar
    c.set_source_rgb(.5,.4,.2);c.arc(cx+38,ty-160,7,0,7);c.fill()
    for i in range(n,0,-1):
        x,h,y=step(i,n);x0,h0,y0=step(i-1,n);k=.55+.45*i/n
        lin(c,0,y,0,y0,(0,[v*.16*k for v in wood]),(1,[v*.42*k for v in wood]));poly(c,[(x-h,y),(x+h,y),(x0+h0,y0),(x0-h0,y0)]);c.fill()
        th=10+18*(1-i/n)
        lin(c,x-h,0,x+h,0,(0,[v*.45*k for v in wood]),(.5,[v*k for v in wood]),(1,[v*.45*k for v in wood]))
        c.rectangle(x-h-8,y-th/2,2*h+16,th);c.fill()
        c.set_source_rgba(.35,.05,.06,.75);poly(c,[(x-h*.42,y-th/2),(x+h*.42,y-th/2),(x0+h0*.42,y0-6),(x0-h0*.42,y0-6)]);c.fill() # runner
        c.set_source_rgba(.75,.2,.2,.3);c.rectangle(x-h*.42,y-th/2,h*.84,th*.6);c.fill()
    for sd in(-1,1):                  # banisters
        for i in range(n+1):
            x,h,y=step(i,n);q=230-120*i/n;c.set_source_rgb(.035,.028,.03);c.set_line_width(17-9*i/n)
            c.move_to(x+sd*(h+12),y);c.line_to(x+sd*(h+12),y-q);c.stroke()
        c.set_line_width(26);c.set_source_rgb(.05,.038,.036)
        for i in range(n+1):
            x,h,y=step(i,n);c.line_to(x+sd*(h+12),y-(230-120*i/n))
        c.stroke()
    return s,c
def grandma():
    s,c=stairs(13,[.17,.15,.2],[.55,.38,.24],[.95,.6,.25],.55)
    x,h,y=step(8,13);rad(c,x+75,y-230,520,[1,.65,.25],.6)
    c.set_source_rgb(.025,.02,.03)
    c.move_to(x-105,y+4);c.curve_to(x-75,y-120,x-85,y-200,x-48,y-262);c.line_to(x+38,y-262);c.curve_to(x+70,y-190,x+72,y-110,x+100,y+4);c.close_path();c.fill()
    c.arc(x-6,y-300,43,0,7);c.fill();c.arc(x-12,y-352,23,0,7);c.fill()
    c.set_line_width(24);c.set_line_cap(1);c.move_to(x+34,y-235);c.line_to(x+82,y-170);c.line_to(x+98,y-215);c.stroke()
    c.set_source_rgb(.85,.8,.68);c.rectangle(x+91,y-268,14,50);c.fill()
    rad(c,x+98,y-285,70,[1,.8,.4],1);c.set_source_rgb(1,.93,.7);c.save();c.translate(x+98,y-286);c.scale(.45,1);c.arc(0,0,17,0,7);c.restore();c.fill()
    return arr(s)
def house():
    s,c=surf();lin(c,0,0,0,BH,(0,[.02,.03,.07]),(.6,[.1,.14,.22]),(1,[.03,.04,.06]));c.paint()
    for _ in range(130):
        c.set_source_rgba(.9,.95,1,random.uniform(.15,.7));c.arc(random.random()*BW,random.random()*900,random.uniform(.8,2.4),0,7);c.fill()
    rad(c,850,400,560,[.7,.8,1],.5);c.set_source_rgb(.9,.92,.88);c.arc(850,400,92,0,7);c.fill()
    for x,y,r in((825,375,17),(880,420,24),(850,450,10)):c.set_source_rgba(.6,.64,.66,.5);c.arc(x,y,r,0,7);c.fill()
    c.set_source_rgb(.022,.028,.042);c.move_to(0,1530);c.curve_to(300,1430,850,1430,BW,1540);c.line_to(BW,BH);c.line_to(0,BH);c.fill()
    c.set_source_rgb(.045,.05,.075);c.rectangle(330,960,520,520);c.fill();poly(c,[(280,970),(590,660),(900,970)]);c.fill();c.rectangle(700,670,60,170);c.fill()
    c.set_source_rgb(.03,.034,.05);c.rectangle(230,1190,150,290);c.fill();poly(c,[(205,1195),(300,1090),(400,1195)]);c.fill()
    for x,y,on in((410,1040,0),(680,1040,0),(545,800,1),(410,1260,0),(680,1260,0)):
        w=90;h=130
        if on:rad(c,x+45,y+60,330,[1,.6,.2],.75)
        c.set_source_rgb(*([1,.7,.3] if on else [.1,.13,.19]));c.rectangle(x,y,w,h);c.fill()
        if on:
            c.set_source_rgb(.04,.02,.02);c.arc(x+45,y+62,17,0,7);c.fill();poly(c,[(x+20,y+130),(x+30,y+82),(x+60,y+82),(x+70,y+130)]);c.fill()
        c.set_source_rgb(.02,.02,.03);c.set_line_width(7);c.rectangle(x,y,w,h);c.move_to(x+45,y);c.line_to(x+45,y+h);c.move_to(x,y+65);c.line_to(x+w,y+65);c.stroke()
    c.set_source_rgb(.02,.02,.028);c.rectangle(545,1310,95,170);c.fill()
    lin(c,0,1480,0,2112,(0,[.1,.12,.16]),(1,[.05,.06,.08]));c.move_to(550,1478);c.curve_to(560,1650,330,1780,280,BH);c.line_to(760,BH);c.curve_to(700,1800,650,1620,636,1478);c.fill()
    def br(x,y,a,l,w):
        if w<1.3:return
        x2,y2=x+l*math.cos(a),y+l*math.sin(a);c.set_source_rgb(.012,.014,.022);c.set_line_width(w);c.set_line_cap(1);c.move_to(x,y);c.line_to(x2,y2);c.stroke()
        for d in(-1,1):br(x2,y2,a+d*random.uniform(.2,.6),l*random.uniform(.66,.84),w*.66)
    br(95,1640,-1.5,300,52);br(1110,1660,-1.65,250,44)
    return arr(s)
def diary():
    s,c=surf();lin(c,0,0,0,BH,(0,[.07,.04,.03]),(.5,[.17,.1,.065]),(1,[.05,.03,.025]));c.paint()
    for i in range(70):
        y=random.random()*BH;c.set_source_rgba(0,0,0,.2);c.set_line_width(random.uniform(1,4));c.move_to(0,y);c.curve_to(400,y+20,800,y-20,BW,y+8);c.stroke()
    c.translate(594,900);c.rotate(-.045)
    c.set_source_rgba(0,0,0,.5);c.rectangle(-420,-610,880,1260);c.fill()
    c.set_source_rgb(.2,.05,.05);c.rectangle(-440,-630,880,1250);c.fill()
    lin(c,-410,0,410,0,(0,[.5,.43,.32]),(.12,[.8,.73,.58]),(1,[.7,.61,.45]));c.rectangle(-410,-605,820,1200);c.fill()
    c.set_line_width(2)
    for i in range(15):c.set_source_rgba(.25,.3,.45,.3);c.move_to(-390,-470+i*74);c.line_to(390,-470+i*74);c.stroke()
    c.select_font_face('Lora',C.FONT_SLANT_ITALIC,0)
    for i,(t,z) in enumerate([("March 3.  Thirteen.",56),("March 4.  Thirteen.",56),("March 5.  Thirteen.",56),("March 6.  Thirteen.",56),("March 7.  Thirteen tonight.",56),("It's on the stairs again.",60)]):
        c.set_source_rgba(.1,.07,.12,.9);c.set_font_size(z);c.move_to(-350,-484+i*74*1);c.show_text(t)
    c.set_source_rgb(.45,.03,.03);c.set_font_size(82);c.move_to(-350,80);c.show_text("Never step on");c.move_to(-350,180);c.show_text("the warm one.")
    c.set_line_width(7)
    for k in(0,1):c.move_to(-345,205+k*14);c.curve_to(-100,190+k*16,40,220+k*8,205,200+k*12);c.stroke()
    return arr(s)
def close():
    s,c=surf();lin(c,0,0,0,BH,(0,[.03,.022,.025]),(1,[.05,.03,.03]));c.paint()
    for y,h,k in((240,200,.45),(620,560,1),(1560,560,.7)):
        lin(c,0,y,0,y+90,(0,[.44*k,.27*k,.18*k]),(1,[.27*k,.15*k,.1*k]));c.rectangle(0,y,BW,90);c.fill()
        lin(c,0,y+90,0,y+h+90,(0,[.02,.01,.012]),(.5,[.12*k,.065*k,.055*k]),(1,[.05,.03,.03]));c.rectangle(0,y+90,BW,h+290);c.fill()
    for i in range(60):
        y=random.choice([240,620,1560])+random.random()*85;x=random.random()*BW;c.set_source_rgba(0,0,0,.3);c.set_line_width(2);c.move_to(x,y);c.line_to(x+random.uniform(80,400),y+3);c.stroke()
    rad(c,594,980,620,[.6,.08,.05],.35)
    return arr(s)
def eyes(o):
    s,c=surf(520,170,C.FORMAT_ARGB32)
    for x in(120,400):
        rad(c,x,85,84,[1,.4,.1],.45*o);c.save();c.translate(x,85);c.scale(1,max(.02,.5*o));c.arc(0,0,50,0,7);c.restore();c.set_source_rgba(.95,.72,.3,1);c.fill()
        c.save();c.translate(x,85);c.scale(.22,max(.02,.47*o));c.arc(0,0,48,0,7);c.restore();c.set_source_rgb(.02,0,0);c.fill()
    return arr(s)
def scenes():
    return [bgr(s) if not isinstance(s,np.ndarray) else cv2.cvtColor(s,cv2.COLOR_BGRA2BGR) for s in
        (grandma(),house(),stairs(12,[.15,.18,.22],[.5,.38,.28],[.6,.72,.9],.45)[0],diary(),stairs(12,[.2,.16,.16],[.6,.42,.28],[.32,.12,.08],.3)[0],close())]
ly,lx=np.mgrid[0:BH//2,0:BW//2].astype(np.float32);LM=np.exp(-(((lx-BW/4)/230)**2+((ly-BH/4)/190)**2));LM=cv2.merge([(LM*245).astype(np.uint8)]*3);LM=cv2.resize(LM,(BW*1,BH*1))
SW=np.exp(-((MX-594)/420)**2-((MY-650)/170)**2).astype(np.float32)
def effect(s,g,t,b,T):
    """Optional motion. s scene, g seconds into the scene, t video time, b the picture, T line times. Return the picture."""
    if s==4:
        k=sum(np.clip((t-T["start"][n])/.35,0,1) for n in("Ten.","Eleven.","Twelve."));walk=np.clip((g)/3.6,0,1)*8
        y=step(min(12,1+walk+k),12)[2]-60;b=cv2.multiply(b,cv2.warpAffine(LM,np.float32([[1,0,6*math.sin(t*3)],[0,1,y-BH/2]]),(BW,BH),borderValue=(8,8,8)),scale=1/190*(.94+.06*math.sin(t*17)))
    if s==5:
        A=min(1,g/5)*46*(math.sin(g*2.1)*.5+.5);b=cv2.remap(b,MX,MY+SW*A,cv2.INTER_LINEAR)
        o=np.clip((t-T["start"]["And it was breathing."]-1.5)/.5,0,1)
        if o>0:
            if T["dur"]-1.35<t<T["dur"]-1.22:o=.05
            e=eyes(float(o));r=b[850:1020,334:854];b[850:1020,334:854]=cv2.add(cv2.multiply(r,cv2.merge([255-e[...,3]]*3),scale=1/255),e[...,:3])
    return b
