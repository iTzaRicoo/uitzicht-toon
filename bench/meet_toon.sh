#!/bin/sh
# meet_toon.sh SECONDEN STAP: draait op de Toon (BusyBox). Leest alleen /proc en /sys en schrijft naar stdout, nooit naar flash.
D=${1:-900}; S=${2:-10}; N=$((D/S)); i=0
echo "META kernel $(uname -r) hz 100 stap $S"
[ -r /proc/version ] && read a < /proc/uptime && echo "META uptime $a"
while [ $i -le $N ]; do
  read up x < /proc/uptime; echo "T $up"
  while read k r; do case "$k" in cpu) echo "C $r"; break;; esac; done < /proc/stat
  while read k v e; do case "$k" in MemTotal:|MemFree:|MemAvailable:|Buffers:|Cached:) echo "M $k $v";; esac; done < /proc/meminfo
  while read r; do case "$r" in *wlan0:*|*eth0:*) echo "N $r";; esac; done < /proc/net/dev
  while read r; do case "$r" in *"mmcblk3 "*) echo "D $r";; esac; done < /proc/diskstats
  [ -r /sys/class/thermal/thermal_zone0/temp ] && read t < /sys/class/thermal/thermal_zone0/temp && echo "H $t"
  for p in /proc/[0-9]*; do read r < $p/stat && echo "P $r"; done 2>/dev/null
  P=$(pidof toonui); P=${P%% *}
  [ -n "$P" ] && while read k v e; do case "$k" in VmRSS:|VmHWM:|Threads:|voluntary*|nonvol*) echo "U $k $v";; esac; done < /proc/$P/status
  i=$((i+1)); [ $i -le $N ] && sleep $S
done
echo EINDE
