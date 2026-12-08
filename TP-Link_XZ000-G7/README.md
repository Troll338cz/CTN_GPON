
|              |                                       |
| ------------ | ------------------------------------- |
| Vendor/Brand | TP-Link                               |
| Model        | XZ000-G7                              |
| Chipset      | GalaChip GC1601                       |
| CPU          | ARMv5l 32-bit                         |
| Flash        | 4MB (cFeon QH32B-104HIP)              |
| RAM          | 32MB                                  |
| System       | Linux (Kernel 3.16.0, uClibc)         |
| HSGMII       | No                                    |
| Optics       | UX3320S SC/APC                        |
| IP address   | 192.168.1.1/24                        |
| Web Gui      | ✅ username `admin`, password `admin` |
| SSH          | ❌                                    |
| Telnet       | ✅ Locked down CLI                    |
| Serial       | ✅ 115200 8-N-1, root shell           |
| Form Factor  | ONT                                   |

# Locked down device warning
Unmodified device allows no access to linux shell and editing OMCI parameters.

To edit SN, PLOAM and LOID you need to reset the device to factory settings and create superadmin on hidden page http://192.168.1.1/superadmin.

# Chinisium PCB warning
Preheat the board before soldering, high intensity heat will delaminate pads due to poor build quality!
