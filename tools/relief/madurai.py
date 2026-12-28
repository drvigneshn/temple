import kit; from kit import *
R=new(1200,1000,float(sys.argv[1]) if len(sys.argv)>1 else 1.5,17)
# the marriage hall: base, two pillars, an arch with leaves
blob(R,[(60,905),(1140,905),(1155,960),(45,960)],26,2,edge=12,smooth=False)
for x in range(100,1130,60): ell(R,x,932,15,13,8,22)
for x in(112,1088):
    blob(R,[(x-28,900),(x-28,190),(x+28,190),(x+28,900)],24,2,edge=14,smooth=False)
    for y in(210,250,540,580,850): blob(R,[(x-38,y-10),(x+38,y-10),(x+38,y+10),(x-38,y+10)],14,18,edge=8,smooth=False)
    for y in range(300,520,44): ell(R,x,y,15,15,8,24)
    for y in range(620,840,44): blob(R,[(x,y-18),(x+16,y),(x,y+18),(x-16,y)],8,24,smooth=False)
t=np.linspace(math.pi,0,26); tube(R,[(600+470*math.cos(a),196-120*math.sin(a),13) for a in t],14,.8); tube(R,[(600+438*math.cos(a),204-104*math.sin(a),7) for a in t],14,.8)
for a in np.linspace(math.pi*.97,math.pi*.03,27):
    x,y=600+438*math.cos(a),206-104*math.sin(a); tube(R,[(x,y,3),(x+1,y+18,7),(x,y+38,1.6)],16,.6)
def feet(x,s=1.33): return R.at(x,890,s)
# Vishnu, on the left, pours the water; four arms
with feet(270):
    tube(R,[(-50,-330,17),(-92,-316,15),(-104,-372,11)],10); tube(R,[(50,-330,17),(84,-330,15),(96,-388,11)],10)
    with R.at(-106,-392): 
        ell(R,0,-8,21,21,10,18); 
        for a in range(0,360,45): line(R,[(0,-8),(17*math.cos(math.radians(a)),-8+17*math.sin(math.radians(a)))],1.4,3); 
        for a in range(0,360,45): tube(R,[(20*math.cos(math.radians(a)),-8+20*math.sin(math.radians(a)),4),(30*math.cos(math.radians(a)),-8+30*math.sin(math.radians(a)),1)],18,.7,gap=.8)
    with R.at(97,-404): tube(R,[(0,16,3),(2,4,13),(-1,-10,12),(1,-24,5),(1,-32,1.6)],18); line(R,[(-10,-8),(0,-3),(11,-9)],1.4,3); line(R,[(-8,-16),(0,-12),(8,-17)],1.4,3)
    stand(24,'m',crownh=74); arm([(-56,-334),(-90,-276),(-58,-226)],z=40); hand(-58,-228,130,58,.8,kind='fist')
    arm([(56,-334),(84,-272),(128,-262)],z=46); hand(124,-262,80,66,.85,kind='fist')
    ell(R,148,-268,15,17,14,70); tube(R,[(148,-284,7),(148,-294,9)],72); tube(R,[(160,-272,5),(174,-280,4),(178,-272,3)],76)
# the bride, looking down
with feet(560,1.22):
    stand(26,'f',crownh=62,tilt=9,bend=-6); arm([(-46,-332),(-76,-276),(-40,-234)],(16,13,13,9),42); hand(-42,-238,64,60,.72,kind='fist')
    tube(R,[(-32,-250,3),(-46,-282,3),(-40,-312,3)],72); ell(R,-38,-320,12,14,12,70); 
    for s in(-1,0,1): line(R,[(-38,-308),(-38+s*7,-322),(-38+s*4,-333)],1.2,2.4)
    arm([(46,-332),(76,-276),(108,-246)],(16,13,13,9),44)
# Shiva; the hands joined
with feet(850):
    tube(R,[(-50,-330,17),(-86,-338,15),(-94,-392,11)],10); tube(R,[(50,-330,17),(94,-318,15),(108,-372,11)],10)
    with R.at(110,-392):  # deer
        tube(R,[(-10,6,6),(4,-6,7),(12,-20,5)],18); tube(R,[(12,-20,5),(22,-20,3)],20); 
        for p in([(-10,6,3),(-14,18,2)],[(-4,2,3),(-2,16,2)],[(6,-4,3),(16,4,2)]): tube(R,p,18)
        for s in(0,7): tube(R,[(8+s*.6,-24,2),(4+s,-36,1)],18)
    with R.at(-94,-406): tube(R,[(0,14,4),(0,-26,4)],18); blob(R,[(0,-26),(20,-34),(22,-8),(0,-14)],8,20,smooth=False)
    stand(24,'m',crownh=66,tilt=-4)
    with R.at(-1.4,-408,1.12,-4):
        for r in(11,): tube(R,[(22+r*math.cos(a),-56+r*math.sin(a),3.4*math.sin((a-.2)/3.6*math.pi)+.6) for a in np.linspace(.2,3.8,12)],56,.8,gap=1)
    arm([(56,-334),(88,-280),(80,-316)],z=42); hand(80,-312,4,62,.85)
    arm([(-56,-334),(-88,-272),(-122,-232)],z=44)
with R.at(690,588): hand(-6,4,78,74,1.0); hand(16,2,-80,84,1.0,flip=True)
# the water that gives her away
for k in(-3,3): tube(R,[(506,520+k,2.6),(560,536+k,2.4),(620,560+k,2.4),(676,592+k,2.4)],74,.8,gap=.5)
# the fire
with R.at(705,888,.8):
    blob(R,[(-46,0),(46,0),(36,-26),(-36,-26)],16,34,smooth=False)
    for x,h in((-22,46),(-8,72),(8,80),(22,50)): tube(R,[(x,-24,10),(x+4,-24-h*.5,8),(x-3,-24-h,1.4)],36)
finish('madurai',(.55,.3),230,400)
