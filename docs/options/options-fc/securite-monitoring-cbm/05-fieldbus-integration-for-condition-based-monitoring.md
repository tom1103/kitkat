# 5 Fieldbus Integration for Condition-based Monitoring

## 5.1 Fieldbus Integration - Options and Parameters

Parameter 16-03 Status Word indicates the overall alarm or warning which is triggered due to condition-based monitoring. Specific alarms and warnings are configured using parameter 16-97 Alarm Word 3 and parameter 16-98 Warning Word 3. To make sure that the fieldbus is integrated for viewing the alarms and warnings in condition-based monitoring, configure the warning and alarm bits as described in the next sections.

## 5.2 Alarm and Warning Numbers with Associated Bits

The bit for each alarm and warning number is configured in parameter 18-55 Active Alarm Number, parameter 18-56 Active Warning Numbers, parameter 16-97 Alarm Word 3, and parameter 16-98 Warning Word 3, as shown in the table. The alarm and warning number is shown in the LCP.

For alarm and warning numbers for cavitation and sine-wave filters, refer to 6.5.8 <u>Alarm and Warning Words - CBM Cavitation</u> and 7.2.9 <u>Alarm and Warning Words - CBM SWF, respectively.</u>

**Table 11: Bits for Configuring Alarm and Warning Number**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Alarm or warning overview</strong></th><th><strong>Alarm number (Parameter 18-55)</strong></th><th><strong>Warning number (Parameter 18-56)</strong></th><th><strong>Alarm word 3 (Parameter 16-97)</strong></th><th><strong>Warning word 3 (Parameter 16-98)</strong></th><th><strong>Description</strong></th></tr>
<tr><td colspan="6"><strong>Stator</strong></td></tr>
<tr><td>Alarm</td><td>510</td><td>–</td><td>31</td><td>–</td><td></td></tr>
<tr><td>Warning S2</td><td>–</td><td>500</td><td>–</td><td>30</td><td></td></tr>
<tr><td>Warning S1</td><td>–</td><td>510</td><td>–</td><td>31</td><td></td></tr>
<tr><td>Max/min thresholds exceed</td><td>520</td><td>–</td><td>–</td><td>19</td><td>Configure the bit<br>to show the alarm when the maxi-mum or minimum threshold value is exceeded during au-tomatic generation or manual change.</td></tr>
<tr><td colspan="6"><strong>Load envelope</strong></td></tr>
<tr><td>Alarm high</td><td>511</td><td>–</td><td>30</td><td>–</td><td>Configure the bit to show load envelope high alarm.</td></tr>
<tr><td>Warning S2 high</td><td>–</td><td>501</td><td>–</td><td>28</td><td>Configure the bit to show load envelope high stage 2 warn-ing.</td></tr>
<tr><td>Warning S1 high</td><td>–</td><td>511</td><td>–</td><td>29</td><td>Configure the bit to show load envelope high stage 1 warn-ing.</td></tr>
<tr><td>Warning S1 low</td><td>–</td><td>516</td><td>–</td><td>19</td><td>Configure the bit to show load envelope low stage 1 warning.</td></tr>
</table>
</div>

<span id="page-38"></span>

**Table 11: Bits for Configuring Alarm and Warning Number - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Alarm or warning overview</strong></th><th><strong>Alarm number (Parameter 18-55)</strong></th><th><strong>Warning number (Parameter 18-56)</strong></th><th><strong>Alarm word 3 (Parameter 16-97)</strong></th><th><strong>Warning word 3 (Parameter 16-98)</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Warning S2 low</td><td>–</td><td>506</td><td>–</td><td>18</td><td>Configure the bit to show load envelope low stage 2 warning.</td></tr>
<tr><td>Alarm Low</td><td>511</td><td>–</td><td>30</td><td>–</td><td>Configure the bit to show low alarm.</td></tr>
<tr><td>Max/min thresholds exceed</td><td>521</td><td>–</td><td>–</td><td>17</td><td>Configure the bit to show an alarm when the minimum or maximum threshold value is exceeded during automatic generation or man-ual change.</td></tr>
<tr><td colspan="6"><strong>Sensor 1</strong></td></tr>
<tr><td>Alarm</td><td>512</td><td>–</td><td>29</td><td>–</td><td>Configure the bit to show an alarm for sensor 1.</td></tr>
<tr><td>Warning S2</td><td>–</td><td>502</td><td>–</td><td>26</td><td>Configure the bit<br>to show a warning stage 2 for sensor 1.</td></tr>
<tr><td>Warning S1</td><td>–</td><td>512</td><td>–</td><td>27</td><td>Configure the bit<br>to show a warning stage 1 for sensor 1.</td></tr>
<tr><td>Max/min thresholds exceed</td><td>522</td><td>–</td><td>–</td><td>17</td><td>Configure the bit to show an alarm when the maximum or minimum threshold value is exceeded during automatic generation or man-ual change.</td></tr>
<tr><td colspan="6"><strong>Sensor 2</strong></td></tr>
<tr><td>Alarm</td><td>513</td><td>–</td><td>28</td><td>–</td><td>Configure the bit to show an alarm for sensor 2.</td></tr>
<tr><td>Warning S2</td><td>–</td><td>503</td><td>–</td><td>24</td><td>Configure the bit<br>to show a warning stage 2 for sensor 2.</td></tr>
<tr><td>Warning S1</td><td>–</td><td>513</td><td>–</td><td>25</td><td>Configure the bit<br>to show a warning stage 1 for sensor 2.</td></tr>
</table>
</div>

<span id="page-39"></span>

**Table 11: Bits for Configuring Alarm and Warning Number - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Alarm or warning overview</strong></th><th><strong>Alarm number (Parameter 18-55)</strong></th><th><strong>Warning number (Parameter 18-56)</strong></th><th><strong>Alarm word 3 (Parameter 16-97)</strong></th><th><strong>Warning word 3 (Parameter 16-98)</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Max/min thresholds exceed</td><td>–</td><td>523</td><td>–</td><td>17</td><td>Configure the bit<br>to show a warn-<br>ing when the max-imum or minimum threshold value is exceeded during au-tomatic generation or manual change.</td></tr>
<tr><td colspan="6"><strong>Sensor 3</strong></td></tr>
<tr><td>Alarm</td><td>514</td><td>–</td><td>27</td><td>–</td><td>Configure the bit to show an alarm for sensor 3.</td></tr>
<tr><td>Warning S2</td><td>–</td><td>504</td><td>–</td><td>22</td><td>Configure the bit<br>to show a warning stage 2 for sensor 3.</td></tr>
<tr><td>Warning S1</td><td>–</td><td>514</td><td>–</td><td>23</td><td>Configure the bit<br>to show a warning stage 1 for sensor 3.</td></tr>
<tr><td>Max/min thresholds exceed</td><td>524</td><td>–</td><td>–</td><td>17</td><td>Configure the bit to show an alarm when the maximum or minimum threshold value is exceeded during automatic generation or man-ual change.</td></tr>
<tr><td colspan="6"><strong>Sensor 4</strong></td></tr>
<tr><td>Alarm</td><td>515</td><td>–</td><td>26</td><td>–</td><td>Configure the bit to show an alarm for sensor 4.</td></tr>
<tr><td>Warning S2</td><td>–</td><td>505</td><td>–</td><td>20</td><td>Configure the bit<br>to show a warning stage 2 for sensor 4.</td></tr>
<tr><td>Warning S1</td><td>–</td><td>515</td><td>–</td><td>21</td><td>Configure the bit<br>to show a warning stage 1 for sensor 4.</td></tr>
<tr><td>Max/min thresholds exceed</td><td>–</td><td>525</td><td>–</td><td>17</td><td>Configure the bit to show an alarm when the maximum or minimum threshold value is exceeded during automatic generation or man-ual change.</td></tr>
</table>
</div>

![](_img/p0039-03.png){width=702px}

<span id="page-40"></span>

## 5.3 Alarm and Warning Conversion

In the following table, the conversion for bit, hexadecimal, and decimal are listed for parameter 16-97 Alarm Word 3 and parameter 16-98 Warning Word 3.

For alarm and warning conversion for cavitation and sine-wave filter, refer to 6.5.8 <u>Alarm and Warning Words - CBM Cavitation</u> and 7.2.9 <u>Alarm and Warning Words - CBM SWF, respectively.</u>

**Table 12: Alarm and Warning Conversion Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Dec</strong></th><th><strong>Alarm Word 3 in para-meter 16-97 Alarm Word 3</strong></th><th><strong>Warning Word 3 in para-meter 16-98 Warning Word 3</strong></th></tr>
<tr><td>0</td><td>1</td><td>1</td><td>Temperature input error</td><td>Temperature input error</td></tr>
<tr><td>1</td><td>2</td><td>2</td><td>Memory module fault</td><td>–</td></tr>
<tr><td>2</td><td>4</td><td>4</td><td>Internal fan error</td><td>Internal fan warning</td></tr>
<tr><td>3</td><td>8</td><td>8</td><td>Sync. fault</td><td>–</td></tr>
<tr><td>4</td><td>10</td><td>16</td><td>ORM fault</td><td>–</td></tr>
<tr><td>5</td><td>20</td><td>32</td><td>–</td><td>Test MOC function</td></tr>
<tr><td>6</td><td>40</td><td>64</td><td>PROFIBUS Converter In-valid</td><td>PROFIBUS Converter time warning</td></tr>
<tr><td>7</td><td>80</td><td>128</td><td>–</td><td>–</td></tr>
<tr><td>8</td><td>100</td><td>256</td><td>–</td><td>–</td></tr>
<tr><td>9</td><td>200</td><td>512</td><td>–</td><td>–</td></tr>
<tr><td>10</td><td>400</td><td>1024</td><td>–</td><td>–</td></tr>
<tr><td>11</td><td>800</td><td>2048</td><td>–</td><td>–</td></tr>
<tr><td>12</td><td>1000</td><td>4096</td><td>–</td><td>–</td></tr>
<tr><td>13</td><td>2000</td><td>8192</td><td>–</td><td>–</td></tr>
<tr><td>14</td><td>4000</td><td>16384</td><td>–</td><td>–</td></tr>
<tr><td>15</td><td>8000</td><td>32768</td><td>–</td><td>–</td></tr>
<tr><td>16</td><td>10000</td><td>65536</td><td>–</td><td>–</td></tr>
<tr><td>17</td><td>20000</td><td>131072</td><td>–</td><td>–</td></tr>
<tr><td>18</td><td>40000</td><td>262144</td><td>–</td><td>CBM Load Envelope Low S2</td></tr>
<tr><td>19</td><td>80000</td><td>524288</td><td>–</td><td>CBM Load Envelope Low S1</td></tr>
<tr><td>20</td><td>100000</td><td>1048576</td><td>–</td><td>Sensor 4 S2</td></tr>
<tr><td>21</td><td>200000</td><td>2097152</td><td>–</td><td>Sensor 4 S1</td></tr>
<tr><td>22</td><td>400000</td><td>4194304</td><td>–</td><td>Sensor 3 S2</td></tr>
<tr><td>23</td><td>800000</td><td>8388608</td><td>–</td><td>Sensor 3 S1</td></tr>
<tr><td>24</td><td>1000000</td><td>16777216</td><td>–</td><td>Sensor 2 S2</td></tr>
<tr><td>25</td><td>2000000</td><td>33554432</td><td>CBM Load Low Alarm</td><td>Sensor 2 S1</td></tr>
<tr><td>26</td><td>4000000</td><td>67108864</td><td>CBM Sensor 4 Alarm</td><td>Sensor 1 S2</td></tr>
<tr><td>27</td><td>8000000</td><td>134217728</td><td>CBM Sensor 3 Alarm</td><td>Sensor 1 S1</td></tr>
</table>
</div>

<span id="page-41"></span>

**Table 12: Alarm and Warning Conversion Table - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Dec</strong></th><th><strong>Alarm Word 3 in para-meter 16-97 Alarm Word 3</strong></th><th><strong>Warning Word 3 in para-meter 16-98 Warning Word 3</strong></th></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>CBM Sensor 2 Alarm</td><td>CBM Load Envelope High S2</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>CBM Sensor 1 Alarm</td><td>CBM Load Envelope High S1</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>CBM Load High Alarm</td><td>CBM Motor Stator Wind-ing S2</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>CBM Motor Stator Wind-ing Alarm</td><td>CBM Motor Stator Wind-ing S1</td></tr>
</table>
</div>

## 5.4 PCD Parameters

This section describes the parameters relevant for configuring the different fieldbus options. Within the array index of the parameter, make sure to configure the option to set up condition-based monitoring via fieldbus.

**Table 13: Fieldbus Option using Parameter** 8-43 PCD Read Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter 8-43 PCD Read Con-figuration</strong></th><th><strong>Parameter 8-43.0 PCD Read Configuration</strong></th><th><strong>Parameter 8-43.2 PCD Read Configuration</strong></th><th><strong>Parameter 8-43.3 PCD Read Configuration</strong></th></tr>
<tr><td>FC</td><td rowspan="3">[1603] Status word</td><td rowspan="3">[1697] Alarm Word 3</td><td rowspan="3">[1698] Warning Word 3</td></tr>
<tr><td>Modbus RTU</td></tr>
<tr><td>Metasys N2</td></tr>
</table>
</div>

**Table 14: Fieldbus Option using Parameter** 9-16 PCD Read Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter 9-16 PCD Read Con-figuration</strong></th><th><strong>Parameter 9-16.0 PCD Read Configuration</strong></th><th><strong>Parameter 9-16.2 PCD Read Configuration</strong></th><th><strong>Parameter 9-16.3 PCD Read Configuration</strong></th></tr>
<tr><td>VLT PROFIBUS DP MCA 101</td><td rowspan="2">[1603] Status word</td><td rowspan="2">[1697] Alarm Word 3</td><td rowspan="2">[1698] Warning Word 3</td></tr>
<tr><td>VLT PROFINET MCA 120</td></tr>
</table>
</div>

**Table 15: Fieldbus Option using Parameter** 10-12 Process Data Config Read

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter 10-12 Process Data Config Read</strong></th><th><strong>Parameter 10-12.0 Process Data Config Read</strong></th><th><strong>Parameter 10-12.2 Process Data Config Read</strong></th><th><strong>Parameter 10-12.3 Process Data Config Read</strong></th></tr>
<tr><td>VLT DeviceNet MCA 104</td><td>[1603] Status word</td><td>[1697] Alarm Word 3</td><td>[1698] Warning Word 3</td></tr>
</table>
</div>

**Table 16: Fieldbus Option using Parameter** 10-51 Process Data Config Read

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter 10-51 Process Data Config Read</strong></th><th><strong>Parameter 10-51.0 Process Data Config Read</strong></th><th><strong>Parameter 10-51.2 Process Data Config Read</strong></th><th><strong>Parameter 10-51.3 Process Data Config Read</strong></th></tr>
<tr><td>VLT CANopen MCA 105</td><td>[1603] Status word</td><td>[1697] Alarm Word 3</td><td>[1698] Warning Word 3</td></tr>
</table>
</div>

<span id="page-42"></span>

**Table 17: Fieldbus Option using Parameter** 12-22 Process Data Config Read

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter 12-22 Process Data Config Read</strong></th><th><strong>Parameter 12-22.0 Process Data Config Read</strong></th><th><strong>Parameter 12-22.2 Process Data Config Read</strong></th><th><strong>Parameter 12-22.3 Process Data Config Read</strong></th></tr>
<tr><td>VLT EtherNet/IP MCA 121</td><td rowspan="3">[1603] Status word</td><td rowspan="3">[1697] Alarm Word 3</td><td rowspan="3">[1698] Warning Word 3</td></tr>
<tr><td>VLT Modbus TCP MCA 122</td></tr>
<tr><td>VLT POWERLINK MCA 123</td></tr>
</table>
</div>

<span id="page-43"></span>
