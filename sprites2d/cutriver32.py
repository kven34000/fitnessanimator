import cv2,numpy as np,os
im=cv2.imread('/home/claude/an/art/river32.png'); H,W=im.shape[:2]; D='/home/claude/fitnessanimator/sprites2d/spr/river32'; os.makedirs(D,exist_ok=True)
[os.remove(D+'/'+f) for f in os.listdir(D)]
cells=[(r,c,2) for r in range(3) for c in range(2)]+[(3,c,3) for c in range(3)]
for k,(r,c,n) in enumerate(cells):
    q=im[r*H//4+2:(r+1)*H//4-2, c*W//n:(c+1)*W//n].astype(np.float32); b,g,rr=q[...,0],q[...,1],q[...,2]; mx=np.maximum(rr,b); a=1-np.clip((g-mx-25)/65,0,1); g2=np.minimum(g,mx)
    water=((b>rr+18)&(b>95)) if n==2 else ((b>rr+25)&(b>110)); water=cv2.morphologyEx(water.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))
    # the water line: lowest rows are all water; remove connected water touching the bottom
    nl,l,s,_=cv2.connectedComponentsWithStats(water); keep=np.zeros_like(water)
    for i in range(1,nl):
        if s[i,4]>1500: keep|=(l==i).astype(np.uint8)
    if n==2: a=a*(1-cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.2))
    m=(a>.4).astype(np.uint8); nl,l,s,_=cv2.connectedComponentsWithStats(m); big=np.zeros_like(m)
    for i in range(1,nl):
        if s[i,4]>2500 and not (s[i,2]>.8*q.shape[1]): big|=(l==i).astype(np.uint8)
    a=a*cv2.dilate(big,np.ones((3,3))); o=np.dstack([b,g2,rr,a*255]).clip(0,255).astype(np.uint8); ys,xs=np.nonzero(a>.3); o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite(f'{D}/f{k}.png',o); print(k,o.shape)
