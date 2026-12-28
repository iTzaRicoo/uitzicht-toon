set -e
cd /f; npm i -g --silent lv_font_conv >/dev/null 2>&1
lv_font_conv --font o400.ttf --size 340 --bpp 4 --format lvgl --no-compress --lv-include lvgl/lvgl.h -o pn_giga.c -r 0x30-0x3a
lv_font_conv --font o300.ttf --size 64 --bpp 4 --format lvgl --no-compress --lv-include lvgl/lvgl.h -o pn_num.c -r 0x2c-0x39 -r 0xb0
