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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-Stop</td></tr>
<tr><td>0</td><td>1</td><td>Coast/DC brake/Q-Stop</td></tr>
<tr><td>1</td><td>0</td><td>No Coast/DC brake/Q-Stop</td></tr>
<tr><td>1</td><td>1</td><td>No Coast/DC brake/Q-Stop</td></tr>
</table>
</div>

**Table 8.3 Parameter 8-50/51/52 Setting: [0] Digital Input**

If [1] Bus is selected, commands are activated only when given via the control word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-Stop</td></tr>
<tr><td>0</td><td>1</td><td>No Coast/DC brake/Q-Stop</td></tr>
<tr><td>1</td><td>0</td><td>Coast/DC brake/Q-Stop</td></tr>
<tr><td>1</td><td>1</td><td>No Coast/DC brake/Q-Stop</td></tr>
</table>
</div>

**Table 8.4 Parameter 8-50/51/52 Setting: [1] Bus**

If [2] Logic AND is selected, activate both signals to perform the function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-Stop</td></tr>
<tr><td>0</td><td>1</td><td>No Coast/DC brake/Q-Stop</td></tr>
<tr><td>1</td><td>0</td><td>No Coast/DC brake/Q-Stop</td></tr>
<tr><td>1</td><td>1</td><td>No Coast/DC brake/Q-Stop</td></tr>
</table>
</div>

**Table 8.5 Parameter 8-50/51/52 Setting: [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-Stop</td></tr>
<tr><td>0</td><td>1</td><td>Coast/DC brake/Q-Stop</td></tr>
<tr><td>1</td><td>0</td><td>Coast/DC brake/Q-Stop</td></tr>
<tr><td>1</td><td>1</td><td>No Coast/DC brake/Q-Stop</td></tr>
</table>
</div>

**Table 8.6 Parameter 8-50/51/52 Setting: [3] Logic OR**

**NOTICE**

**Coasting, Quick Stop, and DC brake functions are active for logic 0’.**

The effect of control mode after the function of parameter 8-53 Start Select and parameter 8-54 Reversing Select are shown in Table 8.7, Table 8.8, Table 8.9, and Table 8.10:

If [0] Digital Input is selected, terminals control the start and reversing functions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 06/15</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/Counter-clockwise</td></tr>
<tr><td>0</td><td>1</td><td>Stop/Counter-clockwise</td></tr>
<tr><td>1</td><td>0</td><td>Start/Clockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/Clockwise</td></tr>
</table>
</div>

**Table 8.7 Parameter 8-53/54 Setting: [0] Digital input**

If [1] Bus is selected, commands are activated only when given via the control word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/Counter-clockwise</td></tr>
<tr><td>0</td><td>1</td><td>Start/Clockwise</td></tr>
<tr><td>1</td><td>0</td><td>Stop/Counter-clockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/Clockwise</td></tr>
</table>
</div>

**Table 8.8 Parameter 8-53/54 Setting: [1] Bus**

If [2] Logic AND is selected, activate both signals to perform the function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/Counter-clockwise</td></tr>
<tr><td>0</td><td>1</td><td>Stop/Counter-clockwise</td></tr>
<tr><td>1</td><td>0</td><td>Stop/Counter-clockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/Clockwise</td></tr>
</table>
</div>

**Table 8.9 Parameter 8-53/54 Setting: [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/Counter-clockwise</td></tr>
<tr><td>0</td><td>1</td><td>Start/Clockwise</td></tr>
<tr><td>1</td><td>0</td><td>Start/Clockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/Clockwise</td></tr>
</table>
</div>

**Table 8.10 Parameter 8-53/54 Setting: [3] Logic OR**

The effect of control mode after the function of parameter 8-55 Set-up Select and parameter 8-56 Preset Reference Select are shown in Table 8.11, Table 8.12, Table 8.13, and Table 8.14:

If [0] Digital input is selected, the terminals control the setup and preset reference functions.

<span id="page-45"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bit 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Msb</td><td>Lsb</td><td>Msb</td><td>Lsb</td><td>Preset reference, set-up number</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>0</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
</table>
</div>

**Table 8.11 Parameter 8-55/56 Setting: [0] Digital input**

If [1] Bus is selected, commands are activated only when given via the control word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bit 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Msb</td><td>Lsb</td><td>Msb</td><td>Lsb</td><td>Preset reference, set-up number</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
</table>
</div>

**Table 8.12 Parameter 8-55/56 Setting: [1] Bus**

If [2] Logic AND is selected, activate both signals to perform the function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bit 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Preset reference, Set-up number</strong></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
</table>
</div>

**Table 8.13 Parameter 8-55/56: [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bit 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Preset reference, set-up number</strong></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>0</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>4</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>4</td></tr>
</table>
</div>

**Table 8.14 Parameter 8-55/56 Setting: [3] Logic OR**

<span id="page-46"></span>

## 8.4 Warnings and Alarms

**NOTICE**

**Refer to the relevant operating instructions for an overview of warning and alarm types and for the full list of warnings and alarms.**

Alarm word, warning word, and DeviceNet warning word are shown on the frequency converter display in hex format. When there is more than 1 warning or alarm, the sum of all warnings or alarms is shown. Alarm word, warning word, and DeviceNet warning word can also be shown using the serial bus in parameter 16-90 Alarm Word, parameter 16-92 Warning Word, and parameter 16-05 Main Actual Value [%].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (Hex)</strong></th><th><strong>Alarm word</strong><br><strong>(parameter 16-90 Alarm Word)</strong></th><th><strong>Alarm number</strong></th><th><strong>Major/</strong><br><strong>minor alarm</strong></th><th><strong>Recoverable/</strong><br><strong>unrecoverable alarm</strong></th></tr>
<tr><td>00000001</td><td>Unused</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>00000002</td><td>Drive overtemperature</td><td>29</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00000004</td><td>Ground fault</td><td>14</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>00000008</td><td>Unused</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>00000010</td><td>Control word timeout</td><td>18</td><td>Minor</td><td>Recoverable</td></tr>
<tr><td>00000020</td><td>Overcurrent</td><td>13</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>00000040</td><td>Torque limit</td><td>12</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00000080</td><td>Motor thermistor over temp.</td><td>11</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00000100</td><td>Motor ETR overtemperature</td><td>10</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00000200</td><td>Inverter overloaded</td><td>9</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00000400</td><td>DC link undervoltage</td><td>8</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00000800</td><td>DC link overvoltage</td><td>7</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00001000</td><td>Short circuit</td><td>16</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>00002000</td><td>Inrush fault</td><td>33</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00004000</td><td>Mains phase loss</td><td>4</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>00008000</td><td>AMA not OK</td><td>50</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00010000</td><td>Live zero error</td><td>2</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00020000</td><td>Internal fault</td><td>38</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>00040000</td><td>Brake resistor power limit</td><td>26</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>00080000</td><td>Motor phase U is missing</td><td>30</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>00100000</td><td>Motor phase V is missing</td><td>31</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>00200000</td><td>Motor phase W is missing</td><td>32</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>00400000</td><td>Fieldbus comm. fault</td><td>34</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>00800000</td><td>24 V supply fault</td><td>47</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>01000000</td><td>Mains failure</td><td>36</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>02000000</td><td>1.8 V supply fault</td><td>48</td><td>Major</td><td>Unrecoverable</td></tr>
<tr><td>04000000</td><td>Brake resistor short circuit</td><td>25</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>08000000</td><td>Brake chopper fault</td><td>27</td><td>Major</td><td>Recoverable</td></tr>
<tr><td>10000000</td><td>Unused</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>20000000</td><td>Unused</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>40000000</td><td>Unused</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>80000000</td><td>Unused</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

**Table 8.15 Alarm Word**

<span id="page-47"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (Hex)</strong></th><th><strong>Warning word</strong><br><strong>(parameter 16-92 Warning Word)</strong></th><th><strong>Warning number</strong></th></tr>
<tr><td>00000001</td><td>Unused</td><td>–</td></tr>
<tr><td>00000002</td><td>Drive over temperature</td><td>29</td></tr>
<tr><td>00000004</td><td>Ground fault</td><td>14</td></tr>
<tr><td>00000008</td><td>Unused</td><td>–</td></tr>
<tr><td>00000010</td><td>Control word timeout</td><td>18</td></tr>
<tr><td>00000020</td><td>Overcurrent</td><td>13</td></tr>
<tr><td>00000040</td><td>Torque limit</td><td>12</td></tr>
<tr><td>00000080</td><td>Motor thermistor over temp.</td><td>11</td></tr>
<tr><td>00000100</td><td>Motor ETR overtemperature</td><td>10</td></tr>
<tr><td>00000200</td><td>Inverter overloaded</td><td>9</td></tr>
<tr><td>00000400</td><td>DC link undervoltage</td><td>8</td></tr>
<tr><td>00000800</td><td>DC link overvoltage</td><td>7</td></tr>
<tr><td>00001000</td><td>DC-link voltage low</td><td>6</td></tr>
<tr><td>00002000</td><td>DC-link voltage high</td><td>5</td></tr>
<tr><td>00004000</td><td>Mains phase loss</td><td>4</td></tr>
<tr><td>00008000</td><td>No motor</td><td>3</td></tr>
<tr><td>00010000</td><td>Live zero error</td><td>2</td></tr>
<tr><td>00020000</td><td>10 V low</td><td>1</td></tr>
<tr><td>00040000</td><td>Brake resistor power limit</td><td>26</td></tr>
<tr><td>00080000</td><td>Brake resistor short circuit</td><td>25</td></tr>
<tr><td>00100000</td><td>Brake chopper fault</td><td>27</td></tr>
<tr><td>00200000</td><td>Speed limit</td><td>49</td></tr>
<tr><td>00400000</td><td>Fieldbus comm. fault</td><td>34</td></tr>
<tr><td>00800000</td><td>24 V supply fault</td><td>47</td></tr>
<tr><td>01000000</td><td>Mains failure</td><td>36</td></tr>
<tr><td>02000000</td><td>Current limit</td><td>59</td></tr>
<tr><td>04000000</td><td>Unused</td><td>–</td></tr>
<tr><td>08000000</td><td>Unused</td><td>–</td></tr>
<tr><td>10000000</td><td>Unused</td><td>–</td></tr>
<tr><td>20000000</td><td>Unused</td><td>–</td></tr>
<tr><td>40000000</td><td>Unused</td><td>–</td></tr>
<tr><td>80000000</td><td>Warning word 2 (ext. stat. word)</td><td>–</td></tr>
</table>
</div>

**Table 8.16 Warning Word**

<span id="page-48"></span>

<span id="page-49"></span>

<span id="page-50"></span>

![](_img/p0050-00.png){width=140px}

Danfoss can accept no responsibility for possible errors in catalogues, brochures and other printed material. Danfoss reserves the right to alter its products without notice. This also applies to products already on order provided that such alterations can be made without subsequential changes being necessary in specifications already agreed. All trademarks in this material are property of the respective companies. Danfoss and the Danfoss logotype are trademarks of Danfoss A/S. All rights reserved. Danfoss A/S Ulsnaes 1 DK-6300 Graasten [vlt-drives.danfoss.com](http://vlt-drives.danfoss.com)

130R0618 MG92F102 *MG92F102*
