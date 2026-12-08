#!/usr/bin/env python3
"""Splice the BOSA (UX3320) calibration block of a TP-Link hwconfig dump into a CDATA hwconfig (mtd1).

usage: splice_hwconfig.py TP_HWCONFIG_DUMP CDATA_MTD1 OUT [--dbh 0xA3|none] [--gpon-sn TEXT]

The 0x400-byte BOSA struct (found at 0x1000 of the TP hwconfig, or located by scanning) is copied to
0x1000 of the CDATA image; everything else (MAC/MACKEY/Model text, CDTC logo block at 0xA000) is kept.
Layout of the struct: A0 @0x000 (checksums at 63 and 95), A2 lower @0x100 (checksum at 95),
LUT3 @0x180 (regs 128..220, 0xAA first / 0x55 last marker), bias @0x200, mod @0x280, apd @0x300.
After patching, the SFF-8472 checksums are recomputed and verified.
"""
import sys, argparse

STRUCT_OFF, STRUCT_LEN = 0x1000, 0x400

def a0_a2_ok(b):
    return (sum(b[0:63]) & 255) == b[63] and (sum(b[64:95]) & 255) == b[95] and \
           (sum(b[0x100:0x100+95]) & 255) == b[0x100+95]

def markers_ok(b):
    return b[0x180] == 0xAA and b[0x180+92] == 0x55

def fix_checksums(b):
    b[63] = sum(b[0:63]) & 255
    b[95] = sum(b[64:95]) & 255
    b[0x100+95] = sum(b[0x100:0x100+95]) & 255

def find_struct(dump):
    cands = [STRUCT_OFF] + [o for o in range(0x100, len(dump) - STRUCT_LEN, 0x100) if o != STRUCT_OFF]
    for o in cands:
        b = dump[o:o+STRUCT_LEN]
        if len(b) == STRUCT_LEN and markers_ok(b) and a0_a2_ok(b):
            return o
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tp'); ap.add_argument('cdata'); ap.add_argument('out')
    ap.add_argument('--dbh', default='0xA3', help="value for LUT3 reg 0xDB (default 0xA3, 'none' keeps TP's)")
    ap.add_argument('--gpon-sn', help='replace GPON_SN in the CDATA text block (same length)')
    a = ap.parse_args()

    tp = open(a.tp, 'rb').read(); cd = bytearray(open(a.cdata, 'rb').read())
    if len(cd) != 0x10000: sys.exit('CDATA hwconfig must be 0x10000 bytes (mtd1)')
    if cd[0xA000:0xA004] != b'CDTC': print('warning: CDTC block not found at 0xA000 in donor')
    o = find_struct(tp)
    if o is None: sys.exit('no valid UX3320 BOSA struct (AA/55 markers + SFF checksums) found in the TP dump')
    b = bytearray(tp[o:o+STRUCT_LEN])
    print('BOSA struct found at TP offset 0x%x' % o)
    print('  A2 temp constants LUT3[168..177]:', list(b[0x180+40:0x180+50]))
    print('  LOS DAC/polarity (157/158):', b[0x180+29], b[0x180+30], ' calib (209/210):', hex(b[0x180+81]), hex(b[0x180+82]))
    if a.dbh.lower() != 'none':
        b[0x180 + 0xDB - 128] = int(a.dbh, 0)
    fix_checksums(b)
    assert a0_a2_ok(b) and markers_ok(b)
    cd[STRUCT_OFF:STRUCT_OFF+STRUCT_LEN] = b
    if a.gpon_sn:
        t = bytes(cd[:0x1000]); i = t.find(b'GPON_SN')
        if i < 0: sys.exit('GPON_SN not in donor text')
        j = t.index(b'\n', i); line = t[i:j]
        k = line.rindex(b'\t') + 1; old = line[k:]
        new = a.gpon_sn.encode()
        if len(new) != len(old): sys.exit('GPON_SN must be %d chars like the donor (%s)' % (len(old), old.decode()))
        cd[i+k:i+k+len(new)] = new
    open(a.out, 'wb').write(cd)
    print('wrote', a.out, len(cd), 'bytes; text block, MAC and MACKEY of the donor were kept')

if __name__ == '__main__':
    main()
