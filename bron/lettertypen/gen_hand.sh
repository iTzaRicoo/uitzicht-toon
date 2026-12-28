set -e
cd /f; apk add -q python3 py3-fonttools >/dev/null 2>&1; npm i -g --silent lv_font_conv >/dev/null 2>&1
fonttools varLib.instancer Caveat.ttf wght=600 -o cav6.ttf >/dev/null 2>&1
for s in 31 34; do lv_font_conv --font cav6.ttf --size $s --bpp 4 --format lvgl --no-compress --lv-include lvgl/lvgl.h -o pn_hand$s.c -r 0x20-0x7e -r 0xa0-0x17f -r 0x2013 -r 0x2019 -r 0x2026 -r 0x20ac; done
