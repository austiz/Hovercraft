import json,math,numpy as np
from scipy.optimize import least_squares
rows=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'hole_sweep.json'))); rows=rows if isinstance(rows,list) else rows['results']
rho,mu=1.2,1.81e-5
D=np.array([r['d_mm'] for r in rows])/1e3;H=np.array([r['h_mm'] for r in rows])/1e3;DP=np.array([r['dp_Pa'] for r in rows]);Q=np.array([r['Q_Ls'] for r in rows])/1e3
L=0.024
def dp_model(c,Q,D,H):
    Co,Cc,kv=c
    Ao=math.pi*D**2/4; Ac=math.pi*D*H
    rin=D/2; rout=rin+L
    visc=kv*6*mu*Q*np.log(rout/rin)/(math.pi*H**3)
    return 0.5*rho*Q**2*(1/(Co*Ao)**2+1/(Cc*Ac)**2)+visc
def Qsolve(c,D,H,DP):
    from scipy.optimize import brentq
    return np.array([brentq(lambda q: dp_model(c,q,d,h)-dp,1e-9,1) for d,h,dp in zip(D,H,DP)])
for name,mask in [('all',np.ones_like(D,bool)),('h<=4mm',H<=0.004001)]:
    r=least_squares(lambda c: Qsolve(c,D[mask],H[mask],DP[mask])/Q[mask]-1,[0.6,0.7,1.0],bounds=([0.3,0.3,0.3],[1.2,1.2,3]))
    e=r.fun; print(name,'Co,Cc,kv=',np.round(r.x,3),'rms %.1f%% max %.1f%%'%(100*np.sqrt(np.mean(e**2)),100*np.abs(e).max()))
    c=r.x
c_all=c
e=Qsolve(c,D,H,DP)/Q-1
for d in (16,24,32):
  print(d, ' '.join('%+.0f'%(100*x) for x,dd,hh,pp in zip(e,D,H,DP) if abs(dd*1e3-d)<.1 and pp==300), '(h .25..12, dp300)')
