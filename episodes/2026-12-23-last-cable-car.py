"""The Last Cable Car: an empty cabin that weighs seventy kilos."""
from draw import *
LINES=[(0,"The last cable car always comes down empty.",.25,.92),(0,"So why does it weigh seventy kilos?",.6,.88),
(1,"I work nights, alone, at the bottom of the mountain.",.35,.92),(1,"At midnight, I bring the last cabin down. Nobody is up there.",.5,.92),
(2,"But every cabin has a scale.",.3,.92),(2,"And the display said seventy.",.6,.88),
(3,"I opened the doors. Nothing. Just cold air.",.6,.88),(3,"The next night, seventy again.",.35,.9),(3,"And wet, bare footprints, leading out.",.8,.85),
(4,"Tonight, the display said zero.",.4,.9),(4,"I actually laughed. It was gone.",.7,.9),
(5,"Then I stepped on the scale in the staff room.",.4,.9),(5,"I weigh sixty kilos.",.7,.86),(5,"It said one hundred and thirty.",1.0,.82),
(6,"I think it likes to be carried.",3.4,.78)]
CUES=[('creak',0,'a',.3),('thud',1,'b',0),('creak',3,'b',-.3),('thud',5,'a',.5),('creak',6,'a',-.2),('breath',6,'b',-.5),('thud',8,'a',-.1),
('heartbeat',11,'b',-.2),('thud',13,'b',-.6),('breath',14,'a',-.7),('sting',14,'b',.35)]
ZOOM=[(.92,1.02),(1.02,.92),(.92,1.03),(.92,1.0),(1.0,.92),(.92,1.04),(.92,1.06)]
SEED=23;DRONE=49
random.seed(23);R=random.uniform
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def stars(c,n,ym):
    for _ in range(n):c.set_source_rgba(.85,.95,1,R(.15,.75));c.arc(R(0,BW),R(0,ym),R(.8,2.6),0,7);c.fill()
def ridge(c,pts,rock,snow,cap):
    """mountain silhouette with snowy faces lit from the left"""
    poly(c,[(0,BH)]+pts+[(BW,BH)]);c.set_source_rgb(*rock);c.fill()
    for i in range(1,len(pts)-1):
        (x0,y0),(x,y),(x1,y1)=pts[i-1:i+2]
        if y<y0 and y<y1:
            k=cap;a=(x+(x0-x)*k,y+(y0-y)*k);b=(x+(x1-x)*k,y+(y1-y)*k)
            z=[(a[0]+(b[0]-a[0])*j/6,a[1]+(b[1]-a[1])*j/6+(55 if j%2 else -25)) for j in range(1,6)]
            poly(c,[(x,y),a]+z+[b]);c.set_source_rgb(*snow);c.fill()
            poly(c,[(x,y)]+[(x+12,y+90)]+z[2:]+[b]);c.set_source_rgba(0,.02,.08,.45);c.fill()
def pine(c,x,y,h,col):
    c.set_source_rgb(*col)
    for i in range(5):
        w=h*(.12+.075*i);t=y-h+h*.17*i;poly(c,[(x,t),(x-w,t+h*.3),(x+w,t+h*.3)]);c.fill()
def cabin(c,x,y,w,h,lit=True):
    """x = centre, y = roof"""
    c.set_source_rgb(.03,.035,.05);c.set_line_width(w*.05);c.move_to(x,y);c.line_to(x,y-h*.55);c.stroke();rr(c,x-w*.17,y-h*.62,w*.34,h*.1,9);c.fill()
    if lit:rad(c,x,y+h*.4,w*1.35,[1,.6,.22],.6)
    lin(c,x-w/2,0,x+w/2,0,(0,[.36,.06,.06]),(.5,[.62,.12,.1]),(1,[.24,.03,.05]));rr(c,x-w/2,y,w,h,w*.12);c.fill()
    c.set_source_rgb(.85,.9,.95);rr(c,x-w*.47,y-h*.035,w*.94,h*.07,h*.03);c.fill()
    lin(c,0,y+h*.14,0,y+h*.6,(0,[1,.83,.5]),(1,[.85,.48,.2]))
    for k in(-1,0,1):rr(c,x+k*w*.305-w*.135,y+h*.14,w*.27,h*.46,w*.03);c.fill()
    c.set_source_rgb(.38,.2,.12);c.rectangle(x-w*.43,y+h*.5,w*.86,h*.035);c.fill()      # empty bench seen through the glass
    for k in(-.75,0,.75):c.rectangle(x+k*w*.5-w*.012,y+h*.5,w*.024,h*.1);c.fill()
    c.set_source_rgba(1,.8,.6,.25);c.rectangle(x-w*.46,y+h*.7,w*.92,h*.025);c.fill()
SEG={'0':'abcdef','1':'bc','3':'abgcd','6':'afgedc','7':'abc'}
def digits(c,txt,cx,y,h,col,glow=True):
    w=h*.52;g=h*.24;W0=len(txt)*(w+g)-g;x=cx-W0/2;t=h*.1
    if glow:rad(c,cx,y+h/2,h*1.7,col,.4)
    def seg(x0,y0,x1,y1):
        c.set_line_width(t);c.set_line_cap(1);c.move_to(x0,y0);c.line_to(x1,y1);c.stroke()
    for ch in txt:
        P=dict(a=(x,y,x+w,y),g=(x,y+h/2,x+w,y+h/2),d=(x,y+h,x+w,y+h),f=(x,y,x,y+h/2),b=(x+w,y,x+w,y+h/2),e=(x,y+h/2,x,y+h),c=(x+w,y+h/2,x+w,y+h));s=t*.75
        for k,(a,b0,a1,b1) in P.items():
            c.set_source_rgb(*col) if k in SEG[ch] else c.set_source_rgba(*col,.05)
            if a==a1:seg(a,b0+s,a1,b1-s)
            else:seg(a+s,b0,a1-s,b1)
        x+=w+g
def valley():
    s,c=surf();lin(c,0,0,0,BH,(0,[.01,.04,.09]),(.5,[.06,.24,.32]),(1,[.05,.12,.18]));c.paint();stars(c,150,900)
    rad(c,250,330,520,[.5,.9,.95],.35)
    ridge(c,[(0,900),(170,640),(330,820),(560,430),(800,790),(960,610),(BW,860)],[.05,.13,.19],[.42,.62,.7],.5)
    ridge(c,[(0,1240),(240,1050),(430,1190),(700,1010),(940,1210),(BW,1060)],[.03,.08,.13],[.2,.35,.43],.45)
    c.set_source_rgb(.018,.045,.075);c.move_to(0,1500);c.curve_to(400,1380,800,1560,BW,1420);c.line_to(BW,BH);c.line_to(0,BH);c.fill()
    for i in range(34):x=R(-20,BW+20);pine(c,x,1560+R(-60,420),R(170,330),[.01,.028,.045])
    c.set_source_rgb(.01,.015,.025);c.set_line_width(9);c.move_to(-10,325);c.line_to(BW,675);c.stroke()
    cabin(c,600,740,440,400);return bgr(s)
def station():
    s,c=surf();lin(c,0,0,0,BH,(0,[.05,.02,.11]),(.55,[.24,.13,.33]),(1,[.12,.08,.2]));c.paint();stars(c,120,700)
    ridge(c,[(0,860),(200,560),(420,760),(800,200),(1080,680),(BW,600)],[.08,.05,.16],[.5,.42,.66],.45)
    c.set_source_rgb(.36,.32,.5);c.move_to(0,1290);c.curve_to(400,1240,800,1300,BW,1250);c.line_to(BW,BH);c.line_to(0,BH);c.fill()
    lin(c,0,1260,0,BH,(0,[.42,.37,.58]),(1,[.1,.07,.17]));c.move_to(0,1300);c.curve_to(400,1250,800,1310,BW,1260);c.line_to(BW,BH);c.line_to(0,BH);c.fill()
    for x,h in((60,420),(170,300),(1110,380)):pine(c,x,1310,h,[.03,.02,.07])
    c.set_source_rgb(.02,.015,.04);c.set_line_width(7)
    for d in(0,46):c.move_to(640,830+d);c.line_to(806+d*.3,215);c.stroke()
    c.set_line_width(20);c.move_to(735,560);c.line_to(735,1000);c.stroke();c.set_line_width(12);c.move_to(690,570);c.line_to(780,570);c.stroke()
    c.set_source_rgb(.1,.08,.15);c.rectangle(250,860,640,440);c.fill()                    # concrete station
    lin(c,250,0,890,0,(0,[.17,.14,.24]),(1,[.07,.05,.11]));c.rectangle(250,860,640,440);c.fill()
    poly(c,[(200,870),(330,760),(930,790),(940,870)]);c.set_source_rgb(.72,.68,.86);c.fill()
    c.set_source_rgb(.02,.015,.03);c.rectangle(610,940,240,360);c.fill()                  # dark cabin bay
    c.set_source_rgb(.3,.25,.4);c.set_line_width(12);c.arc(730,1010,58,0,7);c.stroke();c.set_line_width(5)
    for i in range(6):c.move_to(730,1010);c.line_to(730+56*math.cos(i*1.05),1010+56*math.sin(i*1.05));c.stroke()
    rad(c,420,1050,430,[1,.75,.3],.75);lin(c,0,950,0,1150,(0,[1,.86,.5]),(1,[.95,.6,.25]));c.rectangle(310,950,220,190);c.fill()
    c.set_source_rgb(.05,.025,.05);c.arc(425,1045,30,0,7);c.fill();rr(c,378,1078,94,80,30);c.fill();c.rectangle(392,1012,66,17);c.fill();c.rectangle(304,1138,232,14);c.fill()
    c.set_line_width(8);c.rectangle(310,950,220,190);c.stroke()
    return bgr(s)
def panel(txt,col,tint):
    s,c=surf();T=lambda k:[v*k for v in tint]
    lin(c,0,0,0,BH,(0,T(.25)),(.4,T(.7)),(1,T(.2)));c.paint()
    if txt=='70':                                   # close-up of the instrument wall
        lin(c,60,0,1128,0,(0,T(1.1)),(.5,T(1.7)),(1,T(.9)));rr(c,70,230,1048,1700,40);c.fill()
        for x,y in((120,280),(1068,280),(120,1880),(1068,1880)):c.set_source_rgb(*T(.4));c.arc(x,y,15,0,7);c.fill()
        c.set_source_rgb(*T(.35));rr(c,170,400,848,520,34);c.fill();c.set_source_rgb(.025,.012,.014);rr(c,200,430,788,460,22);c.fill();digits(c,txt,594,510,300,col)
        for i in range(3):                          # gauges
            x=300+i*294;c.set_source_rgb(*T(.35));c.arc(x,1110,112,0,7);c.fill();c.set_source_rgb(.78,.76,.66);c.arc(x,1110,96,0,7);c.fill();c.set_source_rgb(.1,.1,.1);c.set_line_width(5)
            for j in range(9):a=2.6+j*.51;c.move_to(x+74*math.cos(a),1110+74*math.sin(a));c.line_to(x+90*math.cos(a),1110+90*math.sin(a));c.stroke()
            a=(3.3,4.9,5.8)[i];c.set_source_rgb(.7,.08,.05);c.set_line_width(8);c.move_to(x,1110);c.line_to(x+70*math.cos(a),1110+70*math.sin(a));c.stroke();c.arc(x,1110,12,0,7);c.fill()
        for j in range(2):
            for i in range(5):
                x=250+i*172;y=1420+j*190;c.set_source_rgb(*T(.35));c.arc(x,y,50,0,7);c.fill();k=[(.6,.12,.1),(.65,.5,.12),(.12,.4,.22)][(i+j)%3];c.set_source_rgb(*k);c.arc(x,y,38,0,7);c.fill()
    else:                                           # wide view: window on the platform, small display on the desk
        c.set_source_rgb(.02,.03,.05);rr(c,110,190,968,640,16);c.fill();c.save();rr(c,130,210,928,600,10);c.clip()
        lin(c,0,210,0,810,(0,[.02,.05,.1]),(1,[.1,.17,.24]));c.paint();c.set_source_rgb(.5,.6,.68);c.rectangle(0,740,BW,90);c.fill();cabin(c,594,430,430,310);c.restore()
        c.set_source_rgb(*T(.3));c.set_line_width(20);rr(c,120,200,948,620,16);c.stroke();c.set_line_width(12);c.move_to(355,200);c.line_to(355,820);c.move_to(833,200);c.line_to(833,820);c.stroke()
        lin(c,0,1240,0,BH,(0,T(1.5)),(1,T(.4)));poly(c,[(60,1240),(1128,1240),(BW,BH),(0,BH)]);c.fill()
        c.set_source_rgb(*T(.3));rr(c,380,880,428,370,30);c.fill();c.set_source_rgb(.01,.02,.015);rr(c,405,905,378,300,18);c.fill();digits(c,txt,594,950,205,col)
        c.set_source_rgb(.75,.3,.15);rr(c,900,1100,110,140,14);c.fill();c.set_line_width(16);c.arc(1015,1165,34,-1.4,1.4);c.stroke()   # mug
        c.set_source_rgba(1,1,1,.13);c.set_line_width(12)
        for k in(925,965):c.move_to(k,1080);c.curve_to(k+40,1030,k-30,980,k+15,920);c.stroke()
    return bgr(s)
FP=[]
def doors():
    global FP
    s,c=surf();lin(c,0,0,0,BH,(0,[.05,.075,.09]),(.5,[.13,.2,.22]),(1,[.08,.12,.14]));c.paint()
    lin(c,130,0,1058,0,(0,[.3,.05,.05]),(.5,[.55,.11,.09]),(1,[.22,.03,.04]));rr(c,110,170,968,900,70);c.fill()
    c.save();c.rectangle(290,270,608,760);c.clip()
    lin(c,0,270,0,1030,(0,[.75,.82,.7]),(1,[.35,.45,.42]));c.paint()
    poly(c,[(380,340),(808,340),(808,850),(380,850)]);c.set_source_rgb(.5,.6,.55);c.fill()
    c.set_source_rgb(.03,.07,.12);rr(c,410,400,368,240,14);c.fill();c.set_source_rgba(.8,.95,1,.3)
    for _ in range(60):c.arc(R(415,773),R(405,635),R(1,4),0,7);c.fill()
    lin(c,0,850,0,1030,(0,[.24,.3,.3]),(1,[.36,.44,.43]));poly(c,[(380,850),(808,850),(898,1030),(290,1030)]);c.fill()
    c.set_source_rgb(.33,.17,.1);c.rectangle(395,730,398,34);c.fill();c.set_source_rgb(.14,.08,.05);c.rectangle(395,764,398,14);c.fill()
    for x in(430,745):c.rectangle(x,770,14,90);c.fill()
    c.set_source_rgb(.2,.22,.2);c.set_line_width(7);c.move_to(520,300);c.line_to(520,430);c.move_to(668,300);c.line_to(668,430);c.stroke()
    for x in(520,668):c.arc(x,462,30,0,7);c.stroke()
    rad(c,594,320,330,[1,1,.8],.5);c.restore()
    for x in(140,908):                                  # doors slid open
        c.set_source_rgb(.42,.07,.06);c.rectangle(x,270,140,760);c.fill();c.set_source_rgb(.05,.1,.15);rr(c,x+22,330,96,330,12);c.fill();c.set_source_rgba(1,1,1,.12);poly(c,[(x+30,640),(x+30,560),(x+110,400),(x+110,480)]);c.fill()
    c.set_source_rgb(.85,.65,.12);c.rectangle(110,1040,968,26);c.fill()
    lin(c,0,1066,0,BH,(0,[.4,.47,.49]),(1,[.1,.14,.16]));c.rectangle(0,1066,BW,BH);c.fill()   # platform
    c.set_source_rgba(0,0,0,.25);c.set_line_width(5)
    for k in range(-6,7):c.move_to(594+k*150,1066);c.line_to(594+k*330,BH);c.stroke()
    for y in(1130,1230,1380,1600,1880):c.move_to(0,y);c.line_to(BW,y);c.stroke()
    clean=bgr(s)
    for i,(x,y,k) in enumerate(((560,890,.55),(640,945,.68),(545,1010,.82),(665,1125,1.05),(515,1235,1.35),(700,1420,1.8),(470,1700,2.3))):
        sd=-1 if i%2==0 else 1;c.save();c.translate(x,y);c.scale(k*sd,k*.62);c.set_source_rgba(.01,.05,.08,.88)
        c.save();c.scale(.78,1);c.arc(0,-34,24,0,7);c.restore();c.fill()                       # heel at the back, toes forward (towards us)
        c.move_to(-17,-40);c.curve_to(-22,0,-34,20,-28,48);c.curve_to(-15,72,22,70,29,44);c.curve_to(30,15,12,0,17,-40);c.close_path();c.fill()
        for j,(tx,ty,tr) in enumerate(((-26,76,12),(-5,86,9),(11,82,8),(24,74,7),(34,62,6))):c.arc(tx,ty,tr,0,7);c.fill()
        c.set_source_rgba(.85,1,1,.5);c.set_line_width(4);c.move_to(-14,8);c.curve_to(-20,25,-20,35,-14,48);c.stroke();c.restore()
    FP=[clean,bgr(s)];return clean
def boots():
    s,c=surf();c.set_source_rgb(.2,.13,.07);c.paint();q=132
    for j in range(17):
        for i in range(10):
            k=.8+R(-.06,.06)+(.0 if (i+j)%2 else -.42);c.set_source_rgb(.62*k,.45*k,.25*k);c.rectangle(i*q-20,j*q-20,q-5,q-5);c.fill()
    rad(c,594,750,900,[1,.8,.4],.22)
    c.set_source_rgba(0,0,0,.45);rr(c,205,265,810,1010,60);c.fill();lin(c,180,240,1000,1240,(0,[.8,.8,.76]),(1,[.45,.46,.46]));rr(c,184,235,820,1010,60);c.fill()
    c.set_source_rgb(.16,.17,.18);rr(c,224,610,740,595,34);c.fill();c.set_source_rgba(1,1,1,.06);c.set_line_width(8)
    for y in range(640,1200,34):c.move_to(240,y);c.line_to(948,y);c.stroke()
    c.set_source_rgb(.02,.03,.03);rr(c,304,285,580,285,26);c.fill()
    for sd in(-1,1):                                     # boots and trouser legs from above, toes towards the display
        c.save();c.translate(594+sd*165,960);c.scale(sd,1);c.set_source_rgba(0,0,0,.45);rr(c,-88,-250,205,470,95);c.fill()
        lin(c,-100,0,100,0,(0,[.33,.17,.08]),(.5,[.52,.28,.13]),(1,[.25,.12,.06]));c.move_to(-86,200);c.curve_to(-105,0,-108,-250,-10,-262);c.curve_to(105,-255,112,-20,88,200);c.close_path();c.fill()
        c.set_source_rgb(.78,.66,.42);c.set_line_width(9)
        for y in(-120,-70,-20):c.move_to(-48,y);c.line_to(48,y+24);c.move_to(48,y);c.line_to(-48,y+24);c.stroke()
        lin(c,-120,0,120,0,(0,[.06,.09,.16]),(.5,[.15,.2,.32]),(1,[.05,.07,.13]));c.move_to(-112,50);c.curve_to(-60,10,60,10,112,50);c.line_to(190,BH-960);c.line_to(-130,BH-960);c.close_path();c.fill()
        c.restore()
    return bgr(s)
def num(v):
    s,c=surf(560,265);c.set_source_rgb(.02,.03,.03);c.paint();digits(c,v,280,55,155,[1,.25,.15] if v=='130' else [.4,.95,.75]);return bgr(s)
LAY={}
def window():
    s,c=surf();lin(c,0,0,0,BH,(0,[.015,.02,.035]),(.6,[.05,.07,.085]),(1,[.02,.025,.035]));c.paint()
    ridge(c,[(0,1000),(220,700),(420,900),(690,480),(960,880),(BW,720)],[.03,.045,.065],[.1,.14,.18],.4);stars(c,70,560);rad(c,594,820,800,[.4,.6,.6],.28)
    base=bgr(s)
    s,c=surf(f=C.FORMAT_ARGB32)                          # the thing: long pale head
    lin(c,640,300,960,700,(0,[.62,.68,.65]),(.6,[.42,.49,.48]),(1,[.2,.24,.25]))
    c.move_to(650,860);c.curve_to(600,640,620,330,770,318);c.curve_to(930,322,950,600,880,900);c.close_path();c.fill()
    for x in(712,832):
        c.save();c.translate(x,540);c.scale(.72,1.15);rad(c,0,0,95,[.02,.03,.04],1);c.set_source_rgb(.005,.005,.01);c.arc(0,0,44,0,7);c.fill();c.restore();c.set_source_rgb(.95,1,.95);c.arc(x-3,546,7,0,7);c.fill()
    c.set_source_rgba(.03,.03,.04,.95);c.set_line_width(9);c.set_line_cap(1);c.move_to(690,712);c.curve_to(735,722,810,722,868,704);c.stroke()
    c.set_source_rgba(.1,.13,.13,.4);c.set_line_width(4)
    for k in range(4):c.move_to(700+k*8,400+k*22);c.curve_to(750,385+k*22,800,385+k*22,850-k*8,400+k*22);c.stroke()
    LAY['head']=arr(s)
    s,c=surf(f=C.FORMAT_ARGB32)                          # the worker
    lin(c,250,0,940,0,(0,[.1,.13,.2]),(.5,[.17,.22,.32]),(1,[.07,.09,.15]))
    c.move_to(190,BH);c.curve_to(200,1200,215,1000,330,940);c.curve_to(420,900,480,890,510,840);c.line_to(678,840);c.curve_to(708,890,770,900,858,940);c.curve_to(973,1000,988,1200,998,BH);c.close_path();c.fill()
    c.set_source_rgb(.75,.62,.12);c.rectangle(232,1180,724,40);c.fill();c.set_source_rgb(.05,.06,.1);c.set_line_width(6);c.move_to(594,900);c.line_to(594,BH);c.stroke()
    c.set_source_rgb(.38,.1,.1);rr(c,482,830,224,95,42);c.fill()
    lin(c,480,0,710,0,(0,[.62,.45,.36]),(.6,[.5,.35,.28]),(1,[.27,.18,.16]));c.move_to(490,620);c.curve_to(480,760,520,868,594,872);c.curve_to(668,868,708,760,698,620);c.close_path();c.fill()
    for x in(545,643):
        c.save();c.translate(x,705);c.scale(1,.68);c.set_source_rgb(.92,.92,.88);c.arc(0,0,23,0,7);c.fill();c.restore();c.set_source_rgb(.04,.03,.03);c.arc(x+7,705,9.5,0,7);c.fill()   # looking towards its shoulder
        c.set_line_width(9);c.set_line_cap(1);c.set_source_rgb(.16,.09,.06);c.move_to(x-25,668);c.line_to(x+25,668);c.stroke()
    c.set_source_rgba(.2,.1,.08,.7);c.set_line_width(7);c.move_to(598,715);c.line_to(588,770);c.line_to(604,774);c.stroke();c.set_source_rgb(.2,.07,.07);c.save();c.translate(594,820);c.scale(1.5,.8);c.arc(0,0,13,0,7);c.fill();c.restore()
    c.set_source_rgb(.42,.11,.1);c.move_to(478,650);c.curve_to(470,500,540,470,594,468);c.curve_to(650,470,718,500,710,650);c.close_path();c.fill();c.set_source_rgb(.3,.07,.07);rr(c,470,598,248,58,24);c.fill();c.set_source_rgb(.8,.75,.7);c.arc(594,462,34,0,7);c.fill()
    LAY['man']=arr(s)
    s,c=surf(f=C.FORMAT_ARGB32)                          # long hands coming over both shoulders
    for sd in(-1,1):
        c.save();c.translate(594+sd*205,905);c.scale(sd,1);c.set_line_cap(1);c.set_line_join(1)
        for col,o in(((.12,.15,.16),12),((.66,.72,.67),0)):
            c.set_source_rgb(*col)
            c.save();c.scale(1,.75);c.arc(20,20,58+o/2,0,7);c.restore();c.fill()
            for x0,x1,x2,l,w in((-28,-62,-66,170,23),(2,-14,-22,232,24),(32,32,24,240,24),(60,78,68,190,22)):
                c.set_line_width(w+o);c.move_to(x0,20);c.line_to(x1,l*.5);c.line_to(x2,l);c.stroke()
        c.set_source_rgba(.2,.24,.24,.6);c.set_line_width(5)
        for x,y in((-62,85),(-14,116),(32,120),(78,95)):c.move_to(x-9,y);c.line_to(x+9,y+2);c.stroke()
        c.restore()
    LAY['hands']=arr(s)
    s,c=surf(f=C.FORMAT_ARGB32);c.set_source_rgb(.13,.1,.08);c.set_line_width(90);c.rectangle(60,150,1068,1500);c.stroke();c.set_source_rgb(.09,.07,.055);c.rectangle(0,1690,BW,500);c.fill()
    c.set_source_rgba(.7,.9,1,.05);poly(c,[(110,1000),(110,640),(560,190),(760,190)]);c.fill();c.set_source_rgba(.7,.9,1,.04);poly(c,[(110,1200),(110,1090),(1010,190),(1080,190)]);c.fill()
    LAY['frame']=arr(s);return base
def over(b,l,dy=0,o=1.,dx=0):
    if o<=0:return b
    if dy or dx:l=cv2.warpAffine(l,np.float32([[1,0,dx],[0,1,dy]]),(BW,BH))
    if o<1:l=cv2.convertScaleAbs(l,alpha=o)
    return cv2.add(cv2.multiply(b,cv2.merge([255-l[...,3]]*3),scale=1/255),l[...,:3])
N={}
def scenes():
    for v in('60','130','0'):N[v]=num(v)
    return [valley(),station(),panel('70',[1,.25,.12],[.12,.17,.13]),doors(),panel('0',[.35,1,.55],[.2,.14,.1]),boots(),window()]
SN=[(R(0,BW),R(0,BH),R(2,6.5),R(90,260),R(0,6)) for _ in range(150)]
def effect(s,g,t,b,T):
    S=T['start']
    if s in(0,1):                                        # snowfall
        b=b.copy()
        for x,y,r,v,p in SN:cv2.circle(b,(int((x+g*35+25*math.sin(t+p))%BW),int((y+g*v)%BH)),int(r*(1 if s==0 else .7)),(235,225,215),-1,cv2.LINE_AA)
        if s==0:b=cv2.warpAffine(b,cv2.getRotationMatrix2D((594,560),1.0*math.sin(t*1.5),1.05),(BW,BH),borderMode=cv2.BORDER_REFLECT)
    if s==2 and math.sin(t*23)*math.sin(t*3.1)>.8:b=cv2.convertScaleAbs(b,alpha=.72)
    if s==3:
        o=float(np.clip((t-S["And wet, bare footprints, leading out."]-.2)/.9,0,1))
        if o>0:b=cv2.addWeighted(FP[0],1-o,FP[1],o,0)
    if s==5:
        v='130' if t>S["It said one hundred and thirty."]+.35 else '60' if t>S["I weigh sixty kilos."]-.2 else '0'
        b=b.copy();b[295:560,314:874]=N[v]
    if s==6:
        e=T['end']["I think it likes to be carried."];k=float(np.clip((t-e-.2)/1.6,0,1));k=k*k*(3-2*k);h=float(np.clip((t-S["I think it likes to be carried."]-.7)/1.0,0,1))
        b=over(b,LAY['head'],int(105+515*(1-k)),1 if k>0 else 0,55);b=over(b,LAY['man'],int(3*math.sin(t*2)));b=over(b,LAY['hands'],int(-30*(1-h)),h);b=over(b,LAY['frame'])
    return b
