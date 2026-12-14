import struct,hmac,hashlib

def rotl(n,x): x&=0xffffffff; return ((x<<n)|(x>>(32-n)))&0xffffffff
def sha1(data):
    h=[0x67452301,0x10325476,0x98BADCFE,0xC3D2E1F0,0xEFCDAB89]
    ml=len(data)*8; m=data+b'\x80'; m+=b'\0'*((64-(len(m)+4)%64)%64)+struct.pack('>I',ml&0xffffffff)
    for i in range(0,len(m),64):
        w=list(struct.unpack('>16I',m[i:i+64]))
        for t in range(16,80): w.append(rotl(1,w[t-3]^w[t-8]^w[t-14]^w[t-16]))
        a,b,c,d,e=h
        for t in range(80):
            if t<20: f=(b&c)|(~b&0xffffffff&d); k=0x5A827999
            elif t<40: f=b^c^d; k=0x6ED9EBA1
            elif t<60: f=(b&c)|(b&d)|(c&d); k=0x8F1BBCDC
            else: f=b^c^d; k=0xCA62C1D6
            tmp=(rotl(5,a)+f+e+k+w[t])&0xffffffff; e=d; d=c; c=rotl(30,b); b=a; a=tmp
        h=[(x+y)&0xffffffff for x,y in zip(h,(a,b,c,d,e))]
    return struct.pack('>5I',*h)

def hm(key,data):
    key=key.ljust(64,b'\0'); i=bytes(x^0x36 for x in key); o=bytes(x^0x5c for x in key)
    return sha1(o+sha1(i+data))

def mackey(mac,pid):
    m=bytes.fromhex(mac.replace(':','')); c=bytes([0x35,0x6b,0x8b,0xd3]); p=struct.pack('>I',pid)
    key=bytes((c[i]^p[i])^m[j] for i in range(4) for j in range(6))
    return hm(key,m)[:16].hex()

# Known platform IDs
# value found as first arg of j_cdtKeyCheck in libgc_mac_legal_check
# see mackey_platform.c in case you have a valid pair but no platform id (assuming that the generation code itself is identical)
print('F501', mackey('50:5B:1D:89:55:17',0x04000101))
print('Realtek LUNA', mackey('50:5B:1D:89:55:17',0x04020601)) # /bin/omci_app
print('ZTE ZXIC', mackey('50:5B:1D:89:55:17',0x04040101)) # /lib/libdbview.so
