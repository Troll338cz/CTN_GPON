# Running CDATA FD511G-X-F670 ONT firmware on a TP-Link XZ000-G7 unit

![magic](Magic-CDATA-Link.jpg)

## 1. What differs between the two firmwares

Since Galachip is a standalone System-on-Chip (SoC), these devices are largely based on a reference design and differ minimally.

The FD511G model utilizes a laser driver from Semtech, switched few non-critical GPIO lines, and includes an 8MB flash memory chip.

Its firmware can run without major issues on the XZ000-G7 device. 

Same SoC, kernel serdes code, device tree and U-Boot codebase. The only problem is the laser-driver (UX3320) calibration and GPIO.

CDATA's init script does not program the chip correctly for this BOSA. TP-Link's firmware does.

The key values: Table3 reg 209 = 0x40, reg 210 = 0x1F (internal calibration), LOS DAC 157 = 48, LOS polarity 158 = 96.

GPIO pins were corrected inside DTB and make leds fully functional.

## 2. Dump from the stock TP-Link unit
Before replacing the original flash chip, we must extract the laser calibration data from it.

- Full flash read (programmer) or `cat /dev/mtdN > /tmp/x; tftp -p ...` for each partition using open serial console.

- Needed: the hwconfig partition (4 MiB stock layout: mtd5 at offer 0x3F0000). The BOSA struct is at hwconfig+0x1000, 1000 bytes.

- Also note: MAC address, GPON serial (label), anything the OLT registers on, so you can fill it back in later.

## 3. Rebuild the hwconfig with TP-Link data
Take a CDATA donor mtd1 (0x10000 bytes). Replace bytes 0x1000..0x13E7 with the TP-Link BOSA struct.

```sh
python3 splice_hwconfig.py tplink_mtd5.bin mtd1 new_mtd1.bin
```

Struct layout (from +0x1000): A0 @0x000, A2 lower @0x100, LUT3 @0x180, bias @0x200, mod @0x280, apd @0x300.


## 4. Build the firmware (as root)

```sh
unsquashfs -d root -no-xattrs mtd2
rm root/etc/init.d/S99UX3320TempCheck ; cp S99ux3320load root/etc/init.d/ ; chmod 755 root/etc/init.d/S99ux3320load
mksquashfs root sq_new.img -comp xz -b 131072 -noappend -no-xattrs -all-root
python3 make_update.py rootfs1-patched.bin
```

Flash map (8 MiB w25q64):

| dev  |   size   | erasesize |  name        | notes |
| ---- | -------- | --------- | ------------ | ------------------------------------------- |
| mtd0 | 00040000 | 00010000  | "uboot"      | U-Boot with hardcoded ENV                   |
| mtd1 | 00010000 | 00010000  | "hwconfig"   | Factory ENV, BOSA config, ISP customization |
| mtd2 | 00490000 | 00010000  | "rootfs-1"   | Main GPON firmware image                    |
| mtd3 | 002d0000 | 00010000  | "rootfs-2"   | Recovery OS minimal image (telnet only)     |
| mtd4 | 00050000 | 00010000  | "userconfig" | JFFS2 config partition                      |

```sh
python3 build_8mb.py --uboot mtd0 --hwconfig new_mtd1.bin --rootfs1 rootfs1-patched.bin --rootfs2 mtd3 --userconfig mtd4 -o out.bin
```

## 5. Flash and first boot
The TP-Link device has a flash chip that is too small for CDATA firmware, you will need a replacement chip. Any of the following should suffice and be supported by U-Boot and kernel:

- Winbond W25Q64CV, W25Q64DW, W25Q64JV
- GigaDevice GD25Q64ESIGR
- XMC XM25QH64A, XM25QH64B, XM25GH64B
- XTX XT25F64B-S
- Zbit ZB25UQ64ASIG
- Eon EN25Q64
- Possibly other 64 Mbit parts with 64 KiB erase block

Exception to the 4MB rule may apply to certain Brazilian and Turkish units, which come standard with a large chip. In this case, reprogramming might be possible without desoldering with a chip clip.

After flashing the firmware and replacing the chip, the ONU unit should start up with the following OMCI parameters:

|                          |               |
| ------------------------ | ------------- |
| Main Software Version    | V3.2.8        |
| Standby Software Version | V3.2.8        |
| Vendor ID                | CDTC          |
| Version                  | F670.1B       |
| SN                       | CDTC1d895517  |
| SN Password              | 1234567890    |
| LOID                     | User          |
| LOID Password            | Password      |
| Equipment ID             | FD511G-X-F670 |
| OMCC Version             | 160 (0x0A)    |

And device logins:

|                          |                                       |
| ------------------------ | ------------------------------------- |
| Default IP               | 192.168.101.1/24 with DHCP ON         |
| Factory login            | manu / 435f2fab                       |
| Superadmin login         | adminisp / adminisp                   |
| Admin login              | admin / admin                         |
| WAN Settings             | Router mode                           | 
| PPPoE Settings           | PPPoE on VLAN 1104                    |
| MAC                      | 50:5B:1D:89:55:17                     |
| MACKEY                   | 435f2fab3d8b88580d2a6deaffcbdf0a      |

You can reset the unit and customize all those settings as needed.

```sh
# Enable SSH (running on device, firewalled off)
gcsUtil -s InternetGatewayDevice.X_GC_EXT.ServiceControl.3 Policy string Permit
ssh manu@192.168.101.1 -o PubkeyAcceptedAlgorithms=ssh-rsa -o HostKeyAlgorithms=ssh-rsa
```

New MACKEY can be generated with tool [here.](https://tools.qqwee.net/CDATA-MACKEY/)
