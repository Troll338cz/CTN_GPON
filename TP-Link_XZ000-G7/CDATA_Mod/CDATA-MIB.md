```sh
root@FD511G-X-F670:/etc # gccli consoleRedir on
console_redirect successfuly
root@FD511G-X-F670:/etc # gc_omcicli mib get all
==========================
Me:0002(2)
   onudata
==========================
{
  .managedentityid: 00 00 
  .MIBdatasync: 14 
}
==========================
Me:0005(5)
   cardholder
==========================
{
  .managedentityid: 01 01 
  .actualpluginunittype: 2f 
  .expectedpluginunittype: 2f 
  .expectedportcount: 01 
  .expectedequipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .actualequipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .protectionprofilepointer: 00 
  .invokeprotectionswitch: 00 
  .ARC: 00 
  .ARCinterval: 00 
}
{
  .managedentityid: 01 06 
  .actualpluginunittype: 30 
  .expectedpluginunittype: 30 
  .expectedportcount: 00 
  .expectedequipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .actualequipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .protectionprofilepointer: 00 
  .invokeprotectionswitch: 00 
  .ARC: 00 
  .ARCinterval: 00 
}
{
  .managedentityid: 01 80 
  .actualpluginunittype: f8 
  .expectedpluginunittype: f8 
  .expectedportcount: 01 
  .expectedequipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .actualequipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .protectionprofilepointer: 00 
  .invokeprotectionswitch: 00 
  .ARC: 00 
  .ARCinterval: 00 
}
==========================
Me:0006(6)
   circuitpack
==========================
{
  .managedentityid: 01 01 
  .type: 2f 
  .numberofports: 01 
  .serialnumber: 43 44 54 43 1d 89 55 17 
  .version: 46 36 37 30 2e 31 42 00 00 00 00 00 00 00 
  .vendorid: 43 44 54 43 
  .administrativestate: 00 
  .operationalstate: 00 
  .bridgedoripind: 00 
  .equipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .cardconfiguration: 00 
  .totalTCONTbuffernumber: 00 
  .totalpriorityqueuenumber: 00 
  .totaltrafficschedulernumber: 00 
  .powershedoverride: 00 00 00 00 
}
{
  .managedentityid: 01 06 
  .type: 30 
  .numberofports: 01 
  .serialnumber: 43 44 54 43 1d 89 55 17 
  .version: 46 36 37 30 2e 31 42 00 00 00 00 00 00 00 
  .vendorid: 43 44 54 43 
  .administrativestate: 00 
  .operationalstate: 00 
  .bridgedoripind: 00 
  .equipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .cardconfiguration: 00 
  .totalTCONTbuffernumber: 00 
  .totalpriorityqueuenumber: 00 
  .totaltrafficschedulernumber: 00 
  .powershedoverride: 00 00 00 00 
}
{
  .managedentityid: 01 80 
  .type: f8 
  .numberofports: 01 
  .serialnumber: 43 44 54 43 1d 89 55 17 
  .version: 46 36 37 30 2e 31 42 00 00 00 00 00 00 00 
  .vendorid: 43 44 54 43 
  .administrativestate: 00 
  .operationalstate: 00 
  .bridgedoripind: 00 
  .equipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .cardconfiguration: 00 
  .totalTCONTbuffernumber: 08 
  .totalpriorityqueuenumber: 20 
  .totaltrafficschedulernumber: 08 
  .powershedoverride: 00 00 00 00 
}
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
==========================
Me:000b(11)
   physicalpathterminationpointethernetuni
==========================
{
  .managedentityid: 01 01 
  .expectedtype: 2f 
  .sensedtype: 2f 
  .autodetectionconfiguration: 00 
  .ethernetloopbackconfiguration: 00 
  .administrativestate: 00 
  .operationalstate: 00 
  .configurationind: 00 
  .maxframesize: 06 60 
  .DTEorDCEind: 00 
  .pausetime: 00 00 
  .bridgedorIPind: 02 
  .ARC: 00 
  .ARCinterval: 00 
  .PPPoEfilter: 00 
  .powercontrol: 00 
}
==========================
Me:0018(24)
   ethernetperformancemonitoringhistorydata
==========================
==========================
Me:002d(45)
   macbridgeserviceprofile
==========================
{
  .managedentityid: 00 01 
  .spanningtreeind: 01 
  .learningind: 01 
  .portbridgingind: 01 
  .priority: ff ff 
  .maxage: 1e 00 
  .HELLOtime: 05 00 
  .forwarddelay: 05 00 
  .unkownMACaddressdiscard: 00 
  .MAClearningdepth: 00 
  .dynamicfilteringageingtime: 00 00 01 2c 
}
==========================
Me:002e(46)
   macbridgeconfigurationdata
==========================
==========================
Me:002f(47)
   macbridgeportconfigurationdata
==========================
{
  .managedentityid: 21 01 
  .bridgeidpointer: 00 01 
  .portnum: 21 
  .TPtype: 01 
  .TPpointer: 01 01 
  .portpriority: 00 00 
  .portpathcost: 00 01 
  .portspanningtree: 01 
  .deprecated1: 00 
  .deprecated2: 00 
  .portMACaddress: 00 00 00 00 00 00 
  .outboundTDpointer: 00 00 
  .inboundTDpointer: 00 00 
  .MAClearningdepth: 00 
}
{
  .managedentityid: a1 01 
  .bridgeidpointer: 00 01 
  .portnum: a1 
  .TPtype: 0b 
  .TPpointer: 06 01 
  .portpriority: 00 00 
  .portpathcost: 00 01 
  .portspanningtree: 01 
  .deprecated1: 00 
  .deprecated2: 00 
  .portMACaddress: 00 00 00 00 00 00 
  .outboundTDpointer: 00 00 
  .inboundTDpointer: 00 00 
  .MAClearningdepth: 00 
}
{
  .managedentityid: 01 ff 
  .bridgeidpointer: 00 01 
  .portnum: 1f 
  .TPtype: 06 
  .TPpointer: 0f ff 
  .portpriority: 00 00 
  .portpathcost: 00 01 
  .portspanningtree: 00 
  .deprecated1: 00 
  .deprecated2: 00 
  .portMACaddress: 00 00 00 00 00 00 
  .outboundTDpointer: 00 00 
  .inboundTDpointer: 00 00 
  .MAClearningdepth: 00 
}
{
  .managedentityid: 01 01 
  .bridgeidpointer: 00 01 
  .portnum: 01 
  .TPtype: 05 
  .TPpointer: 01 03 
  .portpriority: 00 00 
  .portpathcost: 00 01 
  .portspanningtree: 01 
  .deprecated1: 01 
  .deprecated2: 00 
  .portMACaddress: 00 00 00 00 00 00 
  .outboundTDpointer: 00 00 
  .inboundTDpointer: 00 00 
  .MAClearningdepth: 00 
}
==========================
Me:0031(49)
   macbridgeportfiltertabledata
==========================
{
  .managedentityid: 21 01 
  .MACfiltertable: null
}
{
  .managedentityid: a1 01 
  .MACfiltertable: null
}
{
  .managedentityid: 01 ff 
  .MACfiltertable: null
}
{
  .managedentityid: 01 01 
  .MACfiltertable: null
}
==========================
Me:0032(50)
   macbridgeportbridgetabledata
==========================
{
  .managedentityid: 21 01 
  .bridgetable: null
  .HWPrivate: 00 00 
  .HWbridgetable: null
}
{
  .managedentityid: a1 01 
  .bridgetable: null
  .HWPrivate: 00 00 
  .HWbridgetable: null
}
{
  .managedentityid: 01 ff 
  .bridgetable: null
  .HWPrivate: 00 00 
  .HWbridgetable: null
}
{
  .managedentityid: 01 01 
  .bridgetable: null
  .HWPrivate: 00 00 
  .HWbridgetable: null
}
==========================
Me:0033(51)
   macbridgeperformancemonitoringhistorydata
==========================
==========================
Me:0034(52)
   macbridgeportperformancemonitoringhistorydata
==========================
==========================
Me:0035(53)
   physicalpathterminationpointpotsuni
==========================
==========================
Me:003a(58)
   voiceserviceprofile
==========================
==========================
Me:0044(68)
   iprouterserviceprofile
==========================
==========================
Me:004b(75)
   ipstaticroutes
==========================
==========================
Me:004e(78)
   vlantaggingoperationconfigurationdata
==========================
==========================
Me:004f(79)
   macbridgeportfilterpreassigntable
==========================
{
  .managedentityid: 21 01 
  .IPv4multicastfiltering: 00 
  .IPv6multicastfiltering: 00 
  .IPv4broadcastfiltering: 00 
  .RARPfiltering: 00 
  .IPXfiltering: 00 
  .netBEUIfiltering: 00 
  .appletalkfiltering: 00 
  .bridgemanagementinformationfiltering: 00 
  .ARPfiltering: 00 
  .PPPoEbroadcastfiltering: 00 
}
{
  .managedentityid: a1 01 
  .IPv4multicastfiltering: 00 
  .IPv6multicastfiltering: 00 
  .IPv4broadcastfiltering: 00 
  .RARPfiltering: 00 
  .IPXfiltering: 00 
  .netBEUIfiltering: 00 
  .appletalkfiltering: 00 
  .bridgemanagementinformationfiltering: 00 
  .ARPfiltering: 00 
  .PPPoEbroadcastfiltering: 00 
}
{
  .managedentityid: 01 ff 
  .IPv4multicastfiltering: 00 
  .IPv6multicastfiltering: 00 
  .IPv4broadcastfiltering: 00 
  .RARPfiltering: 00 
  .IPXfiltering: 00 
  .netBEUIfiltering: 00 
  .appletalkfiltering: 00 
  .bridgemanagementinformationfiltering: 00 
  .ARPfiltering: 00 
  .PPPoEbroadcastfiltering: 00 
}
{
  .managedentityid: 01 01 
  .IPv4multicastfiltering: 00 
  .IPv6multicastfiltering: 00 
  .IPv4broadcastfiltering: 00 
  .RARPfiltering: 00 
  .IPXfiltering: 00 
  .netBEUIfiltering: 00 
  .appletalkfiltering: 00 
  .bridgemanagementinformationfiltering: 00 
  .ARPfiltering: 00 
  .PPPoEbroadcastfiltering: 00 
}
==========================
Me:0052(82)
   physicalpathterminationpointvideouni
==========================
==========================
Me:0053(83)
   physicalpathterminationpointlctuni
==========================
==========================
Me:0054(84)
   vlantaggingfilterdata
==========================
{
  .managedentityid: 01 01 
  .VLANfilterlist: 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .forwardoperation: 10 
  .numberofentries: 01 
}
{
  .managedentityid: 21 01 
  .VLANfilterlist: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .forwardoperation: 00 
  .numberofentries: 00 
}
==========================
Me:0059(89)
   ethernetperformancemonitoringhistorydata2
==========================
==========================
Me:0082(130)
   ieee8021pmapperserviceprofile
==========================
==========================
Me:0083(131)
   oltg
==========================
{
  .managedentityid: 00 00 
  .OLTvendorid: 56 53 4f 4c 
  .Equipmentid: 56 31 36 30 30 47 53 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Version: 31 2e 30 2e 30 00 00 00 00 28 20 0a b9 70 
  .Timeofdayinformationused: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
==========================
Me:0085(133)
   onupowershedding
==========================
==========================
Me:0086(134)
   iphostconfigdata
==========================
{
  .managedentityid: 00 00 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 01 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 02 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 03 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 04 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 05 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 06 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 07 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 08 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 09 
  .IPoptions: 00 
  .MACaddress: 50 5b 1d 89 55 18 
  .onuidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .ipaddress: 00 00 00 00 
  .mask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .primaryDNS: 00 00 00 00 
  .secondaryDNS: 00 00 00 00 
  .currentaddress: 00 00 00 00 
  .currentmask: 00 00 00 00 
  .currentgateway: 00 00 00 00 
  .currentprimaryDNS: 00 00 00 00 
  .currentsecondaryDNS: 00 00 00 00 
  .domainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .hostname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
==========================
Me:0087(135)
   iphostperformancemonitoringhistorydata
==========================
==========================
Me:0088(136)
   tcpudpconfigdata
==========================
==========================
Me:0089(137)
   networkaddress
==========================
==========================
Me:008a(138)
   voipconfigdata
==========================
==========================
Me:008b(139)
   voipvoicectp
==========================
==========================
Me:008c(140)
   callcontrolperformancemonitoringhistorydata
==========================
==========================
Me:008d(141)
   voiplinestatus
==========================
==========================
Me:008e(142)
   voipmediaprofile
==========================
==========================
Me:008f(143)
   rtpprofiledata
==========================
==========================
Me:0090(144)
   rtpperformancemonitoringhistorydata
==========================
==========================
Me:0091(145)
   networkdialplantable
==========================
==========================
Me:0092(146)
   voipapplicationserviceprofile
==========================
==========================
Me:0093(147)
   voipfeatureaccesscodes
==========================
==========================
Me:0094(148)
   authenticationsecuritymethod
==========================
==========================
Me:0096(150)
   sipagentconfigdata
==========================
==========================
Me:0097(151)
   sipagentperformancemonitoringhistorydata
==========================
==========================
Me:0098(152)
   sipcallinitiationperformancemonitoringhistorydata
==========================
==========================
Me:0099(153)
   sipuserdata
==========================
==========================
Me:009b(155)
   mgcconfigdata
==========================
==========================
Me:009d(157)
   largestring
==========================
==========================
Me:009e(158)
   onuremotedebug
==========================
{
  .managedentityid: 00 00 
  .commandformat: 00 
  .command: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .replytable: null
}
==========================
Me:00ab(171)
   extendedvlantaggingoperationconfigurationdata
==========================
{
  .managedentityid: f2 01 
  .associationtype: 02 
  .receivedframeVLANtaggingoperationtablemaxsize: 00 00 
  .inputTPID: 81 00 
  .outputTPID: 81 00 
  .downstreammode: 00 
  .receivedframeVLANtaggingoperationtable: 
   f8 00 00 00 88 00 00 00 c0 0f 80 00 00 0f 80 00 
   f8 00 00 00 f8 00 00 00 00 0f 80 00 00 00 00 08 
  .associatedMEpointer: 01 01 
  .DSCPtoPbitmapping: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
==========================
Me:00f7(247)
   onu3g
==========================
{
  .managedentityid: 00 00 
  .CpuUsage: 00 
  .MemoryUsage: 00 
  .ONTtype: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 
  .BroadPackRate: 00 00 00 00 
  .controycode: 00 
  .Coconfigfilecap: 00 00 00 00 
  .Coconfigfilecap2: 00 00 00 00 
  .LoopDetectTime1: 00 00 00 00 
  .LoopDetectTime2: 00 00 00 00 
  .ONUPassword: 00 00 00 00 00 00 00 00 00 00 
  .HoldO5statetime: 00 00 00 00 
  .HoldO6statetime: 00 00 00 00 
  .Option60Enable: 00 
  .Option60ControlLevel: 00 
  .Option60String: 00 00 
  .ONURestoreFactory: 00 
}
==========================
Me:0100(256)
   onug
==========================
{
  .managedentityid: 00 00 
  .vendorid: 43 44 54 43 
  .version: 46 36 37 30 2e 31 42 00 00 00 00 00 00 00 
  .serialnumber: 43 44 54 43 1d 89 55 17 
  .trafficmanagentdoptio: 02 
  .deprecated: 00 
  .batterybackup: 00 
  .administrativestate: 00 
  .operationstate: 00 
  .onusurvivaltime: 00 
  .logiconuid: 75 73 65 72 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .logicpassword: 70 61 73 73 77 6f 72 64 00 00 00 00 
  .credentialsstatus: 00 
  .extendedtclayeroptions: 00 00 
}
==========================
Me:0101(257)
   onu2g
==========================
{
  .managedentityid: 00 00 
  .equipmentid: 46 44 35 31 31 47 2d 58 2d 46 36 37 30 00 00 00 00 00 00 00 
  .OMCCversion: a0 
  .vendorproductcode: 67 63 
  .securitycapability: 01 
  .securitymode: 01 
  .totalpriorityqueuenumber: 00 90 
  .totaltrafficschedulernumber: 0f 
  .deprecated: 01 
  .totalGEMportIDnumber: 01 00 
  .sysuptime: 00 00 b6 08 
  .connectivitycapability: 00 7f 
  .currentconnectivitymode: 00 
  .qosconfigurationflexibility: 00 3f 
  .priorityqueuescalefactor: 00 01 
}
==========================
Me:0106(262)
   tcont
==========================
{
  .managedentityid: 80 00 
  .allocID: 01 19 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 01 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 02 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 03 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 04 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 05 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 06 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 07 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 08 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 09 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 0a 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 0b 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 0c 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 0d 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
{
  .managedentityid: 80 0e 
  .allocID: 00 ff 
  .deprecated: 01 
  .policy: 01 
}
==========================
Me:0107(263)
   anig
==========================
{
  .managedentityid: 80 01 
  .SRindication: 01 
  .totalTCONTnumber: 00 0f 
  .GEMblocklength: 00 30 
  .piggybackDBAreporting: 01 
  .deprecated: 00 
  .SFthreshold: 05 
  .SDthreshold: 09 
  .ARC: 00 
  .ARCinterval: 00 
  .opticalsignallevel: e1 f8 
  .loweropticalthreshold: ff 
  .upperopticalthreshold: ff 
  .ONUresponsetime: 00 00 
  .transmitopticallevel: 04 6c 
  .lowertransmitpowerthreshold: 81 
  .uppertransmitpowerthreshold: 81 
}
==========================
Me:0108(264)
   unig
==========================
{
  .managedentityid: 01 01 
  .Configurationoptionstatus: 00 0e 
  .Administrativestate: 00 
  .Managementcapability: 00 
  .NonOMCImanagementidentifierused: 00 00 
}
{
  .managedentityid: 06 01 
  .Configurationoptionstatus: 00 0e 
  .Administrativestate: 00 
  .Managementcapability: 02 
  .NonOMCImanagementidentifierused: 00 00 
}
==========================
Me:010a(266)
   geminterworkingterminationpoint
==========================
{
  .managedentityid: 01 03 
  .GEMportnetworkCTPconnectivitypointer: 01 03 
  .interworkingoption: 01 
  .serviceprofilepointer: 00 01 
  .interworkingterminationpointpointer: 00 00 
  .PPTPcounter: 00 
  .operationalstate: 00 
  .GALprofilerpointer: 0f ff 
  .GALloopbackconfiguration: 00 
}
==========================
Me:010b(267)
   galethernetperformancemonitoringhistorydata
==========================
==========================
Me:010c(268)
   gemportnetworkctp
==========================
{
  .managedentityid: 0f ff 
  .portID: 0f ff 
  .TCONTpointer: 80 00 
  .direction: 02 
  .trafficmanagementpointerforupstream: 80 07 
  .trafficdescriptorprofilrpointerforupstream: 00 00 
  .UNIcounter: 00 
  .priorityqueuepointerfordownstream: 00 00 
  .encryptionstate: 00 
  .trafficdescriptorprofilepointerfordownstream: 00 00 
  .encryptionkeyring: 00 
}
{
  .managedentityid: 01 03 
  .portID: 01 03 
  .TCONTpointer: 80 00 
  .direction: 03 
  .trafficmanagementpointerforupstream: 80 07 
  .trafficdescriptorprofilrpointerforupstream: 00 00 
  .UNIcounter: 00 
  .priorityqueuepointerfordownstream: 00 07 
  .encryptionstate: 00 
  .trafficdescriptorprofilepointerfordownstream: 00 00 
  .encryptionkeyring: 00 
}
==========================
Me:0110(272)
   galethernetprofile
==========================
{
  .managedentityid: 0f ff 
  .maximumGEMpayloadsize: 06 40 
}
==========================
Me:0111(273)
   thresholddata1
==========================
==========================
Me:0112(274)
   thresholddata2
==========================
==========================
Me:0115(277)
   priorityqueue
==========================
{
  .managedentityid: 00 00 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 01 01 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 01 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 01 01 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 02 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 01 01 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 03 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 01 01 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 04 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 01 01 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 05 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 01 01 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 06 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 01 01 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 07 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 01 01 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 08 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 06 01 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 09 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 06 01 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 0a 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 06 01 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 0b 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 06 01 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 0c 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 06 01 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 0d 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 06 01 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 0e 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 06 01 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 00 0f 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 06 01 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 01 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 00 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 00 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 01 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 00 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 02 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 00 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 03 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 00 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 04 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 00 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 05 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 00 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 06 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 00 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 07 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 00 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 08 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 01 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 09 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 01 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 0a 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 01 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 0b 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 01 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 0c 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 01 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 0d 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 01 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 0e 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 01 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 0f 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 01 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 10 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 02 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 11 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 02 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 12 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 02 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 13 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 02 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 14 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 02 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 15 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 02 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 16 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 02 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 17 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 02 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 18 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 03 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 19 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 03 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 1a 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 03 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 1b 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 03 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 1c 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 03 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 1d 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 03 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 1e 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 03 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 1f 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 03 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 20 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 04 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 21 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 04 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 22 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 04 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 23 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 04 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 24 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 04 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 25 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 04 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 26 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 04 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 27 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 04 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 28 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 05 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 29 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 05 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 2a 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 05 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 2b 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 05 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 2c 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 05 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 2d 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 05 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 2e 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 05 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 2f 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 05 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 30 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 06 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 31 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 06 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 32 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 06 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 33 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 06 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 34 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 06 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 35 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 06 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 36 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 06 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 37 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 06 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 38 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 07 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 39 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 07 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 3a 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 07 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 3b 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 07 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 3c 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 07 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 3d 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 07 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 3e 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 07 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 3f 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 07 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 40 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 08 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 41 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 08 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 42 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 08 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 43 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 08 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 44 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 08 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 45 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 08 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 46 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 08 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 47 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 08 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 48 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 09 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 49 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 09 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 4a 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 09 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 4b 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 09 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 4c 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 09 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 4d 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 09 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 4e 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 09 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 4f 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 09 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 50 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0a 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 51 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0a 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 52 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0a 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 53 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0a 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 54 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0a 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 55 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0a 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 56 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0a 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 57 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0a 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 58 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0b 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 59 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0b 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 5a 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0b 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 5b 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0b 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 5c 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0b 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 5d 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0b 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 5e 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0b 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 5f 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0b 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 60 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0c 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 61 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0c 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 62 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0c 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 63 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0c 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 64 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0c 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 65 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0c 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 66 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0c 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 67 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0c 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 68 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0d 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 69 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0d 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 6a 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0d 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 6b 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0d 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 6c 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0d 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 6d 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0d 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 6e 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0d 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 6f 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0d 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 70 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0e 00 00 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 71 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0e 00 01 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 72 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0e 00 02 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 73 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0e 00 03 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 74 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0e 00 04 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 75 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0e 00 05 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 76 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0e 00 06 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
{
  .managedentityid: 80 77 
  .queueconfigurationoption: 01 
  .maximumqueuesize: 0b b8 
  .allocatequeuesize: 00 00 
  .discardblockcounterresetinterval: 00 00 
  .thresholdvaluefordiscardedblocksduetobufferoverflow: 00 00 
  .relatedport: 80 0e 00 07 
  .trafficschedulerpointer: 00 00 
  .weight: 00 
  .backpressureoperation: 00 00 
  .backpressuretime: 00 00 00 00 
  .backpressureoccurqueuethreshold: 00 00 
  .backpressureclearqueuethreshold: 00 00 
  .packetdropqueuethresholds: 00 00 00 00 00 00 00 00 
  .packetdropmax_p: ff ff 
  .queuedropw_q: 09 
  .dropprecedencecolourmarking: 00 
}
==========================
Me:0116(278)
   trafficscheduler
==========================
{
  .managedentityid: 80 00 
  .TCONTpointer: 80 00 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 01 
  .TCONTpointer: 80 01 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 02 
  .TCONTpointer: 80 02 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 03 
  .TCONTpointer: 80 03 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 04 
  .TCONTpointer: 80 04 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 05 
  .TCONTpointer: 80 05 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 06 
  .TCONTpointer: 80 06 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 07 
  .TCONTpointer: 80 07 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 08 
  .TCONTpointer: 80 08 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 09 
  .TCONTpointer: 80 09 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 0a 
  .TCONTpointer: 80 0a 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 0b 
  .TCONTpointer: 80 0b 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 0c 
  .TCONTpointer: 80 0c 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 0d 
  .TCONTpointer: 80 0d 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
{
  .managedentityid: 80 0e 
  .TCONTpointer: 80 0e 
  .trafficschedulerpointer: 00 00 
  .policy: 00 
  .priorityweight: 00 
}
==========================
Me:0118(280)
   trafficdescriptor
==========================
==========================
Me:0119(281)
   multicastgeminterworkingterminationpoint
==========================
{
  .managedentityid: 0f ff 
  .GEMportnetworkCTPconnectivitypointer: 0f ff 
  .interworkingoption: 01 
  .serviceprofilepointer: 00 01 
  .notused1: 00 00 
  .PPTPcounter: 00 
  .operationalstate: 00 
  .GALprofilerpointer: 0f ff 
  .notused2: 00 
  .ipv4multicastaddresstable: null
  .ipv6multicastaddresstable: null
}
==========================
Me:011f(287)
   omci
==========================
{
  .managedentityid: 00 00 
  .MEtypetable: null
  .Messagetypetable: null
}
==========================
Me:0120(288)
   managedentity
==========================
==========================
Me:0128(296)
   ethernetperformancemonitoringhistorydata3
==========================
==========================
Me:0129(297)
   portmappingpackage
==========================
{
  .managedentityid: 00 00 
  .maxports: 00 
  .portlist1: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .portlist2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .portlist3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .portlist4: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .portlist5: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .portlist6: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .portlist7: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .portlist8: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .combinedporttable: null
}
==========================
Me:012a(298)
   dot1ratelimiter
==========================
==========================
Me:0133(307)
   octetstring
==========================
==========================
Me:0135(309)
   multicastoperationsprofile
==========================
==========================
Me:0136(310)
   multicastsubscriberconfiginfo
==========================
==========================
Me:0137(311)
   multicastsubscribermonitor
==========================
==========================
Me:0138(312)
   fecperformancemonitoringhistorydata
==========================
==========================
Me:013e(318)
   filetransfercontroller
==========================
==========================
Me:0141(321)
   ethernetframeperformancemonitoringhistorydatadownstream
==========================
==========================
Me:0142(322)
   ethernetframeperformancemonitoringhistorydataupstream
==========================
==========================
Me:0149(329)
   virtualethernetinterfacepoint
==========================
{
  .managedentityid: 06 01 
  .administrativestate: 00 
  .operationalstate: 00 
  .interdomainname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .TCPUDPpointer: ff ff 
  .IANAassignedport: ff ff 
}
==========================
Me:014a(330)
   genericstatusportal
==========================
==========================
Me:014c(332)
   enhancedsecuritycontrol
==========================
==========================
Me:014e(334)
   ethernetframeextendedpm
==========================
==========================
Me:0154(340)
   bbftr069managementserver
==========================
{
  .managedentityid: 06 01 
  .Administrativestate: 00 
  .ACSnetworkaddress: ff ff 
  .Associatedtag: ff ff 
  .Attribute4: 00 
  .Attribute5: 00 
  .Attribute6: 00 
  .Attribute7: 00 
  .Attribute8: 00 
  .Attribute9: 00 
  .Attribute10: 00 
  .Attribute11: 00 
  .Attribute12: 00 
  .Inform: 01 
  .Informinterval: 00 00 00 1e 
  .ConnectionRequestAuthentication: 00 
  .CPEnetworkaddress: 00 00 
}
==========================
Me:0155(341)
   gemportnetworkctpperformancemonitoringhistorydata
==========================
==========================
Me:0156(342)
   tcpudpperformancemonitoringhistorydata
==========================
==========================
Me:fff8(65528)
   onuloopdetection
==========================
{
  .managedentityid: 01 01 
  .operatorID: 43 54 43 00 
  .loopdetectionmanagement: 00 01 
  .loopportdown: 00 01 
  .loopdetectionmessagefrequency: 00 00 
  .looprecoveryinterval: 00 00 
  .portandvlantable: null
}
==========================
Me:fff9(65529)
   onucapability
==========================
{
  .managedentityid: 00 00 
  .operatorID: 43 54 43 00 
  .ctcspecversion: 00 
  .onutype: 00 
  .onutxpowersupplycontrol: 01 
}
==========================
Me:fffa(65530)
   loidauthentication
==========================
{
  .managedentityid: 00 00 
  .operatorID: 43 54 43 00 
  .loid: 75 73 65 72 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .password: 70 61 73 73 77 6f 72 64 00 00 00 00 
  .authenticationStatus: 00 
}
==========================
Me:fffb(65531)
   extendedmulticastoperationprofiles
==========================
==========================
Me:ff02(65282)
   extendedmulticastoperationprofiles2
==========================
==========================
Me:015b(347)
   ipv6hostconfigdata
==========================
{
  .managedentityid: 00 00 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
{
  .managedentityid: 00 01 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
{
  .managedentityid: 00 02 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
{
  .managedentityid: 00 03 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
{
  .managedentityid: 00 04 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
{
  .managedentityid: 00 05 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
{
  .managedentityid: 00 06 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
{
  .managedentityid: 00 07 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
{
  .managedentityid: 00 08 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
{
  .managedentityid: 00 09 
  .IPoptions: 00 
  .MACaddress: 00 00 00 00 00 00 
  .ONUidentifier: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6linklocaladdress: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .DefaultRouter: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentaddresstable: null
  .Currentdefaultroutertable: null
  .CurrentDNStable: null
  .DUID: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Onlinkprefix: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Currentonlinkprefixtable: null
  .relayagentoptions: 00 00 
}
==========================
Me:005a(90)
   physicalpathterminationpointvideoani
==========================
==========================
Me:00fa(250)
   zzzextendiphost
==========================
==========================
Me:ff64(65380)
   extendwanconfigdata
==========================
==========================
Me:ff65(65381)
   extendwandspdata
==========================
==========================
Me:ff6e(65390)
   extendedwanconfigcfgdata
==========================
{
  .managedentityid: 00 00 
  .tconnectmode: 00 
  .tconnecttype: ff 
  .tvlan: 00 00 
  .tpriority: ff 
  .tvlanmode: 00 
  .tigmpProxy: 00 
  .tmvlan: 00 00 
  .tmtu: 00 00 
  .tserviceswitch: 00 
  .twanname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .tDSCP: 00 
  .tversion: ff 
  .twanname2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 01 
  .tconnectmode: 00 
  .tconnecttype: ff 
  .tvlan: 00 00 
  .tpriority: ff 
  .tvlanmode: 00 
  .tigmpProxy: 00 
  .tmvlan: 00 00 
  .tmtu: 00 00 
  .tserviceswitch: 00 
  .twanname: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .tDSCP: 00 
  .tversion: ff 
  .twanname2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
==========================
Me:ff6f(65391)
   extendedwandspcfgdata
==========================
{
  .managedentityid: 00 00 
  .twanDSPmode: 00 
  .tPPPOEservername: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .tPPPOEusername: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .tPPPOEpassword: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .tbindlanmask: 00 
  .tbindssidmask: 00 
  .tbindssid5Gmask: 00 
  .tstaticIPaddress: 00 00 00 00 
  .tstaticIPnetmask: 00 00 00 00 
  .tstaticIPgateway: 00 00 00 00 
  .tstaticIPDNS: 00 00 00 00 
  .tstaticIPDNS2: 00 00 00 00 
  .tbridgemode: 00 
  .tenable: 00 
  .tstatus: 00 00 
}
{
  .managedentityid: 00 01 
  .twanDSPmode: 00 
  .tPPPOEservername: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .tPPPOEusername: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .tPPPOEpassword: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .tbindlanmask: 00 
  .tbindssidmask: 00 
  .tbindssid5Gmask: 00 
  .tstaticIPaddress: 00 00 00 00 
  .tstaticIPnetmask: 00 00 00 00 
  .tstaticIPgateway: 00 00 00 00 
  .tstaticIPDNS: 00 00 00 00 
  .tstaticIPDNS2: 00 00 00 00 
  .tbridgemode: 00 
  .tenable: 00 
  .tstatus: 00 00 
}
==========================
Me:ff70(65392)
   extendedwanipv6cfgdata
==========================
{
  .managedentityid: 00 00 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6addressprefix: 00 
  .IPv6gateway: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .AutomaticallygetIPv6address: 00 
  .DHCPv6prefixdelegation: 00 
  .AutomaticallygetDNSv6address: 00 
}
{
  .managedentityid: 00 01 
  .IPv6address: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6addressprefix: 00 
  .IPv6gateway: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6PrimaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .IPv6SecondaryDNS: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .AutomaticallygetIPv6address: 00 
  .DHCPv6prefixdelegation: 00 
  .AutomaticallygetDNSv6address: 00 
}
==========================
Me:ff71(65393)
   extendedwanoptioncfgdata
==========================
{
  .managedentityid: 00 00 
  .Optionstatus: 00 
  .Option60part1: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Option60part2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Attribute4: 00 
  .Attribute5: 00 
  .Attribute6: 00 
  .Attribute7: 00 
  .Attribute8: 00 
  .Attribute9: 00 
  .Attribute10: 00 
  .Attribute11: 00 
  .Attribute12: 00 
  .username2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .username3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .password2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .password3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 01 
  .Optionstatus: 00 
  .Option60part1: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Option60part2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Attribute4: 00 
  .Attribute5: 00 
  .Attribute6: 00 
  .Attribute7: 00 
  .Attribute8: 00 
  .Attribute9: 00 
  .Attribute10: 00 
  .Attribute11: 00 
  .Attribute12: 00 
  .username2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .username3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .password2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .password3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
==========================
Me:ff69(65385)
   extendwificommonconfig
==========================
==========================
Me:ff6a(65386)
   extendwifisecurityconfig
==========================
==========================
Me:ff29(65321)
   zzzwanconfigdata
==========================
{
  .managedentityid: 00 00 
  .service: 00 
  .iphostinstance: 00 00 
  .lanportmask: 00 00 
  .test4: 00 00 
  .mvlan: 00 00 
  .mtu: 00 00 
}
==========================
Me:015e(350)
   hwimagemodedata
==========================
{
  .managedentityid: 00 00 
  .attr1: 00 02 01 02 
  .attr2: 00 00 
  .attr3: 00 00 
  .attr4: 02 58 
  .attr5: 01 00 
  .attr6: 00 00 
  .attr7: 00 00 
  .attr8: 00 00 
  .attr9: 00 00 
  .attr10: 00 00 
  .attr11: 00 00 
  .attr12: 00 00 
  .attr13: 00 00 
  .attr14: 01 08 
  .attr15: 01 08 05 39 77 05 
  .attr16: 39 77 
}
==========================
Me:0172(370)
   hwextendedpptdata
==========================
{
  .managedentityid: 00 00 
  .attr1: 02 01 
  .attr2: 00 00 00 00 
  .attr3: 00 00 00 00 
}
==========================
Me:0175(373)
   extendedont2ability
==========================
{
  .managedentityid: 00 00 
  .attr1: 04 
  .attr2: 45 63 68 6f 4c 69 66 65 20 48 47 38 30 31 30 48 20 47 50 4f 4e 20 54 65 72 00 
  .attr3: 6d 69 6e 61 6c 20 28 43 4c 41 53 53 20 42 2b 2f 50 52 4f 44 55 43 54 20 49 00 
  .attr4: 44 3a 32 31 30 32 33 31 31 42 51 50 36 52 47 32 30 30 30 30 30 38 29 00 00 00 
  .attr5: 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr6: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr7: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr8: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr9: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr10: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr11: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr12: 4c 69 66 65 20 48 47 38 30 31 30 48 20 47 50 4f 4e 20 54 65 72 00 6d 69 6e 61 
  .attr13: 6c 20 28 43 4c 41 53 53 20 42 2b 2f 50 52 4f 44 55 43 54 20 49 00 44 3a 32 31 
  .attr14: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
}
==========================
Me:ff86(65414)
   ontopticaldatdata
==========================
{
  .managedentityid: 00 00 
  .attr1: ff 
  .attr2: ff 
  .attr3: ff 
  .attr4: 00 
  .attr5: f0 
  .attr6: 00 00 00 00 01 04 01 ff ff 4c 54 59 39 37 37 35 
  .attr7: 2d 4d 
  .attr8: 48 43 
  .attr9: 20 20 2b 47 
  .attr10: 80 ff ff 20 
  .attr11: ff 80 
  .attr12: ff ff 
  .attr13: ff 8b b3 8e 0b 52 de 24 
}
==========================
Me:fff3(65523)
   onuloopdetectionboda
==========================
{
  .managedentityid: 00 00 
  .enable: 00 
  .loopDetection: 00 
}
==========================
Me:fff8(65528)
   onuloopdetection
==========================
{
  .managedentityid: 01 01 
  .operatorID: 43 54 43 00 
  .loopdetectionmanagement: 00 01 
  .loopportdown: 00 01 
  .loopdetectionmessagefrequency: 00 00 
  .looprecoveryinterval: 00 00 
  .portandvlantable: null
}
==========================
Me:fff9(65529)
   onucapability
==========================
{
  .managedentityid: 00 00 
  .operatorID: 43 54 43 00 
  .ctcspecversion: 00 
  .onutype: 00 
  .onutxpowersupplycontrol: 01 
}
==========================
Me:fffa(65530)
   loidauthentication
==========================
{
  .managedentityid: 00 00 
  .operatorID: 43 54 43 00 
  .loid: 75 73 65 72 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .password: 70 61 73 73 77 6f 72 64 00 00 00 00 
  .authenticationStatus: 00 
}
==========================
Me:fffb(65531)
   extendedmulticastoperationprofiles
==========================
==========================
Me:ff28(65320)
   fiberhomewanextendconfig
==========================
{
  .managedentityid: 00 00 
  .attr1: 00 
  .attr2: 00 
  .wanPrefixName: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .wanSufixName: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr3: 00 
  .attr4: 00 
  .attr5: 00 
  .attr6: 00 
  .attr7: 00 
  .attr8: 00 
  .attr9: 00 
  .attr10: 00 
  .attr11: 00 
  .attr12: 00 
  .attr13: 00 
  .attr14: 00 
}
==========================
Me:ff2a(65322)
   fiberhomewanconfig
==========================
{
  .managedentityid: 00 00 
  .wanIndex: 00 
  .wanName: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .wanName2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .wanName3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .wanName4: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .wanMode: 00 
  .wanConnectType: 00 
  .vlan: 00 00 
  .cos: 00 00 
  .wanNetEnable: 00 
  .AddrMode: 00 
  .wanQosEnable: 00 
  .Status: 00 
  .Gemctppoint: 00 00 
  .DhcpRemoteId: 00 00 00 00 00 00 00 00 00 00 
}
{
  .managedentityid: 00 01 
  .wanIndex: 00 
  .wanName: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .wanName2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .wanName3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .wanName4: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .wanMode: 00 
  .wanConnectType: 00 
  .vlan: 00 00 
  .cos: 00 00 
  .wanNetEnable: 00 
  .AddrMode: 00 
  .wanQosEnable: 00 
  .Status: 00 
  .Gemctppoint: 00 00 
  .DhcpRemoteId: 00 00 00 00 00 00 00 00 00 00 
}
==========================
Me:ff2b(65323)
   fiberhomepppoeconfig
==========================
{
  .managedentityid: 00 00 
  .PPPOEproxy: 00 
  .PPPOEusername: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEusername2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEpassword: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEpassword2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEservicename: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEservicename2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEmode: 00 
  .attr5: 00 
  .attr6: 00 
  .attr7: 00 
  .attr8: 00 
  .attr9: 00 
  .attr10: 00 
  .attr11: 00 
  .attr12: 00 
}
{
  .managedentityid: 00 01 
  .PPPOEproxy: 00 
  .PPPOEusername: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEusername2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEpassword: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEpassword2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEservicename: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEservicename2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .PPPOEmode: 00 
  .attr5: 00 
  .attr6: 00 
  .attr7: 00 
  .attr8: 00 
  .attr9: 00 
  .attr10: 00 
  .attr11: 00 
  .attr12: 00 
}
==========================
Me:ff2c(65324)
   fiberhomewanportbind
==========================
{
  .managedentityid: 00 00 
  .lanBinding: 00 
  .ssidBinging: 00 
}
{
  .managedentityid: 00 01 
  .lanBinding: 00 
  .ssidBinging: 00 
}
==========================
Me:ff2d(65325)
   fiberhomewanprofile
==========================
{
  .managedentityid: 00 00 
  .wanQuility: 00 01 
}
==========================
Me:ff31(65329)
   fiberhomewaniphostconfig
==========================
{
  .managedentityid: 00 00 
  .ipaddress: 00 00 00 00 
  .netmask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .dns: 00 00 00 00 
  .secondaryDns: 00 00 00 00 
  .WanProtocolType: 00 
  .attr7: 00 
  .attr8: 00 
  .attr9: 00 
  .ipmode: 00 
  .attr11: 00 
  .attr12: 00 
  .dhcpv6mode: 00 
  .attr14: 00 
}
{
  .managedentityid: 00 01 
  .ipaddress: 00 00 00 00 
  .netmask: 00 00 00 00 
  .gateway: 00 00 00 00 
  .dns: 00 00 00 00 
  .secondaryDns: 00 00 00 00 
  .WanProtocolType: 00 
  .attr7: 00 
  .attr8: 00 
  .attr9: 00 
  .ipmode: 00 
  .attr11: 00 
  .attr12: 00 
  .dhcpv6mode: 00 
  .attr14: 00 
}
==========================
Me:ff3a(65338)
   fiberhomewanextvlanconfig
==========================
{
  .managedentityid: 00 00 
  .vlanMode: 00 
  .translationState: 00 
  .translationVid: 00 00 00 00 
  .translationCos: 00 00 
  .QinqState: 00 
  .tpid: 00 00 
  .svlan: 00 00 
  .svlanCos: 00 00 
}
{
  .managedentityid: 00 01 
  .vlanMode: 00 
  .translationState: 00 
  .translationVid: 00 00 00 00 
  .translationCos: 00 00 
  .QinqState: 00 
  .tpid: 00 00 
  .svlan: 00 00 
  .svlanCos: 00 00 
}
==========================
Me:7789(30601)
   onuprikeyinfo
==========================
==========================
Me:ff5a(65370)
   cdataprivateattr
==========================
{
  .managedentityid: 00 00 
  .onuVendor: 63 64 61 74 61 00 00 00 00 00 00 00 00 00 00 00 
  .wanMEversion: 02 
  .ClearLocalWan: 00 
}
==========================
Me:ff80(65408)
   hwextendontt
==========================
==========================
Me:ff87(65415)
   hwextend65415
==========================
{
  .managedentityid: 00 00 
  .attr1: 02 
  .wantable: null
}
==========================
Me:ff89(65417)
   hwextendppp
==========================
{
  .managedentityid: 00 00 
  .Enable: 00 
  .UserName: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr4: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Password: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr6: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr7: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr8: 00 
}
{
  .managedentityid: 00 01 
  .Enable: 00 
  .UserName: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr4: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Password: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr6: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr7: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr8: 00 
}
{
  .managedentityid: 00 02 
  .Enable: 00 
  .UserName: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr4: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Password: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr6: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr7: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr8: 00 
}
{
  .managedentityid: 00 03 
  .Enable: 00 
  .UserName: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr4: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Password: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr6: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr7: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr8: 00 
}
{
  .managedentityid: 00 04 
  .Enable: 00 
  .UserName: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr3: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr4: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .Password: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr6: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr7: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
  .attr8: 00 
}
==========================
Me:ff93(65427)
   hwproprietary
==========================
==========================
Me:ff97(65431)
   hwextendolt
==========================
{
  .managedentityid: 00 00 
  .attr1: ff ff ff ff 
}
==========================
Me:ecb9(60601)
   onuprikeyinfo60601
==========================
```
