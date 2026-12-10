from bisect import*
from glob import*
f,=glob('/input/*')
w=open('/output/'+f[7:-3]+'.out','w')
next(a:=open(f))
for _ in a:
 d=[]
 for x in map(int,next(a).split()):i=bisect_left(d,x);d[i:i+1]=x,
 print(len(d),file=w)