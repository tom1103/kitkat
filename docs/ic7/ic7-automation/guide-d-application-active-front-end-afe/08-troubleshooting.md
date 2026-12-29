# 8 Troubleshooting

## 8.1 Viewing and Resetting Events

The iC7 power converter series can produce three types of events. Info, Warning, and Fault type events.

Info events are events mainly notifications of situations, or for logging events into the event history. Info events are not highlighted through any indicator LEDs and so on. An active info and its details can be viewed in the Active Events list and the same information is stored into the Event History. An info event is reset automatically once the triggering conditions are no longer active.

When a warning event occurs, status indicators on the control panel and control board LEDs turn yellow, and a yellow, triangular warning symbol appears in the device status panel of MyDrive® Insight. An active warning and its details can be viewed in the Active Events list and the same information is stored into the Event History. While a warning is active, the converter remains operational. A warning event is reset automatically once the triggering conditions are no longer active.

When a fault event occurs, status indicators on the control panel and control board LEDs turn red, and a red, bell-shaped fault symbol appears in the device status panel of MyDrive® Insight. An active fault and its details can be viewed in the Active Events list and the same information is stored into the Event History. When a fault becomes active, the converter stops operation. Depending on the fault and the settings, the main circuit breaker can also be opened. To reset a fault event the fault triggering conditions must be inactive, and a reset command (fault acknowledgment) must be given to the converter.

To access the Active Events on the control panel, press the [Info] button on the home screen, or navigate to **3.2.1 Active Events** in the parameter menu **.** With MyDrive® Insight, establish a connection to the drive and navigate to Events > Live.

To access the Even History on the control panel, navigate to **3.2.2 Event History** in the parameter menu **.** With MyDrive® Insight, establish a connection to the drive and navigate to Events > Live.

## 8.2 Reading the Event Summary Table

The following chapter contains a summarized table of all the events in an Active Front End converter.

Events in iC7 converters have 2 different identifiers: Group numbers and Individual numbers. The group numbers for iC7 converters follow the DRIVECOM industry standard error code specification. [The specification originated with the Interbus communication profile. The Interbus V3.0 base profile](http://interbus.de/dl/Basisprofil_V3.0.pdf) [was released on 2018-04-19. The inverter specific profile](http://interbus.de/dl/InterbusProfile_driv_22_de.pdf) was released on 1997-12-15. The error code specification was adopted by CAN in Automation and ODVA and is used within their respective [Converter Profile. The list of standardized error codes can be found within IEC 61800-7-201.](https://sd.ds.dk/Account/LogOn?ReturnUrl=%2f#q=61800-7-201&t=ds)

Unlike individual numbers, the group numbers are not unique since multiple errors can be related to each other. An example is different ground faults which share the Group Number 0x2330.

The rest of the table shows a display name, brief description, possible causes for the event and associated mitigation actions (if applicable).

<span id="page-163"></span>

![](_img/p0163-02.png){width=92px}

## 8.3 Events Summary for Active Front End

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td>0x2110</td><td>4379</td><td>CM Current High</td><td>An excessive common mode current has been detected in the LCL-filter.</td><td>Faulty components. Loose cable connection. Faulty cables.</td><td>Check the components, cables, and connections.</td></tr>
<tr><td>0x2212</td><td>4374</td><td>DC-link Resonance</td><td>A resonance on the DC link with excessive RMS current values has been detected.</td><td>Switching frequency or its 2nd multiple is in the range of system resonance frequency.</td><td>Contact Danfoss service.</td></tr>
<tr><td>0x2221</td><td>4384</td><td>Thermal Overload Rectifier</td><td>The rectifier is thermally overloaded. Mission profile is too demanding.</td><td>Too high loading on the rectifier.</td><td>Check the load profile.</td></tr>
<tr><td>0x2222</td><td>4373</td><td>DC-link Overcurrent</td><td>An overcurrent on the main DC-link capacitors has been detected.</td><td>Faulty DC-link capacitor.</td><td>Contact Danfoss service.</td></tr>
<tr><td rowspan="7">0x2311</td><td>4097</td><td>Inverter Overload</td><td>Thermal overload is detected in the inverter of the drive.</td><td>Too high loading of the inverter.</td><td>Reduce the output load. Consider applying limits.</td></tr>
<tr><td>4368</td><td>Output Current High 0</td><td>The output current of the drive has exceeded its normal range at low speed.</td><td rowspan="2">Shock load or too fast acceleration with high-inertia loads can cause this fault.</td><td rowspan="2">Check that the motor size matches the drive, and the motor data is correct.<br>Check that the motor shaft can be turned.</td></tr>
<tr><td>4369</td><td>Output Current High 1</td><td>The output current of the drive has exceeded its normal range.</td></tr>
<tr><td>4375</td><td>Excessive Current Limiting</td><td>The output current of the drive has exceeded the current limit multiple times.</td><td>Motor and drive mismatch.<br>Motor misconfiguration. Too high loading of the inverter.<br>Blocked motor shaft.</td><td>Check that the motor size matches the drive, and the motor data is correct.<br>Check that the motor shaft can be turned.</td></tr>
<tr><td>4377</td><td>Smart Derating Fault</td><td>A Smart Derating fault is detected.</td><td>The load is too demanding for the current derating level.</td><td>Lower the switching frequency if possible.</td></tr>
<tr><td>4380</td><td>Current Limit Setting Fault</td><td>The actual current limit setting is too high relative to the selected constant control frequency level.</td><td>Incorrect current limit or modulation settings.</td><td>Reduce the control frequency setting or reduce the current limit setting.</td></tr>
<tr><td>5129</td><td>Overload Event</td><td>Overload is detected based on motor current, torque, or power.</td><td>Too high loading of the inverter.</td><td>Reduce the output load. Consider applying limits.</td></tr>
<tr><td rowspan="3">0x2330</td><td>4352</td><td>Ground Fault 0</td><td rowspan="2">A high-impedance ground fault is detected on the output.</td><td rowspan="3">Damaged motor cable or motor.</td><td rowspan="2">Check the insulation of motor cable and motor.</td></tr>
<tr><td>4353</td><td>Ground Fault 1</td></tr>
<tr><td>4354</td><td>Ground Fault 2</td><td>A low-impedance ground fault is detected on the output.</td><td>Power cycle is required. Check the insulation of</td></tr>
</table>
</div>

<span id="page-164"></span>

![](_img/p0164-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td></td><td>4355</td><td>Ground Fault 21</td><td>A high or low-impedance ground fault is detected on the output.</td><td></td><td>motor cable and motor.</td></tr>
<tr><td rowspan="3">0x2340</td><td>4356</td><td>Inverter Short Circuit</td><td>A short circuit at the inverter output is detected.</td><td>Damaged motor cable or motor.</td><td>Power cycle is required. Check the motor and motor cable.</td></tr>
<tr><td>4370</td><td>Output Current High 2</td><td>A critical output overcurrent has been detected.</td><td>Damaged motor cable or motor.</td><td>Power cycle is required. Check for short circuits on the output.</td></tr>
<tr><td>4649</td><td>Desat Gate Driver</td><td>The gate driver has detected desaturation condition.</td><td>Faulty component. Extremely high overcurrent.</td><td>Power cycle is required. Contact the local Danfoss service.<br>If the fault occurs the same time as Overcurrent fault, check installations and components from AC output to load.</td></tr>
<tr><td>0x23fe</td><td>4371</td><td>Current Imbalance</td><td>A current imbalance between paralleled power units has been detected.</td><td>Faulty current measurement. Impedance mismatch from parallel modules to point of common coupling.<br>Transistor switching time compensation disabled.</td><td>Check installation connections.<br>Contact the local Danfoss distributor.</td></tr>
<tr><td rowspan="2">0x3110</td><td>4162</td><td>Grid Voltage Spikes</td><td>Excessive spikes on the grid voltage have been detected.</td><td>Faulty grid supply. Loose cable connection. Faulty cables or fuses.</td><td>Check the grid supply, cables, connections, and fuses.</td></tr>
<tr><td>4164</td><td>Grid Voltage High</td><td>Grid voltage (RMS) above the normal operating range is detected.</td><td>Faulty grid supply. Loose cable connection. Faulty cables or fuses. Wrong unit voltage class selection.</td><td>Check unit voltage class selection.<br>Check the grid supply, cables, connections, and fuses.</td></tr>
<tr><td>0x3120</td><td>4165</td><td>Grid Voltage Low</td><td>A grid voltage (RMS) below the normal operating range is detected.</td><td>Faulty grid supply. Loose cable connection. Faulty cables or fuses. Wrong unit voltage class selection.</td><td>Check unit voltage class selection.<br>Check the grid supply, cables, connections, and fuses.</td></tr>
<tr><td rowspan="2">0x3130</td><td>4160</td><td>Missing Grid Phase</td><td>A missing phase is detected on the grid side.</td><td rowspan="2">Faulty grid supply. Loose cable connection. Faulty cables or fuses.</td><td rowspan="2">Check the grid supply, cables, connections, and fuses.</td></tr>
<tr><td>4163</td><td>Grid Imbalance</td><td>A large imbalance of the grid voltages is detected.</td></tr>
<tr><td>0x3140</td><td>4161</td><td>Grid Frequency Out of Range</td><td>A grid frequency outside the normal</td><td>Input line phase is missing.</td><td>Check the grid supply, cables, connections, and</td></tr>
</table>
</div>

<span id="page-165"></span>

![](_img/p0165-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td>operating range is detected.</td><td rowspan="2">Rated current of supply is too low compared to the AFE unit.<br>Grid frequency is too high or too low.<br>Main Circuit Breaker is open.</td><td rowspan="2">fuses.</td></tr>
<tr><td>4166</td><td>Grid Synchronization Error</td><td>The drive is unable to maintain the synchronization to the grid voltage.</td></tr>
<tr><td>0x3211</td><td>4145</td><td>DC-link Voltage High 1</td><td>The voltage of the DC link is above the normal operating range and has reached a critical level.</td><td rowspan="2">Too fast motor braking. Grid transients.</td><td rowspan="2">Increase deceleration time, enable the overvoltage controller, use AC brake, or use a brake resistor while braking.</td></tr>
<tr><td>0x3212</td><td>4144</td><td>DC-link Voltage High 2</td><td>The voltage of the DC link is above the normal operating range and has reached a critical level.</td></tr>
<tr><td>0x3221</td><td>4146</td><td>DC-link Voltage Low</td><td>The DC-link voltage is below the normal operating range.</td><td>Fault in DC-voltage supply (rectifier or front-end converter).</td><td>Check the DC-supply unit.<br>Try to enable undervoltage protection to keep the drive running as long as possible.</td></tr>
<tr><td rowspan="2">0x32ff</td><td>4147</td><td>DC-link Voltage Ripple</td><td>Excessive voltage ripple has been detected on the main DC-link capacitors.</td><td>Grid voltage imbalance.</td><td>Reduce the output power.</td></tr>
<tr><td>4148</td><td>DC-link Imbalance</td><td>An imbalance across the DC-link capacitors is detected. If the fault remains after resetting the drive, service is required.</td><td>The imbalance can be caused by a component fault of the DC link.</td><td>Try resetting the drive. Inspect the drive. Service the drive. Contact Danfoss service.</td></tr>
<tr><td>0x4110</td><td>4099</td><td>Ambient Temp. High</td><td>The ambient temperature is too high.</td><td>Excessive heating or insufficient cooling of the drive’s ambient temperature.</td><td>Check the temperature and cooling conditions. Lower the temperature or improve the cooling conditions.</td></tr>
<tr><td rowspan="3">0x4280</td><td>5132</td><td>Temp. Protection 1</td><td>Temperature protection 1 is triggered. The temperature has exceeded the configured value.</td><td rowspan="3" colspan="2">The device under Check the status of the measurement is heating monitored device.<br>up. Check the probe<br>The probe connection is connection.<br>faulty.</td></tr>
<tr><td>5133</td><td>Temp. Protection 2</td><td>Temperature protection 2 is triggered. The temperature has exceeded the configured value.</td></tr>
<tr><td>5134</td><td>Temp. Protection 3</td><td>Temperature protection 3 is triggered. The temperature has exceeded the configured value.</td></tr>
</table>
</div>

<span id="page-166"></span>

![](_img/p0166-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="9"></td><td>5135</td><td>Temp. Protection 4</td><td>Temperature protection 4 is triggered. The temperature has exceeded the configured value.</td><td rowspan="7" colspan="2"></td></tr>
<tr><td>5136</td><td>Temp. Protection 5</td><td>Temperature protection 5 is triggered. The temperature has exceeded the configured value.</td></tr>
<tr><td>5137</td><td>Temp. Protection 6</td><td>Temperature protection 6 is triggered. The temperature has exceeded the configured value.</td></tr>
<tr><td>5147</td><td>Temp. Protection 7</td><td>Temperature protection 7 is triggered. The temperature has exceeded the configured value.</td></tr>
<tr><td>5148</td><td>Temp. Protection 8</td><td>Temperature protection 8 is triggered. The temperature has exceeded the configured value.</td></tr>
<tr><td>5149</td><td>Temp. Protection 9</td><td>Temperature protection 9 is triggered. The temperature has exceeded the configured value.</td></tr>
<tr><td>5154</td><td>Temp. Protection 10</td><td>Temperature protection 10 is triggered. The temperature has exceeded the configured value.</td></tr>
<tr><td>5138</td><td>Temperature Sensor Out of Range</td><td>One of the temperature sensor readings is outside of set range.</td><td>The temperature probe is faulty.<br>The connection to the probe is faulty.</td><td>Check the status and connection of the probe.</td></tr>
<tr><td>5241</td><td>Input Section Overtemperature</td><td>An overtemperature is detected in the mains input section of the enclosure.</td><td>Insufficient enclosure cooling.<br>Converter overloading. Faulty overtemperature signal wiring or connection.</td><td>Check the enclosure cooling.<br>Reduce converter load. Check the signal wiring and connection.</td></tr>
<tr><td rowspan="2">0x4281</td><td>5143</td><td>Thermistor Monitor 1</td><td>The input of thermistor monitor 1 has exceeded the 4 kilo ohm threshold.</td><td rowspan="2">The device under measurement is heating up.<br>The thermistor connection is faulty.</td><td rowspan="2">Check the status of the monitored device. Check the thermistor connection.</td></tr>
<tr><td>5144</td><td>Thermistor Monitor 2</td><td>The input of thermistor monitor 2 has exceeded the 4 kilo ohm</td></tr>
</table>
</div>

<span id="page-167"></span>

![](_img/p0167-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td>threshold.</td><td rowspan="2"></td><td rowspan="2"></td></tr>
<tr><td>5145</td><td>Thermistor Monitor 3</td><td>The input of thermistor monitor 3 has exceeded the 4 kilo ohm threshold.</td></tr>
<tr><td rowspan="7">0x42ff</td><td>4200</td><td>Power Option Temp. High 1</td><td>The temperature of a power option has exceeded the normal temperature range.</td><td rowspan="2">Excessive loading of the power option. Insufficient cooling of the ambient temperature around the power option.</td><td rowspan="2">Check the cooling conditions. Reduce the load or the ambient temperature.</td></tr>
<tr><td>4201</td><td>Power Option Temp. High 2</td><td>The temperature of a power option has reached a critical level.</td></tr>
<tr><td>4202</td><td>Power Option Temp. Low</td><td>The temperature of a power option component is too low.</td><td>Excessive heating or insufficient cooling of the ambient temperature around the power option.</td><td>Check the ambient temperature. Increase the ambient temperature around the power option.</td></tr>
<tr><td>4203</td><td>Power Option Temp. Limit</td><td>The temperature of a power option component is at the upper limit of the normal temperature.</td><td>Excessive loading of the power option. Insufficient cooling of the ambient temperature around the power option.</td><td>Check the cooling conditions. Reduce the load or the ambient temperature.</td></tr>
<tr><td>4204</td><td>Power Option Temp. Imbal. 1</td><td>The thermal imbalance between the power option components exceeds the normal operating range.</td><td rowspan="3">Faulty installation of the power option or its thermal measurement components. Defective power option or its thermal measurement components.</td><td rowspan="3">Check the power option component for installation errors or defects.<br>Check the option’s thermal measurement components for installation errors, connection issues, or defects.</td></tr>
<tr><td>4205</td><td>Power Option Temp. Imbal. 2</td><td>An excessive thermal imbalance between power option components has been detected.</td></tr>
<tr><td>4206</td><td>Power Option Temp. Imbal. Limit</td><td>The thermal imbalance between the power option components is at the upper limit of the normal operating range.</td></tr>
<tr><td rowspan="2">0x4310</td><td>4103</td><td>Inverter Temp. Limit</td><td>The temperature of the inverter heat sink is at the upper limit of the normal temperature range.</td><td>High ambient temperature. Insufficient cooling. Overloading of the drive.</td><td>Check cooling and heat sink conditions. Reduce the output current or ambient temperature. The drive may derate if the temperature is not lowered.</td></tr>
<tr><td>4104</td><td>Inverter Temp. High 1</td><td>The temperature of the inverter heat sink has exceeded the normal temperature level. Check cooling and heat sink conditions. Reduce the output current or ambient temperature.</td><td>High ambient temperature. Insufficient cooling. Overloading of the drive.</td><td>Check cooling and heat sink conditions. Reduce the output current to avoid a protected fault.</td></tr>
</table>
</div>

<span id="page-168"></span>

![](_img/p0168-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="9"></td><td>4105</td><td>Inverter Temp. High 2</td><td>The temperature of the inverter heat sink has reached a critical level.</td><td></td><td></td></tr>
<tr><td>4110</td><td>IGBT Temp. High</td><td>An inverter IGBT overtemperature has been detected.</td><td>High ambient temperature. Insufficient cooling. Overloading of the drive.</td><td>Reduce the ambient temperature, the output current and/or the switching frequency. Check the cooling and the condition of the heat sink.</td></tr>
<tr><td>4113</td><td>Rectifier Temp. Limit</td><td>The temperature of the rectifier heat sink is at the upper limit of the normal temperature range.</td><td rowspan="4" colspan="2">High ambient Check cooling and heat temperature. sink conditions. Reduce the output power Insufficient cooling.<br>(torque, speed) or the Overloading of the ambient temperature. drive.</td></tr>
<tr><td>4114</td><td>Rectifier Temp. High 1</td><td>The temperature of the rectifier heat sink has exceeded the normal temperature range.</td></tr>
<tr><td>4115</td><td>Rectifier Temp. High 2</td><td>The temperature of the rectifier heat sink has reached a critical level.</td></tr>
<tr><td>4117</td><td>Power Unit Temp. Limit</td><td>The internal air temperature of the drive is at the upper limit of the normal temperature range.</td></tr>
<tr><td>4118</td><td>Power Unit Temp. High 1</td><td>The internal air temperature of the drive has exceeded its normal temperature range.</td><td rowspan="2">High ambient temperature. Insufficient cooling. Overloading of the drive.</td><td rowspan="2">Check cooling and heat sink conditions. Reduce the output power (torque, speed) or the ambient temperature.</td></tr>
<tr><td>4119</td><td>Power Unit Temp. High 2</td><td>The internal air temperature of the drive has reached a critical value.</td></tr>
<tr><td>4125</td><td>IGBT Temp. High</td><td>An inverter IGBT temperature has reached a critical value.</td><td>High ambient temperature. Insufficient cooling. Overloading of the drive.</td><td>Reduce the drive's output current if possible to avoid a protected fault.</td></tr>
<tr><td rowspan="2">0x4320</td><td>4102</td><td>Ambient Temp. Low</td><td>The drive is operated at a too low ambient temperature.</td><td>Low ambient temperature. Insufficient heating or excessive cooling.</td><td>Check the ambient temperature. Increase the ambient temperature or consider an external heater to increase the temperature around the drive.</td></tr>
<tr><td>4112</td><td>Rectifier Temp. Low</td><td>The temperature of the rectifier heat sink is too low.</td><td>Low ambient temperature. Insufficient heating or</td><td>Check the ambient temperature. Increase the ambient temperature or consider</td></tr>
</table>
</div>

<span id="page-169"></span>

![](_img/p0169-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td>excessive cooling.</td><td>an external heater to increase the temperature around the drive.</td></tr>
<tr><td>4116</td><td>Power Unit Temp. Low</td><td>The internal air temperature of the drive is below the normal operating range.</td><td>Low ambient temperature. Insufficient heating or excessive cooling.</td><td>The drive is operated at a too low ambient temperature. Consider an external heater to avoid this warning or fault.</td></tr>
<tr><td>0x4380</td><td>5240</td><td>Cooling Monitor</td><td>The cooling signal to an external cooling unit is missing.</td><td>Faulty external cooling unit.<br>Faulty external cooling unit signal.</td><td>Check the external cooling unit.<br>Check the signal wiring and connections to the cooling unit.</td></tr>
<tr><td rowspan="6">0x43fe</td><td>4120</td><td>Control Board Temp. Low</td><td>The temperature of the control board is below the normal temperature range.</td><td>Low ambient temperature. Insufficient heating or excessive cooling.</td><td>Check the ambient temperature. Increase the ambient temperature or consider an external heater to increase the temperature at the drive.</td></tr>
<tr><td>4121</td><td>Control Board Temp. Limit</td><td>The temperature of the control board is at the upper limit of the normal temperature range.</td><td rowspan="3" colspan="2">High ambient Check cooling temperature. conditions and load of the control board. Insufficient cooling.<br>Reduce the load on the Overloading of the control board or the control board. ambient temperature. To reduce load, consider reducing switching frequency or number of active features.</td></tr>
<tr><td>4122</td><td>Control Board Temp. High 1</td><td>The temperature of the control board has exceeded its normal temperature range.</td></tr>
<tr><td>4123</td><td>Control Board Temp. High 2</td><td>The temperature of the control board has reached a critical level.</td></tr>
<tr><td>4126</td><td>IGBT Temperature Imbalance</td><td>There is a temperature imbalance between 1 or more IGBTs.</td><td rowspan="2">Defective IGBTs. Insufficient cooling. Defective driver boards.</td><td rowspan="2">Check the condition of IGBT modules and their connections.<br>Check the cooling of the power unit.<br>Check the driver boards.</td></tr>
<tr><td>4127</td><td>IGBT Temperature Imbalance</td><td>An excessive thermal imbalance between the IGBT modules has been detected.</td></tr>
<tr><td>0x5100</td><td>4641</td><td>24V Backup Mode</td><td>The drive is in 24 V backup mode. The control section (including parameter configurations) and installed options are kept operational.</td><td>No connection to the power unit.</td><td>Establish or inspect the connection to the power unit.</td></tr>
<tr><td>0x5110</td><td>4224</td><td>Analog Input Overload</td><td>Analog input overload detected.</td><td>High input voltage or current from external source.<br>Short circuit.</td><td>Check the input voltage supply and prefer using the I/O option’s own 10 V source for analog inputs.</td></tr>
</table>
</div>

<span id="page-170"></span>

![](_img/p0170-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Check the connections.</td></tr>
<tr><td rowspan="2">0x5112</td><td>4640</td><td>24V Supply Fault</td><td>The 24 V supply is outside its normal operating range for the control board.</td><td>Faulty supply, connection, or cables in the control board +24 V external power supply.</td><td>Cycle Power.<br>Inspect the supply source.<br>Inspect the supply connections and cables.</td></tr>
<tr><td>4226</td><td>Supply Overload 24V</td><td>24 V supply overload detected in an I/O option board.</td><td>Short circuit in the digital I/O +24 V control voltage terminal.</td><td>Check the connections.</td></tr>
<tr><td>0x5114</td><td>4642</td><td>3.3V Supply Low</td><td>The voltage of the power board internal 3.3 V supply is below its normal operating range.</td><td rowspan="2">Faulty or insufficient supply voltage for the power board. Defective power board components.</td><td rowspan="2">Check the power board power supply.<br>Check the power board. Contact Danfoss service.</td></tr>
<tr><td>0x5118</td><td>4643</td><td>28V Supply Low</td><td>The voltage of the power board internal 28 V supply is below its normal operating range.</td></tr>
<tr><td>0x511a</td><td>4227</td><td>Supply Overload 10V</td><td>10 V supply overload detected in an I/O option.</td><td>Short circuit in the analog I/O +10 V reference voltage terminal.</td><td>Check the connections.</td></tr>
<tr><td>0x5160</td><td>4225</td><td>Digital Output Overload</td><td>Digital output overload detected.</td><td>Overcurrent in the output due to low resistive loading or short circuit.</td><td>Inspect the output connections.<br>Consider adding pull-down resistors to reduce the current.</td></tr>
<tr><td rowspan="2">0x51fe</td><td>4644</td><td>Gate Driver Voltage Fault</td><td>The gate driver supply voltage is outside its normal operating range.</td><td>Faulty IGBT driver board.</td><td>Power cycle is required. Contact Danfoss service.</td></tr>
<tr><td>4653</td><td>Gate Driver Fault</td><td>A gate driver fault is detected or a link to the gate driver is broken.</td><td>Faulty IGBT driver board or its connection</td><td>Contact Danfoss service.</td></tr>
<tr><td rowspan="2">0x51ff</td><td>4645</td><td>Power Board Supply Fault</td><td>A power supply fault on the power board has been detected.</td><td rowspan="2">Faulty supply, connection, or cables in the power board +24 V auxiliary power supply.</td><td rowspan="2">A power cycle is required.<br>Inspect the supply source.<br>Inspect the supply connections and cables.</td></tr>
<tr><td>4646</td><td>Power Supply Voltage</td><td>A power supply voltage is outside its normal operating range.</td></tr>
<tr><td>0x5210</td><td>4378</td><td>Current Sensor Fault</td><td>A defective current sensor or an error in the calibration of the current sensors has been detected.</td><td>A defective current sensor.<br>Sensor calibration error.</td><td>Service the drive. Contact Danfoss service.</td></tr>
<tr><td>0x54fd</td><td>4647</td><td>Function Disabled</td><td>The protection logic keeps the trip active until the configuration of the power unit protection levels is ready.</td><td>The Functional Safety module is misconfigured.</td><td>Check the Functional Safety Settings.</td></tr>
</table>
</div>

<span id="page-171"></span>

![](_img/p0171-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="3">0x54fe</td><td>4628</td><td>STO Activated</td><td>The Safe Torque-Off (STO) is activated and an unintended restart is prevented until the STO-request has been reset.</td><td rowspan="3" colspan="2">An STO command was Check the validity of the given to the drive. command from its<br>The STO signal or its source.<br>connection is faulty. Check the health and connection of the STO Functional Safety<br>signal and the<br>module is faulty or<br>Functional Safety installed incorrectly.<br>module.</td></tr>
<tr><td>4629</td><td>STO Fault Ch. A</td><td>The Safe Torque-Off (STO) is activated due to a discrepancy fault: Channel A is not activated, while channel B is activated.</td></tr>
<tr><td>4630</td><td>STO Fault Ch. B</td><td>The Safe Torque-Off (STO) is activated due to a discrepancy fault: Channel B is not activated, while channel A is activated.</td></tr>
<tr><td rowspan="3">0x54ff</td><td>4149</td><td>DC-link Short Circuit</td><td>An internal short circuit is detected in the DC link.</td><td rowspan="3" colspan="2">Faulty DC-link A power cycle is components. required.<br>Service the drive. Contact Danfoss service.</td></tr>
<tr><td>4150</td><td>DC Capacitor Short Circuit</td><td>A short circuit in a DC-link capacitor is detected.</td></tr>
<tr><td>4151</td><td>DC-link Short Circuit 2</td><td>A short circuit in the DC-link capacitor is detected.</td></tr>
<tr><td rowspan="2">0x5530</td><td>4790</td><td>Control Data Error</td><td>A data error is detected in the control data database EEPROM.</td><td>Control Data does not match what the current version of the control software expects.</td><td>Contact Danfoss service.</td></tr>
<tr><td>4791</td><td>Invalid PUD</td><td>A data error has been detected in the power unit database EEPROM.</td><td>Power Unit Data does not match what the current version of the control software expects.</td><td>Contact Danfoss service.</td></tr>
<tr><td rowspan="5">0x6100</td><td>4134</td><td>System Time Adjust</td><td>System time has been adjusted.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>4135</td><td>Real Time Clock Hardware Error</td><td>Hardware error has been detected in real-time clock.</td><td>RTC battery missing or with low charge.</td><td>Install or replace the RTC battery.</td></tr>
<tr><td>4304</td><td>License Missing</td><td>A required license is missing.</td><td>A fieldbus connection from an unlicensed protocol was attempted.</td><td>Use a licensed protocol. Acquire a license.</td></tr>
<tr><td>4349</td><td>Authenticity Error</td><td>Files authenticity verification error occurred.</td><td>The application within the drive is either missing or unauthenticated.</td><td>Upload an authenticated application.</td></tr>
<tr><td>4351</td><td>System Fault</td><td>A system fault has been detected. See additional information for details.</td><td>Software issue.</td><td>Cycle power.</td></tr>
</table>
</div>

<span id="page-172"></span>

![](_img/p0172-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="9"></td><td>4357</td><td>Firmware Crash</td><td>A firmware crash occurred and detailed information is provided.</td><td>Control board overloading.<br>Faulty connection to one or more nodes. Faulty circuit boards.</td><td>Check that all boards are properly powered, installed, connected, and wired together. Check the condition of all circuit boards. Reduce control board loading.<br>Contact the Danfoss supplier or the service department if the fault persists.</td></tr>
<tr><td>4567</td><td>Restore Status</td><td>Provides information about the restore operation of a setting.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>4568</td><td>Automatic Reset</td><td>All event conditions have cleared and triggered events have been automatically reset.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>4816</td><td>PLC Task Overrun</td><td>The high CPU load is inhibiting normal operation of the application (PLC task overrun).</td><td rowspan="2">Software issue.<br>Control board overloading.<br>Faulty connection to one or more nodes. Faulty circuit boards.</td><td rowspan="2">Cycle power.<br>Check that all boards are properly powered, installed, connected, and wired together. Check the condition of all circuit boards. Reduce control board loading.<br>Contact the Danfoss supplier or the service department if the fault persists.</td></tr>
<tr><td>4817</td><td>PLC Runtime Error</td><td>The PLC runtime has stopped responding. The application has been halted.</td></tr>
<tr><td>4832</td><td>Node Discovery</td><td>Node discovery and configuration are in progress. The modulation is inhibited.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>4833</td><td>Node Commissioning</td><td>Nodes are being commissioned.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>4834</td><td>Node Missing</td><td>A previously commissioned node is no longer available. The drive is waiting for the node to be available.</td><td>The node is without power.<br>Connection to the node is faulty.</td><td>Check that the node is powered on.<br>Check the connection to the node.<br>If the node has been intentionally removed, recommission the drive.</td></tr>
<tr><td>4851</td><td>Restart Required</td><td>A configuration change requires a soft-cycle or power-cycle to take effect. Modulation is inhibited.</td><td>Configuration change.</td><td>Soft- or power-cycle the drive.</td></tr>
</table>
</div>

<span id="page-173"></span>

![](_img/p0173-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="4"></td><td>4855</td><td>Internal Fault</td><td>An internal fault has been detected related to temporal operations. Note the occurrence number for further troubleshooting directions.</td><td rowspan="2">Software issue.<br>Control board overloading.<br>Faulty connection to one or more nodes. Faulty circuit boards.</td><td rowspan="2">Cycle power.<br>Check that all boards are properly powered, installed, connected, and wired together. Check the condition of all circuit boards. Reduce control board loading.<br>Contact the Danfoss supplier or the service department if the fault persists.</td></tr>
<tr><td>4856</td><td>Internal Fault</td><td>An internal fault has been detected related to asynchronous operations. Note the occurrence number for further troubleshooting directions.</td></tr>
<tr><td>4857</td><td>Software Update</td><td>The drive is currently performing an update of the software.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>5130</td><td>Quick Stop Event</td><td>A quick stop has been requested.</td><td>The user has requested a quick stop, or the quick stop signal is faulty.</td><td>Check why a quick stop was requested.<br>Check the fieldbus or digital input signal health and connection.</td></tr>
<tr><td>0x6180</td><td>5260</td><td>Event Simulation</td><td>The event with the number 5260 is simulated.</td><td>The event simulator was activated with its dedicated test event.</td><td>No action.</td></tr>
<tr><td rowspan="6">0x6181</td><td>4980</td><td>A Digital Input terminal is unknown by system</td><td>A digital input terminal has been selected that is unknown by the system.</td><td rowspan="4" colspan="2">An I/O option has been Check I/O options. moved or removed.<br>Reconfigure the function that is using the terminal in question.</td></tr>
<tr><td>4981</td><td>A Digital Output terminal is unknown by system</td><td>A digital output terminal has been selected that is unknown by the system.</td></tr>
<tr><td>4982</td><td>An Analog Input terminal is unknown by system</td><td>An analog input terminal has been selected that is unknown by the system.</td></tr>
<tr><td>4983</td><td>An Analog Output terminal is unknown by system</td><td>An analog output terminal has been selected that is unknown by the system.</td></tr>
<tr><td>4984</td><td>A Digital Output occupied</td><td>A digital output is in use by another function or fieldbus. If a Fieldbus has taken control over a terminal, it has priority over parameter selection.</td><td rowspan="2">Several entities (fieldbus or I/O) have been configured to use the same terminal.</td><td rowspan="2">Reconfigure I/O and fieldbus functions to use their individual terminals.</td></tr>
<tr><td>4985</td><td>An Analog Output occupied</td><td>An analog output is in use by another function or fieldbus. If a Fieldbus has taken control over a terminal, it has priority</td></tr>
</table>
</div>

<span id="page-174"></span>

![](_img/p0174-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td></td><td></td><td></td><td>over parameter selection.</td><td></td><td></td></tr>
<tr><td rowspan="3">0x61f7</td><td>4800</td><td>Low Storage Space</td><td>The available storage space for the file system is low.</td><td>Too many parameter backups, datalogger, or event log files within the drive’s file system.</td><td>Transfer parameter backups, logs and or datalogger files to external memory to free up space.</td></tr>
<tr><td>4801</td><td>Data Logger Storage</td><td>Volume restriction limits are preventing additional datalogger capture files from being stored.</td><td>Low storage space. Demanding datalogger settings.</td><td>Transfer files to external memory to free up space.<br>Reduce the sampling time, logging window or number of signals.</td></tr>
<tr><td>4802</td><td>Event Logger Storage</td><td>Volume restriction limits are preventing additional event log capture files from being stored.</td><td>Low storage space.</td><td>Transfer files to external memory to free up space.</td></tr>
<tr><td rowspan="6">0x61fb</td><td>4600</td><td>Option Communication Fault</td><td>A fault of the communication with an option or other node has been detected. Note the occurrence number for further troubleshooting directions.</td><td rowspan="6" colspan="2">Faulty connection to the Cycle power.<br>node.<br>Check that all boards Faulty circuit boards. are properly powered, installed, connected, and wired together. Check the condition of all circuit boards. Contact the Danfoss supplier or the service department if the fault persists.</td></tr>
<tr><td>4601</td><td>Internal Communication Fault</td><td>An internal communication fault has been detected in the auxiliary bus. Note the occurrence number for further troubleshooting directions.</td></tr>
<tr><td>4602</td><td>Option Communication Fault</td><td>A fault of the communication with an option has been detected.</td></tr>
<tr><td>4607</td><td>Internal Communication Fault</td><td>An internal communication fault has been detected between different nodes. Note the occurrence number for further troubleshooting directions.</td></tr>
<tr><td>4631</td><td>Internal Communication Fault</td><td>An internal communication fault to a power node has been detected. Note the occurrence number for further troubleshooting directions.</td></tr>
<tr><td>4632</td><td>Internal Communication</td><td>An internal</td></tr>
</table>
</div>

<span id="page-175"></span>

![](_img/p0175-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td>Fault</td><td>communication fault to an optional node has been detected. Note the occurrence number for further troubleshooting directions.</td><td></td><td></td></tr>
<tr><td>4654</td><td>Control Node Disconnected</td><td>Internal communication route to one or more control nodes have been disconnected in a drive-to-drive system.</td><td>Control board or extender board is not powered.<br>Faulty connection. Faulty control node or extender board.</td><td>Check the control board and associated extender board for power, connection, or defect issues.</td></tr>
<tr><td rowspan="6">0x61fc</td><td>4605</td><td>Internal Communication Fault</td><td>An internal communication fault has been detected with high-speed bus to power system. Note the occurrence number for further troubleshooting directions.</td><td rowspan="6" colspan="2">Faulty connection to the Cycle power.<br>node. Check that all boards Faulty circuit boards. are properly powered, installed, connected, and wired together. Check the condition of all circuit boards. Contact the Danfoss supplier or the service department if the fault persists.</td></tr>
<tr><td>4606</td><td>Internal Communication Fault</td><td>An internal communication fault has been detected. Cycle power, check the wiring if applicable, contact the Danfoss supplier or the service department if the fault persists. Note the occurrence number for further troubleshooting directions.</td></tr>
<tr><td>4639</td><td>High Speed Bus Sync Error</td><td>Internal synchronization error detected with high-speed bus connection to parallel control unit.</td></tr>
<tr><td>4648</td><td>High Speed Bus Error</td><td>Internal error detected with high-speed bus connection to parallel control unit. Unexpected time adjustment.</td></tr>
<tr><td>4858</td><td>Internal Fault</td><td>An internal fault has been detected. The power system has not received the required reference for modulation. Note the occurrence number for further troubleshooting directions.</td></tr>
<tr><td>4859</td><td>Internal Fault</td><td>An internal fault (connection from power system) has been</td></tr>
</table>
</div>

<span id="page-176"></span>

![](_img/p0176-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="5"></td><td></td><td></td><td>detected. Note the occurrence number for further troubleshooting directions.</td><td rowspan="5" colspan="2"></td></tr>
<tr><td>4860</td><td>Unexpected Time Adjust</td><td>An internal fault (unexpected time adjustment) has been detected. Note the occurrence number for further troubleshooting directions.</td></tr>
<tr><td>4861</td><td>Synchronization Fault</td><td>An internal fault (time synchronization error between controller and power system) has been detected. Note the occurrence number for further troubleshooting directions.</td></tr>
<tr><td>4862</td><td>PDS</td><td>Internal error detected with high-speed bus connection from controller.</td></tr>
<tr><td>4863</td><td>Internal Fault</td><td>An internal fault (connection with power system) has been detected. Note the occurrence number for further troubleshooting directions.</td></tr>
<tr><td rowspan="2">0x6320</td><td>4350</td><td>Configuration Error</td><td>An invalid system configuration has been detected.</td><td rowspan="2">Incompatible motor type and control principle.<br>Too narrow DC-link voltage bandwidth.</td><td rowspan="2">Check motor type and motor control principle. Check DC-link voltage controller levels.</td></tr>
<tr><td>5301</td><td>Invalid Control Config.</td><td>An invalid control configuration is preventing operation.</td></tr>
<tr><td rowspan="3">0x7180</td><td>5380</td><td>Pre-Charge Failed</td><td>DC-link voltage failed to reach the minimum level within the allowed pre-charge time</td><td>Fault in the pre-charge circuit.<br>Faulty wiring or connection in the pre-charge command. Timing issue.</td><td>Check the pre-charge circuit.<br>Check the pre-charge command wiring and connection.<br>Adjust the pre-charge time.</td></tr>
<tr><td>5250</td><td>Filter energization failure</td><td>The filter failed to energize within the timeout period.</td><td>Faulty filter components or connections.<br>Timing issue.</td><td>Check the filter and its connections.<br>Adjust the filter energization time.</td></tr>
<tr><td>5381</td><td>External Pre-Charge Failed</td><td>DC-link is expected to be externally pre-charged, but the voltage level failed to rise within the timeout period.</td><td>Faulty in the external charging system. Timing issue.</td><td>Check the external system.<br>Adjust the pre-charge time.</td></tr>
</table>
</div>

<span id="page-177"></span>

![](_img/p0177-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="3">0x7082</td><td>5378</td><td>Main Circuit Breaker Tripped</td><td>An external main circuit breaker tripping signal is active.</td><td>Fault in the circuit breaker.<br>Tripping signal’s wiring or connection is faulty.</td><td>Check the circuit breaker.<br>Check the tripping signal’s wiring and connection.</td></tr>
<tr><td>5377</td><td>Main Circuit Breaker Feedback Conflict</td><td>The two main circuit breaker feedback signals conflict with each other.</td><td>Fault in the circuit breaker.<br>One or both feedback signals have faulty wiring or connections. Signal timing issue.</td><td>Check the circuit breaker.<br>Check the feedback signals’ wiring and connection.<br>Adjust the feedback fault delay.</td></tr>
<tr><td>5376</td><td>Main Circuit Breaker Feedback Failure</td><td>The main circuit breaker feedback was not received within the timeout limit, or it was lost during operation.</td><td>Fault in the circuit breaker.<br>Feedback signal has faulty wiring or connections.<br>Signal timing issue.</td><td>Check the circuit breaker.<br>Check the feedback signal’s wiring and connection.<br>Adjust the feedback fault delay.</td></tr>
<tr><td rowspan="4">0x70ff</td><td>4128</td><td>Control Fan Failure</td><td>The control board cooling fan is not running at the commanded speed.</td><td rowspan="4" colspan="2">Blocked or faulty fan. Check the fan's wiring and whether its blocked Faulty fan wiring.<br>or polluted. Replace the fan if necessary.</td></tr>
<tr><td>4129</td><td>Main Fan Failure</td><td>The main cooling fan is not following its reference speed.</td></tr>
<tr><td>4130</td><td>Internal Fan Failure</td><td>The internal fan is running below its reference speed. Check the fan's wiring and whether its blocked or polluted. Replace the fan if necessary.</td></tr>
<tr><td>4133</td><td>LCL Fan Speed Fault</td><td>LCL cooling fan not tracking commanded output.</td></tr>
<tr><td>0x7500</td><td>4638</td><td>Drive to Drive Connection Lost</td><td>Drive to drive connection is lost.</td><td>Fault in the connection between drives.<br>Fault in the extender board.</td><td>Check the connection between the drives. Check the status of the extender boards.</td></tr>
<tr><td>0x7502</td><td>4416</td><td>Analog Input Live Zero</td><td>A live zero event detected in an analog input terminal.</td><td>A faulty wire or connection.</td><td>Check the analog input wiring or connections.</td></tr>
<tr><td rowspan="2">0x7580</td><td>5141</td><td>Control Panel Connection Lost</td><td>The connection to the control panel was lost. Panel control has been released.</td><td>Fault in the panel connection.<br>Error in the panel.</td><td>Check the connection to the panel.<br>Check the panel.</td></tr>
<tr><td>5142</td><td>PC Tool Connection Lost</td><td>The connection to the PC tool was lost. PC control has been released.</td><td>Fault in the PC connection.<br>Error in the PC software or software was closed.</td><td>Check the connection to the PC.<br>Check the status of the PC software.</td></tr>
</table>
</div>

<span id="page-178"></span>

![](_img/p0178-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="3">0x8080</td><td>5125</td><td>Limit Supervision Event 1</td><td rowspan="3">A user define signal is over/under a supervision limit.</td><td rowspan="3" colspan="2">The drive is in an Check the operating undesirable operating point.<br>point. Consider applying speed, current, torque, or power limits.</td></tr>
<tr><td>5126</td><td>Limit Supervision Event 2</td></tr>
<tr><td>5127</td><td>Limit Supervision Event 3</td></tr>
<tr><td rowspan="9">0x8100</td><td>4256</td><td>Address Conflict</td><td>The fieldbus has identified an Address Conflict on the network which made the device back off.</td><td>Two or more devices in the service or fieldbus networks have the same address.</td><td>Change the address of the conflicting devices.</td></tr>
<tr><td>4257</td><td>Ethernet Cable Fault</td><td>At link down a measurement is done to measure the distance to the far end of the cable, indicating where the fault has occurred. This warning occurs at distances &gt; 4 m and Link State Change Down. Actual distance shown in detailed info.</td><td>The service or fieldbus ethernet connection is faulty due to cable or connection issues.</td><td>Check the cables and connections. Utilize the detailed event info.</td></tr>
<tr><td>4258</td><td>Invalid Fieldbus Configuration</td><td>An issue due to an invalid configuration of the fieldbus connection has been detected. See additional detail info.</td><td>Features not supported by the device. Mismatch between configured and available features. Modules not available in the device.</td><td>Depending on the protocol:<br>Check the custom Modbus® mapping. Check for mismatches in the used device and device description files.</td></tr>
<tr><td>4260</td><td>Redundant Controller Missing</td><td>One or more of the expected fieldbus controllers are missing.</td><td></td><td>Check the fieldbus connection or the status of the fieldbus master.</td></tr>
<tr><td>4261</td><td>Fieldbus Topology Mismatch</td><td>The current fieldbus topology does not match the topology provided at commissioning time.</td><td>Wiring mistake. Fieldbus master configuration mistake.</td><td>Reconfigure the fieldbus master or change the connection between X1/X2 ports.</td></tr>
<tr><td>4263</td><td>Ethernet Link Status Changed</td><td>There has been detected a change of the Ethernet link status. Additional info has details about which port and state.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>4265</td><td>Ethernet Redundancy Error</td><td>Primary or backup physical path is missing.</td><td rowspan="3">Connection or cable fault.<br>Wrong interface settings</td><td rowspan="3">Check the connection. Check the interface settings.</td></tr>
<tr><td>4266</td><td>X1 Cable Redundancy</td><td>Indicates that physical path from X1 interface to the controller is missing or wrongly configured.</td></tr>
<tr><td>4267</td><td>X2 Cable Redundancy</td><td>Indicates that physical path from X2 interface</td></tr>
</table>
</div>

<span id="page-179"></span>

![](_img/p0179-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td rowspan="4"></td><td></td><td></td><td>to the controller is missing or wrongly configured.</td><td></td><td></td></tr>
<tr><td>4269</td><td>Network Time Protocol</td><td>Information of Network Time Protocol server. See detailed info.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>4280</td><td>Controller Not in Run</td><td>Controller not in RUN state.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>4281</td><td>Interface Configuration Change</td><td>Interface configuration changed. See detailed info.</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>0x8100</td><td>5161</td><td>Fieldbus Watchdog Supervision</td><td>Fieldbus watchdog supervision has detected too long delay between fieldbus data updates.</td><td>Fieldbus master has lost control, or the current transferred I/O data from the master is not valid.<br>The fieldbus master is not updating the data.</td><td>Check the fieldbus connection, the status of any Ethernet switches or the status of the fieldbus master.</td></tr>
<tr><td>0x8100</td><td>5163</td><td>Primary Process Data Timeout</td><td>The fieldbus I/O data has not been updating any of the process data monitored by the primary process data monitor (Watchdog1).</td><td>This can happen when the direct fieldbus connection to the drive has lost control, or the current received I/O data is not valid.</td><td>Check the fieldbus connection directly to the drive or the status of the fieldbus master.</td></tr>
<tr><td>0x8100</td><td>5165</td><td>Fieldbus Faulted</td><td>One or more of the Fieldbus I/O connections has failed from any protocol.</td><td>An established Fieldbus I/O Connection has been disrupted by, for example, a cable break or power cut of PLC or other infrastructure components.</td><td>Check the fieldbus connection or the status of the fieldbus master.</td></tr>
<tr><td rowspan="5">0x81fd</td><td>4270</td><td>No Modbus® TCP Connection</td><td>No Modbus® TCP communication is currently established.</td><td rowspan="5" colspan="2">Can happen during Establish a connection. startup until first<br>connection is<br>established or if all<br>connections have<br>stopped (gracefully or<br>disruptive).</td></tr>
<tr><td>4271</td><td>No PROFINET® Connection</td><td>No PROFINET® I/O communication is currently established.</td></tr>
<tr><td>4272</td><td>No EtherNet/IP® Connection</td><td>No EtherNet/IP® communication is currently established.</td></tr>
<tr><td>4273</td><td>No EtherCAT® Connection</td><td>No EtherCAT® communication is currently established.</td></tr>
<tr><td>4282</td><td>No Modbus® TCP Connection</td><td>No Modbus® RTU communication is currently established.</td></tr>
<tr><td rowspan="4">0x81fe</td><td>4274</td><td>Loss of Modbus TCP I/O</td><td rowspan="4" colspan="3">One or more of the Event for logging. No action.<br>Fieldbus I/O<br>connections has failed.</td></tr>
<tr><td>4275</td><td>Loss of PROFINET® I/O</td></tr>
<tr><td>4276</td><td>Loss of EtherNet/IP® I/O</td></tr>
<tr><td>4277</td><td>Loss of EtherCAT® Connection</td></tr>
</table>
</div>

<span id="page-180"></span>

![](_img/p0180-01.png){width=92px}

## Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th><strong>Possible causes</strong></th><th><strong>Mitigation Actions</strong></th></tr>
<tr><td></td><td>4283</td><td>Loss of Modbus® RTU Connection</td><td></td><td></td><td></td></tr>
<tr><td>0x81ff</td><td>4278 4279</td><td>Primary Process Data Timeout<br>Secondary Process Data Timeout</td><td>The fieldbus I/O data has not been updating any of the process data monitored by the primary process data monitor (Watchdog1/2).</td><td>Event for logging.</td><td>No action.</td></tr>
<tr><td>0xff01</td><td>5123</td><td>External Event 1</td><td rowspan="2">An external signal has activated an event.</td><td rowspan="2">An external system is requesting for the drive to log an event or to stop running.<br>The event triggering signal is faulty.</td><td rowspan="2">Check the external system.<br>Check the health of the signal.</td></tr>
<tr><td></td><td>5124</td><td>External Event 2</td></tr>
<tr><td rowspan="4">0xff06</td><td>5901</td><td>Logic Input Error</td><td>Configured input function reports an error.</td><td>Warning event. There is an issue with one or more input signals of one or more logic function blocks.</td><td rowspan="4">Change the logic configuration.<br>Check the MyDrive® Insight Logic Feature Application Guide for more information.</td></tr>
<tr><td>5902</td><td>Logic Output Error</td><td>Configured output function reports an error.</td><td>Warning event. There is an issue with one or more output signals of one or more logic function blocks.</td></tr>
<tr><td>5903</td><td>Logic Block Configuration Error</td><td>Logic block configuration is incorrect.</td><td>Warning event. One or more logic function blocks have been configured incorrectly.</td></tr>
<tr><td>5904</td><td>Logic State Error</td><td>Logic state handling reports an error.</td><td>Warning event. One or more logic states have been configured incorrectly.</td></tr>
</table>
</div>

<span id="page-181"></span>

<span id="page-182"></span>

![](_img/p0182-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
