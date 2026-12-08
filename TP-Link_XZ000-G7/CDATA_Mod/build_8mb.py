#!/usr/bin/env python3
"""Assemble an 8 MiB CDATA flash image (w25q64, 64 KiB erase blocks).

Layout: uboot 0x000000/0x40000, hwconfig 0x040000/0x10000, rootfs-1 0x050000/0x490000,
        rootfs-2 0x4e0000/0x2d0000 (starts where rootfs-1 ends), userconfig (jffs2) 0x7b0000/0x50000.
--userconfig: a jffs2 dump of mtd4 (e.g. the factory config of the original unit). Without it the area stays
0xFF, which jffs2 treats as an empty filesystem and the firmware formats on first boot.
rootfs slots may be full-size slot dumps or trimmed update files; both are placed at the slot start.
"""
import sys, argparse
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cdata_image import parse_slot, tag_ok

ap = argparse.ArgumentParser()
for n in ('uboot', 'hwconfig', 'rootfs1', 'rootfs2', 'userconfig'): ap.add_argument('--' + n)
ap.add_argument('-o', required=True)
a = ap.parse_args()
for n in ('uboot', 'hwconfig', 'rootfs1', 'rootfs2'):
    if not getattr(a, n): ap.error('--%s is required' % n)

img = bytearray(b'\xff' * 0x800000)
def put(name, off, size, path):
    d = open(path, 'rb').read()
    if len(d) > size: sys.exit('%s: 0x%x bytes do not fit 0x%x' % (name, len(d), size))
    img[off:off+len(d)] = d
    print('%-10s 0x%06x  %d bytes' % (name, off, len(d)))
    return d
put('uboot', 0x0, 0x40000, a.uboot)
h = put('hwconfig', 0x40000, 0x10000, a.hwconfig)
if len(h) != 0x10000: sys.exit('hwconfig must be exactly 0x10000 bytes')
for name, off, p in (('rootfs-1', 0x50000, a.rootfs1), ('rootfs-2', 0x4e0000, a.rootfs2)):
    d = put(name, off, 0x490000 if name == 'rootfs-1' else 0x2d0000, p)
    s = parse_slot(d); e = tag_ok(bytes(s['tag']), d[:s['tag_off']])
    if e: sys.exit('%s: tag check failed: %s' % (name, e))
if a.userconfig: put('userconfig', 0x7b0000, 0x50000, a.userconfig)
open(a.o, 'wb').write(img)
print('wrote', a.o, len(img), 'bytes')
