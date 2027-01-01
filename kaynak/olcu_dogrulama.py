import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
# order: US L,R  UK L,R(outer)  AU L,R  RND L,R  UKearth
T={'b':[(941.5,1442.8),(991.3,1445.5),(905.5,1481),(1021,1487),(931,1529),(985.8,1532.5),(908,1559),(1003.5,1563.5),(970,1409)],
'd':[(932.7,1482.5),(984,1484),(895.8,1523.3),(1014.7,1526.7),(923.5,1570.8),(979.3,1573),(900,1602.5),(997.5,1605),(961.3,1447)],
'w':[(737.5,1489.4),(763.4,1486.8),(722.1,1504.8),(781.6,1500.3),(739.7,1522.1),(767.5,1518.9),(730.3,1534.4),(779.8,1529.3),(749.1,1474.8)]}
# extremes: left x,right x,top y,bottom y
# NOTE w image coords above measured in 1659px file
Rm={'b':(432,1240,500,1290),'d':(405,1228,533,1332),'w':(442,829,1234,1486)}
Gr={'b':(494,1178,528,1202),'d':(470,1163,560,1239),'w':(None,None,None,1415)}
t=np.linspace(0,2*np.pi,721)
def proj(P,p,f):
    Q=Ro.from_rotvec(p[:3]).apply(P)+p[3:6]; return Q[:,:2]/Q[:,2:]*f+[829.5,1106]
def ext(c): return c[:,0].min(),c[:,0].max(),c[:,1].min(),c[:,1].max()
def run(ukw=29.0,f0=1534,sf=40,verbose=1,usep=12.7,drop=None,user=None):
    def tmpl(y,wr):
        return np.array([(-usep/2,y[0],0),(usep/2,y[0],0),(-ukw/2,0,0),(ukw/2,0,0),(-13.7/2,y[1],0),(13.7/2,y[1],0),(-wr/2,y[2],0),(wr/2,y[2],0),(0,-22.2 if 0 else y[3],0)])
    def res(x):
        f=x[0];P=tmpl(x[1:5],x[5]);R,cx,cy,h,r,zg=x[6:12];o=[(f-f0)/sf,(x[4]+22.2)/1.0,(h-45)/40,(zg)/15]
        for i,k in enumerate('bdw'):
            p=x[12+6*i:18+6*i]
            o+=list(((proj(P,p,f)-T[k])/1.0).ravel())
            C=np.c_[cx+R*np.cos(t),cy+R*np.sin(t),np.full_like(t,-h)]
            o+=[(a-b)/3 for a,b in zip(ext(proj(C,p,f)),Rm[k])]
            C=np.c_[cx+r*np.cos(t),cy+r*np.sin(t),np.full_like(t,-zg)]
            o+=[(a-b)/3 for a,b in zip(ext(proj(C,p,f)),Gr[k]) if b is not None]
        return np.array(o)
    x0=[f0,-9,12,20,-21,25,88,-30,-155,45,82,5]
    for k,D,rx in(('b',390,0.1),('d',380,.1),('w',750,-.8)):
        u=np.mean(T[k],0);x0+=[rx,0,0,(u[0]-829)/f0*D,(u[1]-1106)/f0*D,D]
    best=None
    for s in(1,-1):
        for s2 in(1,-1):
            y=np.array(x0);y[12]*=s;y[18]*=s;y[24]*=s2
            a=least_squares(res,y,loss='soft_l1',max_nfev=400)
            if best is None or a.cost<best.cost:best=a
    a=best;x=a.x
    J=a.jac;cov=np.linalg.pinv(J.T@J)*max(1,2*a.cost/(len(a.fun)-len(x)))
    s=np.sqrt(np.diag(cov))
    print(f'f={x[0]:.0f} cost={a.cost:.1f} outerD={2*x[6]:.1f}±{2*s[6]:.1f} collar h={x[9]:.1f}±{s[9]:.1f} holeD={2*x[10]:.1f}±{2*s[10]:.1f} zg={x[11]:.1f} round={x[5]:.1f} UKearth={x[4]:.1f}')
    return x,res
x,res=run()
print(np.round(res(x)[4:],1)); print(np.round(x[12:],2))
run(ukw=28.6);run(ukw=29.8);run(f0=1450);run(f0=1650);run(sf=400)
