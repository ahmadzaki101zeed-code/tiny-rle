from glob import*
from bisect import*
for n in glob('/input/*'):
 d=[*map(int,open(n).read().split())][1:];f=open(f'/output/{n[7:-2]}out','w')
 while d:
  t=[]
  for x in d[1:d[0]+1]:
   j=bisect_left(t,x);t[j:j+1]=x,
  print(len(t),file=f);d=d[d[0]+1:]