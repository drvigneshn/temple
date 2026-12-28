"""Figures for the carvings: every one is drawn upright in its own frame, z is how far it stands out."""
from lib import *
import lib, sys
R=None
def new(W,H,Q,seed=3,edge=True):
    global R; R=Relief(W,H,Q); R.q_=Q; R.w0,R.h0=W,H; R.h+=fbm(R,seed)*3.4*Q
    if edge:
        ex=np.minimum(np.minimum(R.xx,R.W-R.xx),np.minimum(R.yy,R.H-R.yy))/Q+fbm(R,seed+5,((60,1),(20,.4)))*7
        R.h+=np.clip(1-(ex-6)/44,0,1)**1.4*46*Q
    R.h=nd.gaussian_filter(R.h,1.2*Q); return R
def face(z,b=1,eyes='shut'):
    # upright, centre at 0,0, about 44 wide and 60 high
    ell(R,-23,2,5,15,8,z-4); ell(R,23,2,5,15,8,z-4)
    blob(R,[(0,-30),(17,-26),(22,-6),(19,14),(9,29),(0,33),(-9,29),(-19,14),(-22,-6),(-17,-26)],17,z)
    k=dict(gap=0)
    tube(R,[(0,-9,2),(0,2,3.2),(0,9,4.6)],z+13.5,.75,gap=.5); ell(R,-4.5,10,3,2.4,3,z+14,**k); ell(R,4.5,10,3,2.4,3,z+14,**k)
    for s in(-1,1):
        ell(R,9.8*s,-3,7,3.8,3.2,z+12.8,gap=.35); line(R,[(3.6*s,-1.6),(9.8*s,1.2),(16.4*s,-2.6)],.9,2.2); line(R,[(3*s,-10.5),(9.5*s,-14.5),(17.5*s,-9.5)],1.0,-1.5)
    ell(R,0,17.6,7.5,2.3,3,z+13,gap=.6); ell(R,0,21.3,6,2.4,3,z+13,gap=0); line(R,[(-9,17),(-4,19.6),(0,19),(4,19.6),(9,17)],.9,2.6); ell(R,0,27,5,4,2.5,z+10,gap=0)
def crown(z,h=88):
    blob(R,[(-25,-22),(-21,-48),(-17,-22-h+14),(-8,-22-h),(8,-22-h),(17,-22-h+14),(21,-48),(25,-22),(0,-17)],17,z)
    for y,w in((-26,24),(-36,22.5),(-58,20),(-80,18)): tube(R,[(-w,y,3.3),(0,y+3,3.3),(w,y,3.3)],z+11,.8,gap=1)
    for x in(-13,0,13): ell(R,x,-46,4.6,5.6,5,z+14,gap=1.2); ell(R,x*.86,-68,4.4,5.4,5,z+13,gap=1.2)
    ell(R,0,-24-h,8,8,9,z+5)
def hood(z):
    # frontal, base at 0,0, about 150 high
    blob(R,[(-15,6),(-20,-22),(-46,-52),(-54,-88),(-38,-122),(0,-134),(38,-122),(54,-88),(46,-52),(20,-22),(15,6)],16,z,edge=17)
    blob(R,[(-10,2),(-13,-28),(-20,-60),(-17,-96),(0,-106),(17,-96),(20,-60),(13,-28),(10,2)],8,z+9,edge=9,gap=1.4)
    for i,y in enumerate(range(-10,-88,-9)): w=10+min(i,6)*1.25; line(R,[(-w,y-2),(0,y+2),(w,y-2)],1.3,2.6)
    for s in(-1,1):
        line(R,[(26*s,-36),(42*s,-62),(45*s,-90),(31*s,-113)],1.7,3)
        ell(R,33*s,-82,7,9,4,z+12,gap=1.6); ell(R,33*s,-82,3,4,3,z+15,gap=1)
    blob(R,[(-17,-104),(-20,-124),(-12,-142),(0,-148),(12,-142),(20,-124),(17,-104),(0,-96)],15,z+10)
    for s in(-1,1): ell(R,10*s,-127,5,5,5,z+20,gap=1.4)
    line(R,[(-15,-108),(0,-103),(15,-108)],1.2,3)

def open_face(z):
    face(z)
    for s in(-1,1): line(R,[(3.4*s,-3.5),(9.8*s,-6.4),(17*s,-4)],.9,2); ell(R,9.8*s,-2.9,2.6,2.6,1.2,z+15.6,gap=.5)
def hand(x,y,rot=0,z=0,sc=1,flip=False,kind='open'):
    """wrist at x,y; fingers point up before rot. kind: open palm, fist, give (cupped)"""
    with R.at(x,y,sc,rot,flip):
        if kind=='open':
            blob(R,[(-13,0),(-15,-18),(-12,-32),(13,-32),(15,-16),(12,0)],9,z)
            for i,l in enumerate((24,30,29,22)): tube(R,[(-10.5+i*7,-28,4.2),(-12+i*8,-28-l*.6,3.9),(-12+i*8,-28-l,3)],z+2,.95,gap=.8)
            tube(R,[(12,-12,5),(22,-24,4.2),(23,-34,3.2)],z+3,gap=.8)
        else:
            blob(R,[(-13,2),(-15,-14),(-9,-27),(10,-27),(15,-13),(12,2)],11,z)
            for i in range(4): tube(R,[(-12,-24+i*6.4,3.6),(0,-25.5+i*6.4,4.2),(10,-23+i*6.4,3.4)],z+7,.9,gap=.8)
            tube(R,[(12,-4,4.4),(9,-17,4.2),(-2,-20,3.2)],z+12,gap=.8)
def arm(p,r=(21,17,16,11),z=20,bang=2,cap=True):
    """shoulder, elbow, wrist"""
    (a,b),(c,d),(e,f)=p; mx,my=(a+c)/2,(b+d)/2; tube(R,[(a,b,r[0]),(mx,my,r[1]+1.5),(c,d,r[1])],z); tube(R,[(c,d,r[1]),((c+e)/2,(d+f)/2,r[2]-1),(e,f,r[3])],z+4)
    def ring(x,y,ux,uy,w,zz,t=3.2):
        L=math.hypot(ux,uy); ux/=L; uy/=L; tube(R,[(x-uy*w,y+ux*w,t),(x+ux*3,y+uy*3,t+.4),(x+uy*w,y-ux*w,t)],zz,.85,gap=1)
    for i in range(bang): ring(e-(e-c)*(.1+.11*i),f-(f-d)*(.1+.11*i),e-c,f-d,r[3]+1.5,z+10)
    if cap: ring(mx,my,c-a,d-b,r[1]+2,z+13,3.8); ell(R,mx,my,6,7,6,z+24)
def jewels(w,y,z,n=3):
    for i in range(n): tube(R,[(-w+i*5,y+i*2,3),(-w*.55,y+13+i*11,3.6),(0,y+20+i*13,4.2),(w*.55,y+13+i*11,3.6),(w-i*5,y+i*2,3)],z-i*1.5,.8,gap=1)
    ell(R,0,y+20+(n-1)*13+7,7,9,7,z)
def halo(r,z,rays=26):
    t=np.linspace(math.pi*1.12,-math.pi*.12,40); tube(R,[(r*math.cos(a),-r*math.sin(a),7) for a in t],z,.6)
    for a in np.linspace(math.pi*1.1,-math.pi*.1,rays):
        c,s=math.cos(a),-math.sin(a); tube(R,[(c*(r+7),s*(r+7),6),(c*(r+17)-s*3,s*(r+17)+c*3,5),(c*(r+30),s*(r+30),1.2)],z,.6,gap=1.2)
def stand(z=20,sex='m',arms=(),bend=0,skirt=True,crownh=88,head='crown',tilt=0,eyes=True,legs=True,jew=True,hs=1.12):
    """feet at 0,0, about 430 to the brow. arms are drawn by the caller with arm()"""
    f=sex=='f'; b=bend
    for s in(-1,1) if legs else ():
        tube(R,[(s*24+b,-218,36 if f else 33),(s*25,-140,28 if f else 27),(s*22,-104,20),(s*24,-58,19),(s*20,-16,11)],z)
        blob(R,[(s*8,-14),(s*30,-14),(s*37,4),(s*31,13),(s*12,12)],13,z+4)
        for i in range(4): ell(R,s*(13+i*6),9,3.6,5,5,z+12,gap=.7)
        for y in(-26,-19): tube(R,[(s*20-13,y,3),(s*20,y+4,3.3),(s*20+13,y,3)],z+10,.85,gap=1)
    if skirt:
        if f:
            blob(R,[(-52+b,-228),(52+b,-228),(60,-160),(48,-60),(50,-32),(0,-26),(-50,-32),(-48,-60),(-60,-160)],26,z+10,edge=30)
            for i in range(-4,5): line(R,[(i*9+b,-216),(i*12,-130),(i*10.5,-36)],1.5,3.2)
            for y in(-44,-52): line(R,[(-48,y),(0,y+7),(48,y)],1.4,-2.6)
        else:
            blob(R,[(-46+b,-232),(46+b,-232),(55,-170),(46,-92),(5,-84),(0,-120),(-5,-84),(-46,-92),(-55,-170)],25,z+8,edge=26)
            for k in range(6): line(R,[(-52,-196+k*19),(-26,-186+k*19),(-6,-196+k*18)],1.5,3); line(R,[(52,-196+k*19),(26,-186+k*19),(6,-196+k*18)],1.5,3)
            blob(R,[(-9+b,-224),(9+b,-224),(15,-150),(9,-70),(0,-60),(-9,-70),(-15,-150)],9,z+32)
            for x in(-4,3): line(R,[(x+b,-216),(x*1.8,-150),(x,-74)],1.2,2.4)
    # trunk
    if f: blob(R,[(-34+b,-226),(-30+b*.7,-262),(-40,-300),(-50,-332),(-34,-350),(34,-350),(50,-332),(40,-300),(30+b*.7,-262),(34+b,-226)],27,z+12,edge=32); 
    else: blob(R,[(-38+b,-226),(-35+b*.7,-262),(-50,-306),(-60,-336),(-38,-354),(38,-354),(60,-336),(50,-306),(35+b*.7,-262),(38+b,-226)],29,z+12,edge=34)
    if f:
        for s in(-1,1): ell(R,s*20,-303,18,17,15,z+30,gap=1.2)
        tube(R,[(-42,-291,3),(0,-283,3.4),(42,-291,3)],z+44,.7,gap=1); line(R,[(-38,-316),(0,-306),(38,-316)],1.3,-2.4)
    else: line(R,[(-38,-300),(-16,-290),(0,-300),(16,-290),(38,-300)],1.7,2.4)
    ell(R,b*.6,-248,3.2,4,-3,z+40,gap=1.6)
    for y in(-232,-222): tube(R,[(-46+b,y,4),(b,y+9,5),(46+b,y,4)],z+33,.85,gap=1.2)
    ell(R,b,-220,12,11,10,z+44); 
    for s in(-1,1): tube(R,[(b+s*16,-216,3.6),(b+s*30,-190,3.4),(b+s*42,-214,3)],z+36,.8,gap=1)
    if not f: tube(R,[(-34,-346,2.6),(10,-290,3),(30+b,-236,2.6)],z+42,.8,gap=1)
    tube(R,[(0,-344,17 if f else 20),(tilt*.2,-378,16 if f else 19)],z+16); jew and jewels(34,-352,z+42,2 if f else 3)
    with R.at(tilt*.35,-408-(hs-1.12)*28,hs,tilt):
        if head=='crown': crown(z+10,crownh)
        elif callable(head): head(z+10)
        open_face(z+22)
        for s in(-1,1): ell(R,25*s,19,6,8,8,z+20)
def joined(z=20,x=0,y=-292,r=(20,16,14,9)):
    """both hands laid together before the breast"""
    for s in(-1,1): arm([(s*55,-334),(s*84,-268),(x+s*12,y+18)],r,z)
    for s in(1,-1): blob(R,[(x+s*2-9,y+22),(x+s*2-11,y-4),(x+s*2-4,y-34),(x+s*2+3,y-38),(x+s*2+11,y-4),(x+s*2+9,y+22)],10,z+30+(4 if s<0 else 0),gap=.9)
    for k in(-3,3): line(R,[(x-3+k,y-30),(x-3+k,y-6)],.9,2)
def waves(x0,x1,ys,z,amp=7,ln=46,t=5):
    for i,y in enumerate(ys): tube(R,[(x,y+amp*math.sin((x/ln+i*.45)*2*math.pi),t) for x in np.arange(x0,x1+1,ln/8)],z,.6,gap=.8)
def floor(y,n=13,x0=70,x1=None,h=62):
    x1=x1 or R.w0-x0; blob(R,[(x0+20,y),(x1-20,y),(x1,y+h),(x0,y+h)],26,2,edge=12,smooth=False)
    for i in range(n): ell(R,x0+50+(x1-x0-100)*i/(n-1),y+h*.52,13,12,7,22)
def flower(x,y,r,z,n=8,rot=0):
    for k in(0,1):
        for i in range(n):
            a=2*math.pi*(i+k*.5)/n+rot; c,s=math.cos(a),math.sin(a); q=r*(1-.3*k); blob(R,[(x+c*q*.2-s*q*.12,y+s*q*.2+c*q*.12),(x+c*q*.65-s*q*.24,y+s*q*.65+c*q*.24),(x+c*q,y+s*q),(x+c*q*.65+s*q*.24,y+s*q*.65-c*q*.24),(x+c*q*.2+s*q*.12,y+s*q*.2-c*q*.12)],r*.16,z+k*r*.12,gap=1)
    ell(R,x,y,r*.24,r*.24,r*.16,z+r*.24)
def lotus(w,z,n=9,h=34):
    for k in(1,0):
        for i in range(-n,n+1):
            x=(i+k*.5)*w/n; q=1-abs(x)/w*.35; blob(R,[(x-w/n*.6,2),(x-w/n*.4,-h*.5*q),(x,-h*q),(x+w/n*.4,-h*.5*q),(x+w/n*.6,2),(x,h*.35)],9,z+(0 if k else 6)-abs(i)*.6,gap=1.3)
def finish(name,at=(.5,.35),lz=205,rad=330,w=1000):
    Q=R.q_; R.h=nd.gaussian_filter(R.h,.7*Q)+fbm(R,21,((7,.5),(2.2,.7),(1,.5)))*.24*Q
    al=np.clip(1+.07*fbm(R,33,((50,1),(12,.6),(3,.5))),.72,1.25); h=round(w*R.h0/R.w0)
    rs=lambda a:np.array(Image.fromarray(a.astype(np.float32)).resize((w,h),Image.LANCZOS))
    g=R.h/Q; gy,gx=np.gradient(R.h); n=1/np.sqrt(1+gx*gx+gy*gy)
    ao=np.clip(1-(nd.gaussian_filter(R.h,9*Q)-R.h)/(16*Q),.25,1.12)*np.clip(1-(nd.gaussian_filter(R.h,26*Q)-R.h)/(48*Q),.35,1.1)*al
    lo,hi=float(g.min()),float(g.max()); T=[rs(-gx*n)*.5+.5,rs(-gy*n)*.5+.5,(rs(g)-lo)/(hi-lo),rs(ao)/1.5]
    Image.fromarray((np.clip(np.vstack([np.hstack(T[:2]),np.hstack(T[2:])]),0,1)*255+.5).astype(np.uint8)).convert('RGB').save(name+'-stone.webp',quality=70,method=6)
    im=Image.fromarray(light(R.h,Q,at[0]*R.w0,at[1]*R.h0,lz,rad,alb=al)).resize((w,h),Image.LANCZOS); im.save(name+'-relief.webp',quality=82,method=6); im.save(name+'.png')
    print(name,w,h,'"h":',[round(lo,1),round(hi-lo,1),R.w0,R.h0])
