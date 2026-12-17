set -e
source /usr/share/openfoam/etc/bashrc 2>/dev/null || true
C=/home/user/vhp/case/$1; FLUID=$2
blockMesh -case $C > $C/log.blockMesh 2>&1
python3 - "$C" "$FLUID" <<'PY'
import numpy as np, os, sys
C,F=sys.argv[1],sys.argv[2]
fl=np.load(F); N=fl.shape
os.makedirs(C+'/constant/polyMesh/sets',exist_ok=True)
H=lambda cls,obj,loc='': f'FoamFile\n{{\n    version 2.0;\n    format ascii;\n    class {cls};\n    {"location "+chr(34)+loc+chr(34)+";" if loc else ""}\n    object {obj};\n}}\n'
idx=np.nonzero(fl.transpose(2,1,0).ravel())[0]
with open(C+'/constant/polyMesh/sets/fluid','w') as f:
    f.write(H('cellSet','fluid','constant/polyMesh/sets')+f'\n{len(idx)}\n(\n'); f.write('\n'.join(map(str,idx))); f.write('\n)\n')
print('fluid cells',len(idx))
PY
cd $C
subsetMesh -case $C fluid -patch obstacles -overwrite > log.subsetMesh 2>&1
topoSet -case $C > log.topoSet 2>&1
createPatch -case $C -overwrite > log.createPatch 2>&1
python3 - "$C" <<'PY'
import re,sys
p=sys.argv[1]+'/constant/polyMesh/boundary'; s=open(p).read()
s=re.sub(r'(obstacles\s*\{[^}]*?type\s+)patch;', r'\1wall;', s)
if 'obstacles' in s and 'inGroups' not in s.split('obstacles')[1][:200]:
    s=s.replace('obstacles\n    {','obstacles\n    {\n        inGroups        1(wall);',1)
open(p,'w').write(s)
print(open(p).read()[-900:])
PY
