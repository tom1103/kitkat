# 8 Troubleshooting

## 8.1 Diagnosis

VLT<sup>®</sup> PROFIBUS DP MCA 101 provides a flexible way of performing diagnosis of slave units, based on diagnosis messages.

**Selecting control mode for parameter 8-50 Coasting Select, parameter 8-51 Quick Stop Select, and parameter 8-52 DC Brake Select:** If [0] Digital input is selected, the terminals control the coast and DC brake functions.

**NOTICE**

During normal cyclic data exchange:

1. The slave sets a diagnosis bit, which requests the master to send a diagnosis message during the next scan cycle, instead of the normal data exchange.

2. The slave answers the master with a diagnosis message consisting of standard diagnosis information, 6 bytes, and possibly extended, vendor-specific, diagnosis information. The standard diagnosis messages cover a limited range of general diagnosis possibilities, whereas the extended diagnosis function offers detailed messaging specific to the frequency converter.

See chapter 8.3 Warnings and Alarms for the extended diagnosis messages for the frequency converter. A master or a network analyzing tool is able to translate these diagnosis words into real text messages using the GSD file.

**Coasting, quick stop, and DC brake functions are active for logic 0.**

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-stop|
|0|1|Coast/DC brake/Q-stop|
|1|0|No coast/DC brake/Q-stop|
|1|1|No coast/DC brake/Q-stop|

**Table 8.1 [0] Digital Input**

If [1] Serial communication is selected, commands are activated only when given via serial communication.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-stop|
|0|1|No coast/DC brake/Q-stop|
|1|0|Coast/DC brake/Q-stop|
|1|1|No coast/DC brake/Q-stop|

**NOTICE**

**DP-V1 diagnosis is supported for PROFIBUS SW version 2.X and later versions. The default setting of the PROFIBUS option is DP-V1 diagnosis. When DP-V0 diagnosis is required, change the setting under DP slave Properties.**

## 8.2 No Response to Control Signals

Check that:

- The control word is valid. When bit 10=0 in the control word, the frequency converter does not accept the control word. The default setting is bit 10=1. Set bit 10=1 via the PLC.

- The relationship between bits in the control word and the terminal I/Os is correct. Check the logical relationship in the frequency converter. Set the logic to bit 3=1 and digital input=1 to achieve a successful start.

Select the FC control mode, digital input, and/or serial communication, using parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

**Table 8.2 [1] Serial Communication**

If [2] Logic AND is selected, activate both signals to perform the function.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-stop|
|0|1|No coast/DC brake/Q-stop|
|1|0|No coast/DC brake/Q-stop|
|1|1|No coast/DC brake/Q-stop|

**Table 8.3 [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-stop|
|0|1|Coast/DC brake/Q-stop|
|1|0|Coast/DC brake/Q-stop|
|1|1|No coast/DC brake/Q-stop|

**Table 8.4 [3] Logic OR**

<span id="page-56"></span>

**Selecting control mode for parameter 8-53 Start Select and parameter 8-54 Reversing Select:**

If [0] Digital input is selected, the terminals control the start and reversing functions.

|**Terminal**|**Bit 06/15**|**Function**|
|---|---|---|
|0|0|Stop/clockwise|
|0|1|Stop/counterclockwise|
|1|0|Start/clockwise|
|1|1|Start/clockwise|

**Table 8.5 [0] Digital Input**

If [1] Serial communication is selected, activate commands only when given via serial communication.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/counterclockwise|
|0|1|Start/clockwise|
|1|0|Stop/counterclockwise|
|1|1|Start/clockwise|

**Table 8.6 [1] Serial Communication**

If [2] Logic AND is selected, activate both signals to perform the function.

**Selecting control mode for parameter 8-55 Set-up Select and parameter 8-56 Preset Reference Select:** If [0] Digital input is selected, the terminals control the setup and preset reference functions.

|**Terminal**||**Bit 00**|**/01, 13/14 **|**Function**|
|---|---|---|---|---|
|**Msb**|**Lsb**|**Msb**|**Lsb**|**Preset reference, set-up**<br>**number**|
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

**Table 8.9 [0] Digital Input**

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/counterclockwise|
|0|1|Stop/counterclockwise|
|1|0|Stop/counterclockwise|
|1|1|Start/clockwise|

**Table 8.7 [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/counterclockwise|
|0|1|Start/clockwise|
|1|0|Start/clockwise|
|1|1|Start/clockwise|

**Table 8.8 [3] Logic OR**

If [1] Serial communication is selected, activate commands only when given via serial communication.

|**Terminal**||**Bit 00**|**/01, 13/14 **|**Function**|
|---|---|---|---|---|
|**Msb**|**Lsb**|**Msb**|**Lsb**|**Preset reference, set-up**<br>**number**|
|0|0|0|0|1|
|0|0|0|1|2|
|0|0|1|0|3|
|0|0|1|1|4|
|0|1|0|0|1|
|0|1|0|1|2|
|0|1|1|0|3|
|0|1|1|1|4|
|1|0|0|0|1|
|1|0|0|1|2|
|1|0|1|0|3|
|1|0|1|1|4|
|1|1|0|0|1|
|1|1|0|1|2|
|1|1|1|0|3|
|1|1|1|1|4|

**Table 8.10 [1] Serial Communication**

If [2] Logic AND is selected, activate both signals to perform the function.

<span id="page-57"></span>

|**Terminal**||**Bit 00/**|**01, 13/14 **|**Function**|
|---|---|---|---|---|
|**Msb**|**Lsb**|**Msb**|**Lsb**|**Preset reference, set-up**<br>**number**|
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

**Table 8.11 [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

|**Terminal**||**Bit 00/**|**01, 13/14 **|**Function**|
|---|---|---|---|---|
|**Msb**|**Lsb**|**Msb**|**Lsb**|**Preset reference, set-up**<br>**number**|
|0|0|0|0|1|
|0|0|0|1|2|
|0|0|1|0|3|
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
|1|1|0|1|4|
|1|1|1|0|4|

**Table 8.12 [3] Logic OR**

<span id="page-58"></span>

## 8.3 Warnings and Alarms

**NOTICE**

**Refer to the relevant operating instructions for an overview of warning and alarm types, and for the full list of warnings and alarms.**

Alarm word, warning word, and PROFIBUS warning word are shown on the frequency converter display in hex format. When there is more than 1 warning or alarm, the sum of all warnings or alarms is shown. Alarm word, warning word, and PROFIBUS warning word can also be shown using the fieldbus in parameter 16-90 Alarm Word, parameter 16-92 Warning Word, and parameter 9-53 Profibus Warning Word.

|**Bit (hex)**|**Dec**|**Unit**<br>**diagnose bit**|**Alarm word (parameter 16-90 Alarm**<br>**Word)**|**Alarm word 2**|**Alarm**<br>**number**|
|---|---|---|---|---|---|
|00000001|1|48|Brake check|ServiceTrip, Read/Write|28|
|00000002|2|49|Power card overtemperature|ServiceTrip (reserved)|29|
|00000004|4|50|Earth fault|ServiceTrip, Typecode/<br>Sparepart|14|
|00000008|8|51|Control card over temperature|ServiceTrip (reserved)|65|
|00000010|16|52|Control word timeout|ServiceTrip (reserved)|18|
|00000020|32|53|Over current|–|13|
|00000040|64|54|Torque limit|–|12|
|00000080|128|55|Motor thermistor over temp.|–|11|
|00000100|256|40|Motor ETR over temperature|–|10|
|00000200|512|41|Inverter overloaded|–|9|
|00000400|1024|42|DC-link undervoltage|–|8|
|00000800|2048|43|DC-link overvoltage|–|7|
|00001000|4096|44|Short circuit|–|16|
|00002000|8192|45|Inrush fault|–|33|
|00004000|16384|46|Mains phase loss|–|4|
|00008000|32768|47|AMA not OK|–|50|
|00010000|65536|32|Live zero error|–|2|
|00020000|131072|33|Internal fault|KTY error|38|
|00040000|262144|34|Brake overload|Fans error|26|
|00080000|524288|35|Motor phase U is missing|ECB error|30|
|00100000|1048576|36|Motor phase V is missing|–|31|
|00200000|2097152|37|Motor phase W is missing|–|32|
|00400000|4194304|38|Fieldbus comm. fault|–|34|
|00800000|8388608|39|24 V supply fault|–|47|
|01000000|16777216|24|Mains failure|–|36|
|02000000|33554432|25|1.8 V supply fault|–|48|
|04000000|67108864|26|Brake resistor short circuit|–|25|
|08000000|134217728|27|Brake chopper fault|–|27|
|10000000|268435456|28|Option change|–|67|
|20000000|536870912|29|Drive initialisation|–|80|
|40000000|1073741824|30|Safe stop|PTC 1 Safe Stop (A71)|68|
|80000000|2147483648|31|Mechanical brake low|Dangerous Failure (A72)|63|

**Table 8.13 Parameter 16-90 Alarm Word**

<span id="page-59"></span>

|**Bit (hex)**|**Dec**|**Unit**<br>**diagnose bit**|**Warning word (parameter 16-92 Warning**<br>**Word)**|**Warning word 2**|**Warning**<br>**number**|
|---|---|---|---|---|---|
|00000001|1|112|Brake check|–|28|
|00000002|2|113|Power card overtemperature|–|29|
|00000004|4|114|Earth fault|–|14|
|00000008|8|115|Control card|–|65|
|00000010|16|116|Control word timeout|–|18|
|00000020|32|117|Over current|–|13|
|00000040|64|118|Torque limit|–|12|
|00000080|128|119|Motor thermistor over temp.|–|11|
|00000100|256|104|Motor ETR over temperature|–|10|
|00000200|512|105|Inverter overloaded|–|9|
|00000400|1024|106|DC-link undervoltage|–|8|
|00000800|2048|107|DC-link overvoltage|–|7|
|00001000|4096|108|DC -link voltage low|–|6|
|00002000|8192|109|DC -link voltage high|–|5|
|00004000|16384|110|Mains phase loss|–|4|
|00008000|32768|111|No motor|–|3|
|00010000|65536|96|Live zero error|–|2|
|00020000|131072|97|10 V low|KTY Warn|1|
|00040000|262144|98|Brake overload|Fans Warn|26|
|00080000|524288|99|Brake resistor short circuit|ECB Warn|25|
|00100000|1048576|100|Brake chopper fault|–|27|
|00200000|2097152|101|Speed limit|–|49|
|00400000|4194304|102|Fieldbus comm. fault|–|34|
|00800000|8388608|103|24 V supply fault|–|47|
|01000000|16777216|88|Mains failure|–|36|
|02000000|33554432|89|Current limit|–|59|
|04000000|67108864|90|Low temperature|–|66|
|08000000|134217728|91|Voltage limit|–|64|
|10000000|268435456|92|Encoder loss|–|61|
|20000000|536870912|93|Output frequency limit|–|62|
|40000000|1073741824|94|Unused|PTC 1 Safe Stop (W71)|–|
|80000000|2147483648|95|Warning word 2 (ext. stat. word)|–|–|

**Table 8.14 Parameter 16-92 Warning Word**

<span id="page-60"></span>

|**Bit**|**hex**|**Dec**|**Extended status word**<br>**(parameter 16-94 Ext.**<br>**Status Word)**|
|---|---|---|---|
|0|00000001|1|Ramping|
|1|00000002|2|AMA running|
|2|00000004|4|Start CW/CCW|
|3|00000008|8|Slow down|
|4|00000010|16|Catch up|
|5|00000020|32|Feedback high|
|6|00000040|64|Feedback low|
|7|00000080|128|Output current high|
|8|00000100|256|Output current low|
|9|00000200|512|Output freq hgh|
|10|00000400|1024|Output freq low|
|11|00000800|2048|Brake check OK|
|12|00001000|4096|Braking max|
|13|00002000|8192|Braking|
|14|00004000|16384|Out of speed range|
|15|00008000|32768|OVC active|
|16|00010000|65536|AC brake|
|17|00020000|131072|Password timelock|
|18|00040000|262144|Password protection|
|19|00080000|524288|–|
|20|00100000|1048576|–|
|21|00200000|2097152|–|
|22|00400000|4194304|Unused|
|23|00800000|8388608|Unused|
|24|01000000|16777216|Unused|
|25|02000000|33554432|Unused|
|26|04000000|67108864|Unused|
|27|08000000|134217728|Unused|
|28|10000000|268435456|Unused|
|29|20000000|536870912|Unused|
|30|40000000|1073741824|Unused|
|31|80000000|2147483648|Unused|

**Table 8.15 Extended Status Word**

|**Bit (hex)**|**Unit**<br>**diagnose**<br>**bit**|**PROFIBUS warning word**<br>**(parameter 9-53 Profibus Warning**<br>**Word)**|
|---|---|---|
|00000001|160|Connection with DP-master is not OK.|
|00000002|161|Unused.|
|00000004|162|FDL (fieldbus data link layer) is not OK.|
|00000008|163|Clear data command received.|
|00000010|164|Actual value is not updated.|
|00000020|165|Baud rate search.|
|00000040|166|PROFIBUS ASIC is not transmitting.|
|00000080|167|Initializing of PROFIBUS is not OK.|
|00000100|152|Frequency converter is tripped.|
|00000200|153|Internal CAN error.|
|00000400|154|Wrong configuration data from PLC.|
|00000800|155|Wrong ID sent by PLC.|
|00001000|156|Internal fault occurred.|
|00002000|157|Not configured.|
|00004000|158|Timeout active.|
|00008000|159|Warning 34, Fieldbus faultactive|

**Table 8.16 Parameter 9-53 Profibus Warning Word**

|**Bit (hex)**|**Communication option STW**<br>**(parameter 16-84 Comm. Option STW)**|
|---|---|
|00000001|Parameterization OK.|
|00000002|Configuration OK.|
|00000004|Clear mode active.|
|00000008|Baud rate search.|
|00000010|Waiting for parameterization.|
|00000020|Waiting for configuration.|
|00000040|In data exchange.|
|00000080|Not used.|
|00000100|Not used.|
|00000200|Not used.|
|00000400|Not used.|
|00000800|MCL2/1 connected.|
|00001000|MCL2/2 connected.|
|00002000|MCL2/3 connected.|
|00004000|Data transport active.|
|00008000|Unused.|

**Table 8.17 Parameter 16-84 Comm. Option STW**

**NOTICE**

**Parameter 16-84 Comm. Option STW is not part of extended diagnosis.**

For diagnosis, read out the alarm words, warning words, and extended status words via fieldbus or optional fieldbus.

## 8.4 Fault Messages via DP Diagnosis

The standard DP function features an online diagnosis, which is active during DP initialization and data exchange mode.

<span id="page-61"></span>

## 8.5 Extended Diagnosis

Receive the extended diagnosis function, alarm, and warning information from the frequency converter. The setting of parameter 8-07 Diagnosis Trigger determines which frequency converter events trigger the extended diagnosis function:

- When parameter 8-07 Diagnosis Trigger is set to [0] Disable, no extended diagnosis data is sent regardless of whether it appears in the frequency converter or not.

- When parameter 8-07 Diagnosis Trigger is set to [1] Alarms, extended diagnosis data is sent when 1 or more alarms arrive in the alarm parameter 16-90 Alarm Word or parameter 9-53 Profibus Warning Word.

When parameter 8-06 Reset Control Word Timeout is set to [2] Alarms/Warnings, extended diagnosis data is sent if 1 or more alarms/warnings arrive in the alarm parameter 16-90 Alarm Word or parameter 9-53 Profibus Warning Word, or in the warning parameter 16-92 Warning Word.

The extended diagnosis sequence is as follows:

If an alarm or warning appears, the frequency converter sends a high-priority message to the master via the output data telegram. The master then sends a request for extended diagnosis information, to which the frequency converter replies. When the alarm or warning disappears, the frequency converter again sends a message to the master, and on the following request from the master, returns a standard DP diagnosis frame (6 bytes).

|**Byte**|**Bit**<br>**number**|**Name**|
|---|---|---|
|0–5|–|Standard DP diagnosis data.|
|6|–|PDU length.|
|7|0–7|Status type=0x81.|
|8|8–15|Slot=0.|
|9|16–23|Status information.|
|10|24–31|Parameter 16-90 Alarm Word.|
|11|32–39|Parameter 16-90 Alarm Word.|
|12|40–47|Parameter 16-90 Alarm Word.|
|13|48–55|Parameter 16-90 Alarm Word.|
|14|56–63|Reserved for future use.|
|15|64–71|Reserved for future use.|
|16|72–79|Reserved for future use.|
|17|80–87|Reserved for future use.|
|18|88–95|Parameter 16-92 Warning Word.|
|19|96–103|Parameter 16-92 Warning Word.|
|20|104–111|Parameter 16-92 Warning Word.|
|21|112–119|Parameter 16-92 Warning Word.|
|22|120–127|Reserved for future use.|
|23|128–135|Reserved for future use.|
|24|136–143|Reserved for future use.|
|25|144–151|Reserved for future use.|
|26|152–159|Parameter 9-53 Profibus Warning Word.|
|27|160–167|Parameter 9-53 Profibus Warning Word.|
|28|168–175|Reserved for future use.|
|29|176–183|Reserved for future use.|
|30<br>31|184–191<br>192–199|Reserved for future use.<br>Reserved for future use.|

**Table 8.18 Content of the Extended Diagnosis Frame**

<span id="page-62"></span>

<span id="page-63"></span>

<span id="page-64"></span>

![](_img/p0064-00.png){width=140px}

Danfoss can accept no responsibility for possible errors in catalogues, brochures and other printed material. Danfoss reserves the right to alter its products without notice. This also applies to products already on order provided that such alterations can be made without subsequential changes being necessary in specifications already agreed. All trademarks in this material are property of the respective companies. Danfoss and the Danfoss logotype are trademarks of Danfoss A/S. All rights reserved. Danfoss A/S Ulsnaes 1 DK-6300 Graasten [vlt-drives.danfoss.com](http://vlt-drives.danfoss.com)

130R0591 MG37G202 *MG37G202*
