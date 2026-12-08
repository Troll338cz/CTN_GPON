# CTN_GPON
Firmware collection for cheap GPON bridges


|   Device        |  Firmware dump |  Firmware modded | Supports full OMCI editing | XPON |  Secure boot | ISP |
| --------------- | ---------------|------------------|----------------------------|------|------- | -------- |
| [Comtrend GRG-4284](./Comtrend_GRG-4284/) 		| ✅ | ✅ | ✅ | ✅ | ❌ | Cetin |
| Comtrend GRG-4362 								| ✅ | ✅ | ✅ | ❌ | ❌ | Cetin |
| [Iskratel Innbox G23](./Innbox_G23/)				| ✅ | ✅ | ✅ | ❓ | ❌ | Cetin |
| [Kaon PM1191](./Kaon_PM1191/)						| ✅ | ✅ | ❓ | ❌ | ❌ | T-Mobile |
| [CIG G-25E](./Orange_G-25E/)						| ✅ | ✅ | ❓ | ❓ | ❌ | Orange.sk |
| [Sercomm FG1000R](./Sercomm/FG1000R/)				| ✅ | ❌ | ❓ | ❓ | ✅ | - |
| [Sercomm RHG3006](./Sercomm/RHG3006/)				| ❓ | ❌ | ❌ | ❓ | ✅ | - |
| [Sercomm FGS202](./Sercomm/FGS202/)				| ✅ | ✅ | ❌ | ❌ | ❌ | - |
| [ZTE F6005](./ZTE_F6005/)							| ✅ | ✅ | ✅ | ❌ | ❌ | - |
| [Frontier FOG421](./Frontier_FOG421/)				| ✅ | ❓ | ❓ | ❓ | ❌ | - |
| [Tenda HG1](./Tenda_HG1/)							| ✅ | ✅ | ✅ | ✅ | ❌ | - |
| [Zyxel PM5100-T0](./Zyxel_PM5100-T0/)				| ✅ | ❓ | ❓ | ❓ | ❌ | Cetin |
| [Iskratel Innbox X24](./Innbox_X24/)				| ✅ | ✅ | ❌ | ❌ | ❓ | Cetin |
| [Technicolor AFM0003](./Technicolor_AFM0003TIM/)	| ✅ | ✅ | ❓ | ❓ | ❌ | - |
| [TP-Link XZ000-G7](./TP-Link_XZ000-G7/)			| ✅ | ✅ | ❌ | ✅ | ❌ | - |
| [CDATA-Link XZ000-G7](./TP-Link_XZ000-G7/CDATA_Mod/)	| ✅ | ✅ | ❓ | ✅ | ❌ | - |

## Notes
Comtrend GRG-4284 - After flash works without issues, GPON/EPON tested, OMCI already patched with firmware unlock.

Innbox G23 - After mod most of hardcoded MIBs are removed, worse version of GRG-4284.

CIG G-25E - Old device, not worth looking into OMCI editing, general CIG process should apply.

Comtrend GRG-4362 - Info in my other [repo](https://github.com/Troll338cz/Unlock-Comtrend-GRG-4362), XGS-PON terminal with FXS version available.

Sercomm FG1000R - Secure boot, locked down firmware, probably will only provide dump, jailbreak possible but not worth it.

Sercomm RHG3006 (Vodafone Fiber Station) - Secure boot, don't have tools to dump currently, runs Broadcom SoC.

Sercomm FGS202 - Simple eCos based PON stick, to mod firmware and change settings SPI flash has to be desoldered with hotair gun.

ZTE F6005 - Initial writeup and firmware mod by @giorgiomess, i added and patched Fiberhost/OpenFiber firmware, project missing unlocked bootloder files.

Zyxel PM5100-T0 - For easy unlock zyeng, SPI dump or known login is needed, has per device password for bootloader and users.

Innbox X24 - Limited by software and SDK, missing documentation, Iskratel writes custom code on top of Econet SDK.

Kaon PM1191 - XGS-PON, firmware mod removes TR-069 and fixes webui.

Technicolor AFM0003 - Cheap and simple PON bridge running barebones firmware and a Realtek SoC.

TP-Link XZ000-G7 - Simple XPON bridge based on Galachip SoC, minimal and limited stock firmware.

TP-Link XZ000-G7 + CDATA firmware = "CDATA-Link XZ000-G7" - Hardware modification and CDATA firmware to running on XZ000-G7, allowing more options and access.

## TODO
Flash GRG-4284 firmware into G23 - Crashed for me unsure why, hardware should support it.

ISP testing - [[Tabulka zde](CzechISP.md)] Info on Vodafone custom ONT support, look into CEZNET (Nokia ONU, todo....)

Make archive with all Zyxel firmwares -  ✅  [Firmware files](https://files.qqwee.net/Zyxel/)

Vodafone PM7500 - None sold, secure boot.
