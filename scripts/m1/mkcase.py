import numpy as np, os, sys
C=sys.argv[1]; fluid=np.load('/home/user/vhp/out/fluid.npy'); N=fluid.shape
os.makedirs(C+'/system',exist_ok=True); os.makedirs(C+'/constant/polyMesh/sets',exist_ok=True); os.makedirs(C+'/0',exist_ok=True)
H=lambda cls,obj,loc='': f'FoamFile\n{{\n    version 2.0;\n    format ascii;\n    class {cls};\n    {"location "+chr(34)+loc+chr(34)+";" if loc else ""}\n    object {obj};\n}}\n'
open(C+'/system/blockMeshDict','w').write(H('dictionary','blockMeshDict')+f'''
convertToMeters 1;
vertices ((-0.469 -0.384 0) (0.469 -0.384 0) (0.469 0.384 0) (-0.469 0.384 0) (-0.469 -0.384 1.732) (0.469 -0.384 1.732) (0.469 0.384 1.732) (-0.469 0.384 1.732));
blocks (hex (0 1 2 3 4 5 6 7) ({N[0]} {N[1]} {N[2]}) simpleGrading (1 1 1));
boundary ( walls {{ type wall; faces ((0 4 7 3)(1 2 6 5)(0 1 5 4)(3 7 6 2)(0 3 2 1)(4 5 6 7)); }} );
''')
idx=np.nonzero(fluid.transpose(2,1,0).ravel())[0]  # i fastest
with open(C+'/constant/polyMesh/sets/fluid','w') as f:
    f.write(H('cellSet','fluid','constant/polyMesh/sets')+f'\n{len(idx)}\n(\n'); f.write('\n'.join(map(str,idx))); f.write('\n)\n')
open(C+'/system/controlDict','w').write(H('dictionary','controlDict')+'''
application simpleFoam; startFrom latestTime; startTime 0; stopAt endTime; endTime 1500; deltaT 1;
writeControl timeStep; writeInterval 500; purgeWrite 1; writeFormat binary; writePrecision 8; runTimeModifiable true;
functions {
  flux { type surfaceFieldValue; libs ("libfieldFunctionObjects.so"); writeControl timeStep; writeInterval 50; log true; writeFields false; regionType patch; name hepa; operation sum; fields (phi); }
  probe { type probes; libs ("libsampling.so"); writeControl timeStep; writeInterval 10; fields (U p); probeLocations ((0 0 0.9)(0.2 0 0.4)(-0.2 0.1 1.4)); }
}
''')
open(C+'/system/fvSchemes','w').write(H('dictionary','fvSchemes')+'''
ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; grad(U) cellLimited Gauss linear 1; }
divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div(phi,k) bounded Gauss upwind; div(phi,omega) bounded Gauss upwind; div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear corrected; }
interpolationSchemes { default linear; }
snGradSchemes { default corrected; }
wallDist { method meshWave; }
''')
open(C+'/system/fvSolution','w').write(H('dictionary','fvSolution')+'''
solvers {
 p { solver GAMG; smoother GaussSeidel; tolerance 1e-7; relTol 0.05; }
 "(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-8; relTol 0.1; }
}
SIMPLE { nNonOrthogonalCorrectors 0; consistent yes; pRefCell 0; pRefValue 0; residualControl { p 1e-4; U 1e-5; "(k|omega)" 1e-5; } }
relaxationFactors { equations { U 0.9; ".*" 0.8; } fields { p 1; } }
''')
open(C+'/system/decomposeParDict','w').write(H('dictionary','decomposeParDict')+'numberOfSubdomains 4; method scotch;\n')
open(C+'/system/topoSetDict','w').write(H('dictionary','topoSetDict')+'''
actions (
 { name pin;  type faceSet; action new; source boxToFace; box (-0.374 -0.390 0.114)(-0.322 -0.378 0.166); }
 { name pin;  type faceSet; action subset; source patchToFace; patch walls; }
 { name pout; type faceSet; action new; source boxToFace; box (0.338 -0.390 1.496)(0.390 -0.378 1.548); }
 { name pout; type faceSet; action subset; source patchToFace; patch walls; }
 { name hepa; type faceSet; action new; source boxToFace; box (-0.022 -0.360 1.728)(0.395 0.218 1.740); }
 { name hepa; type faceSet; action subset; source patchToFace; patch walls; }
 { name fret; type faceSet; action new; source boxToFace; box (-0.400 -0.300 1.728)(-0.060 0.300 1.740); }
 { name fret; type faceSet; action subset; source patchToFace; patch walls; }
);
''')
open(C+'/system/createPatchDict','w').write(H('dictionary','createPatchDict')+'''
pointSync false;
patches (
 { name puroxiaIn;  patchInfo { type patch; } constructFrom set; set pin; }
 { name puroxiaOut; patchInfo { type patch; } constructFrom set; set pout; }
 { name hepa;       patchInfo { type patch; } constructFrom set; set hepa; }
 { name fanReturn;  patchInfo { type patch; } constructFrom set; set fret; }
);
''')
