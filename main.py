import os,json,urllib.request as U
SQ=[(2*(i%4)+(i//4&1),i//4) for i in range(32)]
NM=[chr(97+f)+str(r+1) for f,r in SQ]
NB=[[] for _ in range(32)]
JP=[[] for _ in range(32)]
MD={}
for i,(f,r) in enumerate(SQ):
 for d,(df,dr) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):
  f1,r1,f2,r2=f+df,r+dr,f+2*df,r+2*dr
  if 0<=f1<8 and 0<=r1<8:
   j=r1*4+(f1-(r1&1))//2;NB[i].append((d,j))
   if 0<=f2<8 and 0<=r2<8:
    l=r2*4+(f2-(r2&1))//2;JP[i].append((d,j,l));MD[(i,l)]=j
PST=[r*2+max(0,3-abs(2*f-7)//2) for f,r in SQ]
def DF(bd,cur,path,dirs,foe,side,caps):
 ex=False;pc=bd[cur];king=pc in (66,87)
 for d,mid,land in JP[cur]:
  if d in dirs and bd[mid] in foe and bd[land]==46:
   cap=bd[mid];bd[cur]=46;bd[mid]=46;bd[land]=pc;ex=True
   if not king and land//4==(7 if side=='b' else 0):caps.append(path+(land,))
   else:DF(bd,land,path+(land,),dirs,foe,side,caps)
   bd[cur]=pc;bd[mid]=cap;bd[land]=46
 if not ex and len(path)>1:caps.append(path)
def GM(bd,side):
 mine=(98,66) if side=='b' else (119,87)
 foe=(119,87) if side=='b' else (98,66)
 caps=[];mv=[]
 for i in range(32):
  p=bd[i]
  if p not in mine:continue
  king=p in (66,87)
  dirs=(0,1,2,3) if king else ((0,1) if side=='b' else (2,3))
  DF(bd,i,(i,),dirs,foe,side,caps)
  for d,j in NB[i]:
   if d in dirs and bd[j]==46:mv.append((i,j))
 return caps if caps else mv
def MK(bd,mv):
 un=[];p=bd[mv[0]];un.append((mv[0],p));bd[mv[0]]=46
 for a,c in zip(mv,mv[1:]):
  mid=MD.get((a,c))
  if mid is not None:un.append((mid,bd[mid]));bd[mid]=46
 e=mv[-1]
 if p==98 and e//4==7:p=66
 elif p==119 and e//4==0:p=87
 un.append((e,bd[e]));bd[e]=p
 return un
def UN(bd,un):
 for sq,ch in reversed(un):bd[sq]=ch
def EV(bd):
 s=0
 for i,p in enumerate(bd):
  if p==98:s+=100+PST[i]
  elif p==66:s+=290+PST[31-i]//2
  elif p==119:s-=100+PST[31-i]
  elif p==87:s-=290+PST[i]//2
 return s
ND=[0];BUD=[12000];AB=[False];TT={}
INF=10**7
def QS(bd,side,al,be,ncp):
 ND[0]+=1
 if ND[0]>BUD[0]:AB[0]=True;return 0
 if ncp>=40:return 0
 mv=GM(bd,side)
 if not mv:return -99999
 if abs(mv[0][1]//4-mv[0][0]//4)!=2:
  v=EV(bd) if side=='b' else -EV(bd)
  if v>0 and ncp>8:v=v*(48-ncp)//48
  return v
 opp='w' if side=='b' else 'b';best=-INF;a=al
 for m in mv:
  un=MK(bd,m);v=-QS(bd,opp,-be,-a,0);UN(bd,un)
  if AB[0]:return 0
  if v>best:best=v
  if v>a:a=v
  if a>=be:break
 return best
def SE(bd,side,dep,al,be,ncp):
 if dep<=0:return QS(bd,side,al,be,ncp)
 ND[0]+=1
 if ND[0]>BUD[0]:AB[0]=True;return 0
 if ncp>=40:return 0
 key=(bytes(bd),side);ent=TT.get(key);tm=None
 if ent is not None:
  d,v,fl,bm=ent
  if d>=dep:
   if fl==0:return v
   if fl==1:al=max(al,v)
   else:be=min(be,v)
   if al>=be:return v
  tm=bm
 mv=GM(bd,side)
 if not mv:return -99999
 ic=abs(mv[0][1]//4-mv[0][0]//4)==2
 if tm is not None and tm in mv:mv.remove(tm);mv.insert(0,tm)
 opp='w' if side=='b' else 'b';best=-INF;bmv=mv[0];a=al
 for m in mv:
  un=MK(bd,m);v=-SE(bd,opp,dep-1,-be,-a,0 if ic else ncp+1);UN(bd,un)
  if AB[0]:return 0
  if v>best:best=v;bmv=m
  if v>a:a=v
  if a>=be:break
 fl=2 if best<=al else (1 if best>=be else 0)
 TT[key]=(dep,best,fl,bmv)
 return best
def CH(bd,side,legal,ncp):
 bs={''.join(NM[i] for i in m):m for m in GM(bd,side)}
 cand=[(s,bs[s]) for s in legal if s in bs]
 if len(cand)<2:return cand[0][0] if cand else legal[0]
 opp='w' if side=='b' else 'b';best=cand[0][0]
 ND[0]=0;AB[0]=False
 if len(TT)>4e5:TT.clear()
 for dep in range(1,30):
  a=-INF;cur=None
  for s,m in cand:
   un=MK(bd,m);ic=abs(m[1]//4-m[0]//4)==2
   v=-SE(bd,opp,dep-1,-INF,-a if a>-INF else INF,0 if ic else ncp+1)
   UN(bd,un)
   if AB[0]:break
   if v>a:a=v;cur=s
  if AB[0] or cur is None:break
  best=cur
 return best
POST=lambda url,obj:json.loads(U.urlopen(U.Request(url,data=json.dumps(obj).encode())).read().decode())
env=os.environ['MAKEFUN_ENV_URL']
st=POST(env+'/game',{})
while True:
 q=st.get('status')
 if q=='done':break
 if q=='your_move':
  parts=st['position'].split()
  mv=CH(bytearray(parts[0].encode()),parts[1],st['legal_moves'],int(parts[2]))
  st=POST(env+'/move',{'game':st['game'],'move':mv})
 else:st=POST(env+'/game',{})
