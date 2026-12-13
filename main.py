from glob import*
f,=glob('/input/*')
t=iter(open(f).read().split()[1:])
o=''
for r in t:
 w=int(next(t))+2;g='#'*w+''.join('#'+next(t)+'#'for _ in range(int(r)))+'#'*w
 a={g.find('S')};e=g.find('E');s=a;n=0
 while a and e not in a:
  s|=a;a={q for p in a for d in(1,-1,w,-w)if(q:=p+d)not in s and g[q]!='#'};n+=1
 o+=f'{n*(e in a)or-1}\n'
open(f.replace('in','out'),'w').write(o)
