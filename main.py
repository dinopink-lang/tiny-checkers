import json,os,urllib.request as u
D=((1,-1),(1,1),(-1,-1),(-1,1))
C=(15<<28,15)
T=[-1]*128;U=[-1]*128
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d,(a,b) in enumerate(D):
  r1,f1=r+a,f+b
  if 0<=r1<8 and 0<=f1<8:
   T[q*4+d]=r1*4+f1//2;r2,f2=r+2*a,f+2*b
   if 0<=r2<8 and 0<=f2<8:U[q*4+d]=r2*4+f2//2
P=[ord(c)-98 for c in 'ajfjbbbacggdfiiehllimpplqrrrbbba']
Q=[ord(c)-103 for c in 'agjdgmjdgmpjmspjjpsmjpmgdjmgdjga']
def G(b,w,k,s):
 u,t=(b,w) if s==0 else (w,b);o=b|w;c=C[s];a=0 if s==0 else 2;m=[];n=[];v=set();q=u
 while q:
  x=q&-q;q^=x;i=x.bit_length()-1;g=(k>>i)&1;f=0 if g else a;l=3 if g else a+1;J(i,i,g,f,l,o&~x,t,0,c,m,v)
  for d in range(f,l+1):
   y=T[i*4+d]
   if y>=0 and not o>>y&1:n.append(i|y<<5|(not g and(c>>y&1))<<10)
 return m or n
def J(s,i,g,f,l,o,t,p,c,m,v):
 y=0
 for d in range(f,l+1):
  z=U[i*4+d]
  if z<0 or o>>z&1:continue
  w=T[i*4+d]
  if not t>>w&1:continue
  y=1;q=p|1<<w
  if not g and c>>z&1:
   e=(s,z,q)
   if e not in v:v.add(e);m.append(s|z<<5|1024|q<<11)
  else:J(s,z,g,f,l,o&~(1<<w),t&~(1<<w),q,c,m,v)
 if not y and p:
  e=(s,i,p)
  if e not in v:v.add(e);m.append(s|i<<5|p<<11)
def M(b,w,k,s,v):
 f=v&31;t=v>>5&31;r=v>>10&1;p=v>>11;g=k>>f&1
 b,w=(b&~(1<<f)|1<<t,w&~p) if s==0 else (b&~p,w&~(1<<f)|1<<t)
 k&=~p
 if g:k=k&~(1<<f)|1<<t
 elif r:k|=1<<t
 return b,w,k,1-s
def V(b,w,k,s):
 x=y=0;z=b|w;n=z.bit_count()
 while z:
  q=z&-z;z^=q;i=q.bit_length()-1
  if b>>i&1:j=i;sg=1
  else:j=31-i;sg=-1
  if k>>i&1:x+=sg*200;y+=sg*Q[j]
  else:x+=sg*100;y+=sg*P[j]
 r=x+y+int(x*(24-n)/96)
 return r if s==0 else -r
def F(p):
 a=p.split();b=w=k=0
 for i,h in enumerate(a[0]):
  if h=='.':continue
  if h in 'bB':b|=1<<i
  else:w|=1<<i
  if h.isupper():k|=1<<i
 return b,w,k,0 if a[1]=='b' else 1,int(a[2])
class E(Exception):pass
def B(b,w,k,s,q,g):
 Tt={};L=[[0,0] for _ in range(129)];D=[0];lm=[0]
 def O(mv,pl,tm,k,s):
  def sc(v):
   c=v>>11
   return 600000 if v==tm else 500000+c.bit_count()*16+(c&k).bit_count()*8+(v>>10&1)*4 if c else 400000 if v>>10&1 else 300001 if v==L[pl][0] else 300000 if v==L[pl][1] else 0
  mv.sort(key=sc,reverse=True);return mv
 def R(b,w,k,s,q,g,d,a,e,pl):
  D[0]+=1
  if lm[0] and D[0]>=lm[0]:raise E
  if q>=40:return 0
  mv=G(b,w,k,s)
  if not mv:return pl-100000
  if g>=400:return 0
  c=mv[0]>>11
  if pl>=128 or d<=0 and not c:return V(b,w,k,s)
  if d<0:d=0
  y=b|w<<32|k<<64|s<<96|q<<97|g<<104;tm=-1;z=Tt.get(y)
  if z and z[0]>=d and(z[2]==1 or z[2]==2 and z[1]>=e or z[2]==3 and z[1]<=a):return z[1]
  if z:tm=z[3]
  mv=O(mv,pl,tm,k,s);a0=a;be=-100001;bm=mv[0]
  for v in mv:
   nb,nw,nk,ns=M(b,w,k,s,v);r=-R(nb,nw,nk,ns,0 if v>>11 else q+1,g+1,d-1,-e,-a,pl+1)
   if r>be:be=r;bm=v
   if r>a:a=r
   if a>=e:
    if not v>>11 and not v>>10&1:
     if L[pl][0]!=v:L[pl][1]=L[pl][0];L[pl][0]=v
    break
  f=3 if be<=a0 else 2 if be>=e else 1;Tt[y]=(d,be,f,bm)
  return be
 mv=G(b,w,k,s)
 if len(mv)==1:return mv[0]
 o=mv[:]
 for d in range(1,65):
  lm[0]=12000 if d>1 else 0;a=-100001;sc={}
  try:
   for v in o:
    nb,nw,nk,ns=M(b,w,k,s,v);r=-R(nb,nw,nk,ns,0 if v>>11 else q+1,g+1,d-1,-100001,-a,1);sc[v]=r
    if r>a:a=r
  except E:break
  o=sorted(sc,key=sc.get,reverse=True);be=o[0]
  if sc[be]>=99872:break
 return be
# Env driver.
V_=os.environ.get("MAKEFUN_ENV_URL") or exit(1)
def W(p,bo={}):
 try:
  with u.urlopen(V_+p,json.dumps(bo).encode()) as r:return json.load(r)
 except Exception:return None
def S_(n):return (int(n[1])-1)*4+(ord(n[0])-97)//2
def K(m):
 a=[m[i:i+2] for i in range(0,len(m),2)];f=S_(a[0]);t=S_(a[-1]);c=0
 for x,y in zip(a,a[1:]):
  if abs(int(y[1])-int(x[1]))==2:
   mf=(ord(x[0])+ord(y[0])-194)//2;mr=(int(x[1])+int(y[1]))//2-1;c|=1<<(mr*4+mf//2)
 return f,t,c
def H_(g):
 b,w,k,s,q=F(g["position"]);v=B(b,w,k,s,q,g["plies"])
 y=(v&31,v>>5&31,v>>11)
 return next((m for m in g["legal_moves"] if K(m)==y),g["legal_moves"][0])
while 1:
 g=W("/game")
 if not g or g["status"]=="done":break
 while g["status"]=="your_move":
  g=W("/move",{"game":g["game"],"move":H_(g)}) or W("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  if not g:exit(1)
