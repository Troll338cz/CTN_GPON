import struct,sys,subprocess,zlib

DEFAULT=int(sys.argv[1]) if len(sys.argv)>1 else 6
BASE=0x802d0f80; STATE=0x802d1200
INNER=0x8020f208; W=0x801ea9bc; FW=0x80177550

R=dict(zero=0,v0=2,v1=3,a0=4,a1=5,a2=6,t0=8,t1=9,s0=16,s1=17,sp=29,ra=31)
code=[];labels={};fix=[]
def L(n):labels[n]=len(code)
def emit(w):code.append(w)
def I(op,rs,rt,imm):emit(op<<26|R[rs]<<21|R[rt]<<16|imm&0xffff)
def addiu(rt,rs,i):I(9,rs,rt,i)
def ori(rt,rs,i):I(0xd,rs,rt,i)
def lui(rt,i):I(0xf,'zero',rt,i)
def sw(rt,off,rs):I(0x2b,rs,rt,off)
def lw(rt,off,rs):I(0x23,rs,rt,off)
def sltiu(rt,rs,i):I(0xb,rs,rt,i)
def move(rd,rs):emit(R[rs]<<21|rd and 0 or 0) if False else emit(R[rs]<<21|R[rd]<<11|0x25)
def nop():emit(0)
def br(op,rs,rt,l):fix.append((len(code),l));I(op,rs,rt,0)
def bne(rs,rt,l):br(5,rs,rt,l)
def bnez(rs,l):br(5,rs,'zero',l)
def jal(t):emit(3<<26|(t>>2)&0x3ffffff)
def jr(rs):emit(R[rs]<<21|8)
def wr(off,val):  # ioal write(off,val)
    ori('a0','s1',off); jal(W); ori('a1','zero',val)

# --- stub
addiu('sp','sp',-0x30); sw('ra',0x2c,'sp'); sw('s1',0x24,'sp')
lui('t0',STATE>>16); ori('t0','t0',STATE&0xffff)
lw('t1',0,'t0'); bnez('t1','normal'); nop()
addiu('t1','zero',1); sw('t1',0,'t0')
addiu('v0','zero',1); bne('s0','v0','normal'); nop()
ori('s0','zero',DEFAULT)
L('normal')
sltiu('v0','s0',4); bnez('v0','call'); nop()
jal(INNER); addiu('a0','zero',1)
bnez('v0','done'); nop()
lui('t0',0x40); L('dl'); addiu('t0','t0',-1); bnez('t0','dl'); nop()
L('call')
jal(INNER); move('a0','s0')
bnez('v0','done'); nop()
addiu('v1','zero',1); bne('s0','v1','ok'); nop()
lui('s1',2)
wr(0x1580,0x4446); wr(0x1598,0xe0b8); wr(0x1700,0x1000); wr(0x1808,0x70e0)
wr(0x1500,0x10); wr(0x1500,0x30)
ori('a0','s1',0x1500); jal(W); move('a1','zero')
addiu('v0','zero',1); sw('v0',0x10,'sp')
addiu('a0','zero',0x1f9); addiu('a1','zero',0x438); jal(FW); addiu('a2','sp',0x10)
L('ok'); move('v0','zero')
L('done'); lw('ra',0x2c,'sp'); lw('s1',0x24,'sp'); jr('ra'); addiu('sp','sp',0x30)

for i,l in fix:
    off=labels[l]-(i+1); code[i]|=off&0xffff
assert len(code)*4<0x280, len(code)

d=bytearray(open('vmlinux.bin','rb').read())
o=BASE-0x80000000
assert d[o:o+0x300]==bytes(0x300)
for i,w in enumerate(code): d[o+4*i:o+4*i+4]=struct.pack('>I',w)
h=0x8020fa44-0x80000000
assert d[h:h+4]==struct.pack('>I',0x0c083c82)
d[h:h+4]=struct.pack('>I',3<<26|(BASE>>2)&0x3ffffff)
open('vmlinux.patched','wb').write(d)
