# Finds the cameras of several photographs of one vehicle and the places of the points marked in them, all at once ("bundle adjustment"), so that turned
# museum photographs can be measured like a drawing. Needs numpy, scipy and pillow; the pictures stay outside the repository.
#   photos = {'A': ('/tmp/front.jpg', -40, {'S-': (390, 428), 'N': (118, 335), ...}), 'B': ('/tmp/rear.jpg', 125, {...})}
#            picture, the side it is taken from in degrees (0 ahead, + the vehicle's right), points in pixels; 'S-' is the mirror image of 'S' on the left side
#   guess  = {'S': (1.72, .73, 1.2), ...}   rough places of the points on the right side, in metres: x forward, y up, z right, y 0 the ground
#   cons   = lambda d: [(d['Wf'][0] - d['Wr'][0] - 4.63) * 100, ...]   what is known: a published length, wheels on the ground, plates in one plane
#   points, cameras, centres = solve(photos, guess, cons)   prints how far off each photograph is, in pixels of a picture 1000 wide: 1 to 5 is good.
#   rays(photos['A'][0], cameras['A'], centres['A'])(u, v, 'z', .87)   where pixel u, v lies on the plane z = .87
#   over(picture, cameras['A'], centres['A'], 'public/models/r_t26.bin')[0].save('/tmp/over.png')   the baked model's outline in red on the photograph
# A wrong or mirrored point spoils everything: take out the points it names behind the mean. A lens that is known goes in focal = {'A': pixels}.
# The models in italian.py, polish.py, carrier.py and sixton.py were measured this way.
import numpy as np, sys; from PIL import Image,ImageDraw
from scipy.optimize import least_squares; from scipy.spatial.transform import Rotation as Ro
def proj(p,X,c):
    R=Ro.from_euler('yxz',p[3:6]).as_matrix(); q=(X-p[:3])@R.T; f=np.exp(p[6]); return np.c_[c[0]-f*q[:,0]/q[:,2],c[1]-f*q[:,1]/q[:,2]],q[:,2]
def solve(photos,guess,cons,focal={},D=6.,rounds=2,verbose=True):
    """guess: {point: (x,y,z) of the right side}; cons: function(dict of points)->list of residuals in metres*100"""
    names=list(guess); ix={n:i for i,n in enumerate(names)}; ph=list(photos); C={}; O={}
    for n in ph:
        t,a,P=photos[n]; w=Image.open(t).size; k=1000/max(w); C[n]=(w[0]*k/2,w[1]*k/2); O[n]=[(ix[q.rstrip('-')],-1 if q.endswith('-') else 1,u*k,v*k) for q,(u,v) in P.items()]
    X0=np.array([guess[n] for n in names],float); cams=[]
    def cam_res(p,X,n):
        o=O[n]; I=[a[0] for a in o]; Y=X[I]*np.array([[1,1,a[1]] for a in o]); u,z=proj(p,Y,C[n]); d=u-np.array([[a[2],a[3]] for a in o]); d[z<.2]=500; return d
    pri=lambda p,n:np.r_[p[5]*40,(p[6]-np.log(focal.get(n,1100)))*12]
    for n in ph:
        best=None
        for da in(-15,0,15):
            for d in(D*.7,D,D*1.6):
                a=np.radians(photos[n][1]+da); pos=np.array([np.cos(a)*d,1.5,np.sin(a)*d]); L=-pos+[0,.9,0]; p0=np.r_[pos,np.arctan2(-L[0],L[2]),np.arctan2(L[1],np.hypot(L[0],L[2])),0,np.log(focal.get(n,1100))]
                try: r=least_squares(lambda p:np.r_[cam_res(p,X0,n).ravel(),pri(p,n)],p0,loss='soft_l1',f_scale=10,max_nfev=300)
                except Exception: continue
                if best is None or r.cost<best.cost: best=r
        cams.append(best.x)
    def full(v):
        X=v[:X0.size].reshape(-1,3); P=v[X0.size:].reshape(-1,7); r=[cam_res(P[i],X,n).ravel() for i,n in enumerate(ph)]+[pri(P[i],n) for i,n in enumerate(ph)]
        d={n:X[ix[n]] for n in names}; return np.concatenate(r+[np.asarray(cons(d),float).ravel(),((X-X0)*2).ravel()])
    v=np.r_[X0.ravel(),np.array(cams).ravel()]
    for _ in range(rounds): v=least_squares(full,v,loss='soft_l1',f_scale=4,max_nfev=400,x_scale='jac').x
    X=v[:X0.size].reshape(-1,3); P=v[X0.size:].reshape(-1,7)
    if verbose:
        for i,n in enumerate(ph):
            e=np.hypot(*cam_res(P[i],X,n).T); print(n,'cam',np.round(P[i][:3],2),'f',int(np.exp(P[i][6])),'mean off',e.mean().round(1),{q:int(a) for q,a in zip(photos[n][2],e) if a>8})
        for n in names: print(f'{n:5}',np.round(X[ix[n]],3),'guess',guess[n])
    return {n:X[ix[n]] for n in names},{n:P[i] for i,n in enumerate(ph)},C
def over(photo,cam,c,bin,out=None):
    """the baked or previewed model drawn over the photograph from the same camera"""
    from measure import load; im=Image.open(photo).convert('RGB'); k=1000/max(im.size); im=im.resize((int(im.width*k),int(im.height*k))); T=[]
    for part in load(bin)[1]:
        V,I=np.asarray(part[2]),np.asarray(part[3]).reshape(-1,3); q,z=proj(cam,V,c); N=np.cross(V[I[:,1]]-V[I[:,0]],V[I[:,2]]-V[I[:,0]]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
        ok=(z[I]>.1).all(1); T+=list(zip(z[I].mean(1)[ok],q[I][ok],(N[ok]*[.5,.7,.3]).sum(1)))
    T.sort(key=lambda a:-a[0]); m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    for _,b,s in T: d.polygon([tuple(x) for x in b],fill=int(140+s*100))
    A=np.asarray(m).astype(int); E=np.zeros(A.shape,bool); S=E.copy()
    for ax in(0,1): E|=np.abs(np.roll(A,1,ax)-A)>22; S|=(np.roll(A,1,ax)==0)!=(A==0)
    S|=np.roll(S,1,0)|np.roll(S,1,1); o=np.asarray(im.convert('L').convert('RGB')).copy(); o[E]=(255,150,0); o[S]=(255,0,0); return Image.fromarray(o),im,m
def rays(photo,p,c):
    """at(u, v, axis, value): the point of the plane axis = value that is seen in pixel u, v of the photograph"""
    R=Ro.from_euler('yxz',p[3:6]).as_matrix(); f=np.exp(p[6]); k=1000/max(Image.open(photo).size)
    def at(u,v,ax,val): d=np.array([-(u*k-c[0])/f,-(v*k-c[1])/f,1.])@R; return np.round(p[:3]+d*(val-p['xyz'.index(ax)])/d['xyz'.index(ax)],3)
    return at
