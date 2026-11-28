Patch V1.0.0
- LAN_SDS_MODE is now read properly and applyed, verified LAN_SDS_MODE=6 working at 2500BaseX (no auto-neg) linking inside Mikrotik CRS310-8G+2S+.
- WebUI enabled by default
- Added login to telnet shell, same login as WebUI `admin / system`, recovery possible via serial pads if password lost
- Recover link on 2.5G loss, guarded by deamon process /bin/sdswd, only started in LAN_SDS_MODE=6 
