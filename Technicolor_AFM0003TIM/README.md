|                  |                                                 |
| ---------------- | ----------------------------------------------- |
| Vendor/Brand     | Technicolor                                     |
| Model            | AFM0003TIM                                      |
| ODM              | HiSense                                         |
| ODM Product Code | LTE3415-SH+                                     |
| Chipset          | Realtek RTL9601CI                               |
| Flash            | 128MB Micron SPI NAND                           |
| RAM              | 32MB DDR2 on SoC                                |
| System           | Linux 2.6.30.9 (Luna SDK 1.9)                   |
| SFP interfaces   | HSGMII - Needs modded firmware                  |
| Optics           | SC/APC                                          |
| IP address       | 192.168.2.1/24                                  |
| Web Gui          | Can be enabled, user `admin`, password `system` |
| SSH              | No                                              |
| Telnet           | ✅Open shell                                    |
| Form Factor      | miniONT SFP                                     |
| Serial           | ✅PCB pads                                      |
| Serial baud      | 115200                                          |
| Serial encoding  | 8-N-1                                           |
| Multicast        | ✅                                              |

# High CPU use after boot
For about 45s with fiber connected the stick will be slugish, mibSync process causes temporary 100% CPU use by omci_app.

# 2.5G support
Linking at 2500Base-X seems to be fragile on this platform, stock firmware hardcodes LAN_SDS_MODE to 1.

Main issue observed is kernel not properly setting all registers when mode !=1, this was fixed with small injected block. 

Currently the stick does link successfully after patching, stability and stress test are yet to be done.

Adhoc switching between 1G and 2.5G also works if you delay procfs write on the stick before changing link on the host, currently only 2.5G will auto-recover from mismatched link speed thanks to watchdog daemon.


# Extended ME suppoort
| MIB        | Supported |
| ---------- | --------- |
| ZTE 243    | Yes       |
| Huawei 350 | Yes       |
| Huawei 370 | Yes       |
| Huawei 373 | Yes       |
| ZTE 65294  | Yes       |
| ZTE 65282  | No        |
| ME 65408   | Yes       |
| ME 242     | Yes       |
| HSQ 245    | No        |
| HSQ 248    | No        |
| FiberHome  | No        |
| ME 65528   | Yes       |
| ME 65529   | Yes       |
| ME 65530   | Yes       |

