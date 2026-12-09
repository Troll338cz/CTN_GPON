#!/usr/bin/env python3
"""Helpers for the CDATA/Galachip rootfs slot format (reverse engineered from gcImageSwitch,
gccheckheader and U-Boot):

  slot = [squashfs (xz), zero-padded to 4 KiB][uImage kernel: 0x40 header + data][0xA0-byte tag][0xFF padding]

tag (little endian):
  +0x00 u32  length of everything before the tag (= kernel offset + kernel length)
  +0x04 u32  data checksum: byte-wise 16-bit running sum with end-around +1 carry over [0, +0x00)
  +0x0d str  firmware version        +0x2d str hardware version
  +0x38 u32  kernel length (uImage header + data)
  +0x3c u32  kernel offset (= squashfs size rounded up to 4 KiB)
  +0x45 str  build id   +0x65 str board "1601"   +0x69 str customer id
  +0x70 u32  image sequence (u-boot boots the higher one)
  +0x9c u32  byte-sum of tag[0:0x9c]
"""
import struct
import zlib

TAG_LEN = 0xA0
ALIGN = 0x1000

def fold16(data: bytes) -> int:
    s = 0
    for b in data:
        s += b
        if s > 0xFFFF:
            s = (s + 1) & 0xFFFF
    return s

def parse_slot(d: bytes):
    if d[:4] != b'hsqs':
        raise ValueError("not a squashfs slot")
    bytes_used = struct.unpack('<Q', d[0x28:0x30])[0]
    ko = (bytes_used + ALIGN - 1) & ~(ALIGN - 1)
    if d[ko:ko+4] != bytes.fromhex('27051956'):
        raise ValueError("uImage header not found at 0x%x" % ko)
    dsz = struct.unpack('>I', d[ko+12:ko+16])[0]
    tag_off = ko + 0x40 + dsz
    tag = bytearray(d[tag_off:tag_off+TAG_LEN])
    return dict(bytes_used=bytes_used, ko=ko, kernel=d[ko:tag_off], tag_off=tag_off, tag=tag)

def tag_ok(tag: bytes, data_before_tag: bytes):
    errs = []
    if struct.unpack('<I', tag[0:4])[0] != len(data_before_tag):
        errs.append("tag length field mismatch")
    if struct.unpack('<I', tag[4:8])[0] != fold16(data_before_tag):
        errs.append("data checksum mismatch")
    if struct.unpack('<I', tag[0x9c:0xa0])[0] != (sum(tag[:0x9c]) & 0xFFFFFFFF):
        errs.append("tag checksum mismatch")
    return errs

def build_slot(squashfs: bytes, kernel: bytes, old_tag: bytes, slot_size: int, sequence=None):
    sq_len = len(squashfs)
    ko = (sq_len + ALIGN - 1) & ~(ALIGN - 1)
    body = squashfs + b'\0' * (ko - sq_len) + kernel
    tag = bytearray(old_tag)
    struct.pack_into('<I', tag, 0x00, len(body))
    struct.pack_into('<I', tag, 0x04, fold16(body))
    struct.pack_into('<I', tag, 0x38, len(kernel))
    struct.pack_into('<I', tag, 0x3c, ko)
    if sequence is not None:
        struct.pack_into('<I', tag, 0x70, sequence)
    struct.pack_into('<I', tag, 0x9c, sum(tag[:0x9c]) & 0xFFFFFFFF)
    img = body + bytes(tag)
    if len(img) > slot_size:
        raise ValueError("image 0x%x does not fit slot 0x%x" % (len(img), slot_size))
    return img + b'\xff' * (slot_size - len(img))


def to_update_file(slot: bytes) -> bytes:
    """gccheckheader/gcupgrade/the web updater expect the tag in the LAST 0xA0 bytes of the file,
    so an update file is the slot without its 0xFF padding."""
    s = parse_slot(slot)
    return slot[:s['tag_off'] + TAG_LEN]

def verify_update_file(f: bytes, max_size=0x490000):
    """Re-implementation of the checks gccheckheader makes on its -i file (checksum, length, size)."""
    errs = []
    tag = f[-TAG_LEN:]
    body = f[:-TAG_LEN]
    if struct.unpack('<I', tag[0:4])[0] != len(body): errs.append("Length check fail (tag +0 != file size - 0xA0)")
    if struct.unpack('<I', tag[4:8])[0] != fold16(body): errs.append("Checksum check fail (tag +4)")
    if struct.unpack('<I', tag[0x40:0x44])[0] != 0: errs.append("tag +0x40 not zero")
    if struct.unpack('<I', tag[0x9c:0xa0])[0] != (sum(tag[:0x9c]) & 0xFFFFFFFF): errs.append("tag byte-sum fail")
    if len(f) > max_size: errs.append("file larger than slot")
    return errs

def replace_appended_dtb(kernel: bytes, new_dtb: bytes) -> bytes:
    """kernel = uImage (0x40 header + data). The device tree is appended at the very end of the data.
    Replaces it and fixes the uImage size, data CRC and header CRC."""
    magic, hcrc, tm, size, load, ep, dcrc, os_, arch, typ, comp = struct.unpack('>IIIIIIIBBBB', kernel[:32])
    assert magic == 0x27051956 and len(kernel) == 0x40 + size
    dt = kernel.rfind(b'\xd0\x0d\xfe\xed')
    assert dt > 0 and struct.unpack('>I', kernel[dt+4:dt+8])[0] == len(kernel) - dt, "appended DTB not at end"
    data = kernel[0x40:dt] + new_dtb
    hdr = bytearray(kernel[:0x40])
    struct.pack_into('>I', hdr, 12, len(data))
    struct.pack_into('>I', hdr, 24, zlib.crc32(data) & 0xffffffff)
    struct.pack_into('>I', hdr, 4, 0)
    struct.pack_into('>I', hdr, 4, zlib.crc32(bytes(hdr)) & 0xffffffff)
    return bytes(hdr) + data
