import sys,os
C=sys.argv[1]; mode=sys.argv[2]; qfan=float(sys.argv[3]); qpur=float(sys.argv[4])
H=lambda cls,obj: f'FoamFile {{ version 2.0; format ascii; class {cls}; object {obj}; }}\n'
wallU='{ type noSlip; }'
fanon = mode=='A1'
def U():
    b=f'''walls {wallU} obstacles {wallU}
 puroxiaIn {{ type flowRateInletVelocity; volumetricFlowRate {qpur}; value uniform (0 0 0); }}
 puroxiaOut {{ type pressureInletOutletVelocity; value uniform (0 0 0); }}
'''
    if fanon: b+=f''' hepa {{ type flowRateInletVelocity; volumetricFlowRate {qfan}; value uniform (0 0 0); }}
 fanReturn {{ type flowRateOutletVelocity; volumetricFlowRate {qfan}; value uniform (0 0 0); }}
'''
    else: b+=f' hepa {wallU} fanReturn {wallU}\n'
    return H('volVectorField','U')+'dimensions [0 1 -1 0 0 0 0]; internalField uniform (0 0 0);\nboundaryField {\n'+b+'}\n'
def sc(name,dim,val,wall,inl):
    b=f'walls {wall} obstacles {wall}\n puroxiaIn {inl}\n puroxiaOut {{ type inletOutlet; inletValue uniform {val}; value uniform {val}; }}\n'
    if fanon: b+=f' hepa {inl}\n fanReturn {{ type zeroGradient; }}\n'
    else: b+=f' hepa {wall} fanReturn {wall}\n'
    return H('volScalarField',name)+f'dimensions {dim}; internalField uniform {val};\nboundaryField {{\n'+b+'}\n'
os.makedirs(C+'/0',exist_ok=True)
open(C+'/0/U','w').write(U())
k0=1e-4; om0=1.0
open(C+'/0/k','w').write(sc('k','[0 2 -2 0 0 0 0]',k0,f'{{ type kqRWallFunction; value uniform {k0}; }}','{ type turbulentIntensityKineticEnergyInlet; intensity 0.05; value uniform 1e-4; }'))
open(C+'/0/omega','w').write(sc('omega','[0 0 -1 0 0 0 0]',om0,f'{{ type omegaWallFunction; value uniform {om0}; }}','{ type turbulentMixingLengthFrequencyInlet; mixingLength 0.005; value uniform 1; }'))
open(C+'/0/nut','w').write(sc('nut','[0 2 -1 0 0 0 0]',0,'{ type nutkWallFunction; value uniform 0; }','{ type calculated; value uniform 0; }'))
p=H('volScalarField','p')+'dimensions [0 2 -2 0 0 0 0]; internalField uniform 0;\nboundaryField {\n walls { type zeroGradient; } obstacles { type zeroGradient; }\n puroxiaIn { type zeroGradient; }\n puroxiaOut { type fixedValue; value uniform 0; }\n hepa { type zeroGradient; } fanReturn { type zeroGradient; }\n}\n'
open(C+'/0/p','w').write(p)
os.makedirs(C+'/constant',exist_ok=True)
open(C+'/constant/transportProperties','w').write(H('dictionary','transportProperties')+'transportModel Newtonian; nu 1.56e-05;\n')
open(C+'/constant/turbulenceProperties','w').write(H('dictionary','turbulenceProperties')+'simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs off; }\n')
