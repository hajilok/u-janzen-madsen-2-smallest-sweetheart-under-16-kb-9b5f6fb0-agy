import os
import re
from json import*
p,=os.listdir('/input')
n,o,i,e=load(open('/input/'+p)).values()
y='friend heart rest'if o>'l'else'yay hype'if o>'d'else'rant safe quest'
for c in i:
 while o in c.lower():o+='i'
 if c>'i'and any(i in re.findall(r"\w+",c.lower())[1:] for i in re.findall(r"\w\w\w+",e.lower())):
  for i in re.findall(r"\w+",c):
   if i.lower()!=i:y+=' '+i
dump(dict(reply=y+' '+o+' '+n,remember=[i for i in re.findall(r"\w+",e) if i.lower()!=i]),open('/output/'+p[:-2]+'out','w'))