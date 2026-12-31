# Lists the models whose crosses, stars or numbers are torn: painted partly on the plate and partly on something before or below it.
#   python3 tools/blender/signs.py [ids]      all of them take about two minutes on four cores with a share each: signs.py 0/4, 1/4 ...
import sys, importlib
from kit import *; from models import MODELS; from shapes import shape
A = sys.argv[1:]; a, b = map(int, A.pop(0).split('/')) if A and '/' in A[0] else (0, 1); ids = A or [i for i in MODELS if i[:2] != 's_']
for i in ids[a::b]:
    try:
        bpy.ops.wm.read_factory_settings(use_empty=True); m,f=MODELS[i]; k=Kit(True); shape(k,getattr(importlib.import_module(m),f)(k),i); B=set()
        for o in k.objs:
            if 'decal' not in o: continue
            me=o.data; n=sum((p.normal*p.area for p in me.polygons),V()).normalized(); w=0
            for e in me.edges:
                p,q=(me.vertices[j].co for j in e.vertices); d=q-p; dn=abs(d.dot(n)); t=(d-n*d.dot(n)).length
                if dn>.04 and dn>1.2*t: w=max(w,dn)
            if w: B.add((tuple(round(c,1) for c in me.vertices[0].co),round(w,2)))
        if B: print('BAD',i,sorted(B),flush=True)
    except Exception as e: print('ERR',i,repr(e)[:90],flush=True)
