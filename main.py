import os,json,sys,urllib.request
URL=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('MAKEFUN_ENV_URL required')
def post(route,data):
 r=urllib.request.Request(URL+route,json.dumps(data).encode(),{'Content-Type':'application/json'})
 with urllib.request.urlopen(r) as f:return json.load(f)
XY=[(2*(i%4)+(i//4)%2,i//4) for i in range(32)]
NAME=[chr(97+x)+str(y+1) for x,y in XY]
DIR={1:(0,1),-1:(2,3),2:range(4),-2:range(4)}
EDGE={};PS={};MAT={1:100,-1:-100,2:150,-2:-150}
for pc in DIR:
 EDGE[pc]=[];PS[pc]=[]
 for x,y in XY:
  e=[]
  for d in DIR[pc]:
   dx,dy=((-1,1),(1,1),(-1,-1),(1,-1))[d]
   e.append(tuple(XY.index((x+dx*t,y+dy*t)) if (x+dx*t,y+dy*t) in XY else -1 for t in (1,2)))
  EDGE[pc].append(e)
  r=y if pc>0 else 7-y;f=x if pc>0 else 7-x;c=7-abs(2*x-7)-abs(2*y-7)
  guard=(10 if f in (2,6) else 4 if f==4 else 0) if r==0 else 0
  PS[pc].append((1 if pc>0 else -1)*(100+(0,0,1,3,6,10,18,0)[r]+c+guard if abs(pc)==1 else 150+3*c))
def board_of(text):return [{'.':0,'b':1,'B':2,'w':-1,'W':-2}[a] for a in text.split()[0]]
def moves(b,s):
 caps=[];qs=[]
 def walk(at,pc,path,cap):
  more=0
  for mid,to in EDGE[pc][at]:
   if to>=0 and not b[to] and b[mid]*s<0:
    v=b[mid];b[mid]=0;more=1
    seq=path+(to,);taken=cap+((mid,v),)
    if abs(pc)==1 and to//4==(7 if s>0 else 0):caps.append((seq,taken,s*2))
    else:walk(to,pc,seq,taken)
    b[mid]=v
  if cap and not more:caps.append((path,cap,pc))
 for at,pc in enumerate(b):
  if pc*s<=0:continue
  b[at]=0;walk(at,pc,(at,),());b[at]=pc
  if not caps:
   for to,_ in EDGE[pc][at]:
    if to>=0 and not b[to]:qs.append(((at,to),(),s*2 if abs(pc)==1 and to//4==(7 if s>0 else 0) else pc))
 return caps or qs
def put(b,m):
 path,cap,pc=m;old=b[path[0]];b[path[0]]=0;b[path[-1]]=pc
 for at,v in cap:b[at]=0
 return old
def undo(b,m,old):
 b[m[0][-1]]=0;b[m[0][0]]=old
 for at,v in m[1]:b[at]=v
def value(b,s):
 mat=v=n=0
 for at,pc in enumerate(b):
  if pc:mat+=MAT[pc];v+=PS[pc][at];n+=1
 return s*(v+mat*(24-n)//80)
def ab(b,s,q,d,a,z,h):
 global nodes
 nodes+=1
 if nodes>16000:raise OverflowError
 if q>=40:return 0
 d=max(0,d);key=(tuple(b),s,q,h);hit=tt.get(key)
 if hit and hit[0]>=d:
  _,v,flag,_=hit
  if flag==0 or flag==1 and v>=z or flag==-1 and v<=a:return v
 ms=moves(b,s)
 if not ms:return h-10000
 if h>=left:return 0
 if d==0 and not ms[0][1]:return value(b,s)
 hint=hit[3] if hit else None
 ms.sort(key=lambda m:(m==hint,sum(3+abs(v) for i,v in m[1]),abs(m[2])-abs(b[m[0][0]]),m==kill.get(h),hist.get((s,m[0][0],m[0][-1]),0)),reverse=True)
 best=-20000;bound=a;bm=ms[0];nd=d-1+(len(ms)==1 and d>0)
 for n,m in enumerate(ms):
  old=put(b,m)
  try:
   nq=0 if m[1] else q+1
   red=int(d>=3 and n>=4 and not m[1] and abs(old)==abs(m[2]))
   if n:v=-ab(b,-s,nq,nd-red,-a-1,-a,h+1)
   if not n or v>a:v=-ab(b,-s,nq,nd,-z,-a,h+1)
  finally:undo(b,m,old)
  if v>best:best=v;bm=m
  a=max(a,v)
  if a>=z:
   if not m[1]:
    kill[h]=m;k=(s,m[0][0],m[0][-1]);hist[k]=hist.get(k,0)+d*d
   break
 tt[key]=(d,best,-1 if best<=bound else 1 if best>=z else 0,bm)
 return best
def choose(pos,legal):
 global nodes,tt,kill,hist,left
 if len(legal)<2:return legal[0]
 b=board_of(pos);_,turn,q=pos.split();s=1 if turn=='b' else -1;q=int(q)
 nodes=0;tt={};kill={};hist={};left=400-g['plies'];ans=legal[0];v=0
 for d in range(1,65):
  try:
   lo,hi=v-20,v+20;v=ab(b,s,q,d,lo,hi,0)
   if v<=lo or v>=hi:v=ab(b,s,q,d,-20000,20000,0)
   ans=''.join(NAME[i] for i in tt[(tuple(b),s,q,0)][3][0])
   if abs(v)>9900:break
  except OverflowError:break
 return ans
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=post('/move',{'game':g['game'],'move':choose(g['position'],g['legal_moves'])})
 print(g['game'],g['opponent'],g['outcome'],g['reason'],g['clock_left_ms'],file=sys.stderr,flush=True)
print(g,file=sys.stderr)
