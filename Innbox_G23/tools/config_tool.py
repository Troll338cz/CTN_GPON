import sys
if len(sys.argv) != 4:
   print(f"{sys.argv[0]} <infile> <outfile> encrypt|decrypt")
   sys.exit(1)
b = bytearray(open(sys.argv[1], 'rb').read())
for i in range(len(b)):
   if sys.argv[3] == "decrypt" :
         b[i] = b[i] - 1
   if sys.argv[3] == "encrypt" :
         b[i] = b[i] + 1
open(sys.argv[2], 'wb').write(b)
