import os
from bisect import*
i=os.listdir('/input')[0]
s=list(map(int,open('/input/'+i).read().split()))
o=[];k=1
for _ in range(s[0]):
 n=s[k];k+=1;d=[]
 for x in s[k:k+n]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 k+=n;o.append(str(len(d)))
open('/output/'+i[:-3]+'.out','w').write('\n'.join(o))
