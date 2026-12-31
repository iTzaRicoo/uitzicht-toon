#!/usr/bin/env python3
"""scenario.py t|t1 NAAM : zelfde handelingen op een echte Toon, met meting ernaast.
Veilig: tikt nooit in het gebied van de thermostaat (x>655, 62<y<440), kijkt voor en na naar het setpoint en stopt als dat verandert.
Onderdelen: actief (hoofdscherm aan), apps (openen en sluiten), landschap wisselen gebeurt niet (dat is een instelling van de bewoner)."""
import subprocess,sys,time,os,re,json
H=os.path.dirname(os.path.abspath(__file__)); S=os.environ.get('TOONSSH','ssh'); T,NAAM=sys.argv[1],sys.argv[2]; T1=T=='t1'
def sh(c,inp=None,t=90): return subprocess.run([f'{S}/{T}.sh',c],input=inp,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,timeout=t).stdout.decode(errors='replace')
SP=r'''curl -s -m 8 "http://127.0.0.1/happ_thermstat?action=getThermostatInfo"'''
def setp():
    m=re.search(r'"currentSetpoint": ?"?(\d+)',sh(SP)); return m and int(m[1])
TAP=r'''tap() { [ $1 -gt 655 ] && [ $2 -gt 62 ] && [ $2 -lt 440 ] && return; X=$1; Y=$2; [ $M = 1 ] && X=$((X*800/1024)) && Y=$((Y*480/600)); (echo "Pointer 1 $X $Y 1"; usleep 150000; echo "Pointer 1 $X $Y 0"; usleep 60000) | $I; }
'''+('M=1; I=/var/volatile/tmp/tik\n' if T1 else 'M=2; I=/mnt/data/fbvnc_input\n')
def meet(deel,handeling,sec):
    """handeling draait op de Toon naast de meting; loopstat (40 s) geeft beelden, tekentijd en de drukste timers"""
    f=f'{H}/ruw/{NAAM}-{deel}-{T}.txt'; m=open(f'{H}/meet_toon.sh').read()
    c=TAP+f"cat > /var/volatile/tmp/m.sh; L=/var/volatile/tmp/toonui.log; n=$(wc -l < $L); ( {handeling} ) > /dev/null 2>&1 & sleep 3; kill -USR2 $(pidof toonui); sh /var/volatile/tmp/m.sh {sec} 5; wait; echo LOG; tail -n +$((n+1)) $L | grep -aE 'loopstat|fx\\]'"
    o=sh(c,m.encode(),sec+90); a,_,b=o.partition('LOG\n'); open(f,'w').write(a); open(f.replace('.txt','.log'),'w').write(b); print(deel,'klaar' if 'EINDE' in a else 'ONVOLLEDIG',len(b.splitlines()),'loopstat-regels',flush=True)
v=setp(); print('setpoint voor',v)
if T1 and 'ja' not in sh('[ -x /var/volatile/tmp/tik ] && echo ja'): sys.exit('tik ontbreekt op deze Toon')
wek='tap 30 20; sleep 4'
# actief: het scherm dimt vanzelf (Toon 1 na 60 s, Toon 2 na 10 s in deze huizen) en wordt telkens weer gewekt; een tik op een gedimd scherm wekt alleen
actief=('k=0; while [ $k -lt 3 ]; do tap 30 20; sleep 63; k=$((k+1)); done' if T1 else 'k=0; while [ $k -lt 15 ]; do tap 30 20; sleep 12; k=$((k+1)); done')
# landschap: het scherm Uitzicht; elke 6 s een ander seizoen of ander weer (zonder te dimmen), dus steeds een nieuw landschap laden en laten bewegen
landschap=wek+'; tap 560 400; sleep 5; for r in 1 2 3; do for x in 157 245 332 420 70 885 957; do tap $x 511; sleep 5; done; done; tap 989 33'
# apps: de regel met stroom op het hoofdscherm opent de app Energie; sluiten met het kruis. Zelfde plek in elke versie
apps=wek+'; k=0; while [ $k -lt 14 ]; do tap 150 260; sleep 5; tap 989 33; sleep 4; k=$((k+1)); done'
D=sys.argv[3].split(',') if len(sys.argv)>3 else ['actief','apps','landschap']
for d in D:
    time.sleep(75 if T1 else 20); meet(d,{'actief':actief,'apps':apps,'landschap':landschap}[d],{'actief':180,'apps':135,'landschap':125}[d]); n=setp(); print('setpoint',n); 
print('setpoint na',setp()); assert setp()==v,'SETPOINT VERANDERD'
