# Enable console redirection

Required to see output from most of commands

```sh
root@FD511G-X-F670:/etc # gccli consoleRedir on
console_redirect successfuly
```

# MIB Operations

```sh
gc_omcicli mib get {all | meClasId [meInstId]}
gc_omcicli mib set meClasId meInstId offset len 0abc(hex String)
gc_omcicli mib create
gc_omcicli mib delete
gc_omcicli mib reset
gc_omcicli mib support
gc_omcicli mib dump save {file}

# Read specific ME
root@FD511G-X-F670:/etc # gc_omcicli mib get 7
==========================
Me:0007(7)
   softwareimage
==========================
{
  .managedentityid: 00 00 
  .version: 56 33 2e 32 2e 38 00 00 00 00 00 00 00 00 
  .iscommitted: 01 
  .isactive: 01 
  .isvalid: 01 
}
{
  .managedentityid: 00 01 
  .version: 56 33 2e 32 2e 38 00 00 00 00 00 00 00 00 
  .iscommitted: 00 
  .isactive: 00 
  .isvalid: 01 
}
# Dump all to console
root@FD511G-X-F670:/etc # gc_omcicli mib get all
...

# Dump all to a file
root@FD511G-X-F670:/tmp # gc_omcicli mib dump save /var/tmp/mib.txt
```

# OMCI event logging

```sh
# Set debug levels
gc_omcicli dbg {1~7}
gc_omcicli pmdbg {1~7}
```

# OMCI sniffer
```
gc_omcicli capture enable  {file}
gc_omcicli capture disable
```


# Set NVRAM parameters
```sh
# Get/set MAC address and licence key
root@FD511G-X-F670:/tmp # gccli sys mac
PON Mac Address:         50:5B:1D:89:55:17
root@FD511G-X-F670:/tmp # gccli sys mac 50:5B:1D:AA:BB:CC

root@FD511G-X-F670:/tmp # gccli sys mackey
Mackey:                  435f2fab3d8b88580d2a6deaffcbdf0a
root@FD511G-X-F670:/tmp # gccli sys mackey 39dad5c9b958ab42518b0e854302b1cb

root@FD511G-X-F670:/tmp # gccli sys macnum
Mac Num:                 2
root@FD511G-X-F670:/tmp # gccli sys macnum 3


# Get/set LOID details
root@FD511G-X-F670:/tmp # gccli sys loid
LOID Name:               user
root@FD511G-X-F670:/tmp # gccli sys loid secretname
root@FD511G-X-F670:/tmp # gccli sys loidpw
LOID Password:           password
root@FD511G-X-F670:/tmp # gccli sys loidpw secretpw


root@FD511G-X-F670:/tmp # gccli sys sn
SN:                      2410015286
root@FD511G-X-F670:/tmp # gccli sys sn 3133769420

root@FD511G-X-F670:/tmp # gccli sys equipmentid
EquipmentId:             FD511G-X-F670
root@FD511G-X-F670:/tmp # gccli sys equipmentid XPON-SFU


root@FD511G-X-F670:/tmp # gccli sys area
Area:                    CN

root@FD511G-X-F670:/tmp # gccli sys ponmode
Sys Pon Mode:            AUTO
Working Pon Mode:        GPON
root@FD511G-X-F670:/tmp # gccli sys ponmode EPON

root@FD511G-X-F670:/tmp # gccli sys onutype
Sys Pon Type:            SFU
root@FD511G-X-F670:/tmp # gccli sys onutype HGU

root@FD511G-X-F670:/tmp # gccli sys gponsn
Gpon SN:                 CDTC1D895517
root@FD511G-X-F670:/tmp # gccli sys gponsn HWTCA1B2C3D4

root@FD511G-X-F670:/tmp # gccli sys gponpw
Gpon Password:           1234567890
root@FD511G-X-F670:/tmp # gccli sys gponpw 6969696969

root@FD511G-X-F670:/tmp # gccli sys modelid
Model Id:                11AF
root@FD511G-X-F670:/tmp # gccli sys modelid ABBA

root@FD511G-X-F670:/tmp # gccli sys vendor
Vendor:                  CDTC
root@FD511G-X-F670:/tmp # gccli sys vendorid
Vendor Id:               CDTC
root@FD511G-X-F670:/tmp # gccli sys vendor HWTC
root@FD511G-X-F670:/tmp # gccli sys vendorid HWTC

# Set factory user login (non-admin)
root@FD511G-X-F670:/tmp # gccli sys userpw
User Password:           admin
root@FD511G-X-F670:/tmp # gccli sys username
User Name:               admin

# Set manufufactory mode
root@FD511G-X-F670:/tmp # gccli sys mfg
Mfg Mode:                0

# Set ONU model
root@FD511G-X-F670:/tmp # gccli sys model
Model Name:              FD511G-X-F670
root@FD511G-X-F670:/tmp # gccli sys model HG8010

# Commit changes (mtd1 backup recomended before running)
root@FD511G-X-F670:/tmp # gccli sys save
```
