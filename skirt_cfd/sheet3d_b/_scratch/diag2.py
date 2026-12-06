import numpy as np, sys, time
sys.path.insert(0, '.')
import skirt3d_b as S
cfg=S.merge(S.default_config(), dict(S.BENCH["B1"], mesh=dict(h=8.0), verbose=2, maxit=int(sys.argv[1])))
M=S.Model(cfg)
U=np.load('_scratch/Uf.npy'); g=np.load('_scratch/gf.npy')
U,g,inf=M.newton(U,g,film=True,free_g=[0,1,2,3],label="coupled")
np.save('_scratch/Uc.npy',U); np.save('_scratch/gc.npy',g)
R,aux=M.residual(U,g,True)
fn=np.where(M.free_node)[0]
rf=np.sqrt((R[fn,:3]**2).sum(1))/M.An[fn]
o=np.argsort(-rf)[:15]
gap=U[:,2]-M.tp
for i in o:
    n=fn[i]
    print(n, f"rf={rf[i]:.1f}Pa R={R[n,:3]} x={U[n,0]*1e3:.1f},{U[n,1]*1e3:.1f} gap={gap[n]*1e6:.1f}um p={U[n,3]:.1f} pc={aux['pc'][n]:.0f} An={M.An[n]*1e6:.1f}mm2")
