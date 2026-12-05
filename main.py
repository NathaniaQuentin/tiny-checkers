import json,os,sys,urllib.request as q
U=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
R=[i//4 for i in range(32)]
C=[(i%4)*2+R[i]%2 for i in range(32)]
N={F[C[i]]+str(R[i]+1):i for i in range(32)}
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[];J=[]
for i in range(32):
 s=[];j=[]
 for dr,df in D:
  r=R[i]+dr;f=C[i]+df
  if 0<=r<8 and 0<=f<8:
   t=r*4+f//2;s.append(t)
   r2=r+dr;f2=f+df
   j.append((t,r2*4+f2//2) if 0<=r2<8 and 0<=f2<8 else None)
  else:s.append(-1);j.append(None)
 S.append(s);J.append(j)
PM=tuple([6,2,4,7,11,16,22,30][R[i]]+(3 if 2<=C[i]<=5 else 0) for i in range(32))
PK=tuple(max(0,8-int(abs(C[i]-3.5)+abs(R[i]-3.5))) for i in range(32))
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i]
  elif p==2:s+=175+PK[i]
  elif p==3:s-=100+PM[31-i]
  elif p==4:s-=175+PK[31-i]
 return s
def ds(p):return (0,1) if p==1 else (2,3) if p==3 else (0,1,2,3)
def cp(b,sd,i,pa,ca):
 p=b[i];f=0
 for d in ds(p):
  x=J[i][d]
  if x and b[x[0]] and (b[x[0]]<3)!=(sd>0) and not b[x[1]]:
   f=1;v=b[x[0]];b[x[0]]=0;b[i]=0;np=p;cr=0
   if p==1 and R[x[1]]==7:np=2;cr=1
   if p==3 and R[x[1]]==0:np=4;cr=1
   b[x[1]]=np
   if cr:yield pa+(x[1],),ca+(x[0],)
   else:yield from cp(b,sd,x[1],pa+(x[1],),ca+(x[0],))
   b[x[1]]=0;b[i]=p;b[x[0]]=v
 if not f and len(pa)>1:yield pa,ca
def gn(b,sd,co=0):
 m=[]
 for i,p in enumerate(b):
  if p and (p<3)==(sd>0):m+=cp(b,sd,i,(i,),())
 if m or co:return m
 for i,p in enumerate(b):
  if p and (p<3)==(sd>0):
   for d in ds(p):
    t=S[i][d]
    if t>=0 and not b[t]:m.append(((i,t),()))
 return m
T={}
G=[0,20000,0]
class A(Exception):pass
def do(b,m):
 p=b[m[0][0]];cs=[]
 for c in m[1]:cs.append(b[c]);b[c]=0
 b[m[0][0]]=0;l=m[0][-1];np=p
 if p==1 and R[l]==7:np=2
 elif p==3 and R[l]==0:np=4
 b[l]=np;return p,cs
def un(b,m,p,cs):
 l=m[0][-1];b[l]=0;b[m[0][0]]=p
 for c,v in zip(m[1],cs):b[c]=v
def qs(b,sd,a,be,nc):
 G[0]+=1
 if G[0]>G[1]:raise A
 if nc>=40:return 0
 ms=gn(b,sd,1)
 mm=len(ms) if ms else len(gn(b,sd))
 if not mm:return -9999+G[2]
 s=ev(b)*sd+3*(mm-len(gn(b,-sd)))
 if s>=be:return be
 if s>a:a=s
 for m in ms:
  p,cs=do(b,m);v=-qs(b,-sd,-be,-a,0);un(b,m,p,cs)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,sd,d,a,be,nc):
 G[0]+=1
 if G[0]>G[1]:raise A
 if nc>=40:return 0
 if d<=0:return qs(b,sd,a,be,nc)
 k=(bytes(b),sd);e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:be=min(be,e[2])
  if a>=be:return e[2]
 ms=gn(b,sd)
 if not ms:return -9999+G[2]-d
 if e and e[3]:ms.sort(key=lambda m:m!=e[3])
 ms.sort(key=lambda m:-len(m[1]))
 bv=-10**9;bm=0;a0=a;fl=2
 for m in ms:
  p,cs=do(b,m);v=-sr(b,-sd,d-1,-be,-a,0 if m[1] else nc+1);un(b,m,p,cs)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:fl=1;break
 else:fl=0 if bv>a0 else 2
 T[k]=(d,fl,bv,bm)
 return bv
def ch(pos,legal):
 if len(legal)==1:return legal[0]
 f=pos.split();b=[0]*32
 mp={'.':0,'b':1,'B':2,'w':3,'W':4}
 for i,x in enumerate(f[0]):b[i]=mp[x]
 sd=1 if f[1]=='b' else -1;nc=int(f[2])
 rm=[]
 for mv in legal:
  pa=tuple(N[mv[i:i+2]] for i in range(0,len(mv),2));ca=[]
  for x,y in zip(pa,pa[1:]):
   mr=(R[x]+R[y])//2;mf=(C[x]+C[y])//2;ca.append(mr*4+mf//2)
  rm.append((pa,tuple(ca)))
 G[0]=0;bm=rm[0]
 for D0 in range(1,8):
  G[2]=D0;bv=-10**9;bd=bm
  try:
   rm.sort(key=lambda m:m!=bd)
   for m in rm:
    p,cs=do(b,m);v=-sr(b,-sd,D0-1,-10**9,-bv,0 if m[1] else nc+1);un(b,m,p,cs)
    if v>bv:bv=v;bd=m
   bm=bd
  except A:break
 return ''.join(F[C[i]]+str(R[i]+1) for i in bm[0])
def post(p,body):
 r=q.Request(U+p,data=json.dumps(body).encode(),headers={'content-type':'application/json'})
 try:
  with q.urlopen(r) as s:return json.load(s)
 except Exception as e:sys.exit(str(e))
while True:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=post('/move',{'game':g['game'],'move':ch(g['position'],g['legal_moves'])})
 print('game',g['game'],g.get('outcome'),file=sys.stderr)
