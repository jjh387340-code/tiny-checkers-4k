import json,os,urllib.request
E=os.environ["MAKEFUN_ENV_URL"]
A=100000;V=200;N=12000
S=[-1]*128;J=[-1]*128
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d in range(4):
  a=1 if d&1 else -1;b=1 if d<2 else -1
  x=f+a;y=r+b
  if 0<=x<8 and 0<=y<8:S[s*4+d]=y*4+(x>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[s*4+d]=y*4+(x>>1)
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
Q=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
T={};H={};C=[0];Z=[1e9]
def L(m):return(m&-m).bit_length()-1
class X(Exception):pass
def j(a,b,k,f,l,o,t,c,r,z):
 L=len(z)
 for d in range(f,l+1):
  e=J[b*4+d]
  if e<0 or o>>e&1:continue
  g=S[b*4+d]
  if not t>>g&1:continue
  u=c|1<<g
  if not k and r>>e&1:z.append(a|e<<5|u<<10|1<<42)
  else:j(a,e,k,f,l,o&~(1<<g),t&~(1<<g),u,r,z)
 if len(z)==L and c:z.append(a|b<<5|c<<10)
def g(B,W,K,y):
 u=B if y==0 else W;t=W if y==0 else B;r=0xF0000000 if y==0 else 15;f=0 if y==0 else 2;o=B|W;z=[];m=u
 while m:
  q=L(m);m&=m-1;k=(K>>q)&1
  j(q,q,k,0 if k else f,3 if k else f+1,o&~(1<<q),t,0,r,z)
 if z:return z
 m=u
 while m:
  q=L(m);m&=m-1;k=(K>>q)&1
  for d in range(0 if k else f,4 if k else f+2):
   e=S[q*4+d]
   if e>=0 and not o>>e&1:z.append(q|e<<5|(1<<42 if not k and r>>e&1 else 0))
 return z
def p(B,W,K,y,m):
 a=m&31;b=(m>>5)&31;c=(m>>10)&0xFFFFFFFF;d=m>>42
 if y==0:B=(B&~(1<<a))|(1<<b);W&=~c
 else:W=(W&~(1<<a))|(1<<b);B&=~c
 K&=~c
 if (K>>a)&1:K=(K&~(1<<a))|(1<<b)
 elif d:K|=1<<b
 return B,W,K
def v(B,W,K,y):
 a=b=0;n=0;m=B
 while m:
  q=L(m);m&=m-1;n+=1
  if (K>>q)&1:a+=V;b+=Q[q]
  else:a+=100;b+=P[q]
 m=W
 while m:
  q=L(m);m&=m-1;n+=1
  if (K>>q)&1:a-=V;b-=Q[31-q]
  else:a-=100;b-=P[31-q]
 s=a+b+int(a*(24-n)/96)
 return s if y==0 else -s
def n(B,W,K,y,q,d,a,b,e,h):
 C[0]+=1
 if C[0]>Z[0]:raise X
 if q>=40:return 0
 z=g(B,W,K,y)
 if not z:return -A+e
 if h+e>=400:return 0
 t=bool((z[0]>>10)&0xFFFFFFFF)
 if d<=0 and not t:return v(B,W,K,y)
 if d<0:d=0
 k=(B,W,K,y,q);w=T.get(k);u=-1
 if w and w[0]>=d:
  s=w[2]
  if s>A-200:s-=e
  elif s<-A+200:s+=e
  if w[1]==0 or(w[1]==1 and s>=b)or(w[1]==2 and s<=a):return s
  u=w[3]
 def o(m):
  if m==u:return 1<<30
  c=(m>>10)&0xFFFFFFFF
  if c:return(1<<28)+c.bit_count()*4+(K&c).bit_count()*2+(m>>42)
  if m>>42:return 1<<27
  return H.get(y*1024+(m&1023),0)
 z.sort(key=o,reverse=True)
 f=-A-1;i=z[0];c=a
 for m in z:
  B2,W2,K2=p(B,W,K,y,m)
  s=-n(B2,W2,K2,y^1,0 if(m>>10)&0xFFFFFFFF else q+1,d-1,-b,-a,e+1,h)
  if s>f:f=s;i=m
  if s>a:a=s
  if a>=b:
   if not(m>>10)&0xFFFFFFFF and not m>>42:
    x=y*1024+(m&1023);H[x]=H.get(x,0)+d*d+1
   break
 F=2 if f<=c else(1 if f>=b else 0)
 T[k]=(d,F,f+e if f>A-200 else(f-e if f<-A+200 else f),i)
 return f
def R(B,W,K,y,q,h):
 if len(T)>2e5:T.clear()
 z=g(B,W,K,y)
 if len(z)==1:return z[0]
 z.sort(key=lambda m:m>>10,reverse=True)
 F=z[0];C[0]=0
 for d in range(1,17):
  Z[0]=1e9 if d==1 else N
  try:
   a=-A-1;s=[]
   for m in z:
    B2,W2,K2=p(B,W,K,y,m)
    t=-n(B2,W2,K2,y^1,0 if(m>>10)&0xFFFFFFFF else q+1,d-1,-A-1,-a,1,h)
    s.append((t,m))
    if t>a:a=t
   s.sort(key=lambda t:-t[0]);z=[m for _,m in s];F=z[0]
   if s[0][0]>=A-200:break
  except X:break
 return F
def I(x):return(ord(x[1])-49)*4+((ord(x[0])-97)>>1)
def M(t,a,b,c):
 q=[t[i:i+2]for i in range(0,len(t),2)]
 if I(q[0])!=a or I(q[-1])!=b:return 0
 d=0
 for x,y in zip(q,q[1:]):
  if abs(ord(y[1])-ord(x[1]))==2:
   f=(ord(x[0])+ord(y[0]))//2-97;r=(ord(x[1])+ord(y[1]))//2-49;d|=1<<(r*4+(f>>1))
 return d==c
def O(p,b):
 with urllib.request.urlopen(E+p,json.dumps(b).encode())as r:return json.load(r)
def U(s,l,p):
 a,b,q=s.split();B=W=K=0
 for i,ch in enumerate(a):
  k='bBwW'.find(ch)
  if k>=0:
   if k<2:B|=1<<i
   else:W|=1<<i
   if k&1:K|=1<<i
 y=0 if b=='b' else 1;m=R(B,W,K,y,int(q),p);a=m&31;b=(m>>5)&31;c=(m>>10)&0xFFFFFFFF
 for t in l:
  if M(t,a,b,c):return t
 return l[0]
while(d:=O("/game",{}))["status"]!="done":
 while d["status"]=="your_move":d=O("/move",{"game":d["game"],"move":U(d["position"],d["legal_moves"],d["plies"])})
