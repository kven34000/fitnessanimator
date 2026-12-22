import cv2,numpy as np,sys,os
o,*N=sys.argv[1:]; rows=[]; D='/home/claude/fitnessanimator/sprites2d/spr/'
for n in N:
    k=len([f for f in os.listdir(D+n) if f.startswith('f') and f.endswith('.png')]); r=np.full((130,10*160,3),(90,90,90),np.uint8)
    for i in range(min(k,10)):
        f=cv2.imread(f'{D}{n}/f{i}.png',-1); q=min(118/f.shape[0],152/f.shape[1]); q=cv2.resize(f,None,fx=q,fy=q,interpolation=3); a=q[...,3:]/255.; h,w=q.shape[:2]; r[3:3+h,i*160+4:i*160+4+w]=(q[...,:3]*a+r[3:3+h,i*160+4:i*160+4+w]*(1-a)); cv2.putText(r,f'{i} {f.shape[1]}x{f.shape[0]}',(i*160+4,127),0,.36,(255,255,0),1)
    cv2.putText(r,n,(2,12),0,.45,(0,255,255),1); rows.append(r)
cv2.imwrite(o,np.vstack(rows),[1,85])
