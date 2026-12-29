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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bits 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>0</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>0</td><td>No coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
</table>
</div>

If [1] Serial communication is selected, commands are activated only when given via serial communicatio.

**Table 46: [1] Serial Communication**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bits 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>0</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>0</td><td>Coast/DC brake/q-stop</td></tr>
<tr><td>1</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
</table>
</div>

If [2] Logic AND is selected, both signals must be activated to perform the function.

**Table 47: [2] Logic AND**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bits 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>0</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>0</td><td>No coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
</table>
</div>

<span id="page-108"></span>

If [3] Logic OR is selected, activation of 1 signal activates the function.

**Table 48: [3] Logic OR**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bits 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>0</td><td>1</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
</table>
</div>

The control mode affects the functions of parameter 8-53 Start Select and parameter 8-54 Reversing Select as follows:

If [0] Digital input is selected, the terminals control the start and reversing functions.

**Table 49: [0] Digital Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bits 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/Counterclockwise</td></tr>
<tr><td>0</td><td>1</td><td>Stop/Counterclockwise</td></tr>
<tr><td>1</td><td>0</td><td>Start/clockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/clockwise</td></tr>
</table>
</div>

If [1] Serial communication is selected, commands are activated only when given via serial communication.

**Table 50: [1] Serial Communication**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bits 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/Counterclockwise</td></tr>
<tr><td>0</td><td>1</td><td>Start/Clockwise</td></tr>
<tr><td>1</td><td>0</td><td>Stop/Counterclockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/Clockwise</td></tr>
</table>
</div>

If [2] Logic AND is selected, both signals must be activated to perform the function.

**Table 51: [2] Logic AND**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bits 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/Counterclockwise</td></tr>
<tr><td>0</td><td>1</td><td>Stop/Counterclockwise</td></tr>
<tr><td>1</td><td>0</td><td>Stop/Counterclockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/Clockwise</td></tr>
</table>
</div>

If [3] Logic OR is selected, activation of 1 signal activates the function.

**Table 52: [3] Logic OR**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bits 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/Counterclockwise</td></tr>
<tr><td>0</td><td>1</td><td>Start/Clockwise</td></tr>
</table>
</div>

<span id="page-109"></span>

**Table 52: [3] Logic OR -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bits 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>1</td><td>0</td><td>Start/Clockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/Clockwise</td></tr>
</table>
</div>

The control mode affects the functions of parameter 8-55 Setup Select and parameter 8-56 Preset Reference Selectas follows: If [0] Digital input is selected, the terminals control the setup and preset reference functions.

**Table 53: [0] Digital Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bits 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Preset ref. setup number</strong></td></tr>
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

If [1] Serial Communication is selected, commands are activated only when given via serial communication.

**Table 54: [1] Serial Communication**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bits 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Preset ref. setup number</strong></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
</table>
</div>

<span id="page-110"></span>

**Table 54: [1] Serial Communication -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bits 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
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

If [2] Logic AND is selected, both signals must be activated to perform the function.

**Table 55: [2] Logic AND**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bits 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>MSB</strong></td><td><strong>LSB</strong></td><td><strong>MSB</strong></td><td><strong>LSB</strong></td><td><strong>Preset ref. setup number</strong></td></tr>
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

If [3] Logic OR is selected, activation of 1 signal activates the function.

**Table 56: [3] Logic OR**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bits 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Preset ref. setup number</strong></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
</table>
</div>

<span id="page-111"></span>

**Table 56: [3] Logic OR -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bits 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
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
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Unit diagnose bit</strong></th><th><strong>Alarm word (Parameter 16-90 Alarm Word)</strong></th><th><strong>Alarm number</strong></th></tr>
<tr><td>00000001</td><td>48</td><td>Brake check</td><td>28</td></tr>
<tr><td>00000002</td><td>49</td><td>Power card overtemperature</td><td>69</td></tr>
<tr><td>00000004</td><td>50</td><td>Ground fault</td><td>14</td></tr>
<tr><td>00000008</td><td>51</td><td>Control card overtemperature</td><td>65</td></tr>
<tr><td>00000010</td><td>52</td><td>Control word timeout</td><td>18</td></tr>
<tr><td>00000020</td><td>53</td><td>Overcurrent</td><td>13</td></tr>
<tr><td>00000040</td><td>54</td><td>Torque limit</td><td>12</td></tr>
<tr><td>00000080</td><td>55</td><td>Motor thermistor overtempera-ture</td><td>11</td></tr>
<tr><td>00000100</td><td>40</td><td>Motor ETR overtemperature</td><td>10</td></tr>
<tr><td>00000200</td><td>41</td><td>Inverter overloaded</td><td>9</td></tr>
<tr><td>00000400</td><td>42</td><td>DC-link undervoltage</td><td>8</td></tr>
<tr><td>00000800</td><td>43</td><td>DC-link overvoltage</td><td>7</td></tr>
<tr><td>00001000</td><td>44</td><td>Short circuit</td><td>16</td></tr>
<tr><td>00004000</td><td>46</td><td>Mains phase loss</td><td>4</td></tr>
<tr><td>00008000</td><td>47</td><td>AMA not OK</td><td>52</td></tr>
<tr><td>00010000</td><td>32</td><td>Live zero error</td><td>2</td></tr>
<tr><td>00020000</td><td>33</td><td>Internal fault</td><td>38</td></tr>
<tr><td>00040000</td><td>34</td><td>Brake overload</td><td>26</td></tr>
<tr><td>00080000</td><td>35</td><td>Motor phase U is missing</td><td>30</td></tr>
<tr><td>00100000</td><td>36</td><td>Motor phase V is missing</td><td>31</td></tr>
<tr><td>00200000</td><td>37</td><td>Motor phase W is missing</td><td>32</td></tr>
<tr><td>00400000</td><td>38</td><td>Fieldbus comm. fault</td><td>34</td></tr>
<tr><td>00800000</td><td>39</td><td>24 V supply fault</td><td>47</td></tr>
<tr><td>01000000</td><td>24</td><td>Mains failure</td><td>36</td></tr>
<tr><td>04000000</td><td>26</td><td>Brake resistor short circuit</td><td>25</td></tr>
<tr><td>08000000</td><td>27</td><td>Brake chopper fault</td><td>27</td></tr>
<tr><td>10000000</td><td>28</td><td>Option change</td><td>67</td></tr>
<tr><td>20000000</td><td>29</td><td>Drive initialization</td><td>80</td></tr>
<tr><td>80000000</td><td>31</td><td>Mechanical brake low</td><td>63</td></tr>
</table>
</div>

<span id="page-113"></span>

**Table 58: Parameter 16-92 Warning Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Unit diagnose bit</strong></th><th><strong>Warning word (Parameter 16-92 Warning Word)</strong></th><th><strong>Alarm number</strong></th></tr>
<tr><td>00000001</td><td>112</td><td>Brake check</td><td>28</td></tr>
<tr><td>00000002</td><td>113</td><td>Power card overtemperature</td><td>69</td></tr>
<tr><td>00000004</td><td>114</td><td>Ground fault</td><td>14</td></tr>
<tr><td>00000008</td><td>115</td><td>Control card</td><td>65</td></tr>
<tr><td>00000010</td><td>116</td><td>Control word timeout</td><td>18</td></tr>
<tr><td>00000020</td><td>117</td><td>Overcurrent</td><td>13</td></tr>
<tr><td>00000040</td><td>118</td><td>Torque limit</td><td>12</td></tr>
<tr><td>00000080</td><td>119</td><td>Motor thermistor overtempera-ture</td><td>11</td></tr>
<tr><td>00000100</td><td>104</td><td>Motor ETR overtemperature</td><td>10</td></tr>
<tr><td>00000200</td><td>105</td><td>Inverter overloaded</td><td>9</td></tr>
<tr><td>00000400</td><td>106</td><td>DC-link undervoltage</td><td>8</td></tr>
<tr><td>00000800</td><td>107</td><td>DC-link overvoltage</td><td>7</td></tr>
<tr><td>00004000</td><td>110</td><td>Mains phase loss</td><td>4</td></tr>
<tr><td>00008000</td><td>111</td><td>No motor</td><td>3</td></tr>
<tr><td>00010000</td><td>96</td><td>Live zero error</td><td>2</td></tr>
<tr><td>00040000</td><td>98</td><td>Brake overload</td><td>26</td></tr>
<tr><td>00080000</td><td>99</td><td>Brake resistor short circuit</td><td>25</td></tr>
<tr><td>00100000</td><td>100</td><td>Brake chopper fault</td><td>27</td></tr>
<tr><td>00400000</td><td>102</td><td>Fieldbus comm. fault</td><td>34</td></tr>
<tr><td>00800000</td><td>103</td><td>24 V supply fault</td><td>47</td></tr>
<tr><td>01000000</td><td>88</td><td>Mains failure</td><td>36</td></tr>
<tr><td>02000000</td><td>89</td><td>Current limit</td><td>59</td></tr>
<tr><td>10000000</td><td>92</td><td>Encoder loss</td><td>61</td></tr>
<tr><td>40000000</td><td>94</td><td>Unused</td><td>-</td></tr>
</table>
</div>

**Table 59: Parameter 9-53 PROFIBUS Warning Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Unit diagnose bit</strong></th><th><strong>PROFIBUS warning word (parameter 9-53 PROFIBUS Warning Word)</strong></th></tr>
<tr><td>00000001</td><td>160</td><td>Connection with DP-master is not OK.</td></tr>
<tr><td>00000002</td><td>161</td><td>Unused</td></tr>
<tr><td>00000004</td><td>162</td><td>FDL (fieldbus data link layer) is not OK.</td></tr>
<tr><td>00000008</td><td>163</td><td>Clear data command received.</td></tr>
<tr><td>00000010</td><td>164</td><td>Actual value is not updated.</td></tr>
<tr><td>00000020</td><td>165</td><td>Baud rate search.</td></tr>
<tr><td>00000040</td><td>166</td><td>PROFIBUS ASIC is not transmitting.</td></tr>
</table>
</div>

<span id="page-114"></span>

**Table 59: Parameter 9-53 PROFIBUS Warning Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Unit diagnose bit</strong></th><th><strong>PROFIBUS warning word (parameter 9-53 PROFIBUS Warning Word)</strong></th></tr>
<tr><td>00000080</td><td>167</td><td>Initializing of PROFIBUS is not OK.</td></tr>
<tr><td>00000100</td><td>152</td><td>Drive is tripped.</td></tr>
<tr><td>00000200</td><td>153</td><td>Internal CAN error.</td></tr>
<tr><td>00000400</td><td>154</td><td>Wrong configuration data from PLC.</td></tr>
<tr><td>00000800</td><td>155</td><td>Wrong ID sent by PLC.</td></tr>
<tr><td>00001000</td><td>156</td><td>Internal fault occurred.</td></tr>
<tr><td>00002000</td><td>157</td><td>Not configured.</td></tr>
<tr><td>00004000</td><td>158</td><td>Timeout active.</td></tr>
<tr><td>00008000</td><td>159</td><td>Warning 34 active.</td></tr>
</table>
</div>

**Table 60: Parameter 16-84 Comm. Option STW**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (Hex)</strong></th><th><strong>Comm. option STW (parameter 16-84Â Comm. Option STW)</strong></th></tr>
<tr><td>00000001</td><td>Parameterization OK</td></tr>
<tr><td>00000002</td><td>Configuration OK</td></tr>
<tr><td>00000004</td><td>Clearmode active</td></tr>
<tr><td>00000008</td><td>Baud rate search</td></tr>
<tr><td>00000010</td><td>Waiting for parameterization</td></tr>
<tr><td>00000020</td><td>Waiting for configuration</td></tr>
<tr><td>00000040</td><td>In data exchange</td></tr>
<tr><td>00000080</td><td>Not used</td></tr>
<tr><td>00000100</td><td>Not used</td></tr>
<tr><td>00000200</td><td>Not used</td></tr>
<tr><td>00000400</td><td>Not used</td></tr>
<tr><td>00000800</td><td>MCL2/1 connected</td></tr>
<tr><td>00001000</td><td>MCL2/2 connected</td></tr>
<tr><td>00002000</td><td>MCL2/3 connected</td></tr>
<tr><td>00004000</td><td>Data transport active</td></tr>
<tr><td>00008000</td><td>Not used</td></tr>
</table>
</div>

<span id="page-115"></span>

## 8.4 Descriptions of Alarms Word, Warning Word, and Extended Status Word

**Table 61: Description of Alarm Word, Warning Word, and Extended Status Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Dec</strong></th><th><strong>Alarm word (parameter 16-90 Alarm Word)</strong></th><th><strong>Alarm word</strong><br><strong>2 (parameter 16-91 Alarm Word 2)</strong></th><th><strong>Warning word (parameter 16-92 Warning Word)</strong></th><th><strong>Warning word 2 (parameter 16-93 Warning Word 2)</strong></th><th><strong>Extended status word (parame-ter 16-94 Ext. Status Word)</strong></th></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Brake check</td><td>ServiceTrip, Read/Write</td><td>Brake check</td><td>–</td><td>Ramping</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>Pwr. card temp</td><td>ServiceTrip, (re-served)</td><td>Pwr. card temp</td><td>–</td><td>AMA tuning</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Ground fault</td><td>ServiceTrip, Typecode/Spare part</td><td>Ground fault</td><td>–</td><td>Start CW/CCW</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Ctrl. card temp</td><td>ServiceTrip, (re-served)</td><td>Ctrl. card temp</td><td>–</td><td>Slow down</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Ctrl. word TO</td><td>ServiceTrip, (re-served)</td><td>Ctrl. word TO</td><td>–</td><td>Catch up</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Overcurrent</td><td>–</td><td>Overcurrent</td><td>–</td><td>Feedback high</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Torque limit</td><td>–</td><td>Torque limit</td><td>–</td><td>Feedback low</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Motor Th. over</td><td>–</td><td>Motor Th. over</td><td>–</td><td>Output current high</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Motor ETR over</td><td>–</td><td>Motor ETR over</td><td>–</td><td>Output current low</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Inverter overld.</td><td>–</td><td>Inverter overld.</td><td>–</td><td>Output freq. high</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>DC undervolt</td><td>–</td><td>DC undervolt</td><td>–</td><td>Output freq. low</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>DC overvolt</td><td>–</td><td>DC overvolt</td><td>–</td><td>Brake check OK</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Short circuit</td><td>–</td><td>DC voltage low</td><td>–</td><td>Braking max</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Inrush fault</td><td>–</td><td>DC voltage high</td><td>–</td><td>Braking</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Mains ph. loss</td><td>–</td><td>Mains ph. loss</td><td>–</td><td>Out of speed range</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>AMA not OK</td><td>–</td><td>No motor</td><td>–</td><td>OVC active</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Live zero error</td><td>–</td><td>Live zero error</td><td>–</td><td>AC brake</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Internal fault</td><td>KTY error</td><td>10 V low</td><td>KTY Warn</td><td>Password time-lock</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Brake overload</td><td>Fans error</td><td>Brake overload</td><td>Fans warn</td><td>Password pro-tection</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>U phase loss</td><td>ECB error</td><td>Brake resistor</td><td>ECB Warn</td><td>–</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>V phase loss</td><td>–</td><td>Brake IGBT</td><td>–</td><td>–</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>W phase loss</td><td>–</td><td>Speed limit</td><td>–</td><td>–</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Fieldbus fault</td><td>–</td><td>Fieldbus fault</td><td>–</td><td>Unused</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>24 V supply low</td><td>–</td><td>24 V supply low</td><td>–</td><td>Unused</td></tr>
</table>
</div>

![](_img/p0115-04.png){width=720px}

<span id="page-116"></span>

**Table 61: Description of Alarm Word, Warning Word, and Extended Status Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Dec</strong></th><th><strong>Alarm word (parameter 16-90 Alarm Word)</strong></th><th><strong>Alarm word</strong><br><strong>2 (parameter 16-91 Alarm Word 2)</strong></th><th><strong>Warning word (parameter 16-92 Warning Word)</strong></th><th><strong>Warning word 2 (parameter 16-93 Warning Word 2)</strong></th><th><strong>Extended status word (parame-ter 16-94 Ext. Status Word)</strong></th></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Mains failure</td><td>–</td><td>Mains failure</td><td>–</td><td>Unused</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>1.8 V supply low</td><td>–</td><td>Current limit</td><td>–</td><td>Unused</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Brake resistor</td><td>–</td><td>Low temp</td><td>–</td><td>Unused</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Brake IGBT</td><td>–</td><td>Voltage limit</td><td>–</td><td>Unused</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Option change</td><td>–</td><td>Encoder loss</td><td>–</td><td>Unused</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Drive initialized</td><td>–</td><td>Output freq. lim.</td><td>–</td><td>Unused</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Safe stop (A68)</td><td>PTC 1 Safe stop (A71)</td><td>Safe stop (W68)</td><td>PTC 1 Safe stop (W71)</td><td>Unused</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Mech. brake low</td><td>Dangerous fail-ure (A72)</td><td>Extended status word</td><td>–</td><td>Unused</td></tr>
</table>
</div>

The alarm words, warning words and extended status words can be read out via serial bus or optional fieldbus for diagnosis. See also parameter 16-94 Ext. Status Word.

## 8.5 Alarm and Warning Code List

**Table 62: Alarm/Warning Code List**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/triplock</strong></th><th><strong>Parameter reference</strong></th></tr>
<tr><td>1</td><td>10 V low</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>2</td><td>Live zero error</td><td>(X)</td><td>(X)</td><td></td><td>Parameter 6-01<br>Live Zero Timeout Function</td></tr>
<tr><td>3</td><td>No motor</td><td>(X)</td><td></td><td></td><td>Parameter 1-80 Function at Stop</td></tr>
<tr><td>4</td><td>Mains phase loss</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 14-12 Function at Mains Imbalance</td></tr>
<tr><td>5</td><td>DC link voltage high</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>6</td><td>DC link voltage low</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>7</td><td>DC overvoltage</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>8</td><td>DC undervoltage</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>9</td><td>Inverter overloaded</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>10</td><td>Motor overtempera-ture</td><td>(X)</td><td>(X)</td><td></td><td>Parameter 1-90 Motor Thermal Protection</td></tr>
<tr><td>11</td><td>Motor thermistor overtemperature</td><td>(X)</td><td>(X)</td><td></td><td>Parameter 1-90 Motor Thermal Protection</td></tr>
</table>
</div>

![](_img/p0116-07.png){width=701px}

<span id="page-117"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/triplock</strong></th><th><strong>Parameter reference</strong></th></tr>
<tr><td>12</td><td>Torque limit</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>13</td><td>Overcurrent</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>14</td><td>Earth fault</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>15</td><td>Hardware mismatch</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>16</td><td>Short circuit</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>17</td><td>Control word time-out</td><td>(X)</td><td>(X)</td><td></td><td>Parameter 8-04 Control Word Timeout Function</td></tr>
<tr><td>22</td><td>Hoist mech. brake</td><td></td><td></td><td></td><td></td></tr>
<tr><td>23</td><td>Internal fan fault</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>24</td><td>External fan fault</td><td>X</td><td></td><td></td><td>Parameter 14-53 Fan Monitor</td></tr>
<tr><td>25</td><td>Brake resistor short-circuited</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>26</td><td>Brake resistor power limit</td><td>(X)</td><td>(X)</td><td></td><td>Parameter 2-13 Brake Power Monitoring</td></tr>
<tr><td>27</td><td>Brake chopper short-circuited</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>28</td><td>Brake check</td><td>(X)</td><td>(X)</td><td></td><td>Parameter 2-15 Brake Check</td></tr>
<tr><td>29</td><td>Heat sink temp</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>30</td><td>Motor phase U miss-ing</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 4-58 Missing Motor Phase Function</td></tr>
<tr><td>31</td><td>Motor phase V miss-ing</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 4-58 Missing Motor Phase Function</td></tr>
<tr><td>32</td><td>Motor phase W missing</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 4-58 Missing Motor Phase Function</td></tr>
<tr><td>33</td><td>Inrush fault</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>34</td><td>Fieldbus communi-cation fault</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>36</td><td>Mains failure</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>38</td><td>Internal fault</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>39</td><td>Heat sink sensor</td><td></td><td>X</td><td>X</td><td></td></tr>
</table>
</div>

<span id="page-118"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/triplock</strong></th><th><strong>Parameter reference</strong></th></tr>
<tr><td>40</td><td>Overload of digital output terminal 27</td><td>(X)</td><td></td><td></td><td>Parameter 5-00 Digital I/O Mode, parameter 5-01 Terminal 27 Mode</td></tr>
<tr><td>41</td><td>Overload of digital output terminal 29</td><td>(X)</td><td></td><td></td><td>Parameter 5-00 Digital I/O Mode, parameter 5-02 Terminal 29 Mode</td></tr>
<tr><td>42</td><td>Overload of digital output on X30/6</td><td>(X)</td><td></td><td></td><td>Parameter 5-32 Term X30/6 Digi Out (MCB 101)</td></tr>
<tr><td>42</td><td>Overload of digital output on X30/7</td><td>(X)</td><td></td><td></td><td>Parameter 5-33 Term X30/7 Digi Out (MCB 101)</td></tr>
<tr><td>46</td><td>Pwr. card supply</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>47</td><td>24 V supply low</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>48</td><td>1.8 V supply low</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>49</td><td>Speed limit</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>50</td><td>AMA calibration failed</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>51</td><td>AMA check U nom and I nom</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>52</td><td>AMA low I nom</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>53</td><td>AMA motor too big</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>54</td><td>AMA motor too small</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>55</td><td>AMA parameter out of range</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>56</td><td>AMA interrupted by user</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>57</td><td>AMA timeout</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>58</td><td>AMA internal fault</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>59</td><td>Current limit</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>61</td><td>Tracking error</td><td>(X)</td><td>(X)</td><td></td><td>Parameter 4-30 Motor Feedback Loss Function</td></tr>
<tr><td>62</td><td>Output frequency at maximum limit</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>63</td><td>Mechanical brake low</td><td></td><td>(X)</td><td></td><td>Parameter 2-20 Release Brake Current</td></tr>
</table>
</div>

<span id="page-119"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/triplock</strong></th><th><strong>Parameter reference</strong></th></tr>
<tr><td>64</td><td>Voltage limit</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>65</td><td>Control board overtemperature</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>66</td><td>Heat sink tempera-ture low</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>67</td><td>Option configura-tion has changed</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>68</td><td>Safe stop</td><td>(X)</td><td>(X)<sup>(1)(1)</sup></td><td></td><td>Parameter 5-19 Terminal 37 Safe Stop</td></tr>
<tr><td>69</td><td>Pwr. card temp</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>70</td><td>Illegal FC configura-tion</td><td></td><td></td><td>X</td><td></td></tr>
<tr><td>71</td><td>PTC 1 safe stop</td><td>X</td><td>X<sup>(1)</sup></td><td></td><td>Parameter 5-19 Terminal 37 Safe Stop</td></tr>
<tr><td>72</td><td>Dangerous failure</td><td></td><td></td><td>X<sup>(1)</sup></td><td>Parameter 5-19 Terminal 37 Safe Stop</td></tr>
<tr><td>73</td><td>Safe stop auto restart</td><td></td><td></td><td></td><td></td></tr>
<tr><td>77</td><td>Reduced power mode</td><td>X</td><td></td><td></td><td>Parameter 14-59 Actual Number of Inverter Units</td></tr>
<tr><td>79</td><td>Illegal PS config</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>80</td><td>The drive initialized to default value</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>81</td><td>CSIV corrupt</td><td></td><td></td><td></td><td></td></tr>
<tr><td>82</td><td>CSIV parameter error</td><td></td><td></td><td></td><td></td></tr>
<tr><td>85</td><td>Profibus/Profisafe er-ror</td><td></td><td></td><td></td><td></td></tr>
<tr><td>90</td><td>Encoder loss</td><td>(X)</td><td>(X)</td><td></td><td>Parameter 17-61 Feedback Signal Monitoring</td></tr>
<tr><td>91</td><td>Analog input 54 wrong settings</td><td></td><td></td><td>X</td><td>S202</td></tr>
<tr><td>100-199</td><td>See Operating In-structions for MCO 305</td><td></td><td></td><td></td><td></td></tr>
<tr><td>243</td><td>Brake IGBT</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>244</td><td>Heat sink temp</td><td>X</td><td>X</td><td>X</td><td></td></tr>
</table>
</div>

![](_img/p0119-03.png){width=720px}

<span id="page-120"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/triplock</strong></th><th><strong>Parameter reference</strong></th></tr>
<tr><td>245</td><td>Heat sink sensor</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>246</td><td>Pwr.card supply</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>247</td><td>Pwr.card temp</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>248</td><td>Illegal PS config</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>250</td><td>New spare part</td><td></td><td></td><td>X</td><td>Parameter 14-23 Typecode Setting</td></tr>
<tr><td>251</td><td>New type code</td><td></td><td>X</td><td>X</td><td></td></tr>
</table>
</div>

_1) Cannot be auto reset via parameter_ 14-20 Reset Mode _._

(X) Dependent on parameter.

## 8.6 Trip and Trip Lock

A trip occurs when an alarm has been issued. The trip coasts the motor and can be reset by pressing [ _Reset_ ] or by resetting via a digital input (parameter group 5-1* Digital I/O Mode). The event that caused the alarm cannot damage the drive or cause dangerous conditions.

A trip lock occurs when an alarm has been issued and there is a risk of damage to the drive or the connected parts. A trip lock situation can only be reset via power cycling.

**Table 63: LED Indication**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Warning</td><td>Yellow</td></tr>
<tr><td>Alarm</td><td>Flashing red</td></tr>
<tr><td>Trip lock</td><td>Yellow and red</td></tr>
</table>
</div>

## 8.7 LED Status

The VLT® PROFINET MCA 120 has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the interface, see <u>Table 64.</u>

**Table 64: LED Label**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Description</strong></th></tr>
<tr><td>MS</td><td>Module status, reflects the activity on the PROFINET.</td></tr>
<tr><td>NS1</td><td>Network status 1, reflects the activity on port 1.</td></tr>
<tr><td>NS2</td><td>Network status 2, reflects the activity on port 2.</td></tr>
</table>
</div>

<span id="page-121"></span>

![](_img/p0121-01.png){width=682px}

**Figure 18: Overview of the VLT® PROFINET MCA 120 Option Module**

**Table 65: MS: Module Status**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th></tr>
<tr><td>No IP address assigned.</td><td></td><td>Off</td></tr>
<tr><td>No communication to the PROFINET module. The mod-ule is waiting for a configuration telegram from the controller.</td><td></td><td>Green</td></tr>
<tr><td>I/O AR established</td><td></td><td>Solid green</td></tr>
<tr><td>Supervisor AR established, No I/O AR</td><td></td><td>Green</td></tr>
<tr><td>Internal error</td><td></td><td>Red</td></tr>
<tr><td>Wink</td><td></td><td>Yellow</td></tr>
</table>
</div>

**Table 66: NS1 + NS2: Network Status (1 per Port)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Power off</td><td></td><td></td><td>No power or no link on the cor-responding port.</td></tr>
<tr><td rowspan="2">Power on</td><td></td><td>Solid red</td><td>IP address conflict.</td></tr>
<tr><td></td><td>Green</td><td>Waiting for configuration</td></tr>
<tr><td rowspan="2">Running</td><td></td><td>Green</td><td>In data exchange mode.</td></tr>
<tr><td></td><td>Red</td><td>Wrong configuration</td></tr>
<tr><td>Data exchange</td><td></td><td>Yellow</td><td>No increment in "in Octets" counter of corresponding port in the last 60 s.</td></tr>
</table>
</div>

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
