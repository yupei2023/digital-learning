"""Build the tiered pages of B1-B4. Content: tools/tiered/b1.py ... b4.py. Safe to run again."""
import sys,importlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'tiered')); sys.dont_write_bytecode=True
from patches_b import P,SHARED
for n in range(1,5):
    x=importlib.import_module(f'b{n}')
    x.M.build(); x.M.support_pages(x.NOTES,x.BACK,P[x.M.code])
root=Path(__file__).resolve().parents[1]
for f,prs in SHARED.items():
    t=(root/f).read_text(encoding='utf-8')
    for old,new in prs:
        if new and new in t: continue
        assert old in t or not new,(f,old[:60]); t=t.replace(old,new)
    (root/f).write_text(t,encoding='utf-8',newline='\n')
print('Built B1-B4.')
