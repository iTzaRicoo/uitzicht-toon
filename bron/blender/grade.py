import bpy,sys,json,numpy as np; sys.path.insert(0,'/w/bl')
from hdr import load,tone
from PIL import Image
def exr(fn):
    im=bpy.data.images.load(fn); im.colorspace_settings.name='Non-Color'; w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); return a.reshape(h,w,4)[::-1].copy()
def soften(h):
    k=h.shape[1]//256; q=h[:h.shape[0]//k*k,:256*k].reshape(-1,k,256,k,3); return np.median(q.transpose(0,2,1,3,4).reshape(q.shape[0],256,-1,3),2)
def sample(h,u,v):
    H,W,_=h.shape; x=(u%1)*W-.5; y=np.clip(v*H-.5,0,H-1.001); x0=np.floor(x).astype(int); y0=np.floor(y).astype(int); fx=(x-x0)[...,None]; fy=(y-y0)[...,None]
    g=lambda a,b:h[np.clip(b,0,H-1),a%W]; return (g(x0,y0)*(1-fx)+g(x0+1,y0)*fx)*(1-fy)+(g(x0,y0+1)*(1-fx)+g(x0+1,y0+1)*fx)*fy
def sky(A,w0=0,w=1024,hh=600):
    h=load('/w/hdr/'+A['hdr']+'_puresky_%s.hdr'%A.get('res','1k')); h=soften(h) if A.get('soft') else h; px,py=np.meshgrid(np.arange(w0,w0+w)+.5,np.arange(hh)+.5); X=(px-512)/996; Z=(400-py)/996
    az=np.arctan(X) if w<=1100 else X*1.0; el=np.arctan(Z/np.sqrt(1+X*X)) if w<=1100 else np.arctan(Z); el=np.maximum(el,0.004)*A.get('vs',1)
    s=sample(h,A['az']+az/(2*np.pi),.5-el/np.pi)
    g=s.mean(2,keepdims=True); s=np.minimum(s,A.get('smax',30)/max(A.get('sky',1),1e-6)); g=s.mean(2,keepdims=True); s=(g+(s-g)*A.get('sat',1))*np.array(A.get('tint',[1,1,1]),np.float32)*A.get('sky',1); return s
def finish(c,A):
    c=np.maximum(c*A.get('exp',1),0); m=c.mean(2,keepdims=True); c=c*.86+m*.14; pk=c.max(2,keepdims=True); w=np.clip((pk-1.2)/6,0,.55); c=c*(1-w)+pk*w*np.array([1.0,.93,.80]); y=tone(c); g=y.mean(2,keepdims=True); y=g+(y-g)*A.get('gsat',1.0); y=np.clip(y,0,1); k=A.get('con',0); y=y+(y*y*(3-2*y)-y)*k; y=A.get('lift',0)+y*(1-A.get('lift',0)); return y
def comp(A):
    a=exr(A['out']+'_rgb_0001.exr'); m=exr(A['out']+'_mist_0001.exr')[...,0]; s=sky(A); al=a[...,3:4]; hz=s[385:399].mean((0,1)); 
    d=100+np.clip(m,0,1)*2400; f=(1-np.exp(-np.maximum(d-130,0)/A.get('haze',1400)))[...,None]; land=a[...,:3]*(1-f)+hz*A.get('hk',.95)*f*al
    return s,land,al
def dith(y,seed=1): return np.clip(y*255+np.random.default_rng(seed).random(y.shape)-.0,0,255).astype(np.uint8)
if __name__=='__main__':
    from lights import cfg
    X=sys.argv[-1]; A=json.loads(X) if X[0]=='{' else cfg(*X.split('_')); s,l,al=comp(A); Image.fromarray(dith(finish(s*(1-al)+l,A))).save(A['out']+'.png')
