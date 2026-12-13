// Recover the CDATA "platform id" (e.g. 0x04000101 = F501, 0x04020601 = Realtek) from a MAC + MACKEY pair.
// usage: mackey_platform <mac 12 hex> <mackey 32 hex> [first_byte_hex|all]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static inline uint32_t rotl(int n,uint32_t x){return (x<<n)|(x>>(32-n));}
static void sha1(const uint8_t*d,int len,uint8_t out[20]){
  uint32_t h[5]={0x67452301,0x10325476,0x98BADCFE,0xC3D2E1F0,0xEFCDAB89};
  uint8_t m[256]; memset(m,0,sizeof m); memcpy(m,d,len); m[len]=0x80;
  int n=len+1; int pad=(64-(n+4)%64)%64; int tot=n+pad+4; uint32_t ml=len*8;
  m[tot-4]=ml>>24;m[tot-3]=ml>>16;m[tot-2]=ml>>8;m[tot-1]=ml;
  for(int i=0;i<tot;i+=64){uint32_t w[80];
    for(int t=0;t<16;t++)w[t]=m[i+4*t]<<24|m[i+4*t+1]<<16|m[i+4*t+2]<<8|m[i+4*t+3];
    for(int t=16;t<80;t++)w[t]=rotl(1,w[t-3]^w[t-8]^w[t-14]^w[t-16]);
    uint32_t a=h[0],b=h[1],c=h[2],dd=h[3],e=h[4];
    for(int t=0;t<80;t++){uint32_t f,k;
      if(t<20){f=(b&c)|(~b&dd);k=0x5A827999;}else if(t<40){f=b^c^dd;k=0x6ED9EBA1;}
      else if(t<60){f=(b&c)|(b&dd)|(c&dd);k=0x8F1BBCDC;}else{f=b^c^dd;k=0xCA62C1D6;}
      uint32_t tmp=rotl(5,a)+f+e+k+w[t];e=dd;dd=c;c=rotl(30,b);b=a;a=tmp;}
    h[0]+=a;h[1]+=b;h[2]+=c;h[3]+=dd;h[4]+=e;}
  for(int i=0;i<5;i++){out[4*i]=h[i]>>24;out[4*i+1]=h[i]>>16;out[4*i+2]=h[i]>>8;out[4*i+3]=h[i];}
}
static void mackey(const uint8_t mac[6],uint32_t pid,uint8_t out[20]){
  static const uint8_t c[4]={0x35,0x6b,0x8b,0xd3}; uint8_t p[4]={pid>>24,pid>>16,pid>>8,pid};
  uint8_t key[64]={0},ik[64+6],ok[64+20],inner[20]; int idx=0;
  for(int i=0;i<4;i++)for(int j=0;j<6;j++)key[idx++]=(c[i]^p[i])^mac[j];
  for(int i=0;i<64;i++){ik[i]=key[i]^0x36;ok[i]=key[i]^0x5c;}
  memcpy(ik+64,mac,6); sha1(ik,70,inner); memcpy(ok+64,inner,20); sha1(ok,84,out);
}
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: %s mac12hex mackey32hex [first_byte_hex|all]\n",argv[0]);return 1;}
  uint8_t mac[6],want[16];
  for(int i=0;i<6;i++)sscanf(argv[1]+2*i,"%2hhx",&mac[i]);
  for(int i=0;i<16;i++)sscanf(argv[2]+2*i,"%2hhx",&want[i]);
  uint32_t lo=0x04000000,hi=0x04ffffff;
  if(argc>3){ if(!strcmp(argv[3],"all")){lo=0;hi=0xffffffff;} else {uint32_t b=strtoul(argv[3],0,16);lo=b<<24;hi=lo|0xffffff;} }
  uint8_t o[20]; int found=0;
  for(uint64_t p=lo;p<=hi;p++){ mackey(mac,(uint32_t)p,o);
    if(!memcmp(o,want,16)){printf("platform id = 0x%08x\n",(uint32_t)p);found=1;} }
  if(!found)printf("not found in range 0x%08x..0x%08x\n",lo,hi);
  return 0;
}
