# 5. Connection

MCD 200: For the MCD DeviceNet Module to accept serial commands, a link must be fitted across terminals A1-N2 on the soft starter.

In order for the MCD 500 to accept commands from the serial network, the soft starter must be in Auto On mode and links must be fitted to terminals 17, 18 and 25, 18.

In Hand On mode, the starter will not accept commands from the serial network but the starter's status can still be monitored.

![](_img/p0003-06.png){width=536px}

If MCD 500 parameter 3-2Comms in Remoteis set to Disable Comms in Remote, the starter will not accept start or stop commands from the serial network (the starter will still accept reset commands and allow status monitoring).
