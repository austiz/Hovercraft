import numpy as np, sys, time
sys.path.insert(0, '.')
import skirt3d_b as S
cfg=S.merge(S.default_config(), dict(S.BENCH["B1"], mesh=dict(h=8.0), verbose=0, maxit=80))
M=S.Model(cfg)
s=cfg["V"]/12
U,g=M.initial_state(0.09, 0.9*1020*s*s)
U,g,inf=M.newton(U,g,film=False,free_g=[],label="membrane"); print(inf['status'],inf['iters'])
U,g,inf=M.newton(U,g,film=True,free_g=[],label="film"); print(inf['status'],inf['iters'])
np.save('_scratch/Uf.npy',U); np.save('_scratch/gf.npy',g)
