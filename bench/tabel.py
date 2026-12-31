import sys,json; from verwerk import verwerk
for f in sys.argv[1:]:
    r=verwerk(f); g=lambda k:(lambda s:f"gem {s['gem']} med {s['med']} p95 {s['p95']} p99 {s['p99']} max {s['max']}" if s else 'niet meetbaar')(r[k])
    print(f"== {r['bestand']} {r['duur_s']}s"); [print(f"  {k:18} {g(k)}") for k in('cpu_totaal','cpu_toonui','rss_toonui_mb','geheugen_vrij_mb','temp_c')]
    print(f"  rss-groei {r['rss_groei_kb']} kB, net in/uit {r['net_in_kb_min']}/{r['net_uit_kb_min']} kB/min, flash {r['flash_kb_min']} kB/min, threads {r['threads']}"); print('  top', ', '.join(f'{n} {c}' for n,c in r['top']))
