import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
ST=[];JP=[];PM=[];PK=[];A=[0,0,2,4,7,11,16,0];G=[0,8,4,8]
for s in range(32):
 r=s>>2;f=(s&3)*2+(s>>2&1)
 for d in range(4):
  dr=1-(d>1)*2;df=(d&1)*2-1;a=r+dr;b=f+df;ST.append(a*4+(b>>1)if 0<=a<8 and 0<=b<8 else -1)
  a+=dr;b+=df;JP.append(a*4+(b>>1)if 0<=a<8 and 0<=b<8 else -1)
 PM.append(A[r]+3*(1<r<6 and 1<f<6)-(f%7==0)+(G[s&3]if r==0 else 0))
 PK.append(3*(min(f,7-f)+min(r,7-r))-6)
KV=175
def jp(s,k,ds,o,t,tk,st,sd,r):
 y=0
 for d in ds:
  l=JP[s*4+d]
  if l<0 or o>>l&1:continue
  m=ST[s*4+d]
  if not t>>m&1:continue
  y=1;n=tk|1<<m
  if not k and(l>27 if sd==0 else l<4):r.append(st|l<<5|1<<10|n<<11)
  else:jp(l,k,ds,o&~(1<<m),t&~(1<<m),n,st,sd,r)
 if not y and tk:r.append(st|s<<5|tk<<11)
def gn(B,W,K,sd):
 u=B if sd==0 else W;t=W if sd==0 else B;o=B|W;r=[];z=range(4);q=range(sd*2,sd*2+2)
 m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;k=K>>s&1
  jp(s,k,z if k else q,o&~(1<<s),t,0,s,sd,r)
 if r:return r
 m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;k=K>>s&1
  for d in(z if k else q):
   v=ST[s*4+d]
   if v>=0 and not o>>v&1:r.append(s|v<<5|(1<<10 if not k and(v>27 if sd==0 else v<4)else 0))
 return r
def ap(B,W,K,sd,v):
 f=v&31;t=v>>5&31;c=v>>11
 if sd==0:B=B^(1<<f)|(1<<t);W&=~c
 else:W=W^(1<<f)|(1<<t);B&=~c
 K&=~c
 if K>>f&1:K^=(1<<f)|(1<<t)
 elif v>>10&1:K|=1<<t
 return B,W,K
def ev(B,W,K,sd,qq):
 mt=ps=n=0
 for m,sg in((B,1),(W,-1)):
  while m:
   l=m&-m;i=l.bit_length()-1;m^=l;n+=1;j=i if sg>0 else 31-i
   if K>>i&1:mt+=sg*KV;ps+=sg*PK[j]
   else:mt+=sg*100;ps+=sg*PM[j]
 s=mt+ps+mt*(24-n)//96
 return(s if sd==0 else -s)+3
X=IndexError
TT={};KL=[0]*512;ND=0;BUD=12e3
def ng(B,W,K,sd,qq,d,a,b,p):
 global ND;ND+=1
 if ND>BUD:raise X
 if qq>39:return 0
 ms=gn(B,W,K,sd)
 if not ms:return-100000+p
 if d<=0 and not ms[0]>>11:return ev(B,W,K,sd,qq)
 ky=B|W<<32|K<<64|sd<<96|qq<<97;e=TT.get(ky);tm=-1
 if e:
  tm=e[3]
  if e[0]>=d:
   s=e[2]
   if e[1]==0 or e[1]==1 and s>=b or e[1]==2 and s<=a:return s
 def sc(v):
  c=v>>11
  if v==tm:return 1<<30
  if c:return 1<<24|c.bit_count()<<9|(c&K).bit_count()<<7
  if v in KL[p*2:p*2+2]:return 1<<18
  return 0
 ms.sort(key=sc,reverse=True);a0=a;bs=-100001;bm=ms[0]
 for i,v in enumerate(ms):
  B2,W2,K2=ap(B,W,K,sd,v);q2=0 if v>>11 else qq+1
  if i==0:s=-ng(B2,W2,K2,sd^1,q2,d-1,-b,-a,p+1)
  else:
   s=-ng(B2,W2,K2,sd^1,q2,d-1,-a-1,-a,p+1)
   if a<s<b:s=-ng(B2,W2,K2,sd^1,q2,d-1,-b,-a,p+1)
  if s>bs:bs=s;bm=v
  if s>a:a=s
  if a>=b:
   if not v>>11 and not v>>10&1:
    if KL[p*2]!=v:KL[p*2+1]=KL[p*2];KL[p*2]=v
   break
 TT[ky]=(d,0 if a0<bs<b else 1 if bs>=b else 2,bs,bm)
 return bs
def ch(B,W,K,sd,qq):
 global ND,TT,KL
 ms=gn(B,W,K,sd)
 if len(ms)==1:return ms[0]
 TT={};KL=[0]*512;ND=0;bs=ms[0]
 for d in range(1,25):
  try:
   a=-100001;bb=bs
   for v in ms:
    B2,W2,K2=ap(B,W,K,sd,v);q2=0 if v>>11 else qq+1
    s=-ng(B2,W2,K2,sd^1,q2,d-1,-100001,-a,1)
    if s>a:a=s;bb=v
  except X:break
  bs=bb;ms.remove(bs);ms.insert(0,bs)
 return bs
def nm(s):return"abcdefgh"[(s&3)*2+(s>>2&1)]+str(s//4+1)
def pth(B,W,K,sd,v):
 f=v&31;t=v>>5&31;c=v>>11
 if not c:return nm(f)+nm(t)
 k=K>>f&1;ds=range(4)if k else range(sd*2,sd*2+2);o=(B|W)&~(1<<f)
 def dfs(s,rm,tk,pa):
  if not rm:return pa if s==t else None
  for d in ds:
   l=JP[s*4+d]
   if l<0:continue
   m=ST[s*4+d]
   if not rm>>m&1 or((o&~tk)>>l)&1:continue
   if not k and(l>27 if sd==0 else l<4):
    if rm==1<<m and l==t:return pa+[l]
    continue
   r=dfs(l,rm&~(1<<m),tk|1<<m,pa+[l])
   if r:return r
  return None
 r=dfs(f,c,0,[f])
 return"".join(map(nm,r))if r else nm(f)+nm(t)
def post(pp,bb):
 return json.load(U.urlopen(E+pp,json.dumps(bb).encode()))
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   z=g["position"].split();B=W=K=0;sd=z[1]!="b"
   for i,cc in enumerate(z[0]):
    if cc in"bB":B|=1<<i
    if cc in"wW":W|=1<<i
    if cc in"BW":K|=1<<i
   v=ch(B,W,K,sd,int(z[2]));t=pth(B,W,K,sd,v)
   if t not in g["legal_moves"]:t=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":t})
