import numpy as np, sys, time, scipy.sparse as sp, scipy.sparse.linalg as spla
sys.path.insert(0, '.')
import skirt3d_b as S
cfg=S.merge(S.default_config(), dict(S.BENCH["B1"], mesh=dict(h=8.0), verbose=0))
M=S.Model(cfg)
U=np.load('_scratch/Uc.npy'); g=np.load('_scratch/gc.npy')
film=True; free_g=[0,1,2,3]; eps_g=np.array([0.5,1e-6,1e-6,1e-6])
u_idx=M.dof_index(film)
def ev(U,g):
    R,aux=M.residual(U,g,film); G,_=M.global_rows(U,g,R,aux); return R,aux,G
R,aux,G=ev(U,g)
J=M.jacobian(U,g,film)
A=J[u_idx][:,u_idx].tocsc()
lu=spla.splu(A,permc_spec="COLAMD",diag_pivot_thresh=0.1)
r=R.ravel()[u_idx]
du_r=lu.solve(r)
Bc=np.zeros((len(u_idx),4)); Dg=np.zeros((4,4))
for jj,k in enumerate(free_g):
    gp,gm=g.copy(),g.copy(); gp[k]+=eps_g[k]; gm[k]-=eps_g[k]
    Up,Um=U.copy(),U.copy(); M.set_boundary(Up,gp); M.set_boundary(Um,gm)
    Rp,_,Gp=ev(Up,gp); Rm,_,Gm=ev(Um,gm)
    Bc[:,jj]=(Rp.ravel()[u_idx]-Rm.ravel()[u_idx])/(2*eps_g[k]); Dg[:,jj]=(Gp-Gm)/(2*eps_g[k])
Cr=M.global_row_jac(U,g,J,aux,u_idx,film)
XB=np.column_stack([lu.solve(Bc[:,j]) for j in range(4)])
Sm=Dg-Cr@XB
dg=np.linalg.solve(Sm,-G+Cr@du_r)
du=-du_r-XB@dg
print("dg",dg, "max|du| xyz mm", np.abs(du[(u_idx%4)!=3]).max()*1e3, "max dp", np.abs(du[(u_idx%4)==3]).max())
print("S cond", np.linalg.cond(Sm)); print(Sm)
for eps in [1e-4,1e-3,1e-2,0.1,0.3,1.0]:
    Un=U.copy(); Un.ravel()[u_idx]+=eps*du; gn=g+eps*dg; M.set_boundary(Un,gn)
    Rn,_,Gn=ev(Un,gn)
    rn=Rn.ravel()[u_idx]
    pred=(1-eps)*r
    print(f"eps={eps:g} |r_n|={np.linalg.norm(rn):.3e} |r|={np.linalg.norm(r):.3e} lin-err={np.linalg.norm(rn-pred):.3e}  G={Gn}  Gpred={(1-eps)*G}")
print("---- component checks")
is_p=(u_idx%4)==3
for name,v,dgv in [("du_xyz",np.where(~is_p,du,0),np.zeros(4)),("du_p",np.where(is_p,du,0),np.zeros(4))]+[(f"dg{k}",np.zeros_like(du),np.eye(4)[k]*dg[k]) for k in range(4)]:
    for eps in [1e-3,1e-2]:
        Un=U.copy(); Un.ravel()[u_idx]+=eps*v; gn=g+eps*dgv; M.set_boundary(Un,gn)
        Rn,_,Gn=ev(Un,gn)
        lin=A@v+Bc@dgv
        err=Rn.ravel()[u_idx]-r-eps*lin
        Glin=Cr@v+Dg@dgv
        print(f"{name} eps={eps:g} |dR|={np.linalg.norm(Rn.ravel()[u_idx]-r):.3e} err={np.linalg.norm(err):.3e} worst at node {u_idx[np.argmax(np.abs(err))]//4} comp {u_idx[np.argmax(np.abs(err))]%4}; dG={Gn-G} Glin={eps*Glin}")
