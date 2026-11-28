import math
import numpy as np
EARTH_KM=6371.0088
def haversine_km(a,b):
    p1,l1=map(math.radians,a); p2,l2=map(math.radians,b)
    h=math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin((l2-l1)/2)**2
    return 2*EARTH_KM*math.asin(min(1,math.sqrt(h)))
def score(distance_km,k=1491.686):
    if k<=0: raise ValueError("k must be positive")
    return 5000*math.exp(-max(0,distance_km)/k)
def spherical_geometric_median(coords,max_iter=300,tol=1e-7):
    pts=np.asarray(coords,float)
    if pts.ndim!=2 or pts.shape[1]!=2 or not len(pts): raise ValueError("coords must be nonempty Nx2")
    lat=np.radians(pts[:,0]); lon=np.radians(pts[:,1]); xyz=np.c_[np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)]
    cur=xyz.mean(0)
    if np.linalg.norm(cur)<1e-12: cur=xyz[0].copy()
    cur/=np.linalg.norm(cur)
    for _ in range(max_iter):
        d=np.maximum(np.linalg.norm(xyz-cur,axis=1),1e-10); nxt=(xyz/d[:,None]).sum(0)/(1/d).sum()
        if np.linalg.norm(nxt)<1e-12: break
        nxt/=np.linalg.norm(nxt)
        if np.linalg.norm(nxt-cur)<tol: cur=nxt; break
        cur=nxt
    return math.degrees(math.asin(cur[2])),math.degrees(math.atan2(cur[1],cur[0]))
