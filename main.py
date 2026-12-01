import os,sys,json,urllib.request as u
D=((1,-1),(1,1),(-1,-1),(-1,1))
C=(15<<28,15)
T=[-1]*128;U=[-1]*128
for q in range(32):
 r,f=q//4,(q%4)*2+q//4%2
 for d,(a,e) in enumerate(D):
  r1,f1=r+a,f+e
  if 0<=r1<8 and 0<=f1<8:T[q*4+d]=r1*4+f1//2
  r2,f2=r+2*a,f+2*e
  if 0<=r2<8 and 0<=f2<8:U[q*4+d]=r2*4+f2//2
P=[ord(c)-98 for c in 'ajfjbbbacggdfiiehllimpplqrrrbbba']
Q=[ord(c)-103 for c in 'agjdgmjdgmpjmspjjpsmjpmgdjmgdjga']
def J(s,i,g,f,l,o,t,p,c,m,v):
 y=0
 for d in range(f,l+1):
  z=U[i*4+d]
  if z<0 or o>>z&1:continue
  w=T[i*4+d]
  if not t>>w&1:continue
  y=1;q=p|1<<w
  if not g and c>>z&1:
   if (s,z,q) not in v:m.append(s|z<<5|1024|q<<11);v.add((s,z,q))
  else:J(s,z,g,f,l,o&~(1<<w),t&~(1<<w),q,c,m,v)
 if not y and p:
  x=(s,i,p)
  if x not in v:m.append(s|i<<5|p<<11);v.add(x)
def G(b,w,k,s):
 u,t=((b,w),(w,b))[s];o=b|w;c=C[s];a=2*s;m=[];v=set()
 x=u
 while x:
  i=(x&-x).bit_length()-1;x&=x-1;g=k>>i&1;f=0 if g else a;l=3 if g else a+1
  J(i,i,g,f,l,o&~(1<<i),t,0,c,m,v)
 if m:return m
 x=u
 while x:
  i=(x&-x).bit_length()-1;x&=x-1;g=k>>i&1;f=0 if g else a;l=3 if g else a+1
  for d in range(f,l+1):
   y=T[i*4+d]
   if y>=0 and not o>>y&1:m.append(i|y<<5|(not g and c>>y&1)<<10)
 return m
def M(b,w,k,s,v):
 f=v&31;t=v>>5&31;r=v>>10&1;p=v>>11;g=k>>f&1
 if s==0:b=b&~(1<<f)|1<<t;w&=~p
 else:w=w&~(1<<f)|1<<t;b&=~p
 k&=~p
 if g:k=k&~(1<<f)|1<<t
 elif r:k|=1<<t
 return b,w,k,1-s
def V(b,w,k,s):
 x=y=n=0;z=b|w
 while z:
  i=(z&-z).bit_length()-1;z&=z-1;n+=1
  if b>>i&1:j=i;sg=1
  else:j=31-i;sg=-1
  if k>>i&1:x+=sg*200;y+=sg*Q[j]
  else:x+=sg*100;y+=sg*P[j]
 r=x+y+int(x*(24-n)/96)
 return r if s==0 else -r
def F(p):
 a=p.split();b=w=k=0
 for i,ch in enumerate(a[0]):
  if ch in 'bB':b|=1<<i
  if ch in 'wW':w|=1<<i
  if ch.isupper():k|=1<<i
 return b,w,k,0 if a[1]=='b' else 1,int(a[2])
class E(Exception):pass
def B(b,w,k,s,q,g):
 Tt={};L=[[0,0]for _ in range(129)];D=[0];lm=[0]
 def O(mv,pl,tm,k,s):
  def S(v):
   c=v>>11
   if v==tm:return 600000
   if c:return 500000+bin(c).count('1')*16+bin(c&k).count('1')*8+(v>>10&1)*4
   return 400000 if v>>10&1 else 300001 if v==L[pl][0] else 300000 if v==L[pl][1] else 0
  return sorted(mv,key=S,reverse=True)
 def R(b,w,k,s,q,g,d,a,e,pl):
  D[0]+=1
  if lm[0] and D[0]>=lm[0]:raise E
  if q>=40:return 0
  mv=G(b,w,k,s)
  if not mv or g>=400:return pl-100000 if not mv else 0
  c=mv[0]>>11
  if pl>=128 or (d<=0 and not c):return V(b,w,k,s)
  if d<0:d=0
  K=b|w<<32|k<<64|s<<96|q<<97|g<<104;z=Tt.get(K);tm=z[3] if z else 0
  if z and z[0]>=d and (z[2]==1 or z[2]==2 and z[1]>=e or z[2]==3 and z[1]<=a):return z[1]
  mv=O(mv,pl,tm,k,s);a0=a;be=-100001;bm=0
  for v in mv:
   r=-R(*M(b,w,k,s,v),0 if v>>11 else q+1,g+1,d-1,-e,-a,pl+1);be,bm=(r,v) if r>be else (be,bm);a=max(a,r)
   if a>=e and not v>>11 and not v>>10&1:L[pl][1]=L[pl][0];L[pl][0]=v
   if a>=e:break
  Tt[K]=(d,be,3 if be<=a0 else 2 if be>=e else 1,bm);return be
 mv=G(b,w,k,s);o=mv[:]
 if len(mv)==1:return mv[0]
 for d in range(1,65):
  lm[0]=12000 if d>1 else 0;a=-100001;sc={}
  try:
   for v in o:r=-R(*M(b,w,k,s,v),0 if v>>11 else q+1,g+1,d-1,-100001,-a,1);sc[v]=r;a=max(a,r)
  except E:break
  else:o=sorted(o,key=lambda v:-sc[v]);be=o[0]
  if sc[be]>=99872:break
 return be
E_=os.getenv("MAKEFUN_ENV_URL")
if not E_:sys.exit(1)
def W(p,bo={}):
 try:
  q=u.Request(E_+p,json.dumps(bo).encode(),{"Content-Type":"application/json"})
  return json.load(u.urlopen(q))
 except Exception:return None
def S_(a):return (int(a[1])-1)*4+(ord(a[0])-97)//2
def K(m):
 a=[S_(m[i:i+2]) for i in range(0,len(m),2)];p=0
 for x,y in zip(a,a[1:]):
  if abs(x//4-y//4)==2:r=(x//4+y//4)//2;f=((x%4)*2+x//4%2+(y%4)*2+y//4%2)//2;p|=1<<r*4+f//2
 return a[0],a[-1],p
def H_(g):
 b,w,k,s,q=F(g["position"]);v=B(b,w,k,s,q,g["plies"])
 for m in g["legal_moves"]:
  if K(m)==(v&31,v>>5&31,v>>11):return m
 return g["legal_moves"][0]
while 1:
 g=W("/game")
 if not g or g.get("status")=="done":break
 while g and g.get("status")=="your_move":
  m=H_(g)
  if W("/move",{"move":m}) is None and W("/move",{"move":g["legal_moves"][0]}) is None:sys.exit(1)
  g=W("/game")
