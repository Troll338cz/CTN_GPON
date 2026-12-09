#!/usr/bin/env python3
"""usage: make_update.py update.bin   (strip padding so the tag is the last 0xA0 bytes)"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import os
import fdt
from cdata_image import *

# Load stock firmware
d=open('mtd2','rb').read()
s=parse_slot(d)
if not os.path.exists('sq_new.img'):
    print("sq_new.img not found, please repack mtd2 first")
    sys.exit(1)

# Load patched rootfs
sq=open('sq_new.img','rb').read()
print('orig sq',s['bytes_used'],'new sq',len(sq))
# split vmlinuz to dtb
orig_dtb=s['kernel'][s['kernel'].rfind(b'\xd0\x0d\xfe\xed'):]
open('cdata.dtb','wb').write(orig_dtb)
# Fix GPIO in device tree
dtbin=fdt.parse_dtb(open('cdata.dtb','rb').read())
def rm(path):
    parent,name=path.rsplit('/',1); dtbin.get_node(parent or '/').remove_subnode(name)
for p in ('/soc/user-leds/gpio-leds@3','/soc/user-leds/gpio-leds@9','/soc/user-leds/gpio-leds@2',
          '/pinctrl/gpio_22','/pinctrl/gpio_3','/pinctrl/gpio_9'): rm(p)   # keep gpio_14 + longlaser-button (input only)
ul=dtbin.get_node('/soc/user-leds'); pon=ul.get_subnode('gpio-leds@22')
pon.get_property('gpios').data[1]=2; pon._name='gpio-leds@2'
ul.get_property('pinctrl-0').data[:]=[11,16,13]
dtbin.get_node('/soc/xpon_sdk').get_property('led-handle').data[:]=[0x12,0x13]
open('cdata-XZ000-G7.dtb','wb').write(dtbin.to_dtb(version=17))
vmlinuz = replace_appended_dtb(s['kernel'],open('cdata-XZ000-G7.dtb','rb').read())
# Build the final update image
img=build_slot(sq,vmlinuz,bytes(s['tag']),len(d))

open('rootfs1_new.bin','wb').write(img)
slot = img
u = to_update_file(slot)
e = verify_update_file(u)
open(sys.argv[1], 'wb').write(u)
print('update file', len(u), 'bytes;', 'checks OK' if not e else e)
