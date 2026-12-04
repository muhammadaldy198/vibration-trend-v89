
import glob
f=glob.glob('../*/*/*/*')[0]
t,v=eval(open(f).read()).values()
t,v=zip(*[(x,y)for x,y in zip(t,v)if y>.2]);k=len(v)//4
_,b,c,d=[sum(x)for x in zip(*[iter(v)]*k)]
j=4-3*(c<1.2*b>d)-2*(d<.9*c)-(d>1.3*c);j*=k>7
open(f.replace('in','out'),'w').write(f'{{"label":"{'insufficient_data no_change spike_recovery sustained_rise step_stable'.split()[j]}","onset_time":{t[sum(y<1.2*b/k for y in v)]if j>1 else'null'}}}')