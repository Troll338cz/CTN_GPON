/*
 * sdsreg - libc-only register peek/poke for the RTL9602C ("RTL9601CI") LAN SerDes.
 *
 * Talks to the kernel the same way librtk does (raw AF_INET socket, proto 255,
 * get/setsockopt cmds 12822 = reg read, 12819 = reg write, 12818 = reg idx -> address),
 * so it needs no librtk. Addresses below are switch-core offsets (swcore base 0xBB000000
 * is added here, exactly like ioal_mem32_read/write do).
 *
 * Build:  <rsdk>/bin/mips-linux-gcc -O2 -o sdsreg sdsreg.c
 *
 * Usage:
 *   ./sdsreg dump [label]       print the SerDes-related registers
 *   ./sdsreg r <off>            read one word (e.g. 0x21598)
 *   ./sdsreg w <off> <val>      write one word (only 0x20000..0x22fff allowed)
 *   ./sdsreg rxtoggle           repeat the kernel's RX-enable toggle (0x21500: 0x10,0x30,0)
 *   ./sdsreg idx <regidx>       look up the address of a register index and read it
 *   ./sdsreg range [start end]  dump every word in start..end (default 0x21000..0x22000),
 *                               one "0xOFFSET 0xVALUE" per line, for diffing between states
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/socket.h>

#define SWBASE 0xBB000000u

static int rd(unsigned off, unsigned *v)
{
    int fd = socket(2, 3, 255), r;
    unsigned b[3] = { SWBASE + off, 0, 0 };
    socklen_t l = 8;
    if (fd < 0) return -1;
    r = getsockopt(fd, 0, 12822, b, &l);
    close(fd);
    if (r) return r;
    *v = b[1];
    return 0;
}

static int wr(unsigned off, unsigned v)
{
    int fd = socket(2, 3, 255), r;
    unsigned b[2] = { SWBASE + off, v };
    if (fd < 0) return -1;
    r = setsockopt(fd, 0, 12819, b, 8);
    close(fd);
    return r;
}

static int idx2addr(unsigned idx, unsigned *addr)
{
    int fd = socket(2, 3, 255), r;
    unsigned b[3] = { idx, 0, 0 };
    socklen_t l = 12;
    if (fd < 0) return -1;
    r = getsockopt(fd, 0, 12818, b, &l);
    close(fd);
    if (r) return r;
    *addr = b[2];
    if (*addr >= SWBASE) *addr -= SWBASE;   /* tolerate absolute addresses */
    return 0;
}

static void show(unsigned off, const char *name)
{
    unsigned v;
    if (rd(off, &v)) printf("mem 0x%05x = ERR   %s\n", off, name);
    else             printf("mem 0x%05x = 0x%08x   %s\n", off, v, name);
}

static void show_idx(unsigned idx, const char *name)
{
    unsigned a, v;
    if (idx2addr(idx, &a) || a >= 0x400000) { printf("reg idx 0x%03x: lookup failed   %s\n", idx, name); return; }
    if (rd(a, &v)) printf("reg idx 0x%03x @0x%05x = ERR   %s\n", idx, a, name);
    else           printf("reg idx 0x%03x @0x%05x = 0x%08x   %s\n", idx, a, v, name);
}

int main(int argc, char **argv)
{
    unsigned v, off;

    if (argc < 2 || !strcmp(argv[1], "dump")) {
        if (argc > 2) printf("==== %s ====\n", argv[2]);
        show_idx(0x9b,  "WRAP_GPHY_MISC (PATCH_PHY_DONE)");
        show_idx(0xc1,  "ABLTY_FORCE_MODE port0");
        show(0x21500, "rx enable/toggle");
        show(0x21580, "written by modes 4/5/6 only");
        show(0x21598, "written by modes 4/5/6 only");
        show(0x215b4, "TX amp (1G 0x1264, HiSGMII 0x1564, 2500BX final 0x1564)");
        show(0x215b8, "common");
        show(0x215bc, "common");
        show(0x215e4, "common");
        show(0x21680, "1.25G block");
        show(0x2168c, "1.25G block");
        show(0x21698, "1.25G block");
        show(0x21700, "3.125G block");
        show(0x2170c, "3.125G block");
        show(0x21718, "3.125G block");
        show(0x21800, "common (0x1603 written first by every mode)");
        show(0x21808, "written by modes 4/5 only (0x71e0)");
        return 0;
    }
    if (!strcmp(argv[1], "r") && argc == 3) {
        off = strtoul(argv[2], 0, 0);
        if (off >= 0x400000) { puts("offset out of range"); return 1; }
        if (rd(off, &v)) { puts("read failed"); return 1; }
        printf("0x%05x = 0x%08x\n", off, v);
        return 0;
    }
    if (!strcmp(argv[1], "w") && argc == 4) {
        off = strtoul(argv[2], 0, 0);
        if (off < 0x20000 || off >= 0x23000) { puts("refusing: write outside 0x20000..0x22fff"); return 1; }
        if (wr(off, strtoul(argv[3], 0, 0))) { puts("write failed"); return 1; }
        return 0;
    }
    if (!strcmp(argv[1], "rxtoggle")) {
        wr(0x21500, 0x10);
        wr(0x21500, 0x30);
        wr(0x21500, 0x00);
        puts("rx toggled");
        return 0;
    }
    if (!strcmp(argv[1], "range")) {
        unsigned a = argc > 2 ? strtoul(argv[2], 0, 0) : 0x21000;
        unsigned e = argc > 3 ? strtoul(argv[3], 0, 0) : 0x22000;
        if (a < 0x20000 || e > 0x23000 || a >= e) { puts("range must be inside 0x20000..0x23000"); return 1; }
        for (; a < e; a += 4) {
            if (rd(a, &v)) printf("0x%05x ERR\n", a);
            else           printf("0x%05x 0x%08x\n", a, v);
        }
        return 0;
    }
    if (!strcmp(argv[1], "idx") && argc == 3) {
        show_idx(strtoul(argv[2], 0, 0), "");
        return 0;
    }
    puts("usage: sdsreg dump [label] | r <off> | w <off> <val> | rxtoggle | idx <regidx> | range [start end]");
    return 1;
}
