/*
 * sdswd - link watchdog daemon for the RTL9602C LAN SerDes in 2.5G (mode 6, AN off).
 *
 * Replaces wd.sh + sdsreg: one process, one raw socket kept open, no fork/exec in the loop.
 * Every POLL seconds:
 *   - read 0x21c00; if bit 12 (fiber AN enable) is set the stick is in 1G auto-neg: do nothing
 *   - read 0x21c84 twice (first read clears the latched-low link bit), test bit 2 of the second
 *   - after FAILS consecutive "no link" polls, repeat the kernel's RX-enable toggle
 *     (0x21500 <- 0x10, 0x30, 0), then wait HOLDOFF seconds before checking again
 *
 * Build:  <rsdk>/bin/mips-linux-gcc -Os -s -o sdswd sdswd.c
 * Usage:  sdswd          daemonize (fork, setsid, no stdio)
 *         sdswd -f       stay in foreground
 *         sdswd -v       foreground, print each poll and every toggle
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <fcntl.h>
#include <sys/socket.h>

#define SWBASE   0xBB000000u
#define POLL     2
#define FAILS    3
#define HOLDOFF  5

static int fd = -1;

static int rd(unsigned off, unsigned *v)
{
    unsigned b[3] = { SWBASE + off, 0, 0 };
    socklen_t l = 8;
    if (getsockopt(fd, 0, 12822, b, &l)) return -1;
    *v = b[1];
    return 0;
}

static int wr(unsigned off, unsigned v)
{
    unsigned b[2] = { SWBASE + off, v };
    return setsockopt(fd, 0, 12819, b, 8);
}

int main(int argc, char **argv)
{
    int verbose = argc > 1 && !strcmp(argv[1], "-v");
    int fg = verbose || (argc > 1 && !strcmp(argv[1], "-f"));
    int bad = 0;

    fd = socket(2, 3, 255);
    if (fd < 0) { perror("socket"); return 1; }

    if (!fg) {
        if (fork() > 0) _exit(0);
        setsid();
        chdir("/");
        close(0); close(1); close(2);
        open("/dev/null", O_RDWR); dup(0); dup(0);
    }

    for (;; sleep(POLL)) {
        unsigned c, v;
        if (rd(0x21c00, &c)) { bad = 0; continue; }
        if (c & 0x1000) { bad = 0; continue; }          /* AN on: 1G mode, not our job */
        if (rd(0x21c84, &v) || rd(0x21c84, &v)) continue;
        bad = (v & 4) ? 0 : bad + 1;
        if (verbose) printf("c00=%04x c84=%04x bad=%d\n", c, v, bad);
        if (bad >= FAILS) {
            wr(0x21500, 0x10); wr(0x21500, 0x30); wr(0x21500, 0);
            if (verbose) printf("rxtoggle\n");
            bad = 0;
            sleep(HOLDOFF);
        }
    }
}
