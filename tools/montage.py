import sys,cv2,numpy as np
o,cols,*n=sys.argv[1:]; cols=int(cols); ims=[]
for k in n:
    a=cv2.imread(k+'.png'); h=430; a=cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=3); cv2.putText(a,k,(8,24),0,.8,(0,0,255),2); ims.append(a)
rows=[np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]
W=max(r.shape[1] for r in rows); cv2.imwrite(o,np.vstack([np.hstack([r,np.zeros((r.shape[0],W-r.shape[1],3),np.uint8)]) for r in rows]),[1,85])
