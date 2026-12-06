import numpy as np, sys
sys.path.insert(0, '.')
import skirt3d_b as S
cfg=S.merge(S.default_config(), dict(S.BENCH["B1"], mesh=dict(h=8.0), verbose=0))
M=S.Model(cfg)
U=np.load('_scratch/Uc.npy'); g=np.load('_scratch/gc.npy')
n=54
print("node",n,"Xm",M.Xm[n]*1e3,"x",U[n,:3]*1e3,"free",M.free_node[n])
bi=set(M.bi.tolist())
tris=np.where((M.tri==n).any(1))[0]
print("tris",tris, "boundary nodes in them", [[v in bi for v in M.tri[t]] for t in tris])
for t in [-2e-8,-1e-8,0,1e-8,2e-8,1e-7,1e-6]:
    gg=g.copy(); gg[1]+=t; UU=U.copy(); M.set_boundary(UU,gg)
    R,_=M.residual(UU,gg,True)
    print(f"dH={t:g} R54={R[n,:3]}")
