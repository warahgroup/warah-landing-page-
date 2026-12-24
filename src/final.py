import sys;sys.path.insert(0,'/tmp/b')
from scene import *
x=build();N=36
o=[];
for st in(5,1):o+=[i for i in range(0,N,st) if i not in o]
for i in o:seq(x,i/(N-1));render(x[0],f'/tmp/b/f/{i:02d}.jpg',1440,810,24,95)
for k in('crown','edge','dusk'):stills(x,k);render(x[0],f'/tmp/b/f/{k}.jpg',1920,1080,48,95)
