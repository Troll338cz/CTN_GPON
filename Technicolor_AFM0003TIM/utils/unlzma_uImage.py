import lzma,sys,struct
d = open(sys.argv[1],'rb').read()

magic,crc,ts,size,load,ep,dcrc,os_,arch,typ,comp=struct.unpack('>IIIIIIIBBBB',d[:32])
print(hex(magic),'size',size,'load',hex(load),'ep',hex(ep),'os',os_,'arch',arch,'type',typ,'comp',comp,d[32:64])

d = d[64:64+size]

try:
    k=lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(d)
except Exception as e:
    print('lzma err',e); raise

open('vmlinux.bin','wb').write(k)
