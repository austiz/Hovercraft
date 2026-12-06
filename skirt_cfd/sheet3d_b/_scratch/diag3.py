import numpy as np, sys, time
sys.path.insert(0, '.')
import skirt3d_b as S
reg=float(sys.argv[2])
cfg=S.merge(S.default_config(), dict(S.BENCH["B1"], mesh=dict(h=8.0), verbose=1, maxit=int(sys.argv[1])))
M=S.Model(cfg)
M.reg=np.maximum(M.reg, reg)
U=np.load('_scratch/Uc.npy'); g=np.load('_scratch/gc.npy')
U,g,inf=M.newton(U,g,film=True,free_g=[0,1,2,3],label="coupled")
print(inf['status'],inf['iters'],inf['time_s'])
np.save('_scratch/Uc2.npy',U); np.save('_scratch/gc2.npy',g)
