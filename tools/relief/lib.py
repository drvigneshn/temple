import numpy as np, math
from scipy import ndimage as nd
from PIL import Image, ImageDraw
class Relief:
    def __init__(s,W,H,q=1.25):
        s.q=q; s.W,s.H=int(W*q),int(H*q); s.h=np.zeros((s.H,s.W),np.float32); s.yy,s.xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); s.M=np.eye(3); s.k=1.0
    # local frames
    def at(s,x,y,sc=1,rot=0,flip=False):
        a=math.radians(rot); f=-1 if flip else 1; c,n=math.cos(a)*sc,math.sin(a)*sc
        old=(s.M.copy(),s.k)
        s.M=s.M@np.array([[c*f,-n,x],[n*f,c,y],[0,0,1]]); s.k*=sc; return _Ctx(s,old)
    def P(s,pts): p=np.array(pts,float); return (np.c_[p[:,:2],np.ones(len(p))]@s.M.T)[:,:2]*s.q
def cr(p,n=14,closed=False):
    p=np.array(p,float); N=len(p)
    if N<3 and not closed: t=np.linspace(0,1,n*2)[:,None]; return p[0]*(1-t)+p[1]*t
    o=[]
    for i in range(N if closed else N-1):
        g=(lambda j:p[j%N]) if closed else (lambda j:p[min(max(j,0),N-1)])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(p[-1])
    return np.array(o)
class _Ctx:
    def __init__(s,r,o): s.r,s.o=r,o
    def __enter__(s): return s.r
    def __exit__(s,*a): s.r.M,s.r.k=s.o
def merge(R,o,m,z,gap,bx):
    y0,y1,x0,x1=bx; H=R.h[y0:y1,x0:x1]
    base=z*R.k*R.q
    if gap:
        d=nd.distance_transform_edt(~m); g=gap*R.k*R.q
        cut=np.clip(1-d/(g*2.2),0,1)**1.5*g*1.1; H-=np.where(m,0,cut)
    v=o+base; H[m]=np.maximum(v,H-6*R.q)[m]
def tube(R,pts,z=0,flat=1.,gap=2.2):
    """pts: (x,y,r)"""
    c=cr(pts,n=18); X=R.P(c); r=np.maximum(c[:,2],.3)*R.k*R.q
    # dense along the line
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(X,axis=0).T))]; n=max(4,int(L[-1]/max(.8,r.min()*.18))); n=min(n,1400); t=np.linspace(0,L[-1],n)
    X=np.c_[np.interp(t,L,X[:,0]),np.interp(t,L,X[:,1])]; r=np.interp(t,L,r)
    m=r.max()+14*R.q; x0,x1=int(max(0,X[:,0].min()-m)),int(min(R.W,X[:,0].max()+m)); y0,y1=int(max(0,X[:,1].min()-m)),int(min(R.H,X[:,1].max()+m))
    if x1<=x0 or y1<=y0:return
    o=np.full((y1-y0,x1-x0),-1.,np.float32)
    for (x,y),q in zip(X,r):
        a0,a1=max(y0,int(y-q)),min(y1,int(y+q)+2); b0,b1=max(x0,int(x-q)),min(x1,int(x+q)+2)
        if a1<=a0 or b1<=b0: continue
        d=(R.xx[a0:a1,b0:b1]-x)**2+(R.yy[a0:a1,b0:b1]-y)**2; v=np.sqrt(np.maximum(q*q-d,0)); v[d>q*q]=-1
        np.maximum(o[a0-y0:a1-y0,b0-x0:b1-x0],v,out=o[a0-y0:a1-y0,b0-x0:b1-x0])
    mk=o>=0; merge(R,o*flat,mk,z,gap,(y0,y1,x0,x1))
def mask(R,X,m=20):
    x0,x1=int(max(0,X[:,0].min()-m)),int(min(R.W,X[:,0].max()+m)); y0,y1=int(max(0,X[:,1].min()-m)),int(min(R.H,X[:,1].max()+m))
    im=Image.new('L',(max(1,(x1-x0)*2),max(1,(y1-y0)*2))); ImageDraw.Draw(im).polygon([((a-x0)*2,(b-y0)*2) for a,b in X],fill=255)
    return np.array(im.resize((max(1,x1-x0),max(1,y1-y0)),Image.BOX))>127,(y0,y1,x0,x1)
def blob(R,pts,hgt,z=0,edge=None,gap=2.2,smooth=True):
    X=R.P(cr(pts,closed=True) if smooth else pts); m,bx=mask(R,X)
    if not m.any(): return
    d=nd.distance_transform_edt(m); e=(edge*R.k*R.q) if edge else d.max(); t=np.clip(d/e,0,1)
    o=hgt*R.k*R.q*np.sqrt(np.maximum(1-(1-t)**2,0)); o=nd.gaussian_filter(o,min(2.2*R.k*R.q,e*.12)); merge(R,o.astype(np.float32),m,z,gap,bx)
def ell(R,x,y,a,b,hgt,z=0,rot=0,gap=2.2):
    t=np.linspace(0,2*np.pi,40,endpoint=False); c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot))
    X=R.P([(x+a*math.cos(u)*c-b*math.sin(u)*s,y+a*math.cos(u)*s+b*math.sin(u)*c) for u in t]); m,bx=mask(R,X); y0,y1,x0,x1=bx
    if not m.any(): return
    d=nd.distance_transform_edt(m); u=np.clip(d/d.max(),0,1); merge(R,(hgt*R.k*R.q*np.sqrt(1-(1-u)**2)).astype(np.float32),m,z,gap,bx)
def line(R,pts,w,dep):
    """a groove (dep>0) or a raised thread (dep<0)"""
    X=R.P(cr(pts)); w=w*R.k*R.q; dep=dep*R.k*R.q; m=w*2+3
    x0,x1=int(max(0,X[:,0].min()-m)),int(min(R.W,X[:,0].max()+m)); y0,y1=int(max(0,X[:,1].min()-m)),int(min(R.H,X[:,1].max()+m))
    if x1<=x0 or y1<=y0:return
    im=Image.new('L',((x1-x0)*3,(y1-y0)*3),255); ImageDraw.Draw(im).line([((a-x0)*3,(b-y0)*3) for a,b in X],fill=0,width=1)
    d=nd.distance_transform_edt(np.array(im)>0)[1::3,1::3]/3; R.h[y0:y1,x0:x1]-=dep*np.exp(-(d/(w*.6))**2)
def fbm(R,seed,o=((90,1),(38,.5),(14,.25),(5,.12))):
    r=np.random.default_rng(seed); s=np.zeros_like(R.h)
    for f,a in o:
        n=nd.gaussian_filter(r.standard_normal((R.H,R.W)).astype(np.float32),f*R.q/2); s+=a*n/n.std()
    return s
def light(h,q,lx,ly,lz,rad,amb=(.05,.045,.06),col=(1.,.52,.2),shadow=True,alb=None):
    gy,gx=np.gradient(h); n=np.dstack([-gx,-gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    H,W=h.shape; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); L=np.dstack([lx*q-xx,ly*q-yy,lz*q-h]); D=np.linalg.norm(L,axis=2); L/=D[...,None]
    df=np.clip((n*L).sum(2),0,1); sh=np.ones_like(h)
    if shadow:
        for i in range(1,30):
            t=i*2.6*q; px=np.clip(xx+L[...,0]*t,0,W-1); py=np.clip(yy+L[...,1]*t,0,H-1); hh=nd.map_coordinates(h,[py,px],order=1)
            sh=np.minimum(sh,np.clip(1-(hh-(h+L[...,2]*t))/(2.5*q+t*.12),0,1))
    ao=np.clip(1-(nd.gaussian_filter(h,9*q)-h)/(16*q),.25,1.12)*np.clip(1-(nd.gaussian_filter(h,26*q)-h)/(48*q),.35,1.1)
    fall=1/(1+(D/(rad*q))**2); hv=n[...,2:3]; Hh=L+np.array([0,0,1]); Hh/=np.linalg.norm(Hh,axis=2,keepdims=True); sp=np.clip((n*Hh).sum(2),0,1)**22
    a=alb if alb is not None else 1
    I=(df*sh*fall*2.5*ao*a)[...,None]*np.array(col)+(ao*a)[...,None]*np.array(amb)*(.4+.6*hv)+(sp*sh*fall*.32)[...,None]*np.array(col)
    I=1-np.exp(-I*1.05); return (np.clip(I,0,1)**(1/1.75)*255).astype(np.uint8)
