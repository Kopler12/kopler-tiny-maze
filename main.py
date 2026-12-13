from glob import*;f,=glob('/input/*');t=iter(open(f).read().split()[1:]);w=open('/output/'+f[7:-2]+'out','w')
for R in t:
 C=~int(next(t));g='#'.join(map(next,[t]*int(R)))+'#'*-C;v={g.find('S'):0};q=[*v]
 for x in q:
  for n in x-1,x+1,x+C,x-C:
   if g[n]>'#'and n not in v:v[n]=v[x]+1;q+=n,
 print(v.get(g.find('E'),-1),file=w)
#zz