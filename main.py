import os
from bisect import*
I=os.listdir('/input')[0]
n=map(int,open('/input/'+I).read().split())
r=[]
for _ in[0]*next(n):
 d=[]
 for _ in[0]*next(n):
  x=next(n);k=bisect_left(d,x);d[k:k+1]=[x]
 r+=str(len(d)),
open('/output/'+I[:-2]+'out','w').write('\n'.join(r))
