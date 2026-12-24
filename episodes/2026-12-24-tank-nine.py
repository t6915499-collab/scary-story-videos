"""Tank Nine: an empty aquarium tank whose sign is printed backwards."""
from draw import *
LINES=[(0,"Tank nine has no fish.",.25,.92),(0,"Only a sign, printed backwards.",.6,.88),
(1,"I clean the aquarium at night, alone.",.3,.92),(1,"Every other tank glows. Tank nine is just black water.",.5,.92),
(2,"But every night, there are handprints on its glass.",.35,.9),(2,"I scrub and scrub. They never come off.",.45,.9),(2,"They're on the inside.",.8,.82),
(3,"Tonight, I took a photo of the sign, and flipped it.",.4,.92),(3,"Feeding time. Midnight.",.7,.82),
(4,"I looked at my watch.",.3,.9),(4,"One minute to twelve.",.8,.85),
(5,"Behind me, the door locked itself.",.6,.88),(5,"Then a light came on.",.4,.88),(5,"Not in the tank. On my side of the glass.",.9,.84),
(6,"The sign was never backwards.",.6,.82),(6,"Not for them.",3.3,.76)]
CUES=[('thud',1,'b',0),('breath',3,'b',-.6),('thud',4,'a',.9),('creak',5,'a',.3),('thud',6,'a',-.1),('thud',8,'a',-.15),
('heartbeat',9,'b',0),('knock',11,'b',-.25),('thud',12,'b',-.5),('breath',13,'b',-.6),('sting',15,'b',.2)]
ZOOM=[(.92,1.03),(1.0,.92),(.92,1.0),(.92,1.03),(1.02,.92),(.92,1.0),(.93,1.0)]
SEED=9;DRONE=46
random.seed(9);R=random.uniform
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def text(c,t,x,y,z,col):
    c.select_font_face('Montserrat',0,1);c.set_font_size(z);c.set_source_rgb(*col);c.move_to(x-c.text_extents(t)[4]/2,y);c.show_text(t)
def sign(c,x,y,k,flip,hang=True):
    """the enamel sign, x,y = centre"""
    c.save();c.translate(x,y);c.scale(-k if flip else k,k)
    if hang:
        c.set_source_rgb(.55,.6,.6);c.set_line_width(5)
        for s in(-200,200):c.move_to(s,-110);c.line_to(s,-230);c.stroke()
    c.set_source_rgba(0,0,0,.4);rr(c,-272,-112,560,250,20);c.fill()
    lin(c,-280,-120,280,130,(0,[.95,.92,.8]),(1,[.72,.7,.58]));rr(c,-280,-122,560,244,20);c.fill()
    c.set_source_rgb(.62,.1,.08);c.set_line_width(9);rr(c,-262,-104,524,208,12);c.stroke()
    text(c,'FEEDING TIME',0,-12,62,(.62,.1,.08));text(c,'MIDNIGHT',0,66,74,(.08,.09,.1));c.restore()
def person(c,x,y,h,col,mop=True):
    """standing figure, y = feet"""
    c.save();c.translate(x,y);c.scale(h/400,h/400);c.set_source_rgb(*col)
    c.arc(0,-362,34,0,7);c.fill();rr(c,-13,-335,26,30,8);c.fill();rr(c,-37,-388,74,24,10);c.fill();c.rectangle(-37,-372,92,9);c.fill()
    c.move_to(-58,-300);c.curve_to(-40,-322,40,-322,58,-300);c.line_to(48,-150);c.line_to(-48,-150);c.close_path();c.fill()
    rr(c,-46,-165,42,165,10);c.fill();rr(c,4,-165,42,165,10);c.fill()
    c.set_line_width(23);c.set_line_cap(1);c.set_line_join(1);c.move_to(-52,-292);c.line_to(-72,-215);c.line_to(-62,-140);c.stroke();c.move_to(52,-292);c.line_to(82,-230);c.line_to(98,-250);c.stroke()
    if mop:
        c.set_line_width(9);c.move_to(98,-340);c.line_to(98,-20);c.stroke();poly(c,[(82,-30),(114,-30),(132,2),(64,2)]);c.fill()
    c.restore()
def hand(c,x,y,k,a,al,col=(.7,.95,.88)):
    c.push_group();c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.set_source_rgb(*col);c.set_line_cap(1)
    c.move_to(-46,-20);c.curve_to(-52,50,-34,86,4,86);c.curve_to(44,84,54,40,46,-20);c.curve_to(20,-38,-20,-38,-46,-20);c.fill()
    for x0,y0,x1,y1,w in((-36,-44,-54,-138,23),(-12,-52,-17,-172,25),(14,-52,20,-168,25),(38,-42,55,-132,22),(50,30,98,-24,25)):
        c.set_line_width(w);c.move_to(x0,y0);c.line_to((x0+x1)/2,(y0+y1)/2);c.stroke();c.move_to(x0+(x1-x0)*.72,y0+(y1-y0)*.72);c.line_to(x1,y1);c.stroke()
    c.restore();c.pop_group_to_source();c.paint_with_alpha(al)
def tiles(c,y0,y1,q,a):
    c.set_source_rgba(0,0,0,a);c.set_line_width(4)
    for i in range(int(BW/q)+2):c.move_to(i*q,y0);c.line_to(i*q,y1);c.stroke()
    for j in range(int((y1-y0)/q)+1):c.move_to(0,y0+j*q);c.line_to(BW,y0+j*q);c.stroke()
def tank9():
    s,c=surf();lin(c,0,0,0,BH,(0,[.05,.13,.14]),(.5,[.16,.36,.35]),(1,[.06,.14,.15]));c.paint();tiles(c,0,BH,99,.2)
    rad(c,594,130,800,[.7,1,.85],.45)
    c.set_source_rgb(.45,.5,.48);rr(c,130,390,928,1010,46);c.fill();c.set_source_rgb(.2,.24,.24);rr(c,152,412,884,966,34);c.fill()
    lin(c,0,430,0,1360,(0,[.02,.07,.08]),(.6,[.008,.022,.03]),(1,[.002,.008,.012]));rr(c,174,434,840,922,24);c.fill()
    for x,y in((150,410),(1038,410),(150,1380),(1038,1380)):c.set_source_rgb(.7,.75,.7);c.arc(x,y,9,0,7);c.fill()
    c.set_source_rgb(.85,.65,.2);c.arc(594,262,84,0,7);c.fill();c.set_source_rgb(.05,.1,.1);c.arc(594,262,72,0,7);c.fill();text(c,'9',594,300,108,(.95,.78,.35))
    sign(c,594,780,1.12,True)
    c.set_source_rgba(.8,1,.95,.055);poly(c,[(174,1100),(174,820),(560,434),(760,434)]);c.fill();poly(c,[(500,1356),(600,1356),(1014,940),(1014,840)]);c.fill()
    lin(c,0,1440,0,BH,(0,[.12,.24,.24]),(1,[.03,.07,.08]));c.rectangle(0,1440,BW,BH);c.fill()
    return bgr(s)
def fish(c,x,y,k,col,d=1):
    c.save();c.translate(x,y);c.scale(k*d,k);c.set_source_rgb(*col);c.save();c.scale(1,.6);c.arc(0,0,40,0,7);c.restore();c.fill();poly(c,[(-32,0),(-68,-26),(-60,0),(-68,26)]);c.fill()
    c.set_source_rgba(1,1,1,.55);c.rectangle(-5,-22,9,44);c.fill();c.set_source_rgb(0,0,0);c.arc(23,-5,5,0,7);c.fill();c.restore()
def jelly(c,x,y,k,col):
    rad(c,x,y,170*k,col,.5);c.set_line_width(5*k);c.set_line_cap(1)
    for i in range(7):
        a=x+(i-3)*17*k;c.set_source_rgba(*col,.6);c.move_to(a,y);c.curve_to(a+25*k,y+60*k,a-28*k,y+110*k,a+10*k,y+(150+20*(i%3))*k);c.stroke()
    c.set_source_rgba(*[min(1,v*1.15) for v in col],.9);c.move_to(x-66*k,y+8*k);c.curve_to(x-66*k,y-90*k,x+66*k,y-90*k,x+66*k,y+8*k);c.curve_to(x+30*k,y+26*k,x-30*k,y+26*k,x-66*k,y+8*k);c.fill()
def hall():
    s,c=surf();c.set_source_rgb(.035,.02,.09);c.paint()
    lin(c,0,1130,0,BH,(0,[.2,.1,.36]),(1,[.04,.02,.1]));c.rectangle(0,1130,BW,BH);c.fill()
    # left jellyfish tank, right reef tank, black tank straight ahead
    lin(c,0,200,0,1300,(0,[.12,.1,.55]),(1,[.35,.12,.6]));poly(c,[(0,110),(385,420),(385,1090),(0,1400)]);c.fill()
    lin(c,0,200,0,1300,(0,[.08,.6,.72]),(1,[.04,.25,.5]));poly(c,[(BW,110),(803,420),(803,1090),(BW,1400)]);c.fill()
    for x,y,k,col in((120,470,1.15,(.95,.45,.85)),(300,640,.7,(.6,.65,1)),(150,900,.95,(.5,.8,1)),(310,900,.55,(1,.5,.7))):jelly(c,x,y,k,col)
    for i in range(6):
        x=840+i*62;c.set_source_rgb(*[(.95,.35,.3),(.9,.5,.2),(.75,.25,.6)][i%3]);b=1085+i*48
        for q in(-1,0,1):c.set_line_width(20);c.set_line_cap(1);c.move_to(x,b);c.curve_to(x,b-60,x+q*36,b-70,x+q*38,b-130-R(0,60));c.stroke()
    for x,y,k,col,d in((880,520,.7,(1,.55,.1),1),(1020,430,1.1,(1,.82,.15),-1),(960,690,.95,(1,.4,.25),1),(1100,790,1.2,(.95,.9,.4),-1),(870,850,.6,(1,.7,.2),-1),(1080,590,.7,(.9,.4,.7),1)):fish(c,x,y,k,col,d)
    c.set_source_rgb(.1,.07,.2);c.rectangle(385,420,418,690);c.fill();c.set_source_rgb(.38,.34,.5);rr(c,438,520,312,470,18);c.fill();c.set_source_rgb(.004,.004,.012);rr(c,454,536,280,438,10);c.fill()
    c.set_source_rgb(.85,.65,.2);c.arc(594,472,31,0,7);c.fill();text(c,'9',594,487,42,(.08,.04,.12));sign(c,594,690,.36,True)
    c.set_source_rgb(.02,.01,.05);poly(c,[(0,0),(BW,0),(803,420),(385,420)]);c.fill()
    c.set_source_rgb(.03,.02,.07);c.set_line_width(20)
    for p in([(0,110),(385,420),(385,1090),(0,1400)],[(BW,110),(803,420),(803,1090),(BW,1400)]):poly(c,p);c.stroke()
    c.set_source_rgba(.6,.4,1,.16);poly(c,[(0,1430),(385,1110),(520,1110),(300,BH),(0,BH)]);c.fill();c.set_source_rgba(.2,.8,.95,.16);poly(c,[(BW,1430),(803,1110),(690,1110),(880,BH),(BW,BH)]);c.fill()
    rad(c,594,1080,330,[.5,.4,.9],.35);person(c,594,1200,390,(.012,.008,.03));return bgr(s)
HP=[(300,420,1.05,-.25),(850,340,1.15,.2),(560,640,1.3,-.05),(880,760,1.1,.35),(290,900,1.2,-.4),(620,1010,1.05,.12)]
GL=[];GLOVE=None
def glass():
    global GLOVE
    s,c=surf();lin(c,0,0,0,BH,(0,[.02,.16,.13]),(.5,[.015,.09,.08]),(1,[.005,.03,.03]));c.paint()
    for _ in range(90):c.set_source_rgba(.5,1,.8,R(.04,.2));c.arc(R(0,BW),R(0,BH),R(1,5),0,7);c.fill()
    GL.append(bgr(s))
    for x,y,k,a in HP:
        rad(c,x,y,200*k,[.3,.9,.7],.16);hand(c,x,y,k,a,.72)
        c.set_source_rgba(.7,.95,.88,.3);c.set_line_width(6)
        for d in(-22,14):c.move_to(x+d,y+100*k);c.line_to(x+d,y+100*k+R(50,130));c.stroke()
        GL.append(bgr(s))
    s,c=surf(f=C.FORMAT_ARGB32);c.set_line_cap(1)        # rubber glove with a cloth
    c.set_source_rgb(.25,.35,.55);c.set_line_width(170);c.move_to(760,1010);c.line_to(1180,1700);c.stroke()
    c.set_source_rgb(.9,.72,.12);c.set_line_width(150);c.move_to(640,810);c.line_to(800,1075);c.stroke();c.set_source_rgb(.72,.55,.06);c.set_line_width(24);c.move_to(728,1115);c.line_to(872,1028);c.stroke()
    c.set_source_rgb(.82,.35,.4);c.move_to(400,600);c.curve_to(520,540,700,590,740,680);c.curve_to(770,790,640,850,520,830);c.curve_to(400,840,350,700,400,600);c.fill()
    for i in range(4):
        x=500+i*56;y=700-i*18;c.set_source_rgb(.98,.8,.2);c.set_line_width(56);c.move_to(x+90,y+100);c.line_to(x,y);c.stroke()
        c.set_source_rgba(.5,.35,0,.55);c.set_line_width(5);c.move_to(x+112,y+72);c.line_to(x+27,y-18);c.stroke()
    GLOVE=arr(s);return GL[0]
PH=[]
def phone():
    for flip in(True,False):
        random.seed(5);s,c=surf();lin(c,0,0,BW,BH,(0,[.2,.07,.11]),(.5,[.33,.13,.14]),(1,[.09,.03,.06]));c.paint();tiles(c,0,BH,148,.16);rad(c,594,680,850,[1,.6,.45],.35)
        c.save();c.translate(594,700);c.rotate(-.05)
        c.set_source_rgb(.62,.42,.34);rr(c,-10,180,480,1700,150);c.fill()        # palm and wrist
        c.set_source_rgba(0,0,0,.4);rr(c,-375,-500,790,1060,70);c.fill()
        c.set_source_rgb(.05,.05,.06);rr(c,-390,-525,780,1060,70);c.fill();c.set_source_rgb(.3,.3,.33);c.set_line_width(6);rr(c,-390,-525,780,1060,70);c.stroke()
        c.save();rr(c,-360,-495,720,1000,46);c.clip();lin(c,0,-495,0,505,(0,[.06,.2,.2]),(1,[.01,.05,.06]));c.paint();rad(c,0,-40,520,[.6,1,.9],.35);sign(c,0,-20,1.16,flip)
        c.set_source_rgba(0,0,0,.55);c.rectangle(-360,350,720,160);c.fill();c.set_source_rgb(1,1,1);c.arc(0,425,42,0,7);c.fill();c.set_line_width(6);c.arc(0,425,54,0,7);c.stroke()
        for q in(-1,1):poly(c,[(190+q*12,390),(190+q*12,460),(190+q*52,460)]);c.fill()       # flip icon
        c.restore();c.set_source_rgb(.7,.48,.39);c.set_line_cap(1);c.set_line_width(92)
        for y in(-40,90,220,345):c.move_to(-470,y+20);c.line_to(-385,y);c.stroke()
        c.set_line_width(105);c.move_to(480,480);c.line_to(385,240);c.stroke();c.set_source_rgb(.88,.68,.6);c.save();c.translate(374,205);c.rotate(-.35);rr(c,-24,-30,48,62,20);c.restore();c.fill()
        c.restore();PH.append(bgr(s))
    return PH[0]
WC=(594,680)
def watch():
    s,c=surf();lin(c,0,0,BW,BH,(0,[.38,.2,.05]),(.5,[.2,.09,.03]),(1,[.06,.025,.015]));c.paint();rad(c,250,200,900,[1,.7,.25],.45)
    c.save();c.translate(*WC);c.rotate(.12)
    lin(c,0,-270,0,290,(0,[.5,.33,.26]),(.4,[.78,.56,.45]),(1,[.36,.22,.18]));c.rectangle(-900,-265,1800,550);c.fill()   # forearm
    c.set_source_rgb(.15,.2,.33);c.move_to(-900,-315);c.line_to(-520,-300);c.curve_to(-490,-100,-490,100,-520,325);c.line_to(-900,340);c.fill()
    lin(c,-150,0,150,0,(0,[.13,.06,.04]),(.5,[.3,.15,.09]),(1,[.1,.05,.03]));c.rectangle(-150,-420,300,850);c.fill();c.restore()
    x,y=WC;c.set_source_rgba(0,0,0,.4);c.arc(x+16,y+24,372,0,7);c.fill();lin(c,x-360,y-360,x+360,y+360,(0,[.98,.93,.78]),(.5,[.6,.48,.25]),(1,[.85,.75,.5]));c.arc(x,y,364,0,7);c.fill()
    c.set_source_rgb(.93,.9,.82);c.arc(x,y,318,0,7);c.fill()
    for i in range(60):
        a=i*math.pi/30;r=268 if i%5==0 else 292;c.set_source_rgb(.1,.08,.08);c.set_line_width(12 if i%5==0 else 4);c.move_to(x+r*math.sin(a),y-r*math.cos(a));c.line_to(x+308*math.sin(a),y-308*math.cos(a));c.stroke()
    text(c,'12',x,y-190,74,(.1,.08,.08));text(c,'6',x,y+242,74,(.1,.08,.08));text(c,'3',x+218,y+26,74,(.1,.08,.08));text(c,'9',x-218,y+26,74,(.1,.08,.08))
    c.set_line_cap(1);c.set_source_rgb(.06,.05,.07)
    for a,l,w in((-math.pi/360,165,24),(-math.pi/30,262,15)):c.set_line_width(w);c.move_to(x-30*math.sin(a),y+30*math.cos(a));c.line_to(x+l*math.sin(a),y-l*math.cos(a));c.stroke()
    c.arc(x,y,20,0,7);c.fill();return bgr(s)
LT=[]
def lamp():
    for on in(0,1):
        s,c=surf();k=1 if on else .62
        lin(c,0,0,0,BH,(0,[.1*k,.1*k,.13*k]),(.55,[.36*k,.35*k,.38*k]),(1,[.1*k,.1*k,.12*k]));c.paint();tiles(c,0,1200,120,.22)
        lin(c,0,1130,0,BH,(0,[.3*k,.29*k,.3*k]),(1,[.05,.05,.06]));c.rectangle(0,1130,BW,BH);c.fill()
        c.set_source_rgb(.1*k,.12*k,.16*k);c.rectangle(395,470,398,662);c.fill();lin(c,410,0,780,0,(0,[.5*k,.16*k,.12*k]),(1,[.36*k,.09*k,.08*k]));c.rectangle(415,490,358,640);c.fill()   # steel door
        c.set_source_rgb(.09*k,.03*k,.03*k);c.set_line_width(7);c.rectangle(445,525,298,240);c.rectangle(445,800,298,290);c.stroke();c.set_source_rgb(.75*k,.72*k,.6*k);rr(c,720,765,34,90,8);c.fill()
        rad(c,737,735,70,[1,.1,.05],1);c.set_source_rgb(1,.2,.12);c.arc(737,735,11,0,7);c.fill()
        c.set_source_rgb(.03,.03,.04);c.set_line_width(10);c.move_to(594,0);c.line_to(594,170);c.stroke();poly(c,[(535,170),(653,170),(735,265),(453,265)]);c.fill()
        if on:
            c.save();poly(c,[(465,265),(723,265),(1130,1330),(58,1330)]);g=C.LinearGradient(0,265,0,1330);g.add_color_stop_rgba(0,1,1,.88,.75);g.add_color_stop_rgba(1,1,1,.88,0);c.set_source(g);c.fill();c.restore()
            c.save();c.translate(594,1200);c.scale(1,.2);c.arc(0,0,530,0,7);c.restore();c.set_source_rgba(1,1,.88,.35);c.fill()
            rad(c,594,262,330,[1,1,.85],1);c.set_source_rgb(1,1,.94);c.save();c.translate(594,265);c.scale(1,.24);c.arc(0,0,118,0,7);c.restore();c.fill()
            c.save();c.translate(594,1200);c.scale(1,.16);c.arc(0,0,150,0,7);c.restore();c.set_source_rgba(0,0,0,.6);c.fill()
        person(c,594,1200,560,(.03,.04,.07) if on else (.008,.01,.02));LT.append(bgr(s))
    return LT[0]
SIL=[]
def inside():
    s,c=surf();lin(c,0,0,0,BH,(0,[.0,.09,.12]),(.5,[.0,.06,.09]),(1,[.0,.015,.03]));c.paint()
    rad(c,594,640,950,[.2,.85,.85],.5);c.save();rr(c,170,190,848,900,30);c.clip()          # the glass, seen from the water
    lin(c,0,190,0,1090,(0,[.62,.82,.76]),(1,[.8,.92,.82]));c.paint();tiles(c,0,930,106,.13);lin(c,0,930,0,1090,(0,[.5,.66,.6]),(1,[.7,.82,.74]));c.rectangle(0,930,BW,200);c.fill()
    rad(c,594,560,520,[1,1,.9],.8);c.save();c.translate(594,1012);c.scale(1,.18);c.arc(0,0,130,0,7);c.restore();c.set_source_rgba(0,.1,.1,.45);c.fill();person(c,594,1015,430,(.06,.12,.2));c.restore()
    c.set_source_rgb(.01,.05,.07);c.set_line_width(34);rr(c,160,180,868,920,36);c.stroke()
    for x,y,k,a in((250,900,.62,-.3),(925,860,.68,.3),(915,610,.55,.15)):hand(c,x,y,k,a,.55,(.05,.28,.3))
    sign(c,594,415,1.12,False)
    c.set_source_rgba(.6,1,.95,.05)
    for x in(80,420,760):poly(c,[(x,0),(x+130,0),(x+330,BH),(x+60,BH)]);c.fill()
    b=bgr(s)
    for x,y,k,shade in((330,830,.62,.055),(860,850,.6,.055),(120,900,.8,.03),(1070,890,.82,.03),(594,1010,.95,.008)):
        s,c=surf(f=C.FORMAT_ARGB32);c.save();c.translate(x,y);c.scale(k,k)                 # long heads, seen from behind
        c.set_source_rgb(shade*.3,shade*1.2,shade*1.5)
        c.move_to(-70,250);c.curve_to(-120,120,-128,-150,0,-160);c.curve_to(128,-150,120,120,70,250);c.curve_to(120,330,300,330,330,520);c.line_to(360,4200);c.line_to(-360,4200);c.line_to(-330,520);c.curve_to(-300,330,-120,330,-70,250);c.fill()
        c.set_source_rgba(.45,.95,.9,.5);c.set_line_width(7);c.move_to(-82,150);c.curve_to(-122,20,-110,-150,0,-158);c.curve_to(110,-150,122,20,82,150);c.stroke()
        c.restore();SIL.append(arr(s))
    s,c=surf(f=C.FORMAT_ARGB32)                          # face of the nearest one, when it turns round
    c.save();c.translate(594,1010);c.scale(.95,.95)
    lin(c,-110,0,110,0,(0,[.2,.33,.32]),(.5,[.4,.53,.49]),(1,[.14,.25,.25]));c.move_to(-66,190);c.curve_to(-115,60,-118,-140,0,-150);c.curve_to(118,-140,115,60,66,190);c.curve_to(40,215,-40,215,-66,190);c.fill()
    for q in(-1,1):
        c.set_source_rgb(.0,.02,.03);c.save();c.translate(q*50,-10);c.rotate(q*-.25);c.scale(1,.8);c.arc(0,0,37,0,7);c.restore();c.fill();c.set_source_rgb(1,1,.9);c.arc(q*50,-6,8,0,7);c.fill()
    c.set_source_rgb(.0,.03,.04);c.set_line_width(9);c.set_line_cap(1);c.move_to(-74,118);c.curve_to(-30,106,30,106,74,118);c.stroke();c.restore();SIL.append(arr(s));return b
def over(b,l,dy=0,o=1.,dx=0):
    if o<=0:return b
    if dy or dx:l=cv2.warpAffine(l,np.float32([[1,0,dx],[0,1,dy]]),(BW,BH))
    if o<1:l=cv2.convertScaleAbs(l,alpha=o)
    return cv2.add(cv2.multiply(b,cv2.merge([255-l[...,3]]*3),scale=1/255),l[...,:3])
def scenes():return [tank9(),hall(),glass(),phone(),watch(),lamp(),inside()]
SIDE=((np.abs(MX-594)>225)&(MY<1400)).astype(np.float32)
BUB=[(R(180,1010),R(0,BH),R(2,7),R(60,170),R(0,6)) for _ in range(45)]
def sm(x):x=float(np.clip(x,0,1));return x*x*(3-2*x)
def effect(s,g,t,b,T):
    S=T['start'];E=T['end']
    if s==0 and math.sin(t*21)*math.sin(t*2.7)>.82:b=cv2.convertScaleAbs(b,alpha=.75)
    if s==1:b=cv2.remap(b,MX+SIDE*7*np.sin(MY/75+t*2.2),MY+SIDE*6*np.sin(MX/90+t*1.6),cv2.INTER_LINEAR)
    if s==2:
        n=g/.55+1;i=int(min(6,n));b=GL[i]
        if i<6:b=cv2.addWeighted(GL[i],1-(n%1),GL[i+1],n%1,0)
        a=S["I scrub and scrub. They never come off."];z=E["I scrub and scrub. They never come off."];k=sm((t-a+.3)/.5)*(1-sm((t-z-.1)/.5))
        b=over(b,GLOVE,int(1100*(1-k)+45*math.cos(t*9)),1 if k>0 else 0,int(125+120*math.sin(t*9)))
        if k<.02:b=b.copy()
    if s==3:
        a=S["Tonight, I took a photo of the sign, and flipped it."];z=E["Tonight, I took a photo of the sign, and flipped it."]
        b=PH[1] if t>z-.45 else PH[0]
        if 0<t-a-1.3<.18:b=cv2.convertScaleAbs(b,alpha=1.2,beta=90)
    if s==4:
        b=b.copy();a=(30+int(g*2)/2*2)*math.pi/30;x,y=WC;cv2.line(b,(int(x-50*math.sin(a)),int(y+50*math.cos(a))),(int(x+275*math.sin(a)),int(y-275*math.cos(a))),(30,30,200),7,cv2.LINE_AA);cv2.circle(b,(x,y),11,(30,30,200),-1,cv2.LINE_AA)
    if s==5:
        d=t-E["Then a light came on."]+.45;b=LT[1] if d>.32 or 0<d<.09 or .17<d<.22 else LT[0]
    if s==6:
        b=b.copy()
        for x,y,r,v,p in BUB:cv2.circle(b,(int(x+14*math.sin(t*1.5+p)),int((y-g*v)%BH)),int(r),(210,220,150),1,cv2.LINE_AA)
        a=S["Not for them."]
        for i in range(5):k=sm((t-a+.3-i*.33)/1.1);b=over(b,SIL[i],int(1000*(1-k)+5*math.sin(t*1.7+i)),1 if k>0 else 0)
        b=over(b,SIL[5],int(5*math.sin(t*1.7+4)),float(np.clip((t-T['dur']+1.65)/.12,0,1)))
    return b
