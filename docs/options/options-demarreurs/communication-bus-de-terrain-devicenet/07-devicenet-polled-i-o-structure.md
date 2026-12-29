# 7. DeviceNet Polled I/O Structure

Once the EDS file has been loaded, the DeviceNet Module must be added to the scanner list with parameters shown in the following table:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>I/O connection type</td><td>Polled</td></tr>
<tr><td>Poll receive size</td><td>14 bytes</td></tr>
<tr><td>Poll transmit size</td><td>2 bytes</td></tr>
</table>
</div>

Once the soft starter, module and Master have been set up, configured and powered up, the Master will transmit 2 bytes of data to the module and receive 14 bytes of data from the module.

Master > Slave polled I/O output data is as follows:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Byte</strong></th><th><strong>Bit</strong></th><th><strong>Function</strong></th></tr>
<tr><td rowspan="4">0</td><td>0</td><td>0 = Stop command<br>1 = Start command</td></tr>
<tr><td>1</td><td>0 = Enable Start or Stop command<br>1 = Quick Stop (i.e. coast to stop) and disable Start command</td></tr>
<tr><td>2</td><td>0 = Enable Start or Stop command<br>1 = Reset command and disable Start command</td></tr>
<tr><td>3 to 7</td><td>Reserved</td></tr>
<tr><td rowspan="2">1</td><td>0 to 1</td><td>0 = Use soft starter remote input to select motor set<br>1 = Use primary motor set when starting <sup>1</sup><br>2 = Use secondary motor set when starting <sup>1</sup><br>3 = Reserved</td></tr>
<tr><td>2 to 7</td><td>Reserved</td></tr>
</table>
</div>

1 Ensure that the programmable input is not set to Motor Set Select before using this function.

<span id="page-5"></span>

Slave > Master polled I/O input data is as follows:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Byte</strong></th><th><strong>Bit</strong></th><th><strong>Function</strong></th><th><strong>Value</strong></th></tr>
<tr><td rowspan="8">0</td><td>0</td><td>Trip</td><td>1 = Tripped</td></tr>
<tr><td>1</td><td>Warning</td><td>1 = Warning</td></tr>
<tr><td>2</td><td>Running</td><td>0 = Unknown, not ready, ready to start or tripped 1 = Starting, running, stopping or jogging</td></tr>
<tr><td>3</td><td>Reserved</td><td></td></tr>
<tr><td>4</td><td>Ready</td><td>0 = Start or stop command not acceptable<br>1 = Start or stop command acceptable</td></tr>
<tr><td>5</td><td>Control from Net</td><td>1 = Always except in Program mode</td></tr>
<tr><td>6</td><td>Local/Remote</td><td>0 = Local control<br>1 = Remote control</td></tr>
<tr><td>7</td><td>At reference</td><td>1 = Running (full voltage at the motor)</td></tr>
<tr><td>1</td><td>0 to 7</td><td>Status</td><td>0 = Unknown (menu open)<br>2 = Starter not ready (restart delay, thermal delay or run simulation)<br>3 = Ready to start (including warning state)<br>4 = Starting or running<br>5 = Soft stopping<br>7 = Trip<br>8 = Jog forward<br>9 = Jog reverse</td></tr>
<tr><td>2</td><td>0 to 7</td><td>Trip/Warning code</td><td>See trip code table.</td></tr>
<tr><td rowspan="3">3</td><td>0</td><td>Initialised</td><td>1 = Phase sequence bit is valid (bit 1) after 1<sup>st</sup> start</td></tr>
<tr><td>1</td><td>Phase sequence</td><td>1 = Positive phase sequence detected</td></tr>
<tr><td>2 to 7</td><td>Reserved</td><td></td></tr>
<tr><td>4 <sup>1</sup></td><td>0 to 7</td><td>Motor current (low byte)</td><td rowspan="2">Current (A)</td></tr>
<tr><td>5 <sup>1</sup></td><td>0 to 7</td><td>Motor current (high byte)</td></tr>
<tr><td>6</td><td>0 to 7</td><td>Current %FLC (low byte)</td><td rowspan="2">Current as a percentage of soft starter FLC setting (%)</td></tr>
<tr><td>7</td><td>0 to 7</td><td>Current %FLC (high byte)</td></tr>
<tr><td>8</td><td>0 to 7</td><td>% Motor 1 temperature</td><td>Motor 1 thermal model</td></tr>
<tr><td>9</td><td>0 to 7</td><td>% Motor 2 temperature</td><td>Motor 2 thermal model</td></tr>
<tr><td>10</td><td>0 to 7</td><td>% Power factor</td><td>Percentage power factor<br>(100 = power factor of 1)</td></tr>
<tr><td>11</td><td>0 to 7</td><td>Power (low byte)</td><td>Power low byte, scaled by power scale</td></tr>
<tr><td rowspan="3">12</td><td>0 to 3</td><td>Power (high nibble)</td><td>Power high nibble, scaled by power scale</td></tr>
<tr><td>4 to 5</td><td>Power scale</td><td>0 = Multiply power by 10 to get W<br>1 = Multiply power by 100 to get W<br>2 = Power (kW)<br>3 = Multiply power by 10 to get kW</td></tr>
<tr><td>6 to 7</td><td>Reserved</td><td></td></tr>
<tr><td rowspan="2">13</td><td>0 to 3</td><td>Digital Input state</td><td>0 = Start (0 = open, 1 = closed)<br>1 = Stop<br>2 = Reset<br>3 = Input A</td></tr>
<tr><td>4 to 7</td><td>Reserved</td><td></td></tr>
</table>
</div>

1 For models MCD5-0428C and smaller this value will be 10 times greater than the value displayed on the LCP.

<span id="page-6"></span>

### 7.1.1. Trip Codes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Trip Type</strong></th><th><strong>MCD 201</strong></th><th><strong>MCD 202</strong></th><th><strong>MCD 500</strong></th></tr>
<tr><td>0</td><td>No trip</td><td></td><td></td><td></td></tr>
<tr><td>11</td><td>Input A trip</td><td></td><td></td><td></td></tr>
<tr><td>20</td><td>Motor overload (thermal model)</td><td></td><td></td><td></td></tr>
<tr><td>21</td><td>Heatsink overtemperature</td><td></td><td></td><td></td></tr>
<tr><td>23</td><td>L1 phase loss</td><td></td><td></td><td></td></tr>
<tr><td>24</td><td>L2 phase loss</td><td></td><td></td><td></td></tr>
<tr><td>25</td><td>L3 phase loss</td><td></td><td></td><td></td></tr>
<tr><td>26</td><td>Current imbalance</td><td></td><td></td><td></td></tr>
<tr><td>28</td><td>Instantaneous overcurrent</td><td></td><td></td><td></td></tr>
<tr><td>29</td><td>Undercurrent</td><td></td><td></td><td></td></tr>
<tr><td>50</td><td>Power loss/Power circuit</td><td></td><td></td><td></td></tr>
<tr><td>54</td><td>Phase sequence</td><td></td><td></td><td></td></tr>
<tr><td>55</td><td>Frequency (Mains supply)</td><td></td><td></td><td></td></tr>
<tr><td>60</td><td>Unsupported option (function not available in inside delta)</td><td></td><td></td><td></td></tr>
<tr><td>61</td><td>FLC too high (FLC out of range)</td><td></td><td></td><td></td></tr>
<tr><td>62</td><td>Parameter out of Range</td><td></td><td></td><td></td></tr>
<tr><td>70</td><td>Miscellaneous</td><td></td><td></td><td></td></tr>
<tr><td>75</td><td>Motor thermistor</td><td></td><td></td><td></td></tr>
<tr><td>101</td><td>Excess start time</td><td></td><td></td><td></td></tr>
<tr><td>102</td><td>Motor connection</td><td></td><td></td><td></td></tr>
<tr><td>104</td><td>Internal fault x (where x is the fault code detailed in the table below).</td><td></td><td></td><td></td></tr>
<tr><td>113</td><td>Starter communication (between module and soft starter)</td><td></td><td></td><td></td></tr>
<tr><td>114</td><td>Network communication (between module and network)</td><td></td><td></td><td></td></tr>
<tr><td>115</td><td>L1-T1 shorted</td><td></td><td></td><td></td></tr>
<tr><td>116</td><td>L2-T2 shorted</td><td></td><td></td><td></td></tr>
<tr><td>117</td><td>L3-T3 shorted</td><td></td><td></td><td></td></tr>
<tr><td>119</td><td>Time-overcurrent (Bypass overload)</td><td></td><td></td><td></td></tr>
<tr><td>121</td><td>Battery/clock</td><td></td><td></td><td></td></tr>
<tr><td>122</td><td>Thermistor circuit</td><td></td><td></td><td></td></tr>
</table>
</div>

For MCD 500, time-overcurrent protection is only available on internally bypassed models.

The table below details the internal fault code associated with trip code 104.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Internal fault</strong></th><th><strong>Message displayed on the LCP</strong></th></tr>
<tr><td>70 ~ 72</td><td>Current Read Err Lx</td></tr>
<tr><td>73</td><td>Power On in Simulation mode</td></tr>
<tr><td>74 ~ 76</td><td>Motor connection Tx</td></tr>
<tr><td>77 ~ 79</td><td>Firing fail SCRx</td></tr>
<tr><td>80 ~ 82</td><td>VZC Fail Px</td></tr>
<tr><td>83</td><td>Low Control Volts</td></tr>
<tr><td>84 ~ 98</td><td>Internal fault X<br>Contact your local supplier with the fault code (X).</td></tr>
</table>
</div>

<span id="page-7"></span>
