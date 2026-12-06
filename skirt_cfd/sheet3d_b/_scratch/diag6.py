import numpy as np, sys
sys.path.insert(0, '.')
import skirt3d_b as S
cfg=S.merge(S.default_config(), dict(S.BENCH["B1"], mesh=dict(h=8.0), verbose=0))
M=S.Model(cfg)
U=np.load('_scratch/Uc.npy'); g=np.load('_scratch/gc.npy')
film=True; u_idx=M.dof_index(film); is_p=(u_idx%4)==3
J=M.jacobian(U,g,film); A=J[u_idx][:,u_idx]
rng=np.random.default_rng(0)
v=np.where(~is_p, rng.standard_normal(len(u_idx))*1e-3, 0)
R0,_=M.residual(U,g,film)
for e in [1e-2,1e-3,1e-4]:
    Up=U.copy(); Up.ravel()[u_idx]+=e*v; Um=U.copy(); Um.ravel()[u_idx]-=e*v
    Rp,_=M.residual(Up,g,film); Rm,_=M.residual(Um,g,film)
    d=(Rp.ravel()[u_idx]-Rm.ravel()[u_idx])/(2*e); Jv=A@v
    err=np.abs(d-Jv); k=np.argmax(err)
    one=(Rp.ravel()[u_idx]-R0.ravel()[u_idx])/e
    print(e, "central err", err.max(), "at", u_idx[k]//4, u_idx[k]%4, "|Jv|max",np.abs(Jv).max(), " one-sided err", np.abs(one-Jv).max())
n=1579
print("node",n,"Xm",M.Xm[n]*1e3,"x",U[n,:3]*1e3,"gap",(U[n,2]-M.tp[n])*1e6,"p",U[n,3],"pc",M.contact_p(U[:,2])[n])
for n in [1163,1624]:
    print("node",n,"Xm",M.Xm[n]*1e3,"x",U[n,:3]*1e3,"gap",(U[n,2]-M.tp[n])*1e6,"p",U[n,3])
