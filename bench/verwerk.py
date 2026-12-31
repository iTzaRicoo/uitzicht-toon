#!/usr/bin/env python3
"""verwerk.py BESTAND... : maakt van ruwe metingen gemiddelde, mediaan, P95, P99 en piek. Rekent nergens iets bij wat niet gemeten is."""
import sys, re, json, statistics as st
def pct(v, p):
    v = sorted(v); k = (len(v)-1)*p/100; f = int(k); c = min(f+1, len(v)-1); return v[f]+(v[c]-v[f])*(k-f)
def stat(v): return dict(gem=round(st.mean(v),2), med=round(st.median(v),2), p95=round(pct(v,95),2), p99=round(pct(v,99),2), max=round(max(v),2), min=round(min(v),2), n=len(v)) if v else None
def lees(f):
    S=[]; cur=None
    for l in open(f, errors='replace'):
        k, _, r = l.rstrip('\n').partition(' ')
        if k=='T': cur=dict(t=float(r),P={},M={},U={},N=[0,0],D=None,H=None); S.append(cur)
        elif cur is None: continue
        elif k=='C': cur['C']=[int(x) for x in r.split()]
        elif k=='M': a,b=r.split(); cur['M'][a[:-1]]=int(b)
        elif k=='U': a,b=r.split(); cur['U'][a[:-1]]=int(b)
        elif k=='H': cur['H']=int(r)/1000 if int(r)>1000 else int(r)
        elif k=='N':
            x=r.split(':')[1].split(); cur['N'][0]+=int(x[0]); cur['N'][1]+=int(x[8])
        elif k=='D': cur['D']=int(r.split()[9])*512
        elif k=='P':
            m=re.match(r'(\d+) \((.*)\) \S (.*)', r)
            if m: x=m[3].split(); cur['P'][m[1]]=(m[2], int(x[10])+int(x[11]), int(x[20]))
    return [s for s in S if 'C' in s]
def verwerk(f):
    S=lees(f); tot=[]; ui=[]; pp={}
    for a,b in zip(S,S[1:]):
        d=[y-x for x,y in zip(a['C'],b['C'])]; T=sum(d[:8]) or 1; tot.append(100*(T-d[3]-d[4])/T)
        for p,(n,c,_) in b['P'].items():
            if p in a['P'] and a['P'][p][0]==n: 
                q=100*(c-a['P'][p][1])/T; pp.setdefault(n,{}).setdefault(b['t'],0); pp[n][b['t']]+=q
        if 'toonui' in pp and b['t'] in pp['toonui']: ui.append(pp['toonui'][b['t']])
    dur=S[-1]['t']-S[0]['t']; avail=lambda s: s['M'].get('MemAvailable', s['M'].get('MemFree',0)+s['M'].get('Buffers',0)+s['M'].get('Cached',0))/1024
    rss=[s['U']['VmRSS']/1024 for s in S if 'VmRSS' in s['U']]
    top=sorted(((sum(v.values())/(len(S)-1),n) for n,v in pp.items()), reverse=True)[:10]
    return dict(bestand=f.split('/')[-1], duur_s=round(dur), cpu_totaal=stat(tot), cpu_toonui=stat(ui), rss_toonui_mb=stat(rss), rss_groei_kb=round((rss[-1]-rss[0])*1024) if rss else None,
        geheugen_vrij_mb=stat([avail(s) for s in S]), temp_c=stat([s['H'] for s in S if s['H'] is not None]),
        net_in_kb_min=round((S[-1]['N'][0]-S[0]['N'][0])/1024/dur*60,1), net_uit_kb_min=round((S[-1]['N'][1]-S[0]['N'][1])/1024/dur*60,1),
        flash_kb_min=round((S[-1]['D']-S[0]['D'])/1024/dur*60,1) if S[0]['D'] is not None else None, threads=S[-1]['U'].get('Threads'), top=[[n,round(c,2)] for c,n in top])
if __name__=='__main__':
    for f in sys.argv[1:]: print(json.dumps(verwerk(f), ensure_ascii=False, indent=1))
