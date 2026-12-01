import os,json,random,urllib.request
N=[[]for _ in range(32)]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8 and(x+y)%2==0:
   j=x*4+(y//2 if x%2==0 else(y-1)//2);x+=a;y+=b
   k=x*4+(y//2 if x%2==0 else(y-1)//2)if 0<=x<8 and 0<=y<8 else-1
   N[i].append((j,k,a))
M=["abcdefgh"[2*(i%4)+((i//4)&1)]+str(i//4+1)for i in range(32)]
R=random.Random(987654321)
Z=[[R.getrandbits(64)for _ in range(5)]for _ in range(32)]
K=175;B=9000;D=0;T={};H=[0]*1024;L=[0]*64
class A(Exception):pass
def P(t):
 p=t.split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b,1 if p[1]=="b" else-1
def C(b,s):
 o=[]
 def r(i,p,h,t):
  f=0
  for j,k,d in N[i]:
   if(p in(2,-2)or d==s)and k>=0 and b[j]*s<0 and b[k]==0:
    v=b[j];b[j]=0;b[i]=0;b[k]=p;q=h+[k];w=t+[j];x=k//4
    if(p==1 and x==7)or(p==-1 and x==0):b[k]=p*2;o.append((tuple(q),tuple(w)));b[k]=p
    else:r(k,p,q,w)
    b[k]=0;b[i]=p;b[j]=v;f=1
  if not f and len(h)>1:o.append((tuple(h),tuple(t)))
 for i,p in enumerate(b):
  if p*s>0:
   for j,k,d in N[i]:
    if(p in(2,-2)or d==s)and k>=0 and b[j]*s<0 and b[k]==0:
     v=b[j];b[j]=0;b[i]=0;b[k]=p;x=k//4
     if(p==1 and x==7)or(p==-1 and x==0):b[k]=p*2;o.append(((i,k),(j,)));b[k]=p
     else:r(k,p,[i,k],[j])
     b[k]=0;b[i]=p;b[j]=v
 return o
def G(b,s):
 c=C(b,s)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for j,k,d in N[i]:
    if(p in(2,-2)or d==s)and b[j]==0:m.append(((i,j),()))
 return m
def E(b):
 t=0;n=0;m=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;f=2*(i%4)+(r&1);c=3 if 2<=f<=5 else 0
   if p==1:t+=100+6*r+c+(4 if r==0 else 0);m+=100
   elif p==-1:t-=100+6*(7-r)+c+(4 if r==7 else 0);m-=100
   elif p==2:t+=K+(4 if 2<=r<=5 and 2<=f<=5 else 0);m+=K
   else:t-=K+(4 if 2<=r<=5 and 2<=f<=5 else 0);m-=K
 return t+m*(24-n)//32
def Y(b,m,h):
 p,c=m;q=b[p[0]];h^=Z[p[0]][q+2];w=[]
 for j in c:w.append((j,b[j]));h^=Z[j][b[j]+2];b[j]=0
 b[p[0]]=0;r=p[-1]//4;n=q*2 if(q==1 and r==7)or(q==-1 and r==0)else q;b[p[-1]]=n;h^=Z[p[-1]][n+2]
 return q,w,h
def U(b,m,q,w):
 p,c=m;b[p[-1]]=0;b[p[0]]=q
 for j,v in w:b[j]=v
def S(b,s,d,a,be,h,q):
 global D
 D+=1
 if D>B:raise A()
 if d<=0:
  m=G(b,s)
  if not m:return-100000
  if not m[0][1]:return s*E(b)
 else:
  m=G(b,s)
  if not m:return-100000-d
 e=T.get((h,s));v0=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
  v0=e[3]
 m.sort(key=lambda m:(0 if m==v0 else 1,-1000*len(m[1])-100*sum(3 if abs(b[j])==2 else 1 for j in m[1])-500*((m[0][-1]//4)in(0,7))-H[m[0][0]*32+m[0][-1]]-(500 if L[d]==m[0][0]*32+m[0][-1] else 0)))
 bs=-1000000;fl=2
 for m in m:
  q,w,hh=Y(b,m,h)
  v=-S(b,-s,d-1,-be,-a,hh,q+1)
  U(b,m,q,w)
  if v>bs:
   bs=v;v0=m
   if v>a:
    a=v;fl=0
    if a>=be:
     fl=1;H[m[0][0]*32+m[0][-1]]+=d*d
     if d<64:L[d]=m[0][0]*32+m[0][-1]
     break
 T[(h,s)]=(d,bs,fl,v0)
 return bs
def O(b,s):
 m=G(b,s)
 if len(m)==1:return m[0]
 global D
 h=0
 for i,p in enumerate(b):
  if p:h^=Z[i][p+2]
 z=m[0];D=0;d=1
 while d<=12:
  try:
   a=-1000000
   for v in sorted(m,key=lambda v:v!=z):
    q,w,hh=Y(b,v,h);x=-S(b,-s,d-1,-1000000,-a,hh,0);U(b,v,q,w)
    if x>a:a=x;z=v
   d+=1
  except A:break
 return z
def F(p,d):
 u=os.environ.get("MAKEFUN_ENV_URL","http://127.0.0.1:8080")
 r=urllib.request.Request(u+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 with urllib.request.urlopen(r)as x:return json.load(x)
def main():
 while 1:
  g=F("/game",{})
  if g.get("status")=="done":return
  while g.get("status")=="your_move":
   b,s=P(g["position"]);l=g.get("legal_moves")or[]
   if len(l)==1:v=l[0]
   else:
    v="".join(M[i]for i in O(b,s)[0])
    if v not in l:v=l[0]
   g=F("/move",{"game":g["game"],"move":v})
if __name__=="__main__":main()
