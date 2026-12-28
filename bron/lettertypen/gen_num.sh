set -e
cd /f; npm i -g --silent lv_font_conv >/dev/null 2>&1
lv_font_conv --font o300.ttf --size 130 --bpp 4 --format lvgl --no-compress --lv-include lvgl/lvgl.h -o pn_sum.c -r 0x30-0x39 -r 0x20 -r 0xd7
