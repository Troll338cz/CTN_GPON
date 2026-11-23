Same patches applyed as with Orange firmware:
- Start telnet and networking on boot
- Replace reads and writes to encrypt_data to normal env variables, if you had PLOAM saved you can read the value with env editor and decrypt it to get the data out.
- Env editor and memory dump commands moved to diag commands

This image is prepatched and generated with its respective headers computed for Image0

## Patching

Following bytes were changed in IDA:

```sh
# Telnet LAN check
10051430	0x4	10 40 00 18 	08 01 45 25 
# Start network on boot
1005266C	0x2	14 40 	00 00 
1005266F	0x1	1B 	00 
# encrypt_data in setenv
100210D4	0x2	10 40 	00 00 
100210D7	0x1	06 	00 
100210E8	0x4	14 40 00 40 	08 00 84 7B 
# getcryptenv to getenv
1004BC7E	0x2	86 3C 	7B 59 
1004BCAA	0x2	86 3C 	7B 59 
1004F16E	0x2	86 3C 	7B 59 
10051172	0x2	86 3C 	7B 59 
1001B3F6	0x2	86 3C 	7B 59 
1001BC66	0x2	86 3C 	7B 59 
# diag command jump to 0x101B6B40
10005FAF	0x1	00 	1B 
10005FB2	0x2	2D 34 	6B 40
```

Values for patch.py:

```py
# You need vanila TIM image .bin with above patches added, then change patch.py

SPLICE_OFFSET = 0x1B6B40 
PAD_BEFORE = 0 # I forgot to acount for 0x80 in the diag jump, ither fix the jump or remove the padding
OLD_LENGTH = 1797048 
```
