import json,os,urllib.request as u
from random import Random
U=os.environ["MAKEFUN_ENV_URL"]
R=Random(int(os.environ.get("MAKEFUN_TRIAL_SEED")or 0))
def ps(p):
 a=b=c=d=0
 for i,ch in enumerate(p.split()[0]):
  n=(i//4)*8+i%4*2+(i//4)%2
  if ch=="b":a|=1<<n
  elif ch=="B":b|=1<<n
  elif ch=="w":c|=1<<n
  elif ch=="W":d|=1<<n
 return(a,b,c,d,p.split()[1]=="w")
def jp(i,mm,mk,om,ok,kg,t,ph,cp):
 f=0
 for o in(7,9,-7,-9):
  if not kg and((t==0)!=(o>0)):continue
  j=i+o;k=j+o
  if j<0 or j>63 or k<0 or k>63 or abs(j%8-i%8)+abs(k%8-j%8)!=2:continue
  if not(om|ok)>>j&1 or(mm|mk|om|ok)>>k&1:continue
  f=1;w=1<<j
  if kg:nm,nk=mm,mk^(1<<i)^(1<<k)
  else:nm,nk=mm^(1<<i)^(1<<k),mk
  if not kg and k//8==(7,0)[t]:cp.append(ph+(k,));continue
  jp(k,nm,nk,om&~w,ok&~w,kg,t,ph+(k,),cp)
 if not f and len(ph)>1:cp.append(ph)
def gn(s):
 a,b,c,d,t=s
 mm,mk,om,ok=(a,b,c,d)if t==0 else(c,d,a,b)
 cp=[];x=mm|mk
 while x:
  y=x&-x;x^=y;i=y.bit_length()-1;jp(i,mm,mk,om,ok,bool(y&mk),t,(i,),cp)
 if cp:return cp
 mv=[];x=mm|mk
 while x:
  y=x&-x;x^=y;i=y.bit_length()-1;kg=bool(y&mk)
  for o in(7,9,-7,-9):
   if not kg and((t==0)!=(o>0)):continue
   j=i+o
   if 0<=j<64 and abs(j%8-i%8)==1 and not(a|b|c|d)>>j&1:mv.append((i,j))
 return mv
def ap(s,mv):
 a,b,c,d,t=s
 mm,mk,om,ok=(a,b,c,d)if t==0 else(c,d,a,b)
 for x,y in zip(mv,mv[1:]):
  if abs(x//8-y//8)==2:
   m=(x+y)//2;om&=~(1<<m);ok&=~(1<<m)
 i,j=mv[0],mv[-1]
 if(1<<i)&mk:mk^=(1<<i)|(1<<j)
 else:
  mm^=(1<<i)|(1<<j)
  if j//8==(7,0)[t]:mm&=~(1<<j);mk|=1<<j
 return(mm,mk,om,ok,1)if t==0 else(om,ok,mm,mk,0)
VM=[3*(n//8)+(2<=n%8<=5)for n in range(64)]
WM=[3*(7-n//8)+(2<=n%8<=5)for n in range(64)]
VK=[3*(2<=n//8<=5 and 2<=n%8<=5)for n in range(64)]
def sc(x,t):
 v=0
 while x:
  y=x&-x;x^=y;v+=t[y.bit_length()-1]
 return v
def ev(s):
 a,b,c,d,t=s
 A,B,C,D=a.bit_count(),b.bit_count(),c.bit_count(),d.bit_count()
 v=100*(A-C)+140*(B-D)+sc(a,VM)-sc(c,WM)+sc(b,VK)-sc(d,VK)
 v+=v*(24-A-B-C-D)//96
 return v if t==0 else -v
T={};K={};N=0
class X(Exception):pass
def qs(s,al,be,pl):
 global N;N+=1
 if N>46000:raise X
 v=ev(s)
 if v>=be:return v
 if v>al:al=v
 if pl>14:return al
 ms=gn(s)
 if not ms:return-9999+pl
 for m in ms:
  if abs(m[0]//8-m[1]//8)!=2:continue
  v=-qs(ap(s,m),-be,-al,pl+1)
  if v>al:al=v
  if al>=be:return al
 return al
def sr(s,dep,al,be,pl):
 global N;N+=1
 if N>46000:raise X
 bm=0;k=s+(dep,);z=T.get(k);a0=al
 if z:
  v,f,bm=z
  if f==0:return v
  if f==1:al=max(al,v)
  else:be=min(be,v)
  if al>=be:return v
 if dep==0:return qs(s,al,be,0)
 ms=gn(s)
 if not ms:return-9999+pl
 ms.sort(key=lambda m:(m!=bm,-len(m),m not in K.get(dep,())))
 bv=-99999
 for m in ms:
  v=-sr(ap(s,m),dep-1,-be,-al,pl+1)
  if v>bv:bv=v;bm=m
  if v>al:al=v
  if al>=be:K[dep]=(m,)+K.get(dep,())[:1];break
 T[k]=(bv,0 if a0<bv<be else 1 if bv>=be else 2,bm)
 return bv
def rt(s,ms,pl):
 global N;N=0
 if len(T)>200000:T.clear()
 R.shuffle(ms);best=ms[0];bs=-99999;scs={}
 for dep in range(1,10):
  try:
   ms.sort(key=lambda m:m!=best);bv=-99999;al=-99999;cur=best;sc2={}
   for m in ms:
    v=-sr(ap(s,m),dep-1,-99999,-al,1);sc2[m]=v
    if v>bv:bv=v;cur=m
    if v>al:al=v
   best,bs,scs=cur,bv,sc2
  except X:break
 if pl>=12 and bs>50:
  cd=[m for m in ms if scs.get(m,-99999)>=bs-80]
  if cd:best=max(cd,key=lambda m:(len(m),m[-1]//8*(1,-1)[s[4]]))
 return best
def po(p,b):
 q=u.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})
 with u.urlopen(q)as r:return json.load(r)
def ch(p,lg):
 s=ps(p);mp={tuple((int(mv[i+1])-1)*8+ord(mv[i])-97 for i in range(0,len(mv),2)):mv for mv in lg};ms=list(mp)
 return mp[ms[0]if len(ms)==1 else rt(s,ms,int(p.split()[2]))]
while 1:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  m=ch(g["position"],g["legal_moves"])
  try:g=po("/move",{"game":g["game"],"move":m})
  except Exception:g=po("/move",{"game":g["game"],"move":g["legal_moves"][0]})
