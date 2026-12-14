import sys
from nodalab.engine.mask_analysis import read_pex,simulate_pex
from pathlib import Path
import numpy as np
m=read_pex(Path(sys.argv[1]))
def edge(t,v,rise):
    k=np.where((t[:-1]>=.99e-9)&((v[:-1]<.6)&(v[1:]>=.6) if rise else (v[:-1]>.6)&(v[1:]<=.6)))[0][0]
    return (t[k]+(t[k+1]-t[k])*(.6-v[k])/(v[k+1]-v[k]))*1e12
for seed in [1,*range(1,33)]:
 t,i,o=simulate_pex(m,'A','Y','VSS','VDD',1.2,1e-9,'tt_stat',27,seed)
 print(seed,edge(t,o,False)-edge(t,i,True),edge(t,o,True)-edge(t,i,False),flush=True)
