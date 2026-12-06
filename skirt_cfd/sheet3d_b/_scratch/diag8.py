import numpy as np, sys
sys.path.insert(0, '.')
import skirt3d_b as S
cfg=S.merge(S.default_config(), dict(S.BENCH["B1"], mesh=dict(h=8.0), verbose=1, maxit=80))
M=S.Model(cfg)
U=np.load('_scratch/Uc.npy'); g=np.load('_scratch/gc.npy')
U,g,inf=M.solve_outer(U,g,True,[0,1,2,3])
print(inf['status'],inf['iters'],inf['outer'],inf['time_s'])
np.save('_scratch/Uo.npy',U); np.save('_scratch/go.npy',g)
