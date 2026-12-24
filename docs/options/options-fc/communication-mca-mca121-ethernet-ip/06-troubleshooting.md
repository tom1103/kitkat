# 6 Troubleshooting

## 6.1 LED Status

The EtherNet/IP interface has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the EtherNet/IP interface, see Table 16.

**Table 16: LED Label**

|**LED label**|**Description**|
|---|---|
|MS|Module status, reflects the activity on the EtherNet/IP stack.|
|NS1|Network status 1, reflects the activity on port 1.|
|NS2|Network status 2, reflects the activity on port 2.|

![](_img/p0102-06.png){width=682px}

**Figure 20: Overview of the EtherNet/IP Module**

**Table 17: MS: Module Status**

|**State**|**LED**||**Description**|
|---|---|---|---|
|Standby||Flashing green|The device needs commission-<br>ing.|
|Device operational||Solid green|The device is operational.|
|Major recoverable fault||Flashing red|The device has detected a re-<br>coverable fault (MAR).|
|Major unrecoverable fault||Solid red|The device has detected an un-<br>recoverable fault (MAU).|
|Self-test||Flashing red/green|The EIP option is in self-test<br>mode.|

<span id="page-103"></span>

**Table 18: NS1 + NS2: Network Status (1 per Port)**

|**State**|**LED**||**Description**|
|---|---|---|---|
|No connections||Flashing green|There are no established CIP<br>connections to the device.|
|Connected||Solid green|There is at least 1 established<br>CIP connection to the device.|
|Connection timeout||Flashing red|1 or more CIP connections have<br>timed out.|
|Duplicate IP||Solid red|The IP address assigned to the<br>device is already in use.|
|Self-test||Flashing red/green|The EIP option is in self-test<br>mode.|

## 6.2 No Communication with the Drive

If there is no communication with the drive, proceed with the following checks:

### Check the link status

If CIP connection is not established, the status of the Ethernet link cannot be directly identified using the LEDs. Verify presence of the link in parameter 12-10 Link Status.

Verify that the link is steadily present in parameter 12-11 Link Duration. The parameter shows the duration of the present link and is preset to 00:00:00:00 when the link is broken.

### Check the cabling

In rare cases of cabling misconfiguration, the option may show the presence of a link even if no communication is running. Exchange the cable if in doubt.

### Check the IP address

Verify that the option has a valid IP address in parameter 12-01 IP Address. If the option has identified a duplicate IP address, the NS LEDs are solid red. If the option is set up for BOOTP or DHCP, verify that a BOOTP or DHCP server is connected in parameter 12-04 DHCP Server. If no server is connected, the parameter shows 000.000.000.000.

## 6.3 Warnings and Alarms

NOTE: Refer to the drive-specific operating guide for an overview of warning and alarm types, and for the full list of warnings and alarms.

Alarm words and warning words are shown in the display in hex format. When there is more than 1 warning or alarm, the sum of all warnings and alarms is shown. Warning words and alarm words are shown in parameter 16-90 Alarm Word to parameter 16-99 Ext. Status Word 3 and in parameter 18-67 Alarm Word 4 to parameter 18-68 Warning Word 4.

**Table 19: Parameter 16-90 Alarm Word**

|**Bit (hex)**|**Alarm word (parameter 16-90 Alarm**|**CIP classification**|
|---|---|---|
||**Word)**||
|00000001|Brake check|–|
|00000002|Power card overtemperature|MAR|
|00000004|Ground fault|MAU|

<span id="page-104"></span>

**Table 19: Parameter 16-90 Alarm Word -** (continued)

|**Bit (hex)**|**Alarm word (parameter 16-90 Alarm**<br>**Word)**|**CIP classification**|
|---|---|---|
|00000008|Control card overtemperature|–|
|00000010|Control word timeout|MAR|
|00000020|Torque limit|MAU|
|00000040|Overcurrent|MAR|
|00000080|Motor thermistor overtemperature|MAR|
|00000100|Motor ETR overtemperature|MAR|
|00000200|Inverter overloaded|MAR|
|00000400|DC-link undervoltage|MAR|
|00000800|DC-link overvoltage|MAR|
|00001000|Short circuit|MAU|
|00002000|Inrush fault|MAR|
|00004000|Mains phase loss|MAU|
|00008000|AMA not OK|MAR|
|00010000|Live zero error|MAR|
|00020000|Internal fault|MAU|
|00040000|Brake overload|MAU|
|00080000|Motor phase U is missing|MAU|
|00100000|Motor phase V is missing|MAU|
|00200000|Motor phase W is missing|MAU|
|00400000|Fieldbus fault|MAR|
|00800000|24 V supply fault|MAU|
|01000000|Mains failure|MAR|
|02000000|1.8 V supply fault|MAU|
|04000000|Brake resistor short circuit|MAR|
|08000000|Brake chopper fault|MAR|
|10000000|Option change|–|
|20000000|Drive initialized|–|
|40000000|Safe stop|MAR|
|80000000|Mech. brake low|–|

**Table 20: Parameter 16-91 Alarm Word 2**

|**Bit (hex)**|**Alarm word (parameter 16-91 Alarm Word 2)**|
|---|---|
|00000001|Service trip, read/write|
|00000002|Gate drive voltage fault|
|00000004|Service trip, type code/spare part|
|00000008|Service trip (reserved)|

<span id="page-105"></span>

**Table 20: Parameter 16-91 Alarm Word 2 -** (continued)

|**Bit (hex)**|**Alarm word (parameter 16-91 Alarm Word 2)**|
|---|---|
|00000010|Service trip (reserved)|
|00000020|No flow|
|00000040|Dry pump|
|00000080|End-of-curve|
|00000100|Broken belt|
|00000200|Discharge high|
|00000400|Start failed|
|00000800|Speed limit|
|00001000|External interlock|
|00002000|Illegal option combi.|
|00004000|No safety option|
|00008000|Flow/pressure infor missing|
|00010000|Earth fault DESAT/Hoist mech. brake|
|00020000|KTY error|
|00040000|Fans error|
|00080000|ECB error|
|00100000|Option detection|
|00200000|Option fault|
|00400000|Locked rotor|
|00800000|Position ctrl. fault|
|01000000|Tension limit/Overspeed|
|02000000|Current limit|
|04000000|Motor not at standstill|
|08000000|AIC fault|
|10000000|Feedback fault|
|20000000|Feedback error/monitor, locked rotor|
|40000000|PTC thermistor|
|80000000|Dangerous failure|

**Table 21: Parameter 16-92 Warning Word**

|**Bit (hex)**|**Alarm word (parameter 16-92 Warning Word)**|
|---|---|
|00000001|Brake check|
|00000002|Power card overtemperature|
|00000004|Ground fault|
|00000008|Control card overtemperature|
|00000010|Control word timeout|
|00000020|Overcurrent|

<span id="page-106"></span>

**Table 21: Parameter 16-92 Warning Word -** (continued)

|**Bit (hex)**|**Alarm word (parameter 16-92 Warning Word)**|
|---|---|
|00000040|Torque limit|
|00000080|Motor thermistor overtemperature|
|00000100|Motor ETR overtemperature|
|00000200|Inverter overloaded|
|00000400|DC-link undervoltage|
|00000800|DC-link overvoltage|
|00001000|DC-link voltage low|
|00002000|DC-link voltage high|
|00004000|Mains phase loss|
|00008000|No motor|
|00010000|Live zero error|
|00020000|10 V low|
|00040000|Brake resistor power limit|
|00080000|Brake resistor short circuit|
|00100000|Brake chopper fault|
|00200000|Speed limit|
|00400000|Fieldbus communication fault|
|00800000|24 V supply fault|
|01000000|Mains failure|
|02000000|Current limit|
|04000000|Low temperature|
|08000000|Voltage limit|
|10000000|Encoder loss|
|20000000|Output frequency limit|
|40000000|Safe stop|
|80000000|Extended status word|

**Table 22: Parameter 16-93 Warning Word 2**

|**Bit (hex)**|**Alarm word (parameter 16-93 Warning Word 2)**|
|---|---|
|00000001|Start delayed|
|00000002|Stop delayed|
|00000004|Clock failure|
|00000008|Fire mode/emergency mode was active|
|00000010|Check valve failure|
|00000020|No flow|
|00000040|Dry pump|
|00000080|End-of-curve|

<span id="page-107"></span>

**Table 22: Parameter 16-93 Warning Word 2 -** (continued)

|**Bit (hex)**|**Alarm word (parameter 16-93 Warning Word 2)**|
|---|---|
|00000100|Broken belt|
|00000200|Discharge high|
|00000400|Multi-monitor underload|
|00000800|Multi-monitor overload|
|00001000|Compressor interlock|
|00002000|Mechanical brake sliding|
|00004000|Safe option warning|
|00008000|Auto DC braking|
|00010000|Hoist mech. brake|
|00020000|KTY warning|
|00040000|Fans warning|
|00080000|ECB warning|
|00100000|Terminal 27 overload|
|00200000|Terminal 29 overload|
|00400000|Memory module|
|00800000|Reserved|
|01000000|Overspeed|
|02000000|Power limit motor|
|04000000|Power limit generator|
|08000000|AIC fault|
|10000000|Feedback fault|
|20000000|Back EMF too high|
|40000000|PTC thermistor|
|80000000|Production mode|

**Table 23: Parameter 16-94 Extended Status Word**

|**Bit (hex)**|**Alarm word (parameter 16-94 Extended Status Word)**|
|---|---|
|00000001|Ramping|
|00000002|AMA running|
|00000004|Start CW/CCW|
|00000008|Slow down|
|00000010|Catch up|
|00000020|Feedback high|
|00000040|Feedback low|
|00000080|Output current high|
|00000100|Output current low|
|00000200|Output frequency high|

<span id="page-108"></span>

**Table 23: Parameter 16-94 Extended Status Word -** (continued)

|**Bit (hex)**|**Alarm word (parameter 16-94 Extended Status Word)**|
|---|---|
|00000400|Output frequency low|
|00000800|Brake check OK|
|00001000|Braking maximum|
|00002000|Braking|
|00004000|Out of speed range|
|00008000|OVC active|
|00010000|AC brake|
|00020000|Password timelock|
|00040000|Password protection|
|00080000|Reference high|
|00100000|Reference low|
|00200000|Local reference/Remote reference|
|00400000|Production mode notification|
|00800000|Derag|
|01000000|Oil boost|
|02000000|Derating|
|04000000|AIC sleeping|
|08000000|Reactive current = ref ±10%|
|10000000|DC-link voltage = ref ±10%|
|20000000|Regenerating|
|40000000|Regen current limit|
|80000000|Production|

**Table 24: Parameter 16-95 Extended Status Word 2**

|**Bit (hex)**|**Alarm word (parameter 16-95 Extended Status Word 2)**|
|---|---|
|00000001|Off|
|00000002|Hand/Auto|
|00000004|PROFIBUS OFF1 active|
|00000008|PROFIBUS OFF2 active|
|00000010|PROFIBUS OFF3 active|
|00000020|Relay 123 active|
|00000040|Start prevented|
|00000080|Control ready|
|00000100|Drive ready|
|00000200|Quick stop|
|00000400|DC brake|
|00000800|Stop|

<span id="page-109"></span>

**Table 24: Parameter 16-95 Extended Status Word 2 -** (continued)

|**Bit (hex)**|**Alarm word (parameter 16-95 Extended Status Word 2)**|
|---|---|
|00001000|Stand by|
|00002000|Freeze output request|
|00004000|Freeze output|
|00008000|Jog request|
|00010000|Jog|
|00020000|Start request|
|00040000|Start|
|00080000|Start applied|
|00100000|Start delay|
|00200000|Sleep|
|00400000|Sleep boost|
|00800000|Running|
|01000000|Bypass|
|02000000|Fire mode/Emergency mode|
|04000000|External interlock|
|08000000|Fire mode/Emergency mode limit exceed|
|10000000|Fly start active|
|20000000|Heat sink clean warning|
|40000000|Check value ramping|
|80000000|Running (VLT® AQUA Drive FC 202 only)|

<span id="page-110"></span>
