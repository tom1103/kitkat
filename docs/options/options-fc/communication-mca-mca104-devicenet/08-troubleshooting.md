# 8 Troubleshooting

## 8.1 LED Status

The 2 bicolor LEDs on the DeviceNet card indicate the status of DeviceNet communication:

- The lower LED (NS) indicates the net status.

- The upper LED (MS) indicates the module status.

![](_img/p0042-08.png){width=307px}

![](_img/p0042-09.png){width=313px}

**Illustration 8.1 LED Panel DeviceNet MCA 104**

![](_img/p0042-11.png){width=649px}

**Table 8.1 LED: Module Status (MS)**

<span id="page-43"></span>

![](_img/p0043-02.png){width=649px}

**Table 8.2 LED: Network Status (NS)**

## 8.2 No Communication with the Frequency Converter

When there is no communication with the frequency converter, proceed with the following checks:

1. Check that cabling is correct.

Check that the cables are connected to the correct terminals as shown in Illustration 8.2.

![](_img/p0043-08.png){width=307px}

![](_img/p0043-09.png){width=313px}

**Illustration 8.2 Correct Cabling**

2. The 24 V network voltage is applied.

3. The correct EDS file is installed. Download the [correct EDS file from www.danfoss.com/drives.](http://www.danfoss.com/drives)

4. Check that the bus connection is terminated at both ends.

If not, terminate the bus connection with termination resistors at the initial and final nodes. Refer to Illustration 8.3. Termination is performed between terminal 2 (CAN_L) and 4 (CAN_H) with a resistor: 121 Ω, 1% metal film, ¼ W.

![](_img/p0043-15.png){width=307px}

**Illustration 8.3 Topology**

- 8.3 Frequency Converter Does Not Respond to Control Signals

For Danfoss control word profile (instances 100/150 and 101/151), check that:

1. The control word is valid. When bit 10=0 in the control word, the frequency converter does not accept the control word, because the default setting is bit 10=1. Set bit 10=1 via the PLC.

2. The relationship between bits in the control word and the terminal I/O is correct. Check the logical relationship in the frequency converter.

   - Set the logic to bit 3=1 and digital input=1 to achieve a successful start.

Define the logical relationship in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select according to the following range of options. Select the FC control mode, digital input and/or bus communication, using

<span id="page-44"></span>

parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

The effect of control mode after the function of parameter 8-50 Coasting Select, parameter 8-51 Quick Stop Select, and parameter 8-52 DC Brake Select are shown in Table 8.3, Table 8.4, Table 8.5, and Table 8.6:

If [0] Digital input is selected, terminals control the coast and DC brake functions.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-Stop|
|0|1|Coast/DC brake/Q-Stop|
|1|0|No Coast/DC brake/Q-Stop|
|1|1|No Coast/DC brake/Q-Stop|

**Table 8.3 Parameter 8-50/51/52 Setting: [0] Digital Input**

If [1] Bus is selected, commands are activated only when given via the control word.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-Stop|
|0|1|No Coast/DC brake/Q-Stop|
|1|0|Coast/DC brake/Q-Stop|
|1|1|No Coast/DC brake/Q-Stop|

**Table 8.4 Parameter 8-50/51/52 Setting: [1] Bus**

If [2] Logic AND is selected, activate both signals to perform the function.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-Stop|
|0|1|No Coast/DC brake/Q-Stop|
|1|0|No Coast/DC brake/Q-Stop|
|1|1|No Coast/DC brake/Q-Stop|

**Table 8.5 Parameter 8-50/51/52 Setting: [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Coast/DC brake/Q-Stop|
|0|1|Coast/DC brake/Q-Stop|
|1|0|Coast/DC brake/Q-Stop|
|1|1|No Coast/DC brake/Q-Stop|

**Table 8.6 Parameter 8-50/51/52 Setting: [3] Logic OR**

**NOTICE**

**Coasting, Quick Stop, and DC brake functions are active for logic 0’.**

The effect of control mode after the function of parameter 8-53 Start Select and parameter 8-54 Reversing Select are shown in Table 8.7, Table 8.8, Table 8.9, and Table 8.10:

If [0] Digital Input is selected, terminals control the start and reversing functions.

|**Terminal**|**Bit 06/15**|**Function**|
|---|---|---|
|0|0|Stop/Counter-clockwise|
|0|1|Stop/Counter-clockwise|
|1|0|Start/Clockwise|
|1|1|Start/Clockwise|

**Table 8.7 Parameter 8-53/54 Setting: [0] Digital input**

If [1] Bus is selected, commands are activated only when given via the control word.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/Counter-clockwise|
|0|1|Start/Clockwise|
|1|0|Stop/Counter-clockwise|
|1|1|Start/Clockwise|

**Table 8.8 Parameter 8-53/54 Setting: [1] Bus**

If [2] Logic AND is selected, activate both signals to perform the function.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/Counter-clockwise|
|0|1|Stop/Counter-clockwise|
|1|0|Stop/Counter-clockwise|
|1|1|Start/Clockwise|

**Table 8.9 Parameter 8-53/54 Setting: [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

|**Terminal**|**Bit 02/03/04**|**Function**|
|---|---|---|
|0|0|Stop/Counter-clockwise|
|0|1|Start/Clockwise|
|1|0|Start/Clockwise|
|1|1|Start/Clockwise|

**Table 8.10 Parameter 8-53/54 Setting: [3] Logic OR**

The effect of control mode after the function of parameter 8-55 Set-up Select and parameter 8-56 Preset Reference Select are shown in Table 8.11, Table 8.12, Table 8.13, and Table 8.14:

If [0] Digital input is selected, the terminals control the setup and preset reference functions.

<span id="page-45"></span>

|**Terminal**||**Bit 00/**|**01, 13/14 **|**Function**|
|---|---|---|---|---|
|Msb|Lsb|Msb|Lsb|Preset reference, set-up<br>number|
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

**Table 8.11 Parameter 8-55/56 Setting: [0] Digital input**

If [1] Bus is selected, commands are activated only when given via the control word.

|**Terminal**||**Bit 00/**|**01, 13/14 **|**Function**|
|---|---|---|---|---|
|Msb|Lsb|Msb|Lsb|Preset reference, set-up<br>number|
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

**Table 8.12 Parameter 8-55/56 Setting: [1] Bus**

If [2] Logic AND is selected, activate both signals to perform the function.

|**Terminal**||**Bit 00/**|**01, 13/14 **|**Function**|
|---|---|---|---|---|
|**Msb**|**Lsb**|**Msb**|**Lsb**|**Preset reference, Set-up**<br>**number**|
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

**Table 8.13 Parameter 8-55/56: [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

|**Terminal**||**Bit 00**|**/01, 13/14 **|**Function**|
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

**Table 8.14 Parameter 8-55/56 Setting: [3] Logic OR**

<span id="page-46"></span>

## 8.4 Warnings and Alarms

**NOTICE**

**Refer to the relevant operating instructions for an overview of warning and alarm types and for the full list of warnings and alarms.**

Alarm word, warning word, and DeviceNet warning word are shown on the frequency converter display in hex format. When there is more than 1 warning or alarm, the sum of all warnings or alarms is shown. Alarm word, warning word, and DeviceNet warning word can also be shown using the serial bus in parameter 16-90 Alarm Word, parameter 16-92 Warning Word, and parameter 16-05 Main Actual Value [%].

|**Bit (Hex)**|**Alarm word**|**Alarm number**|**Major/**|**Recoverable/**|
|---|---|---|---|---|
||**(parameter 16-90 Alarm Word)**||**minor alarm**|**unrecoverable alarm**|
|00000001|Unused|–|–|–|
|00000002|Drive overtemperature|29|Major|Recoverable|
|00000004|Ground fault|14|Major|Unrecoverable|
|00000008|Unused|–|–|–|
|00000010|Control word timeout|18|Minor|Recoverable|
|00000020|Overcurrent|13|Major|Unrecoverable|
|00000040|Torque limit|12|Major|Recoverable|
|00000080|Motor thermistor over temp.|11|Major|Recoverable|
|00000100|Motor ETR overtemperature|10|Major|Recoverable|
|00000200|Inverter overloaded|9|Major|Recoverable|
|00000400|DC link undervoltage|8|Major|Recoverable|
|00000800|DC link overvoltage|7|Major|Recoverable|
|00001000|Short circuit|16|Major|Unrecoverable|
|00002000|Inrush fault|33|Major|Recoverable|
|00004000|Mains phase loss|4|Major|Unrecoverable|
|00008000|AMA not OK|50|Major|Recoverable|
|00010000|Live zero error|2|Major|Recoverable|
|00020000|Internal fault|38|Major|Unrecoverable|
|00040000|Brake resistor power limit|26|Major|Unrecoverable|
|00080000|Motor phase U is missing|30|Major|Unrecoverable|
|00100000|Motor phase V is missing|31|Major|Unrecoverable|
|00200000|Motor phase W is missing|32|Major|Unrecoverable|
|00400000|Fieldbus comm. fault|34|Major|Recoverable|
|00800000|24 V supply fault|47|Major|Unrecoverable|
|01000000|Mains failure|36|Major|Recoverable|
|02000000|1.8 V supply fault|48|Major|Unrecoverable|
|04000000|Brake resistor short circuit|25|Major|Recoverable|
|08000000|Brake chopper fault|27|Major|Recoverable|
|10000000|Unused|–|–|–|
|20000000|Unused|–|–|–|
|40000000|Unused|–|–|–|
|80000000|Unused|–|–|–|

**Table 8.15 Alarm Word**

<span id="page-47"></span>

|**Bit (Hex)**|**Warning word**<br>**(parameter 16-92 Warning**<br>**Word)**|**Warning**<br>**number**|
|---|---|---|
|00000001|Unused|–|
|00000002|Drive over temperature|29|
|00000004|Ground fault|14|
|00000008|Unused|–|
|00000010|Control word timeout|18|
|00000020|Overcurrent|13|
|00000040|Torque limit|12|
|00000080|Motor thermistor over temp.|11|
|00000100|Motor ETR overtemperature|10|
|00000200|Inverter overloaded|9|
|00000400|DC link undervoltage|8|
|00000800|DC link overvoltage|7|
|00001000|DC-link voltage low|6|
|00002000|DC-link voltage high|5|
|00004000|Mains phase loss|4|
|00008000|No motor|3|
|00010000|Live zero error|2|
|00020000|10 V low|1|
|00040000|Brake resistor power limit|26|
|00080000|Brake resistor short circuit|25|
|00100000|Brake chopper fault|27|
|00200000|Speed limit|49|
|00400000|Fieldbus comm. fault|34|
|00800000|24 V supply fault|47|
|01000000|Mains failure|36|
|02000000|Current limit|59|
|04000000|Unused|–|
|08000000|Unused|–|
|10000000|Unused|–|
|20000000|Unused|–|
|40000000|Unused|–|
|80000000|Warning word 2 (ext. stat.<br>word)|–|

**Table 8.16 Warning Word**

<span id="page-48"></span>

<span id="page-49"></span>

<span id="page-50"></span>

![](_img/p0050-00.png){width=140px}

Danfoss can accept no responsibility for possible errors in catalogues, brochures and other printed material. Danfoss reserves the right to alter its products without notice. This also applies to products already on order provided that such alterations can be made without subsequential changes being necessary in specifications already agreed. All trademarks in this material are property of the respective companies. Danfoss and the Danfoss logotype are trademarks of Danfoss A/S. All rights reserved. Danfoss A/S Ulsnaes 1 DK-6300 Graasten [vlt-drives.danfoss.com](http://vlt-drives.danfoss.com)

130R0618 MG92F102 *MG92F102*
