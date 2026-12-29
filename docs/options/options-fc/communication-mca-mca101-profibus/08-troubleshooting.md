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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>0</td><td>1</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>0</td><td>No coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
</table>
</div>

**Table 8.1 [0] Digital Input**

If [1] Serial communication is selected, commands are activated only when given via serial communication.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>0</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
</table>
</div>

**NOTICE**

**DP-V1 diagnosis is supported for PROFIBUS SW version 2.X and later versions. The default setting of the PROFIBUS option is DP-V1 diagnosis. When DP-V0 diagnosis is required, change the setting under DP slave Properties.**

## 8.2 No Response to Control Signals

Check that:

- The control word is valid. When bit 10=0 in the control word, the frequency converter does not accept the control word. The default setting is bit 10=1. Set bit 10=1 via the PLC.

- The relationship between bits in the control word and the terminal I/Os is correct. Check the logical relationship in the frequency converter. Set the logic to bit 3=1 and digital input=1 to achieve a successful start.

Select the FC control mode, digital input, and/or serial communication, using parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

**Table 8.2 [1] Serial Communication**

If [2] Logic AND is selected, activate both signals to perform the function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>0</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>0</td><td>No coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
</table>
</div>

**Table 8.3 [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>0</td><td>1</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>0</td><td>Coast/DC brake/Q-stop</td></tr>
<tr><td>1</td><td>1</td><td>No coast/DC brake/Q-stop</td></tr>
</table>
</div>

**Table 8.4 [3] Logic OR**

<span id="page-56"></span>

**Selecting control mode for parameter 8-53 Start Select and parameter 8-54 Reversing Select:**

If [0] Digital input is selected, the terminals control the start and reversing functions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 06/15</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/clockwise</td></tr>
<tr><td>0</td><td>1</td><td>Stop/counterclockwise</td></tr>
<tr><td>1</td><td>0</td><td>Start/clockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/clockwise</td></tr>
</table>
</div>

**Table 8.5 [0] Digital Input**

If [1] Serial communication is selected, activate commands only when given via serial communication.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/counterclockwise</td></tr>
<tr><td>0</td><td>1</td><td>Start/clockwise</td></tr>
<tr><td>1</td><td>0</td><td>Stop/counterclockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/clockwise</td></tr>
</table>
</div>

**Table 8.6 [1] Serial Communication**

If [2] Logic AND is selected, activate both signals to perform the function.

**Selecting control mode for parameter 8-55 Set-up Select and parameter 8-56 Preset Reference Select:** If [0] Digital input is selected, the terminals control the setup and preset reference functions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bit 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Preset reference, set-up number</strong></td></tr>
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

**Table 8.9 [0] Digital Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/counterclockwise</td></tr>
<tr><td>0</td><td>1</td><td>Stop/counterclockwise</td></tr>
<tr><td>1</td><td>0</td><td>Stop/counterclockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/clockwise</td></tr>
</table>
</div>

**Table 8.7 [2] Logic AND**

If [3] Logic OR is selected, activation of 1 signal activates the function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Bit 02/03/04</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>0</td><td>Stop/counterclockwise</td></tr>
<tr><td>0</td><td>1</td><td>Start/clockwise</td></tr>
<tr><td>1</td><td>0</td><td>Start/clockwise</td></tr>
<tr><td>1</td><td>1</td><td>Start/clockwise</td></tr>
</table>
</div>

**Table 8.8 [3] Logic OR**

If [1] Serial communication is selected, activate commands only when given via serial communication.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bit 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Preset reference, set-up number</strong></td></tr>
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

**Table 8.10 [1] Serial Communication**

If [2] Logic AND is selected, activate both signals to perform the function.

<span id="page-57"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal</strong></th><th colspan="2"><strong>Bit 00/01, 13/14</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Msb</strong></td><td><strong>Lsb</strong></td><td><strong>Preset reference, set-up number</strong></td></tr>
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

**Table 8.11 [2] Logic AND**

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

**Table 8.12 [3] Logic OR**

<span id="page-58"></span>

## 8.3 Warnings and Alarms

**NOTICE**

**Refer to the relevant operating instructions for an overview of warning and alarm types, and for the full list of warnings and alarms.**

Alarm word, warning word, and PROFIBUS warning word are shown on the frequency converter display in hex format. When there is more than 1 warning or alarm, the sum of all warnings or alarms is shown. Alarm word, warning word, and PROFIBUS warning word can also be shown using the fieldbus in parameter 16-90 Alarm Word, parameter 16-92 Warning Word, and parameter 9-53 Profibus Warning Word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Dec</strong></th><th><strong>Unit diagnose bit</strong></th><th><strong>Alarm word (parameter 16-90 Alarm Word)</strong></th><th><strong>Alarm word 2</strong></th><th><strong>Alarm number</strong></th></tr>
<tr><td>00000001</td><td>1</td><td>48</td><td>Brake check</td><td>ServiceTrip, Read/Write</td><td>28</td></tr>
<tr><td>00000002</td><td>2</td><td>49</td><td>Power card overtemperature</td><td>ServiceTrip (reserved)</td><td>29</td></tr>
<tr><td>00000004</td><td>4</td><td>50</td><td>Earth fault</td><td>ServiceTrip, Typecode/Sparepart</td><td>14</td></tr>
<tr><td>00000008</td><td>8</td><td>51</td><td>Control card over temperature</td><td>ServiceTrip (reserved)</td><td>65</td></tr>
<tr><td>00000010</td><td>16</td><td>52</td><td>Control word timeout</td><td>ServiceTrip (reserved)</td><td>18</td></tr>
<tr><td>00000020</td><td>32</td><td>53</td><td>Over current</td><td>–</td><td>13</td></tr>
<tr><td>00000040</td><td>64</td><td>54</td><td>Torque limit</td><td>–</td><td>12</td></tr>
<tr><td>00000080</td><td>128</td><td>55</td><td>Motor thermistor over temp.</td><td>–</td><td>11</td></tr>
<tr><td>00000100</td><td>256</td><td>40</td><td>Motor ETR over temperature</td><td>–</td><td>10</td></tr>
<tr><td>00000200</td><td>512</td><td>41</td><td>Inverter overloaded</td><td>–</td><td>9</td></tr>
<tr><td>00000400</td><td>1024</td><td>42</td><td>DC-link undervoltage</td><td>–</td><td>8</td></tr>
<tr><td>00000800</td><td>2048</td><td>43</td><td>DC-link overvoltage</td><td>–</td><td>7</td></tr>
<tr><td>00001000</td><td>4096</td><td>44</td><td>Short circuit</td><td>–</td><td>16</td></tr>
<tr><td>00002000</td><td>8192</td><td>45</td><td>Inrush fault</td><td>–</td><td>33</td></tr>
<tr><td>00004000</td><td>16384</td><td>46</td><td>Mains phase loss</td><td>–</td><td>4</td></tr>
<tr><td>00008000</td><td>32768</td><td>47</td><td>AMA not OK</td><td>–</td><td>50</td></tr>
<tr><td>00010000</td><td>65536</td><td>32</td><td>Live zero error</td><td>–</td><td>2</td></tr>
<tr><td>00020000</td><td>131072</td><td>33</td><td>Internal fault</td><td>KTY error</td><td>38</td></tr>
<tr><td>00040000</td><td>262144</td><td>34</td><td>Brake overload</td><td>Fans error</td><td>26</td></tr>
<tr><td>00080000</td><td>524288</td><td>35</td><td>Motor phase U is missing</td><td>ECB error</td><td>30</td></tr>
<tr><td>00100000</td><td>1048576</td><td>36</td><td>Motor phase V is missing</td><td>–</td><td>31</td></tr>
<tr><td>00200000</td><td>2097152</td><td>37</td><td>Motor phase W is missing</td><td>–</td><td>32</td></tr>
<tr><td>00400000</td><td>4194304</td><td>38</td><td>Fieldbus comm. fault</td><td>–</td><td>34</td></tr>
<tr><td>00800000</td><td>8388608</td><td>39</td><td>24 V supply fault</td><td>–</td><td>47</td></tr>
<tr><td>01000000</td><td>16777216</td><td>24</td><td>Mains failure</td><td>–</td><td>36</td></tr>
<tr><td>02000000</td><td>33554432</td><td>25</td><td>1.8 V supply fault</td><td>–</td><td>48</td></tr>
<tr><td>04000000</td><td>67108864</td><td>26</td><td>Brake resistor short circuit</td><td>–</td><td>25</td></tr>
<tr><td>08000000</td><td>134217728</td><td>27</td><td>Brake chopper fault</td><td>–</td><td>27</td></tr>
<tr><td>10000000</td><td>268435456</td><td>28</td><td>Option change</td><td>–</td><td>67</td></tr>
<tr><td>20000000</td><td>536870912</td><td>29</td><td>Drive initialisation</td><td>–</td><td>80</td></tr>
<tr><td>40000000</td><td>1073741824</td><td>30</td><td>Safe stop</td><td>PTC 1 Safe Stop (A71)</td><td>68</td></tr>
<tr><td>80000000</td><td>2147483648</td><td>31</td><td>Mechanical brake low</td><td>Dangerous Failure (A72)</td><td>63</td></tr>
</table>
</div>

**Table 8.13 Parameter 16-90 Alarm Word**

<span id="page-59"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Dec</strong></th><th><strong>Unit diagnose bit</strong></th><th><strong>Warning word (parameter 16-92 Warning Word)</strong></th><th><strong>Warning word 2</strong></th><th><strong>Warning number</strong></th></tr>
<tr><td>00000001</td><td>1</td><td>112</td><td>Brake check</td><td>–</td><td>28</td></tr>
<tr><td>00000002</td><td>2</td><td>113</td><td>Power card overtemperature</td><td>–</td><td>29</td></tr>
<tr><td>00000004</td><td>4</td><td>114</td><td>Earth fault</td><td>–</td><td>14</td></tr>
<tr><td>00000008</td><td>8</td><td>115</td><td>Control card</td><td>–</td><td>65</td></tr>
<tr><td>00000010</td><td>16</td><td>116</td><td>Control word timeout</td><td>–</td><td>18</td></tr>
<tr><td>00000020</td><td>32</td><td>117</td><td>Over current</td><td>–</td><td>13</td></tr>
<tr><td>00000040</td><td>64</td><td>118</td><td>Torque limit</td><td>–</td><td>12</td></tr>
<tr><td>00000080</td><td>128</td><td>119</td><td>Motor thermistor over temp.</td><td>–</td><td>11</td></tr>
<tr><td>00000100</td><td>256</td><td>104</td><td>Motor ETR over temperature</td><td>–</td><td>10</td></tr>
<tr><td>00000200</td><td>512</td><td>105</td><td>Inverter overloaded</td><td>–</td><td>9</td></tr>
<tr><td>00000400</td><td>1024</td><td>106</td><td>DC-link undervoltage</td><td>–</td><td>8</td></tr>
<tr><td>00000800</td><td>2048</td><td>107</td><td>DC-link overvoltage</td><td>–</td><td>7</td></tr>
<tr><td>00001000</td><td>4096</td><td>108</td><td>DC -link voltage low</td><td>–</td><td>6</td></tr>
<tr><td>00002000</td><td>8192</td><td>109</td><td>DC -link voltage high</td><td>–</td><td>5</td></tr>
<tr><td>00004000</td><td>16384</td><td>110</td><td>Mains phase loss</td><td>–</td><td>4</td></tr>
<tr><td>00008000</td><td>32768</td><td>111</td><td>No motor</td><td>–</td><td>3</td></tr>
<tr><td>00010000</td><td>65536</td><td>96</td><td>Live zero error</td><td>–</td><td>2</td></tr>
<tr><td>00020000</td><td>131072</td><td>97</td><td>10 V low</td><td>KTY Warn</td><td>1</td></tr>
<tr><td>00040000</td><td>262144</td><td>98</td><td>Brake overload</td><td>Fans Warn</td><td>26</td></tr>
<tr><td>00080000</td><td>524288</td><td>99</td><td>Brake resistor short circuit</td><td>ECB Warn</td><td>25</td></tr>
<tr><td>00100000</td><td>1048576</td><td>100</td><td>Brake chopper fault</td><td>–</td><td>27</td></tr>
<tr><td>00200000</td><td>2097152</td><td>101</td><td>Speed limit</td><td>–</td><td>49</td></tr>
<tr><td>00400000</td><td>4194304</td><td>102</td><td>Fieldbus comm. fault</td><td>–</td><td>34</td></tr>
<tr><td>00800000</td><td>8388608</td><td>103</td><td>24 V supply fault</td><td>–</td><td>47</td></tr>
<tr><td>01000000</td><td>16777216</td><td>88</td><td>Mains failure</td><td>–</td><td>36</td></tr>
<tr><td>02000000</td><td>33554432</td><td>89</td><td>Current limit</td><td>–</td><td>59</td></tr>
<tr><td>04000000</td><td>67108864</td><td>90</td><td>Low temperature</td><td>–</td><td>66</td></tr>
<tr><td>08000000</td><td>134217728</td><td>91</td><td>Voltage limit</td><td>–</td><td>64</td></tr>
<tr><td>10000000</td><td>268435456</td><td>92</td><td>Encoder loss</td><td>–</td><td>61</td></tr>
<tr><td>20000000</td><td>536870912</td><td>93</td><td>Output frequency limit</td><td>–</td><td>62</td></tr>
<tr><td>40000000</td><td>1073741824</td><td>94</td><td>Unused</td><td>PTC 1 Safe Stop (W71)</td><td>–</td></tr>
<tr><td>80000000</td><td>2147483648</td><td>95</td><td>Warning word 2 (ext. stat. word)</td><td>–</td><td>–</td></tr>
</table>
</div>

**Table 8.14 Parameter 16-92 Warning Word**

<span id="page-60"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>hex</strong></th><th><strong>Dec</strong></th><th><strong>Extended status word (parameter 16-94 Ext. Status Word)</strong></th></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Ramping</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>AMA running</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Start CW/CCW</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Slow down</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Catch up</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Feedback high</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Feedback low</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Output current high</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Output current low</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Output freq hgh</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>Output freq low</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>Brake check OK</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Braking max</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Braking</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Out of speed range</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>OVC active</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>AC brake</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Password timelock</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Password protection</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>–</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>–</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>–</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Unused</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>Unused</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Unused</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Unused</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Unused</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Unused</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Unused</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Unused</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Unused</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Unused</td></tr>
</table>
</div>

**Table 8.15 Extended Status Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Unit diagnose bit</strong></th><th><strong>PROFIBUS warning word</strong><br><strong>(parameter 9-53 Proﬁbus Warning Word)</strong></th></tr>
<tr><td>00000001</td><td>160</td><td>Connection with DP-master is not OK.</td></tr>
<tr><td>00000002</td><td>161</td><td>Unused.</td></tr>
<tr><td>00000004</td><td>162</td><td>FDL (ﬁeldbus data link layer) is not OK.</td></tr>
<tr><td>00000008</td><td>163</td><td>Clear data command received.</td></tr>
<tr><td>00000010</td><td>164</td><td>Actual value is not updated.</td></tr>
<tr><td>00000020</td><td>165</td><td>Baud rate search.</td></tr>
<tr><td>00000040</td><td>166</td><td>PROFIBUS ASIC is not transmitting.</td></tr>
<tr><td>00000080</td><td>167</td><td>Initializing of PROFIBUS is not OK.</td></tr>
<tr><td>00000100</td><td>152</td><td>Frequency converter is tripped.</td></tr>
<tr><td>00000200</td><td>153</td><td>Internal CAN error.</td></tr>
<tr><td>00000400</td><td>154</td><td>Wrong conﬁguration data from PLC.</td></tr>
<tr><td>00000800</td><td>155</td><td>Wrong ID sent by PLC.</td></tr>
<tr><td>00001000</td><td>156</td><td>Internal fault occurred.</td></tr>
<tr><td>00002000</td><td>157</td><td>Not conﬁgured.</td></tr>
<tr><td>00004000</td><td>158</td><td>Timeout active.</td></tr>
<tr><td>00008000</td><td>159</td><td>Warning 34, Fieldbus fault active</td></tr>
</table>
</div>

**Table 8.16 Parameter 9-53 Profibus Warning Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Communication option STW</strong><br><strong>(parameter 16-84 Comm. Option STW)</strong></th></tr>
<tr><td>00000001</td><td>Parameterization OK.</td></tr>
<tr><td>00000002</td><td>Conﬁguration OK.</td></tr>
<tr><td>00000004</td><td>Clear mode active.</td></tr>
<tr><td>00000008</td><td>Baud rate search.</td></tr>
<tr><td>00000010</td><td>Waiting for parameterization.</td></tr>
<tr><td>00000020</td><td>Waiting for conﬁguration.</td></tr>
<tr><td>00000040</td><td>In data exchange.</td></tr>
<tr><td>00000080</td><td>Not used.</td></tr>
<tr><td>00000100</td><td>Not used.</td></tr>
<tr><td>00000200</td><td>Not used.</td></tr>
<tr><td>00000400</td><td>Not used.</td></tr>
<tr><td>00000800</td><td>MCL2/1 connected.</td></tr>
<tr><td>00001000</td><td>MCL2/2 connected.</td></tr>
<tr><td>00002000</td><td>MCL2/3 connected.</td></tr>
<tr><td>00004000</td><td>Data transport active.</td></tr>
<tr><td>00008000</td><td>Unused.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Byte</strong></th><th><strong>Bit number</strong></th><th><strong>Name</strong></th></tr>
<tr><td>0–5</td><td>–</td><td>Standard DP diagnosis data.</td></tr>
<tr><td>6</td><td>–</td><td>PDU length.</td></tr>
<tr><td>7</td><td>0–7</td><td>Status type=0x81.</td></tr>
<tr><td>8</td><td>8–15</td><td>Slot=0.</td></tr>
<tr><td>9</td><td>16–23</td><td>Status information.</td></tr>
<tr><td>10</td><td>24–31</td><td>Parameter 16-90 Alarm Word.</td></tr>
<tr><td>11</td><td>32–39</td><td>Parameter 16-90 Alarm Word.</td></tr>
<tr><td>12</td><td>40–47</td><td>Parameter 16-90 Alarm Word.</td></tr>
<tr><td>13</td><td>48–55</td><td>Parameter 16-90 Alarm Word.</td></tr>
<tr><td>14</td><td>56–63</td><td>Reserved for future use.</td></tr>
<tr><td>15</td><td>64–71</td><td>Reserved for future use.</td></tr>
<tr><td>16</td><td>72–79</td><td>Reserved for future use.</td></tr>
<tr><td>17</td><td>80–87</td><td>Reserved for future use.</td></tr>
<tr><td>18</td><td>88–95</td><td>Parameter 16-92 Warning Word.</td></tr>
<tr><td>19</td><td>96–103</td><td>Parameter 16-92 Warning Word.</td></tr>
<tr><td>20</td><td>104–111</td><td>Parameter 16-92 Warning Word.</td></tr>
<tr><td>21</td><td>112–119</td><td>Parameter 16-92 Warning Word.</td></tr>
<tr><td>22</td><td>120–127</td><td>Reserved for future use.</td></tr>
<tr><td>23</td><td>128–135</td><td>Reserved for future use.</td></tr>
<tr><td>24</td><td>136–143</td><td>Reserved for future use.</td></tr>
<tr><td>25</td><td>144–151</td><td>Reserved for future use.</td></tr>
<tr><td>26</td><td>152–159</td><td>Parameter 9-53 Proﬁbus Warning Word.</td></tr>
<tr><td>27</td><td>160–167</td><td>Parameter 9-53 Proﬁbus Warning Word.</td></tr>
<tr><td>28</td><td>168–175</td><td>Reserved for future use.</td></tr>
<tr><td>29</td><td>176–183</td><td>Reserved for future use.</td></tr>
<tr><td>30</td><td>184–191</td><td>Reserved for future use.</td></tr>
<tr><td>31</td><td>192–199</td><td>Reserved for future use.</td></tr>
</table>
</div>

**Table 8.18 Content of the Extended Diagnosis Frame**

<span id="page-62"></span>

<span id="page-63"></span>

<span id="page-64"></span>

![](_img/p0064-00.png){width=140px}

Danfoss can accept no responsibility for possible errors in catalogues, brochures and other printed material. Danfoss reserves the right to alter its products without notice. This also applies to products already on order provided that such alterations can be made without subsequential changes being necessary in specifications already agreed. All trademarks in this material are property of the respective companies. Danfoss and the Danfoss logotype are trademarks of Danfoss A/S. All rights reserved. Danfoss A/S Ulsnaes 1 DK-6300 Graasten [vlt-drives.danfoss.com](http://vlt-drives.danfoss.com)

130R0591 MG37G202 *MG37G202*
