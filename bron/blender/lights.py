B=dict(res='4k',samples=48,con=.30,gsat=1.05)
LIGHTS={
 'dagh':dict(hdr='kloofendal_43d_clear',az=.36,sun=[-128,30,4.4,[1,.94,.84]],sky=.95,exp=.80,sat=1.1),
 'dagp':dict(hdr='kloofendal_48d_partly_cloudy',az=.40,sun=[-124,30,4.6,[1,.94,.84]],sky=.85,exp=.78),
 'dagb':dict(hdr='kloofendal_overcast',az=.74,sky=.62,exp=.62,sat=.95,tint=[.95,1,1.06],haze=1000),
 'storm':dict(hdr='overcast_soil',az=.45,sky=.26,exp=.72,tint=[.86,.96,1.16],lights=.5,haze=900,ripple=.22),
 'zonh':dict(hdr='qwantani_sunset',az=.565,sun=[11,4.5,2.2,[1,.50,.20],2],sky=.24,sat=1.5,tint=[1.16,.84,.74],lights=.45,exp=.70,smax=2.6,gsat=1.12),
 'zonp':dict(hdr='belfast_sunset',az=.56,sun=[10,4,2.0,[1,.45,.22],3],sky=.22,sat=1.8,tint=[1.14,.84,.88],lights=.5,exp=.74,smax=3,gsat=1.1),
 'schemer':dict(hdr='qwantani_dusk_2',az=.52,sky=.10,sat=1.75,tint=[.86,.88,1.22],lights=1,exp=.85,haze=1100),
 'mist':dict(res='1k',hdr='kloofendal_misty_morning',az=.4,sky=.60,exp=.62,tint=[.97,1,1.04],haze=130,hk=1.0,lights=.35),
 'nachth':dict(soft=1,hdr='qwantani_moonrise',az=.36,sun=[-35,38,.16,[.66,.78,1],1],sky=.13,sat=.9,tint=[.60,.80,1.25],lights=.8,exp=1.0,smax=.40),
 'nachtb':dict(res='1k',smax=.13,hdr='kloppenheim_07',az=.36,sky=.16,sat=.6,tint=[.62,.80,1.16],lights=.8,exp=1.0,haze=1000),
}
def cfg(season,light,**k):
    d=dict(B); d.update(LIGHTS[light]); d.update(season=season,mode='land',out='/w/out/%s_%s'%(season,light)); d.update(k); return d
