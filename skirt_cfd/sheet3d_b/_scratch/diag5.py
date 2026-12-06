import numpy as np, sys
sys.path.insert(0, '.')
import skirt3d_b as S
cfg=S.merge(S.default_config(), dict(S.BENCH["B1"], mesh=dict(h=8.0), verbose=0))
M=S.Model(cfg)
U=np.load('_scratch/Uc.npy'); g=np.load('_scratch/gc.npy')
gap=U[:,2]-M.tp
bset=set(M.bi.tolist())
for n in [2499,54,1453,1745,2490,2010]:
    print(n, "X0", M.X0[n]*1e3 if hasattr(M,'X0') else None, "x", U[n,:3]*1e3, "gap um", gap[n]*1e6, "free", M.free_node[n], "nbr boundary", any(n in bset for n in [n]))
# element states
tri=M.tri; Xl=U[tri,:3].reshape(-1,9)
X0,X1,X2=Xl[:,0:3],Xl[:,3:6],Xl[:,6:9]; D1,D2=X1-X0,X2-X0; DmI=M.DmI
F0=D1*DmI[:,0,0][:,None]+D2*DmI[:,1,0][:,None]; F1=D1*DmI[:,0,1][:,None]+D2*DmI[:,1,1][:,None]
E11=0.5*((F0*F0).sum(1)-1);E22=0.5*((F1*F1).sum(1)-1);E12=0.5*(F0*F1).sum(1)
m=0.5*(E11+E22); rr=np.sqrt((0.5*(E11-E22))**2+E12**2); e1,e2=m+rr,m-rr
taut=(e1>0)&(e2>-M.nu*e1); wr=(e1>0)&~taut; sl=e1<=0
print("taut",taut.sum(),"wrinkled",wr.sum(),"slack",sl.sum())
print("e1 percentiles taut",np.percentile(e1[taut],[5,50,95]),"wr",np.percentile(e1[wr],[5,50,95]))
print("near-switch: |e1|<1e-4:",(np.abs(e1)<1e-4).sum(), " |e2+nu e1|<1e-4:",(np.abs(e2+M.nu*e1)<1e-4).sum())
print("e2 percentiles wr", np.percentile(e2[wr],[5,50,95]))
