# HW Info
|                 |                                                                            |
| --------------- | -------------------------------------------------------------------------- |
| CPU             | Realtek RTL9601D                                                           |
| DRAM            | 32 MB                                                                      |
| Flash Size      | 16 MB                                                                      |
| CPU Arch        | MIPSBE Realtek Lexra                                                       |
| CPU Clock       | 300MHz                                                                     |
| ODM device      | [Comnect GP601R-V3](https://comnect.com/products/info.html?id=107)         |
| Bootloader      | U-Boot RSDK 2011                                                           |
| System          | Linux 2.6                                                                  |
| Ethernet ports  | 1x 1000Base-T                                                              |
| Optics          | SC/APC                                                                     |
| IP address      | 192.168.150.1/24                                                           |
| Web Gui         | ✅                                                                         |
| SSH             | ✅                                                                         |
| Telnet          | ✅                                                                         |
| FTP             | ✅                                                                         |
| Serial          | ✅                                                                         |
| Serial baud     | 115200                                                                     |
| Serial encoding | 8-N-1                                                                      | 
| Form Factor     | ONT                                                                        |

GRG-4284 and G23 are idential device hardware, Comtrend software uses newer SDK but i haven't got crossflash to boot properly.

Comtrend firmware will hang on boot and shorty after crash with OOM error.
