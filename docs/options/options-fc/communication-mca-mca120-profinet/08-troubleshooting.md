# 8 Troubleshooting

## 8.1 No Response to Control Signals

- Is the control word correct?

   - ¢ If bit 10 = 0 in the control word, the drive does not accept the control word.

- Is the relationship between bits in the control word and the terminal I/O correct?

   - ¢ Check the logical relationship in the drive.

Define the logic relationship in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select according to the following range options. Select the FC control mode, digital input, and/or serial communication via parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

If parameter 8-01 Control Site is set to digital only, the drive does not react on commands sent via the control word.

The following tables show the effect of a coast command on the drive for the full range of settings in parameter 8-50 Coasting Select.

The control mode affects the functions of parameter 8-50 Coasting Select, parameter 8-51 Quick Stop Select, and parameter 8-52 DC Brake Select as follows:

If [0] Digital input is selected, the terminals control the coast and DC brake functions.

NOTE: Coasting, quick stop, and DC brake functions are active for logic 0.

**Table 45: [0] Digital Input**

|**Terminal**|**Bits 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-stop|
|0|1|No coast/DC brake/Q-stop|
|1|0|No coast/DC brake/Q-stop|
|1|1|No coast/DC brake/Q-stop|

If [1] Serial communication is selected, commands are activated only when given via serial communicatio.

**Table 46: [1] Serial Communication**

|**Terminal**|**Bits 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-stop|
|0|1|No coast/DC brake/Q-stop|
|1|0|Coast/DC brake/q-stop|
|1|1|No coast/DC brake/Q-stop|

If [2] Logic AND is selected, both signals must be activated to perform the function.

**Table 47: [2] Logic AND**

|**Terminal**|**Bits 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-stop|
|0|1|No coast/DC brake/Q-stop|
|1|0|No coast/DC brake/Q-stop|
|1|1|No coast/DC brake/Q-stop|

<span id="page-108"></span>

If [3] Logic OR is selected, activation of 1 signal activates the function.

**Table 48: [3] Logic OR**

|**Terminal**|**Bits 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-stop|
|0|1|Coast/DC brake/Q-stop|
|1|0|Coast/DC brake/Q-stop|
|1|1|No coast/DC brake/Q-stop|

The control mode affects the functions of parameter 8-53 Start Select and parameter 8-54 Reversing Select as follows:

If [0] Digital input is selected, the terminals control the start and reversing functions.

**Table 49: [0] Digital Input**

|**Terminal**|**Bits 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/Counterclockwise|
|0|1|Stop/Counterclockwise|
|1|0|Start/clockwise|
|1|1|Start/clockwise|

If [1] Serial communication is selected, commands are activated only when given via serial communication.

**Table 50: [1] Serial Communication**

|**Terminal**|**Bits 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/Counterclockwise|
|0|1|Start/Clockwise|
|1|0|Stop/Counterclockwise|
|1|1|Start/Clockwise|

If [2] Logic AND is selected, both signals must be activated to perform the function.

**Table 51: [2] Logic AND**

|**Terminal**|**Bits 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/Counterclockwise|
|0|1|Stop/Counterclockwise|
|1|0|Stop/Counterclockwise|
|1|1|Start/Clockwise|

If [3] Logic OR is selected, activation of 1 signal activates the function.

**Table 52: [3] Logic OR**

|**Terminal**|**Bits 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/Counterclockwise|
|0|1|Start/Clockwise|

<span id="page-109"></span>

**Table 52: [3] Logic OR -** (continued)

|**Terminal**|**Bits 02/03/04**|**Function**|
|---|---|---|
|1|0|Start/Clockwise|
|1|1|Start/Clockwise|

The control mode affects the functions of parameter 8-55 Setup Select and parameter 8-56 Preset Reference Selectas follows: If [0] Digital input is selected, the terminals control the setup and preset reference functions.

**Table 53: [0] Digital Input**

|**Terminal**||**Bits 00/0**|**1, 13/14**|**Function**|
|---|---|---|---|---|
|**Msb**|**Lsb**|**Msb**|**Lsb**|**Preset ref. setup number**|
|0|0|0|0|1|
|0|0|0|1|1|
|0|0|1|0|1|
|0|0|1|1|1|
|0|1|0|0|2|
|0|1|0|1|2|
|0|1|1|0|2|
|0|1|1|1|2|
|1|0|0|0|3|
|1|0|0|1|3|
|1|0|1|0|3|
|1|0|1|1|3|
|1|1|0|0|4|
|1|1|0|1|4|
|1|1|1|0|4|
|1|1|1|1|4|

If [1] Serial Communication is selected, commands are activated only when given via serial communication.

**Table 54: [1] Serial Communication**

|**Terminal**||**Bits 00/0**|**1, 13/14**|**Function**|
|---|---|---|---|---|
|**Msb**|**Lsb**|**Msb**|**Lsb**|**Preset ref. setup number**|
|0|0|0|0|1|
|0|0|0|1|2|
|0|0|1|0|3|
|0|0|1|1|4|
|0|1|0|0|1|
|0|1|0|1|2|
|0|1|1|0|3|
|0|1|1|1|4|

<span id="page-110"></span>

**Table 54: [1] Serial Communication -** (continued)

|**Terminal**||**Bits 00/**|**01, 13/14**|**Function**|
|---|---|---|---|---|
|1|0|0|0|1|
|1|0|0|1|2|
|1|0|1|0|3|
|1|0|1|1|4|
|1|1|0|0|1|
|1|1|0|1|2|
|1|1|1|0|3|
|1|1|1|1|4|

If [2] Logic AND is selected, both signals must be activated to perform the function.

**Table 55: [2] Logic AND**

|**Terminal**||**Bits 00/0**|**1, 13/14**|**Function**|
|---|---|---|---|---|
|**MSB**|**LSB**|**MSB**|**LSB**|**Preset ref. setup number**|
|0|0|0|0|1|
|0|0|0|1|1|
|0|0|1|0|1|
|0|0|1|1|1|
|0|1|0|0|1|
|0|1|0|1|2|
|0|1|1|0|1|
|0|1|1|1|2|
|1|0|0|0|1|
|1|0|0|1|1|
|1|0|1|0|3|
|1|0|1|1|3|
|1|1|0|0|1|
|1|1|0|1|2|
|1|1|1|0|3|
|1|1|1|1|4|

If [3] Logic OR is selected, activation of 1 signal activates the function.

**Table 56: [3] Logic OR**

|**Terminal**||**Bits 00/01,**|**13/14**|**Function**|
|---|---|---|---|---|
|**Msb**|**Lsb**|**Msb**|**Lsb**|**Preset ref. setup number**|
|0|0|0|0|1|
|0|0|0|1|2|
|0|0|1|0|3|

<span id="page-111"></span>

**Table 56: [3] Logic OR -** (continued)

|**Terminal**||**Bits 00/**|**01, 13/14**|**Function**|
|---|---|---|---|---|
|0|0|1|1|4|
|0|1|0|0|2|
|0|1|0|1|2|
|0|1|1|0|4|
|0|1|1|1|4|
|1|0|0|0|3|
|1|0|0|1|4|
|1|0|1|0|3|
|1|0|1|1|4|
|1|1|0|0|4|
|1|1|0|1|2|
|1|1|1|0|4|
|1|1|1|1|4|

## 8.2 Warnings and Alarms

A warning or an alarm is signaled by the relevant indicator light on the front of the drive and indicated by a code on the display.

A warning remains active until its cause is no longer present. Under certain circumstances, operation of the motor may still be continued. Warning messages may be critical, but are not necessarily so.

In the event of an alarm, the drive trips. Reset the alarm to resume operation once the cause has been rectified.

3 ways to reset:

- Press [ _Reset_ ].

- Via a digital input with the reset function.

- Via serial communication/optional fieldbus.

NOTE: After a manual reset pressing [ _Reset_ ], press [ _Auto On_ ] to restart the motor.

If an alarm cannot be reset, the reason may be that its cause has not been rectified, or the alarm is trip locked.

Alarms that are trip locked offer extra protection, meaning that the mains supply must be switched off before the alarm can be reset. After being switched back on, the drive is no longer blocked and can be reset once the cause has been rectified.

Alarms that are not trip locked can also be reset using the automatic reset function in parameter 14-20 Reset Mode (Warning: Automatic wake up is possible.)

If a warning or alarm is marked against a code in the alarm/warning code list, this means that either a warning occurs before an alarm, or it is possible to specify whether a warning or an alarm should be shown for a given fault.

This is possible, for instance, in parameter 1-90 Motor Thermal Protection. After an alarm or trip, the motor carries on coasting, and the alarm and warning flash. Once the problem has been rectified, only the alarm continues flashing until the drive is reset.

NOTE: No missing motor phase detection (numbers 30-32) and no stall detection are active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

<span id="page-112"></span>

## 8.3 Alarm Words and Warning Words

PROFINET alarm words and warning words are shown on the drive display in hex format. When there is more than 1 warning or alarm, the sum of all warnings or alarms is shown. Alarm word, warning word, and PROFINET warning word can also be shown via the fieldbus in parameter 16-90 Alarm Word, parameter 16-92 Warning Word, and parameter 9-53 PROFIBUS Warning Word.

**Table 57: Parameter 16-90 Alarm Word**

|**Bit (hex)**|**Unit diagnose bit**|**Alarm word (Parameter 16-90**<br>**Alarm Word)**|**Alarm number**|
|---|---|---|---|
|00000001|48|Brake check|28|
|00000002|49|Power card overtemperature|69|
|00000004|50|Ground fault|14|
|00000008|51|Control card overtemperature|65|
|00000010|52|Control word timeout|18|
|00000020|53|Overcurrent|13|
|00000040|54|Torque limit|12|
|00000080|55|Motor thermistor overtempera-<br>ture|11|
|00000100|40|Motor ETR overtemperature|10|
|00000200|41|Inverter overloaded|9|
|00000400|42|DC-link undervoltage|8|
|00000800|43|DC-link overvoltage|7|
|00001000|44|Short circuit|16|
|00004000|46|Mains phase loss|4|
|00008000|47|AMA not OK|52|
|00010000|32|Live zero error|2|
|00020000|33|Internal fault|38|
|00040000|34|Brake overload|26|
|00080000|35|Motor phase U is missing|30|
|00100000|36|Motor phase V is missing|31|
|00200000|37|Motor phase W is missing|32|
|00400000|38|Fieldbus comm. fault|34|
|00800000|39|24 V supply fault|47|
|01000000|24|Mains failure|36|
|04000000|26|Brake resistor short circuit|25|
|08000000|27|Brake chopper fault|27|
|10000000|28|Option change|67|
|20000000|29|Drive initialization|80|
|80000000|31|Mechanical brake low|63|

<span id="page-113"></span>

**Table 58: Parameter 16-92 Warning Word**

|**Bit (hex)**|**Unit diagnose bit**|**Warning word (Parameter**<br>**16-92 Warning Word)**|**Alarm number**|
|---|---|---|---|
|00000001|112|Brake check|28|
|00000002|113|Power card overtemperature|69|
|00000004|114|Ground fault|14|
|00000008|115|Control card|65|
|00000010|116|Control word timeout|18|
|00000020|117|Overcurrent|13|
|00000040|118|Torque limit|12|
|00000080|119|Motor thermistor overtempera-<br>ture|11|
|00000100|104|Motor ETR overtemperature|10|
|00000200|105|Inverter overloaded|9|
|00000400|106|DC-link undervoltage|8|
|00000800|107|DC-link overvoltage|7|
|00004000|110|Mains phase loss|4|
|00008000|111|No motor|3|
|00010000|96|Live zero error|2|
|00040000|98|Brake overload|26|
|00080000|99|Brake resistor short circuit|25|
|00100000|100|Brake chopper fault|27|
|00400000|102|Fieldbus comm. fault|34|
|00800000|103|24 V supply fault|47|
|01000000|88|Mains failure|36|
|02000000|89|Current limit|59|
|10000000|92|Encoder loss|61|
|40000000|94|Unused|-|

**Table 59: Parameter 9-53 PROFIBUS Warning Word**

|**Bit (hex)**|**Unit diagnose bit**|**PROFIBUS warning word (parameter 9-53**<br>**PROFIBUS Warning Word)**|
|---|---|---|
|00000001|160|Connection with DP-master is not OK.|
|00000002|161|Unused|
|00000004|162|FDL (fieldbus data link layer) is not OK.|
|00000008|163|Clear data command received.|
|00000010|164|Actual value is not updated.|
|00000020|165|Baud rate search.|
|00000040|166|PROFIBUS ASIC is not transmitting.|

<span id="page-114"></span>

**Table 59: Parameter 9-53 PROFIBUS Warning Word -** (continued)

|**Bit (hex)**|**Unit diagnose bit**|**PROFIBUS warning word (parameter 9-53**<br>**PROFIBUS Warning Word)**|
|---|---|---|
|00000080|167|Initializing of PROFIBUS is not OK.|
|00000100|152|Drive is tripped.|
|00000200|153|Internal CAN error.|
|00000400|154|Wrong configuration data from PLC.|
|00000800|155|Wrong ID sent by PLC.|
|00001000|156|Internal fault occurred.|
|00002000|157|Not configured.|
|00004000|158|Timeout active.|
|00008000|159|Warning 34 active.|

**Table 60: Parameter 16-84 Comm. Option STW**

|**Bit (Hex)**|**Comm. option STW (parameter 16-84Â Comm. Option STW)**|
|---|---|
|00000001|Parameterization OK|
|00000002|Configuration OK|
|00000004|Clearmode active|
|00000008|Baud rate search|
|00000010|Waiting for parameterization|
|00000020|Waiting for configuration|
|00000040|In data exchange|
|00000080|Not used|
|00000100|Not used|
|00000200|Not used|
|00000400|Not used|
|00000800|MCL2/1 connected|
|00001000|MCL2/2 connected|
|00002000|MCL2/3 connected|
|00004000|Data transport active|
|00008000|Not used|

<span id="page-115"></span>

## 8.4 Descriptions of Alarms Word, Warning Word, and Extended Status Word

**Table 61: Description of Alarm Word, Warning Word, and Extended Status Word**

|**Bit**|**Hex**|**Dec**|**Alarm word**<br>**(parameter**<br>**16-90 Alarm**<br>**Word)**|**Alarm word**<br>**2 (parameter**<br>**16-91 Alarm**<br>**Word 2)**|**Warning word**<br>**(parameter**<br>**16-92 Warning**<br>**Word)**|**Warning word**<br>**2 (parameter**<br>**16-93 Warning**<br>**Word 2)**|**Extended status**<br>**word (parame-**<br>**ter 16-94 Ext.**<br>**Status Word)**|
|---|---|---|---|---|---|---|---|
|0|00000001|1|Brake check|ServiceTrip,<br>Read/Write|Brake check|–|Ramping|
|1|00000002|2|Pwr. card temp|ServiceTrip, (re-<br>served)|Pwr. card temp|–|AMA tuning|
|2|00000004|4|Ground fault|ServiceTrip,<br>Typecode/Spare<br>part|Ground fault|–|Start CW/CCW|
|3|00000008|8|Ctrl. card temp|ServiceTrip, (re-<br>served)|Ctrl. card temp|–|Slow down|
|4|00000010|16|Ctrl. word TO|ServiceTrip, (re-<br>served)|Ctrl. word TO|–|Catch up|
|5|00000020|32|Overcurrent|–|Overcurrent|–|Feedback high|
|6|00000040|64|Torque limit|–|Torque limit|–|Feedback low|
|7|00000080|128|Motor Th. over|–|Motor Th. over|–|Output current<br>high|
|8|00000100|256|Motor ETR over|–|Motor ETR over|–|Output current<br>low|
|9|00000200|512|Inverter overld.|–|Inverter overld.|–|Output freq.<br>high|
|10|00000400|1024|DC undervolt|–|DC undervolt|–|Output freq. low|
|11|00000800|2048|DC overvolt|–|DC overvolt|–|Brake check OK|
|12|00001000|4096|Short circuit|–|DC voltage low|–|Braking max|
|13|00002000|8192|Inrush fault|–|DC voltage high|–|Braking|
|14|00004000|16384|Mains ph. loss|–|Mains ph. loss|–|Out of speed<br>range|
|15|00008000|32768|AMA not OK|–|No motor|–|OVC active|
|16|00010000|65536|Live zero error|–|Live zero error|–|AC brake|
|17|00020000|131072|Internal fault|KTY error|10 V low|KTY Warn|Password time-<br>lock|
|18|00040000|262144|Brake overload|Fans error|Brake overload|Fans warn|Password pro-<br>tection|
|19|00080000|524288|U phase loss|ECB error|Brake resistor|ECB Warn|–|
|20|00100000|1048576|V phase loss|–|Brake IGBT|–|–|
|21|00200000|2097152|W phase loss|–|Speed limit|–|–|
|22|00400000|4194304|Fieldbus fault|–|Fieldbus fault|–|Unused|
|23|00800000|8388608|24 V supply low|–|24 V supply low|–|Unused|

![](_img/p0115-04.png){width=720px}

<span id="page-116"></span>

**Table 61: Description of Alarm Word, Warning Word, and Extended Status Word -** (continued)

|**Bit**|**Hex**|**Dec**|**Alarm word**<br>**(parameter**<br>**16-90 Alarm**<br>**Word)**|**Alarm word**<br>**2 (parameter**<br>**16-91 Alarm**<br>**Word 2)**|**Warning word**<br>**(parameter**<br>**16-92 Warning**<br>**Word)**|**Warning word**<br>**2 (parameter**<br>**16-93 Warning**<br>**Word 2)**|**Extended status**<br>**word (parame-**<br>**ter 16-94 Ext.**<br>**Status Word)**|
|---|---|---|---|---|---|---|---|
|24|01000000|16777216|Mains failure|–|Mains failure|–|Unused|
|25|02000000|33554432|1.8 V supply low|–|Current limit|–|Unused|
|26|04000000|67108864|Brake resistor|–|Low temp|–|Unused|
|27|08000000|134217728|Brake IGBT|–|Voltage limit|–|Unused|
|28|10000000|268435456|Option change|–|Encoder loss|–|Unused|
|29|20000000|536870912|Drive initialized|–|Output freq. lim.|–|Unused|
|30|40000000|1073741824|Safe stop (A68)|PTC 1 Safe stop<br>(A71)|Safe stop (W68)|PTC 1 Safe stop<br>(W71)|Unused|
|31|80000000|2147483648|Mech. brake low|Dangerous fail-<br>ure (A72)|Extended status<br>word|–|Unused|

The alarm words, warning words and extended status words can be read out via serial bus or optional fieldbus for diagnosis. See also parameter 16-94 Ext. Status Word.

## 8.5 Alarm and Warning Code List

**Table 62: Alarm/Warning Code List**

|**Number**|**Description**|**Warning**|**Alarm/trip**|**Alarm/triplock**|**Parameter**<br>**reference**|
|---|---|---|---|---|---|
|1|10 V low|X||||
|2|Live zero error|(X)|(X)||Parameter6-01<br>Live Zero Timeout<br>Function|
|3|No motor|(X)|||Parameter1-80<br>Function at Stop|
|4|Mains phase loss|(X)|(X)|(X)|Parameter14-12<br>Function at Mains<br>Imbalance|
|5|DC link voltage high|X||||
|6|DC link voltage low|X||||
|7|DC overvoltage|X|X|||
|8|DC undervoltage|X|X|||
|9|Inverter overloaded|X|X|||
|10|Motor overtempera-<br>ture|(X)|(X)||Parameter1-90<br>Motor Thermal<br>Protection|
|11|Motor thermistor<br>overtemperature|(X)|(X)||Parameter1-90<br>Motor Thermal<br>Protection|

![](_img/p0116-07.png){width=701px}

<span id="page-117"></span>

|**Number**|**Description**|**Warning**|**Alarm/trip**|**Alarm/triplock**|**Parameter**<br>**reference**|
|---|---|---|---|---|---|
|12|Torque limit|X|X|||
|13|Overcurrent|X|X|X||
|14|Earth fault|X|X|X||
|15|Hardware mismatch||X|X||
|16|Short circuit||X|X||
|17|Control word time-<br>out|(X)|(X)||Parameter8-04<br>Control Word<br>Timeout Function|
|22|Hoist mech. brake|||||
|23|Internal fan fault|X||||
|24|External fan fault|X|||Parameter14-53 Fan<br>Monitor|
|25|Brake resistor short-<br>circuited|X||||
|26|Brake resistor power<br>limit|(X)|(X)||Parameter2-13<br>Brake Power<br>Monitoring|
|27|Brake chopper<br>short-circuited|X|X|||
|28|Brake check|(X)|(X)||Parameter2-15<br>Brake Check|
|29|Heat sink temp|X|X|X||
|30|Motor phase U miss-<br>ing|(X)|(X)|(X)|Parameter4-58<br>Missing Motor Phase<br>Function|
|31|Motor phase V miss-<br>ing|(X)|(X)|(X)|Parameter4-58<br>Missing Motor Phase<br>Function|
|32|Motor phase W<br>missing|(X)|(X)|(X)|Parameter4-58<br>Missing Motor Phase<br>Function|
|33|Inrush fault||X|X||
|34|Fieldbus communi-<br>cation fault|X|X|||
|36|Mains failure|X|X|||
|38|Internal fault||X|X||
|39|Heat sink sensor||X|X||

<span id="page-118"></span>

|**Number**|**Description**|**Warning**|**Alarm/trip**|**Alarm/triplock**|**Parameter**<br>**reference**|
|---|---|---|---|---|---|
|40|Overload of digital<br>output terminal 27|(X)|||Parameter5-00<br>Digital I/O Mode,<br>parameter 5-01<br>Terminal 27 Mode|
|41|Overload of digital<br>output terminal 29|(X)|||Parameter5-00<br>Digital I/O Mode,<br>parameter 5-02<br>Terminal 29 Mode|
|42|Overload of digital<br>output on X30/6|(X)|||Parameter5-32<br>Term X30/6 Digi Out<br>(MCB 101)|
|42|Overload of digital<br>output on X30/7|(X)|||Parameter5-33<br>Term X30/7 Digi Out<br>(MCB 101)|
|46|Pwr. card supply||X|X||
|47|24 V supply low|X|X|X||
|48|1.8 V supply low||X|X||
|49|Speed limit|X||||
|50|AMA calibration<br>failed||X|||
|51|AMA check Unom<br>and Inom||X|||
|52|AMA low Inom||X|||
|53|AMA motor too big||X|||
|54|AMA motor too<br>small||X|||
|55|AMA parameter out<br>of range||X|||
|56|AMA interrupted by<br>user||X|||
|57|AMA timeout||X|||
|58|AMA internal fault|X|X|||
|59|Current limit|X||||
|61|Tracking error|(X)|(X)||Parameter4-30<br>Motor Feedback<br>Loss Function|
|62|Output frequency at<br>maximum limit|X||||
|63|Mechanical brake||(X)||Parameter2-20|
||low||||Release Brake<br>Current|

<span id="page-119"></span>

|**Number**|**Description**|**Warning**|**Alarm/trip**|**Alarm/triplock**|**Parameter**<br>**reference**|
|---|---|---|---|---|---|
|64|Voltage limit|X||||
|65|Control board<br>overtemperature|X|X|X||
|66|Heat sink tempera-<br>ture low|X||||
|67|Option configura-<br>tion has changed||X|||
|68|Safe stop|(X)|(X)<sup>(1)(1)</sup>||Parameter5-19<br>Terminal 37 Safe|
||||||Stop|
|69|Pwr. card temp||X|X||
|70|Illegal FC configura-<br>tion|||X||
|71|PTC 1 safe stop|X|X<sup>(1)</sup>||Parameter5-19<br>Terminal 37 Safe<br>Stop|
|72|Dangerous failure|||X<sup>(1)</sup>|Parameter5-19<br>Terminal 37 Safe<br>Stop|
|73|Safe stop auto<br>restart|||||
|77|Reduced power<br>mode|X|||Parameter14-59<br>Actual Number of<br>Inverter Units|
|79|Illegal PS config||X|X||
|80|The drive initialized<br>to default value||X|||
|81|CSIV corrupt|||||
|82|CSIV parameter error|||||
|85|Profibus/Profisafe er-<br>ror|||||
|90|Encoder loss|(X)|(X)||Parameter17-61<br>Feedback Signal<br>Monitoring|
|91|Analog input 54<br>wrong settings|||X|S202|
|100-199|See Operating In-<br>structions for MCO<br>305|||||
|243|Brake IGBT|X|X|||
|244|Heat sink temp|X|X|X||

![](_img/p0119-03.png){width=720px}

<span id="page-120"></span>

|**Number**|**Description**|**Warning**|**Alarm/trip**|**Alarm/triplock**|**Parameter**<br>**reference**|
|---|---|---|---|---|---|
|245|Heat sink sensor||X|X||
|246|Pwr.card supply||X|X||
|247|Pwr.card temp||X|X||
|248|Illegal PS config||X|X||
|250|New spare part|||X|Parameter14-23|
||||||Typecode Setting|
|251|New type code||X|X||

_1) Cannot be auto reset via parameter_ 14-20 Reset Mode _._

(X) Dependent on parameter.

## 8.6 Trip and Trip Lock

A trip occurs when an alarm has been issued. The trip coasts the motor and can be reset by pressing [ _Reset_ ] or by resetting via a digital input (parameter group 5-1* Digital I/O Mode). The event that caused the alarm cannot damage the drive or cause dangerous conditions.

A trip lock occurs when an alarm has been issued and there is a risk of damage to the drive or the connected parts. A trip lock situation can only be reset via power cycling.

**Table 63: LED Indication**

|Warning|Yellow|
|---|---|
|Alarm|Flashing red|
|Trip lock|Yellow and red|

## 8.7 LED Status

The VLT® PROFINET MCA 120 has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the interface, see <u>Table 64.</u>

**Table 64: LED Label**

|**LED label**|**Description**|
|---|---|
|MS|Module status, reflects the activity on the PROFINET.|
|NS1|Network status 1, reflects the activity on port 1.|
|NS2|Network status 2, reflects the activity on port 2.|

<span id="page-121"></span>

![](_img/p0121-01.png){width=682px}

**Figure 18: Overview of the VLT® PROFINET MCA 120 Option Module**

**Table 65: MS: Module Status**

|**State**|**LED**|
|---|---|
|No IP address assigned.|Off|
|No communication to the|Green|
|PROFINET module. The mod-<br>ule is waiting for a configuration<br>telegram from the controller.||
|I/O AR established|Solid green|
|Supervisor AR established, No I/|Green|
|O AR||
|Internal error|Red|
|Wink|Yellow|

**Table 66: NS1 + NS2: Network Status (1 per Port)**

|**State**|**LED**||**Description**|
|---|---|---|---|
|Power off|||No power or no link on the cor-<br>responding port.|
|Power on||Solid red|IP address conflict.|
|||Green|Waiting for configuration|
|Running||Green|In data exchange mode.|
|||Red|Wrong configuration|
|Data exchange||Yellow|No increment in "in Octets"<br>counter of corresponding port<br>in the last 60 s.|

During normal operation, the MS and at least 1 NS LED shows a constant green light.

**Wink command**

The interface responds to a wink command from the network by flashing all 3 LEDs yellow simultaneously.

<span id="page-122"></span>

## 8.8 No Communication with the Drive

If there is no communication with the drive, proceed with the following checks:

### Check the link status

The status of the Ethernet link can be directly identified using the LEDs when no BACnet connection is established. Verify presence of the link in parameter 12-10 Link Status.

Verify that the link is steadily present in parameter 12-11 Link Duration. The parameter shows the duration of the present link and is preset to 00:00:00:00 when the link is broken.

### Check the cabling

In rare cases of cabling misconfiguration, the option may show the presence of a link even if no communication is running. Exchange the cable if in doubt.

### Check the IP address

Verify that the option has a valid IP address in parameter 12-01 IP Address. If the option has identified a duplicate IP address, the NS LEDs are solid red. If the option is set up for BOOTP or DHCP, verify that a BOOTP or DHCP server is connected in parameter 12-04 DHCP Server. If no server is connected, the parameter shows 000.000.000.000.

## 8.9 Warning 34, Fieldbus Fault Appears

_Warning 34, Fieldbus Fault_ is not related to wiring. The warning appears when:

- there is no master communication for 60 s after power-up.

- the master is in stop mode.

- master communication is not established, or is configured incorrectly.

- the wiring is incorrect.

Troubleshooting:

- Check the master mode and master configuration.

- Check the wiring for correct master mode and communication.

<span id="page-123"></span>
