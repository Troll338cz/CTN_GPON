#!/usr/bin/env python3
"""usage: make_update.py slot.bin update.bin   (strip padding so the tag is the last 0xA0 bytes)"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import os
from cdata_image import *

d=open('mtd2','rb').read(); s=parse_slot(d)
if not os.path.exists('sq_new.img'):
    print("sq_new.img not found, please repack mtd2 first")
    sys.exit(1)
sq=open('sq_new.img','rb').read()
print('orig sq',s['bytes_used'],'new sq',len(sq))
img=build_slot(sq,s['kernel'],bytes(s['tag']),len(d))

open('rootfs1_new.bin','wb').write(img)
slot = img
u = to_update_file(slot)
e = verify_update_file(u)
open(sys.argv[2], 'wb').write(u)
print('update file', len(u), 'bytes;', 'checks OK' if not e else e)
