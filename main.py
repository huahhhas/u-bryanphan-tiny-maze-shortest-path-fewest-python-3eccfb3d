import os
f=os.listdir('/input')[0]
t=iter(open('/input/'+f).read().split())
o=''
for _ in range(int(next(t))):
 r=int(next(t));c=int(next(t))+1
 g='#'*c+'#'.join(next(t)for _ in range(r))+'#'*c
 v=q={g.index('S')};e=g.index('E');d=0
 while q and e not in q:d+=1;q={p+x for p in q for x in(1,-1,c,-c)if g[p+x]!='#'}-v;v|=q
 o+=f'{d if e in q else-1}\n'
open('/output/'+f[:-3]+'.out','w').write(o)
