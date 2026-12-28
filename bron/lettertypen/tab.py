from fontTools.ttLib import TTFont
f=TTFont('o400b.ttf'); g=f['glyf']; h=f['hmtx']; c=f.getBestCmap(); W=max(h[c[48+i]][0] for i in range(10) if i!=0); W=max(W,int(h[c[48]][0]*.96))
for i in range(10):
    n=c[48+i]; w,l=h[n]; d=(W-w)//2; G=g[n]; G.coordinates.translate((d,0)); G.recalcBounds(g); h[n]=(W,l+d)
f.save('o400t.ttf')
