import lzma,struct,zlib,time,sys
d=open('vmlinux.patched','rb').read()
f=[{'id':lzma.FILTER_LZMA1,'dict_size':1<<24,'lc':3,'lp':0,'pb':2,'preset':9|lzma.PRESET_EXTREME,'mode':lzma.MODE_NORMAL,'nice_len':273}]
c=lzma.compress(d,format=lzma.FORMAT_RAW,filters=f)
pay=bytes([0x5d])+struct.pack('<I',1<<24)+struct.pack('<Q',len(d))+c

back=lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(pay)
assert back==d, 'roundtrip'
o=open(sys.argv[1],'rb').read()
hd=bytearray(o[:64])
hd[12:16]=struct.pack('>I',len(pay))
hd[4:8]=b'\0\0\0\0'
hd[8:12]=struct.pack('>I',int(time.time()))
hd[24:28]=struct.pack('>I',zlib.crc32(pay)&0xffffffff)
hd[4:8]=struct.pack('>I',0)
hc=zlib.crc32(bytes(hd))&0xffffffff
hd[4:8]=struct.pack('>I',hc)
img=bytes(hd)+pay
#img+=b'\0'*(len(o)-len(img))
#assert len(img)==len(o)
open(sys.argv[2],'wb').write(img)
print(len(pay),len(o[64:64+0x12a1c8]),hex(hc))
