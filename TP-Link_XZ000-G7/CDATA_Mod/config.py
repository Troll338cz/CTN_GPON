b = bytearray(open('config.bin', 'rb').read())
for i in range(len(b)):
    if b[i] != 10: # Skip \n
        b[i] ^= 0x26
open('config.xml', 'wb').write(b)
