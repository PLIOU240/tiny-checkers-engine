import os,json,urllib.request as u
NB=[];ST=[];NM=[];VM=[];VK=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);n=[];s=[]
 for a,b in ((-1,-1),(1,-1),(-1,1),(1,1)):
  x=f+a;y=r+b
  if 0<=x<8 and 0<=y<8:
   j=4*y+x//2;s+=[j];X=f+2*a;Y=r+2*b
   n+=[(j,4*Y+X//2)] if 0<=X<8 and 0<=Y<8 else [(j,-1)]
  else:s+=[-1];n+=[(-1,-1)]
 NB+=[n];ST+=[s];NM+=[chr(97+f)+str(r+1)]
 c=4 if 2<=f<=5 else 0;VM+=[100+7*r+c+(6 if r==0 else 0)];VK+=[168+c]
def P(p):
 t=p.split();b=[0]*32
 for i,ch in enumerate(t[0]):b[i]=(1,2,-1,-2,0)['bBwW'.find(ch)]
 return b,1 if t[1]=='b' else -1,int(t[2])
def M(m):return "".join(NM[s] for s in m[0])
def J(b,s,q,pa,tk,out):
 p=b[q];k=p==2 or p==-2;ds=(0,1,2,3) if k else ((2,3) if s>0 else (0,1))
 for d in ds:
  o,l=NB[q][d]
  if o>=0 and l>=0 and b[l]==0 and b[o] and b[o]*s<0:
   b[q]=0;v=b[o];b[o]=0;b[l]=p
   if not k and ((s>0 and l>=28) or (s<0 and l<4)):out.append((pa+[l],tk+[o]))
   else:
    n0=len(out);J(b,s,l,pa+[l],tk+[o],out)
    if len(out)==n0:out.append((pa+[l],tk+[o]))
   b[l]=0;b[o]=v;b[q]=p
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,s,i,[i],[],c)
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p*s>0:
   k=p==2 or p==-2;ds=(0,1,2,3) if k else ((2,3) if s>0 else (0,1))
   for d in ds:
    j=ST[i][d]
    if j>=0 and b[j]==0:q.append(([i,j],[]))
 return q
def A(b,m,s):
 n=b[:];pa,tk=m;p=n[pa[0]];n[pa[0]]=0
 for t in tk:n[t]=0
 e=pa[-1]
 if p==1 and e>=28:p=2
 if p==-1 and e<4:p=-2
 n[e]=p;return n
def V(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=VM[i]
  elif p==2:s+=VK[i]
  elif p==-1:s-=VM[31-i]
  elif p==-2:s-=VK[31-i]
 return s
W=100000;TT={};ND=[0];LM=[3000]
class X(Exception):pass
def Q(b,s,a,be,pl):
 ND[0]+=1
 if ND[0]>LM[0]:raise X
 if pl>=400:return 0
 st=V(b)*s
 if st>=be:return be
 if st>a:a=st
 ms=G(b,s)
 if not ms:return -W+pl
 if not ms[0][1]:return a
 for m in ms:
  sc=-Q(A(b,m,s),-s,-be,-a,pl+1)
  if sc>=be:return be
  if sc>a:a=sc
 return a
def S(b,s,d,a,be,nc,pl):
 ND[0]+=1
 if ND[0]>LM[0]:raise X
 if nc>=40 or pl>=400:return 0
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=G(b,s)
 if not ms:return -W+pl
 if d<=0:return Q(b,s,a,be,pl)
 t=e[3] if e else None;z=[]
 for m in ms:
  v=(100 if m==t else 0)+10*len(m[1])
  en=m[0][-1]
  if (s>0 and en>=28) or (s<0 and en<4):v+=5
  z.append((-v,m))
 z.sort(key=lambda y:y[0]);o=[m for _,m in z];bs=-W-1;bm=o[0];al=a
 for m in o:
  sc=-S(A(b,m,s),-s,d-1,-be,-al,0 if m[1] else nc+1,pl+1)
  if sc>bs:bs=sc;bm=m
  if sc>al:al=sc
  if al>=be:break
 f=2 if bs<=a else (1 if bs>=be else 0)
 if len(TT)>30000:TT.clear()
 TT[k]=(d,bs,f,bm);return bs
def B(b,s,nc,pl,lm):
 ms=G(b,s)
 if len(ms)==1:return ms[0]
 LM[0]=lm;ND[0]=0
 def rk(m):
  en=m[0][-1];cr=1 if ((s>0 and en>=28) or (s<0 and en<4)) else 0
  return (-len(m[1]),-cr)
 o=sorted(ms,key=rk);bt=o[0];d=1
 try:
  while d<=14:
   al=-W-1;cb=bt;cs=-W-1
   for m in o:
    sc=-S(A(b,m,s),-s,d-1,-W-1,-al,0 if m[1] else nc+1,pl+1)
    if sc>cs:cs=sc;cb=m
    if sc>al:al=sc
   bt=cb;o.remove(bt);o.insert(0,bt);d+=1
 except X:pass
 return bt
def C(b,s,nc,pl,rt,gn,lg):
 pc=sum(map(bool,b))
 lm=6000 if rt<700 else 16000 if rt<1100 else 30000 if rt<1300 else 60000
 if pc<=10:lm*=2
 if lm>100000:lm=100000
 if gn>16:lm=lm//2
 elif gn>8:lm=lm*3//4
 m=B(b,s,nc,pl,lm);ms=M(m)
 return lg[0] if lg and ms not in lg else ms
E=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080')
def R(p,o):
 for _ in range(2):
  try:
   q=u.Request(E+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
   return json.loads(u.urlopen(q,timeout=15).read())
  except Exception:pass
def main():
 while 1:
  g=R('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   b,s,n=P(g['position'])
   m=C(b,s,n,g['plies'],g.get('opponent_rating') or 1200,g.get('game') or 1,g.get('legal_moves') or [])
   g=R('/move',{'game':g['game'],'move':m})
   if 'status' not in g:g=R('/game',{})
if __name__=='__main__':main()
