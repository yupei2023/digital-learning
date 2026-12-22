"""Build the tiered pages of M1-M5. Content: tools/tiered/m1.py ... m5.py. Safe to run again."""
import sys,importlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'tiered')); sys.dont_write_bytecode=True
from patches import P,SHARED
from patches_b import SHARED as LATER
for n in range(1,6):
    x=importlib.import_module(f'm{n}')
    x.M.build(); x.M.support_pages(x.NOTES,x.BACK,P[x.M.code])
root=Path(__file__).resolve().parents[1]
def later(f,x):
    """The same sentence after the B1-B4 build has edited it."""
    for o,n in LATER.get(f,[]): x=x.replace(o,n)
    return x
for f,prs in SHARED.items():
    t=(root/f).read_text(encoding='utf-8')
    for old,new in prs:
        assert old in t or new in t or later(f,new+' ').strip() in t,(f,old[:60]); t=t.replace(old,new)
    (root/f).write_text(t,encoding='utf-8',newline='\n')
print('Built M1-M5.')
