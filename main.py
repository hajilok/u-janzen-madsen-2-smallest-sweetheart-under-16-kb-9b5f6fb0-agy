import os
import re
from json import*
w,=os.listdir('/input')
n,o,i,s=load(open('/input/'+w)).values()
y='friend heart rest'if o>'i'else'yay hype'if o>'d'else'rant safe quest'
for t in i:
 while o in t.lower():o+='i'
 if t>'i'and any(i in re.findall(r"\w+",t.lower())[1:] for i in re.findall(r"\w\w\w+",s.lower())):
  for i in re.findall(r"\w+",t):
   if i!=i.lower():y+=' '+i
dump(dict(reply=y+' '+o+' '+n,remember=[i for i in re.findall(r"\w+",s) if i!=i.lower()]),open('/output/'+w[:-2]+'out','w'))