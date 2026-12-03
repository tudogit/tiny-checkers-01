import json,os,urllib.request
U=os.getenv("MAKEFUN_ENV_URL")
M=10**5;KV=130;BD=4500
def P(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode())
 with urllib.request.urlopen(r) as x:return json.load(x)
SQ={1<<i:i for i in range(32)}
CR=[15<<28,15];TB=[];FB=[];BB=[]
def MP(r,f):
 m=r*-~r//2+4*(2<=r<=5>=f>=2)-2*(f in(0,7))
 return m+(8*(f in(2,6))+4*(f==4))*(r==0)
VL=[[],[],[],[]];VM=[100,KV,-100,-KV]
for q in range(32):
 r,f=q>>2,((q&3)<<1)|(q>>2&1);t=[];u=[];v=[]
 for d,(a,b)in enumerate([(1,-1),(1,1),(-1,-1),(-1,1)]):
  r1,f1=r+a,f+b
  if 0<=r1<8>f1>=0:
   to=r1*4+(f1>>1);r2,f2=r1+a,f1+b
   ld=r2*4+(f2>>1)if 0<=r2<8>f2>=0 else-1
   e=(1<<to,to,1<<ld if~ld else 0,ld);t.append(e);(u if d<2 else v).append(e)
 TB.append(t);FB.append(u);BB.append(v);k=4*min(f,7-f,r,7-r)-8;a=100+MP(r,f);b=KV+k;VL[0].append(a);VL[1].append(b);VL[2].append(-100-MP(7-r,7-f));VL[3].append(-b)
def JP(s0,q,kg,tt,oc,th,tk,cr,o):
 an=0
 for mb,to,lb,l in tt[q]:
  if not lb or oc&lb or not th&mb:continue
  an=1;t=tk|mb
  if not kg and cr&lb:o.append(s0|l<<5|1024|t<<11)
  else:JP(s0,l,kg,tt,oc&~mb,th&~mb,t,cr,o)
 if not an and tk:o.append(s0|q<<5|tk<<11)
def GN(b,w,k,sd):
 us,th=(b,w)if sd==0 else(w,b);oc=us|th;cr=CR[sd];o=[]
 m=us
 while m:
  bt=m&-m;m^=bt;q=SQ[bt];kg=k&bt
  JP(q,q,kg,TB if kg else FB if sd==0 else BB,oc^bt,th,0,cr,o)
 if not o:
  m=us
  while m:
   bt=m&-m;m^=bt;q=SQ[bt];kg=k&bt
   for tb,t,lb,l in TB[q]if kg else FB[q]if sd==0 else BB[q]:
    if not oc&tb:o.append(q|t<<5|((not kg and cr&tb>0)<<10))
 return o
def EV0(b,w,k):
 e=t=c=0;m=b|w
 while m:
  bt=m&-m;m^=bt;i=2*(w&bt>0)+(k&bt>0);e+=VL[i][SQ[bt]];t+=VM[i];c+=1
 return e+t*(24-c)//64
def AM(b,w,k,sd,mv):
 fr=mv&31;to=mv>>5&31;cw=mv>>10&1;cp=mv>>11;wk=k>>fr&1;x=1<<fr|1<<to
 if sd==0:b^=x;w&=~cp
 else:w^=x;b&=~cp
 k&=~cp
 if wk:k^=x
 elif cw:k|=1<<to
 return b,w,k
TT={};ND=0;LM=0;KL={}
def SR(b,w,k,sd,qt,gp,dp,al,be,pl):
 global ND
 ND+=1
 if ND>LM:raise TimeoutError
 if qt>=40:return 0
 if dp<0:dp=0
 key=(b,w,k,sd,qt);tm=0;en=TT.get(key)
 if en:
  ed,es,ef,em=en;tm=em
  if ed>=dp and(ef==0 or(ef==1 and es>=be)or(ef==2 and es<=al)):return es
 ms=GN(b,w,k,sd)
 if not ms:return-M+pl
 if gp>=400:return 0
 if dp<=0 and not ms[0]>>11:
  e=EV0(b,w,k);s=e if sd==0 else-e;return s-s*qt//80 if s>0 else s
 k1=KL.get(pl,0);ms.sort(key=lambda mv:(mv==tm,(mv>>11).bit_count()*8+((mv>>11)&k).bit_count()*2+(mv>>10&1)*6+(4 if mv==k1 else 0)),reverse=True)
 bs=-M-1;bm=ms[0];a0=al;th=sd^1
 for i,mv in enumerate(ms):
  cp=mv>>11
  b2,w2,k2=AM(b,w,k,sd,mv)
  nq=0 if cp else qt+1
  if i==0:s=-SR(b2,w2,k2,th,nq,gp+1,dp-1,-be,-al,pl+1)
  else:
   s=-SR(b2,w2,k2,th,nq,gp+1,dp-1,-al-1,-al,pl+1)
   if al<s<be:s=-SR(b2,w2,k2,th,nq,gp+1,dp-1,-be,-al,pl+1)
  if s>bs:bs,bm=s,mv
  if s>al:al=s
  if al>=be:
   if not cp:KL[pl]=mv
   break
 TT[key]=(dp,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def TM(lm,k,sd):
 pa=[(int(lm[i+1])-1)*4+((ord(lm[i])-97)>>1)for i in range(0,len(lm),2)];cp=0
 for a,b in zip(pa,pa[1:]):
  if abs((b>>2)-(a>>2))==2:cp|=next(mb for mb,to,lb,l in TB[a]if l==b)
 fr,to=pa[0],pa[-1]
 return fr|to<<5|(not k>>fr&1 and CR[sd]>>to&1)<<10|cp<<11
def CH(pos,gp,legal):
 global ND,LM,TT
 f=pos.split();b=w=k=0
 for q,ch in enumerate(f[0]):
  if ch=='.':continue
  t="bBwW".index(ch)
  if t<2:b|=1<<q
  else:w|=1<<q
  if t&1:k|=1<<q
 sd=f[1]!='b';qt=int(f[2])
 od=[(TM(lm,k,sd),lm)for lm in legal]
 if len(od)==1:return legal[0]
 if gp<5 or len(TT)>4e5:TT={}
 bd=BD*24//max((b|w).bit_count(),10)
 for d in range(1,65):
  LM=1<<60 if d==1 else bd;ND=0;al=-M-1;sc=[];tb=od[0]
  try:
   for mv,lm in od:
    b2,w2,k2=AM(b,w,k,sd,mv)
    s=-SR(b2,w2,k2,sd^1,0 if mv>>11 else qt+1,gp+1,d-1,-M-1,-al,1)
    sc.append((s,mv,lm))
    if s>al:al=s;tb=(mv,lm)
  except TimeoutError:break
  sc.sort(reverse=1);od=[(mv,lm)for s,mv,lm in sc];bs=tb
  if al>=M-130:break
 return bs[1]
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":CH(g["position"],g["plies"],g["legal_moves"])})
