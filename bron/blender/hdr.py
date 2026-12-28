import numpy as np
def load(fn):
    d=open(fn,'rb').read(); i=d.index(b'\n\n')+2; j=d.index(b'\n',i); a=d[i:j].split(); H,W=int(a[1]),int(a[3]); p=j+1
    out=np.zeros((H,W,4),np.uint8); b=np.frombuffer(d,np.uint8)
    for y in range(H):
        assert b[p]==2 and b[p+1]==2; p+=4
        for c in range(4):
            x=0
            while x<W:
                n=int(b[p]); p+=1
                if n>128: n-=128; out[y,x:x+n,c]=b[p]; p+=1
                else: out[y,x:x+n,c]=b[p:p+n]; p+=n
                x+=n
    e=np.ldexp(1.0,out[...,3].astype(int)-136); return out[...,:3].astype(np.float32)*e[...,None].astype(np.float32)
def tone(x,exp=1.0):
    x=x*exp; a,b,c,d,e=2.51,.03,2.43,.59,.14
    y=np.clip((x*(a*x+b))/(x*(c*x+d)+e),0,1); return np.where(y<=.0031308,12.92*y,1.055*np.power(np.maximum(y,1e-9),1/2.4)-.055)
