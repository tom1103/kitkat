# 9.7 Events Summary for Motion Application Software

The following tables list the events that can occur in the Motion application software. The events specific to Basic I/O are listed in a separate table after the main table.

The tables are structured in the following columns:

- Group number (Column 1)

The event group number in hexadecimal format

- Event number (Column 2)

The unique event number

- Display name (Column 3)

The short descriptive name of the event

- Description (Column 4)

A detailed description of the event, and if applicable, potential causes and mitigating actions to eliminate the problem.

- Type of event (Columns 5-8)

The type of event: I - Info, W - Warning, F - Fault, PF - Protected Fault

- Inverter/brake chopper action (Columns 9-10)

The reaction of the inverter (drive output) and the brake chopper: C - Coasts the motor, RC - Ramps down and coasts the motor

<span id="page-429"></span>

**Table 112: Summary Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x20FF</td><td>4372</td><td>Short term current injec-tion</td><td>Short Term Current Injection has started. The Grid Converter might trip if the time limit is exceeded.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2110</td><td>4379</td><td>CM Current High</td><td>An excessive common mode current is de-tected in the LCL-filter.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2110</td><td>4701</td><td>Imax1IntAfe</td><td>Inverter input over-current (integrated AFE).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2212</td><td>4374</td><td>DC-link Resonance</td><td>A resonance on the DC link with excessive RMS current values is detected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2221</td><td>4384</td><td>Thermal Overload Recti-fier</td><td>The rectifier is thermally overloaded. Mission profile is too demanding.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2222</td><td>4373</td><td>DC-link Overcurrent</td><td>An overcurrent on the main DC-link capaci-tors is detected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2310</td><td>5170</td><td>Current Limit Timeout</td><td>The drive has exceeded the allowed time in current limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4097</td><td>Inverter Overload</td><td>Thermal overload is detected in the inverter of the drive. Reduce the output load.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4367</td><td>Demagnetization Protec-tion PM Motor</td><td>The motor current is higher than the set threshold for the demagnetization protec-tion.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4368</td><td>Output Current High 0</td><td>The output current of the drive has exceeded its normal range at low speed. Shock load or too fast acceleration with high-inertia loads can cause this fault. Check that the motor size matches the drive and the motor data<br>is correct. Check that the motor shaft can be turned.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4369</td><td>Output Current High 1</td><td>The output current of the drive has exceeded its normal range. Shock load or too fast ac-celeration with high-inertia loads can cause this fault. Check that the motor size matches the drive and the motor data is correct. Check that the motor shaft can be turned.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4375</td><td>Excessive Current Limiting</td><td>The output current of the drive has exceeded the current limit multiple times. Check that the motor size matches the drive and the motor data is correct. Check that the motor shaft can be turned.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-430"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x2311</td><td>4377</td><td>Smart Derating Fault</td><td>A Smart Derating fault is detected. The load is too demanding for the current derating level. Lower the switching frequency if possi-ble.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4380</td><td>Current Limit Setting Fault</td><td>The actual current limit setting is too high relative to the selected constant control fre-quency level. Reduce the control frequency setting or reduce the current limit setting.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x2330</td><td>4352</td><td>Ground Fault 0</td><td>A high-impedance ground fault is detected on the output. Check the insulation of motor cable and motor.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4353</td><td>Ground Fault 1</td><td>A high-impedance ground fault is detected on the output. Check the insulation of motor cable and motor.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4354</td><td>Ground Fault 2</td><td>A low-impedance ground fault is detected on the output. Check the insulation of motor cable and motor.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4355</td><td>Ground Fault 21</td><td>A high or low-impedance ground fault is de-tected on the output. Check the insulation of motor cable and motor.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4732</td><td>Iearth2Sd</td><td>Low-impedance earth fault.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x2340</td><td>4356</td><td>Inverter Short Circuit</td><td>A short circuit at the inverter output is de-tected. Check the motor and motor cable.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2340</td><td>4370</td><td>Output Current High 2</td><td>A critical output overcurrent is detected. Check for short circuits on the output.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2340</td><td>4649</td><td>Desat Gate Driver</td><td>The gate driver has detected a desaturation condition.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x2340</td><td>4731</td><td>Imax2GateDriver</td><td>Inverter output fast overcurrent.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x23FE</td><td>4371</td><td>Current Imbalance</td><td>A current imbalance between paralleled power units is detected.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x23FF</td><td>4175</td><td>Motor Disconnected</td><td>The motor is disconnected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x23FF</td><td>4176</td><td>Missing Motor Phase</td><td>A missing motor phase is detected. Check motor, motor cables, and connections.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3110</td><td>4162</td><td>Grid Voltage Spikes</td><td>Excessive spikes on the grid voltage have been detected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3110</td><td>4164</td><td>Grid Voltage High</td><td>Grid voltage exceeded the high voltage limit. The limit depends on the voltage class con-figured in parameter "2.2.1.1 Unit Voltage Class".</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-431"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x3120</td><td>4165</td><td>Grid Voltage Low</td><td>Grid voltage dropped below the low voltage limit. The limit depends on the voltage class configured in parameter "2.2.1.1 Unit Voltage Class".</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3120</td><td>4714</td><td>LineRmsUnderVolt-ageIntAfe</td><td>Grid voltage (RMS) below normal operating range (integrated AFE).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3130</td><td>4160</td><td>Missing Grid Phase</td><td>A missing phase is detected on the grid side. Check the grid supply, cables, connections, and fuses.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3130</td><td>4163</td><td>Grid Imbalance</td><td>A large imbalance of the grid voltages is de-tected. Check for uneven loads on the grid.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3140</td><td>4161</td><td>Grid Frequency Out of Range</td><td>Grid frequency is outside of the operating range.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3140</td><td>4166</td><td>Grid Synchronization Error</td><td>The converter is unable to maintain the syn-chronization to the grid voltage. This error is only applicable if the converter is in one of the grid following modes.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3140</td><td>4716</td><td>LinePllLockIntAfe</td><td>Unable to maintain PLL lock on grid fre-quency (integrated AFE).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3211</td><td>4144</td><td>DC-link Voltage High 2</td><td>The voltage of the DC link is above the nor-mal operating range and has reached a crit-ical level. Can be caused by too fast motor braking or grid transients. Increase decelera-tion time, enable the overvoltage controller, use AC brake, or use a brake resistor while braking.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x3211</td><td>4710</td><td>UdcOverVoltIntAfe</td><td>DC-link voltage above normal operating range. Detected by high-speed spike protec-tion method (integrated AFE).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x3211</td><td>4726</td><td>GridDisturbanceDetected</td><td>Excessive DC-link voltage at coast. Force in-tegrated front end to run to reduce DC-link voltage.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x3212</td><td>4145</td><td>DC-link Voltage High 1</td><td>The voltage of the DC link is above the nor-mal operating range. Can be caused by too fast motor braking or grid transients. In-crease deceleration time, enable the over-voltage controller, use AC brake, or use a brake resistor while braking.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-432"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x3221</td><td>4146</td><td>DC-link Voltage Low</td><td>The DC-link voltage is below the normal op-erating range. Try to enable undervoltage protection to keep the drive running as long as possible.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x32FF</td><td>4147</td><td>DC-link Voltage Ripple</td><td>Excessive voltage ripple is detected on the main DC-link capacitors. This can be caused by an imbalance of the grid. Reduce the out-put power.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x32FF</td><td>4148</td><td>DC-link Imbalance</td><td>An imbalance across the DC-link capacitors is detected. The imbalance can be caused by a component fault of the DC link. If the fault remains after resetting the drive, service is re-quired.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x4110</td><td>4099</td><td>Ambient Temp. High</td><td>The ambient temperature is too high. Check the temperature and cooling conditions. Lower the temperature or improve the cool-ing conditions.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4210</td><td>4107</td><td>Brake Chopper Temp. Limit</td><td>The temperatute of the brake chopper heat sink is at the upper limit of the normal tem-perature range. Check cooling and heat sink conditions. Reduce the generated regenera-tive power.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4210</td><td>4108</td><td>Brake Chopper Temp. High 1</td><td>The temperature of the brake chopper heat sink has exceeded the normal temperature range. Check cooling and heat sink condi-tions. Reduce the generated regenerative power.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4210</td><td>4109</td><td>Brake Chopper Temp. High 2</td><td>The temperature of the brake chopper heat sink has reached a critical level. Check cool-ing and heat sink conditions. Reduce the generated regenerative power.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4220</td><td>4106</td><td>Brake Chopper Temp. Low</td><td>The temperature of the brake chopper heat sink is too low. Check the ambient temper-ature. Increase the ambient temperature or consider an external heater to increase the temperature around the drive.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4280</td><td>5132</td><td>Temp. Protection 1</td><td>Temperature protection 1 is triggered. The temperature has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
</table>
</div>

<span id="page-433"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x4280</td><td>5133</td><td>Temp. Protection 2</td><td>Temperature protection 2 is triggered. The temperature has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5134</td><td>Temp. Protection 3</td><td>Temperature protection 3 is triggered. The temperature has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5135</td><td>Temp. Protection 4</td><td>Temperature protection 4 is triggered. The temperature has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5136</td><td>Temp. Protection 5</td><td>Temperature protection 5 is triggered. The temperature has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5137</td><td>Temp. Protection 6</td><td>Temperature protection 6 is triggered. The temperature has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5158</td><td>Motor Temperature</td><td>The analog temperature sensor has ex-ceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x4281</td><td>5157</td><td>Motor Thermistor</td><td>The motor thermistor is too hot.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x42FE</td><td>4136</td><td>High LCL Temperature</td><td>LCL temperature is above the normal operat-ing range.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x42FF</td><td>4200</td><td>Power Option Temp. High 1</td><td>The temperature of a power option has exceeded the normal temperature range. Check the cooling conditions. Reduce the load or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4201</td><td>Power Option Temp. High 2</td><td>The temperature of a power option has reached a critical level. Check the cooling conditions. Reduce the load or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4202</td><td>Power Option Temp. Low</td><td>The temperature of a power option compo-nent is to low. Check the ambient tempera-ture. Increase the ambient temperature or consider an external heater to increase the temperature around the power option.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4203</td><td>Power Option Temp. Limit</td><td>The temperature of a power option compo-nent is at the upper limit of the normal tem-perature. Check the cooling conditions. Re-duce the load or the ambient temperature.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x42FF</td><td>4204</td><td>Power Option Temp. Im-bal. 1</td><td>The thermal imbalance between the power option components exceeds the normal op-erating range.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
</table>
</div>

<span id="page-434"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x42FF</td><td>4205</td><td>Power Option Temp. Im-bal. 2</td><td>An excessive thermal imbalance between power option components is detected.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4206</td><td>Power Option Temp. Im-bal. Limit</td><td>The thermal imbalance between the power option components is at the upper limit of the normal operating range.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4103</td><td>Inverter Temp. Limit</td><td>The temperature of the inverter heat sink<br>is at the upper limit of the normal tempera-ture range. Check cooling and heat sink con-ditions. Reduce the output current or ambi-ent temperature. The drive may derate if the temperature is not lowered.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4104</td><td>Inverter Temp. High 1</td><td>The temperature of the inverter heat sink has exceeded the normal temperature level. Check cooling and heat sink conditions. Re-duce the output current or ambient temper-ature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4105</td><td>Inverter Temp. High 2</td><td>The temperature of the inverter heat sink has reached a critical level. Check cooling and heat sink conditions. Reduce the output cur-rent to avoid a protected fault.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4110</td><td>IGBT Temp. High</td><td>An inverter IGBT overtemperature is de-tected. Reduce the ambient temperature, the output current and/or the switching fre-quency. Check the cooling and the condition of the heat sink.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4113</td><td>Rectifier Temp. Limit</td><td>The temperature of the rectifier heat sink is at the upper limit of the normal tempera-ture range. Check cooling and heat sink con-ditions. Reduce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4114</td><td>Rectifier Temp. High 1</td><td>The temperature of the rectifier heat sink has exceeded the normal temperature range. Check cooling and heat sink conditions. Re-duce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4115</td><td>Rectifier Temp. High 2</td><td>The temperature of the rectifier heat sink has reached a critical level. Check cooling and heat sink conditions. Reduce the output power (torque, speed) or the ambient tem-perature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-435"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x4310</td><td>4117</td><td>Power Unit Temp. Limit</td><td>The internal air temperature of the drive is<br>at the upper limit of the normal tempera-ture range. Check cooling and heat sink con-ditions. Reduce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4118</td><td>Power Unit Temp. High 1</td><td>The internal air temperature of the drive has exceeded its normal temperature range. Check cooling and heat sink conditions. Re-duce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4119</td><td>Power Unit Temp. High 2</td><td>The internal air temperature of the drive<br>has reached a critical value. Check cooling and heat sink conditions. Reduce the output power (torque, speed) or the ambient tem-perature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4125</td><td>IGBT Temp. High</td><td>An inverter IGBT temperature has reached<br>a critical value. Reduce the output current<br>of the drive if possible to avoid a protected fault.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4320</td><td>4102</td><td>Heat Sink Temperature Low</td><td>Heat sink temperature is below normal oper-ating range. Check the ambient temperature. Increase the ambient temperature or con-sider an external heater to increase the tem-perature around the product.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4320</td><td>4112</td><td>Rectifier Temp. Low</td><td>The temperature of the rectifier heat sink is too low. Check the ambient temperature. In-crease the ambient temperature or consider an external heater to increase the tempera-ture around the drive.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4320</td><td>4116</td><td>Power Unit Temp. Low</td><td>The internal air temperature of the drive is below the normal operating range. The drive is operated at a too low ambient tempera-ture. Consider an external heater to avoid this warning or fault.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4380</td><td>5240</td><td>Cooling Monitor</td><td>The cooling signal is missing.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-436"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x43FE</td><td>4120</td><td>Control Board Temp. Low</td><td>The temperature of the control board is be-low the normal temperature range. The drive is operated at a too low ambient temper-ature. Check the ambient temperature. In-crease the ambient temperature or consider an external heater to increase the tempera-ture at the drive.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FE</td><td>4121</td><td>Control Board Temp. Limit</td><td>The temperature of the control board is at the upper limit of the normal temperature range. Check cooling conditions and load of the control board. Reduce the load on the control board or the ambient temperature.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FE</td><td>4122</td><td>Control Board Temp. High 1</td><td>The temperature of the control board has ex-ceeded its normal temperature range. Check cooling conditions and load of the control board. Reduce the load on the control board or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FE</td><td>4123</td><td>Control Board Temp. High 2</td><td>The temperature of the control board has reached a critical level. Check cooling condi-tions and load of the control board. Reduce the load on the control board or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4124</td><td>Brake Chopper Tempera-ture Imbalance</td><td>There is a temperature imbalance between 1 or more brake chopper IGBTs.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FF</td><td>4126</td><td>IGBT Temperature Imbal-ance</td><td>There is a temperature imbalance between 1 or more IGBTs.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FF</td><td>4127</td><td>IGBT Temperature Imbal-ance</td><td>An excessive thermal imbalance between the IGBT modules is detected. Check the con-dition of IGBT modules their connections the cooling and the driver boards.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FF</td><td>4131</td><td>Temperature Imbalance Brake IGBT</td><td>There is a temperature imbalance between 1 or more brake chopper IGBTs.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4132</td><td>IGBT temperature delta</td><td>There is a temperature imbalance between 1 or more IGBTs.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4840</td><td>Rectifier Temp. Maximum Imbalance</td><td>There is an imbalance between one or more of the rectifier power module temperatures.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4841</td><td>Rectifier Temp. Imbalance</td><td>There is an imbalance between one or more of the rectifier power module temperatures.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-437"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x4480</td><td>5400</td><td>AHF High Temp. Derate</td><td>A too high temperature is detected in the connected AHF (Advanced Harmonic Filter). Output is derated to 50%.</td><td></td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>0x4480</td><td>5401</td><td>AHF High Temp. Stop</td><td>A too high temperature is detected in the connected AHF (Advanced Harmonic Filter). Operation of the drive is stopped.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x5100</td><td>4208</td><td>Service Mode Exit</td><td>The drive has left service mode. A power cy-cle is required to reset the drive.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x5100</td><td>4641</td><td>24V Backup Mode</td><td>The drive is in 24V backup mode. The control section (including parameter configurations) and installed options are kept operational.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x5100</td><td>4803</td><td>Service Mode Active</td><td>Drive is in service mode.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x5112</td><td>4640</td><td>24V Supply Fault</td><td>The 24V supply is outside its normal operat-ing range.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x5114</td><td>4642</td><td>3.3V Supply Low</td><td>The voltage of the internal 3.3V supply is be-low its normal operating range.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x5118</td><td>4643</td><td>28V Supply Low</td><td>The voltage of the internal 28V supply is be-low its normal operating range.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x51FE</td><td>4644</td><td>Gate Driver Voltage Fault</td><td>The gate driver supply voltage is outside its normal operating range.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x51FE</td><td>4653</td><td>Gate Driver Fault</td><td>A gate driver fault is detected or a link to the gate driver is broken.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x51FF</td><td>4645</td><td>Power Board Supply Fault</td><td>A power supply fault on the power board is detected.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x51FF</td><td>4646</td><td>Power Supply Voltage</td><td>A power supply voltage is outside its normal operating range.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x5210</td><td>4378</td><td>Current Sensor Fault</td><td>A defective current sensor or an error in the calibration of the current sensors is detected.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x5400</td><td>5173</td><td>Power Limit Timeout Re-generative</td><td>The drive has exceeded the allowed time in power limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x5400</td><td>5174</td><td>Power Limit Timeout Mo-toring</td><td>The drive has exceeded the allowed time in power limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x5480</td><td>4152</td><td>Shoot Through Fault In Afe</td><td>Converter shoot through detected.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x54FD</td><td>4647</td><td>Function Disabled</td><td>The protection logic keeps the trip active un-til the configuration of the power unit pro-tection levels is ready.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-438"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x54FE</td><td>4628</td><td>STO Activated</td><td>The Safe Torque-Off (STO) is activated and an unintended restart is prevented until the STO-request is reset.</td><td></td><td>X</td><td></td><td></td><td>C</td><td></td></tr>
<tr><td>0x54FE</td><td>4629</td><td>STO Fault Ch. A</td><td>The Safe Torque-Off (STO) is activated due to a discrepancy fault: Channel A is not acti-vated, while channel B is activated.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FE</td><td>4630</td><td>STO Fault Ch. B</td><td>The Safe Torque-Off (STO) is activated due to a discrepancy fault: Channel B is not acti-vated, while channel A is activated.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FF</td><td>4149</td><td>DC-link Short Circuit</td><td>An internal short circuit is detected in the DC link. Service is required.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x54FF</td><td>4150</td><td>DC Capacitor Short Circuit</td><td>A short circuit in a DC-link capacitor is de-tected. Service is required.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FF</td><td>4151</td><td>DC-link Short Circuit 2</td><td>A short circuit in the DC-link capacitor is de-tected. Service is required.</td><td>X</td><td></td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x5530</td><td>4790</td><td>Control Data Error</td><td>A data error is detected in the control data database EEPROM.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x5530</td><td>4791</td><td>Invalid PUD</td><td>A data error is detected in the power unit database EEPROM.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x6100</td><td>4134</td><td>System Time Adjust</td><td>System time is adjusted.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4135</td><td>Real Time Clock Hardware Error</td><td>A hardware error is detected in the real time clock.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4304</td><td>License Missing</td><td>A required license is missing.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4349</td><td>Authenticity Error</td><td>Files authenticity verification error occurred.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x6100</td><td>4351</td><td>System Fault</td><td>A system fault is detected. See additional in-formation for details.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4357</td><td>Firmware Crash</td><td>A firmware crash occurred and detailed infor-mation is provided.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4567</td><td>Restore Status</td><td>Provides information about the restore oper-ation of a setting.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4568</td><td>Automatic Reset</td><td>All event conditions have cleared, and the triggered events are automatically reset.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4816</td><td>PLC Task Overrun</td><td>The high CPU load is inhibiting normal oper-ation of the application (PLC task overrun).</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4817</td><td>PLC Runtime Error</td><td>The PLC runtime has stopped responding. The application is halted.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4832</td><td>NodeDiscovery</td><td>Node discovery and configuration in progress. Modulation is inhibited.</td><td>X</td><td></td><td></td><td></td><td>RC</td><td>C</td></tr>
</table>
</div>

<span id="page-439"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x6100</td><td>4833</td><td>Node Commissioning</td><td>Nodes are being commissioned.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4834</td><td>Node Missing</td><td>A previously commissioned node is no longer available. The drive is waiting for the node to be available. If the node has been re-moved, recommission the drive.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4851</td><td>Restart Required</td><td>A configuration change requires a soft-cycle or power-cycle to take effect. Modulation is inhibited.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4853</td><td>StartupOccurrence</td><td>This occurrence masks over various occur-rences that might be active during startup, that we dont want to show the end user</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4854</td><td>ResetByDemand</td><td>Drive reset is requested by user, and will be performed shortly</td><td>X</td><td></td><td></td><td></td><td>C</td><td></td></tr>
<tr><td>0x6100</td><td>4855</td><td>Internal Fault</td><td>An internal fault is detected. Cycle power, check the wiring if applicable, contact the service provider if the fault persists. Note the event number for further troubleshooting di-rections.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x6100</td><td>4856</td><td>Internal Fault</td><td>An internal fault is detected (connection from controller). Cycle power, check the in-ternal wiring, contact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4857</td><td>Software Update</td><td>The drive is currently performing an update of the software.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>6000</td><td>Motion Internal Fb Error</td><td>Motion command is not executed due to In-ternal Error.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>6001</td><td>Drive Disabled Error</td><td>Motion command is rejected when drive is disabled. Please Start the Drive.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>6007</td><td>Motion License Missing</td><td>Motion License for the feature is not present.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x6180</td><td>5260</td><td>Event Simulation</td><td>The event with the number 5260 is simu-lated.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6180</td><td>5264</td><td>Event Simulation SS2 Inst 1</td><td>Event simulation SS2 Instance 1.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6180</td><td>5265</td><td>Event Simulation SS2 Inst 2</td><td>Event simulation SS2 Instance 2.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6181</td><td>4980</td><td>Invalid Digital Input selec-tion</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

![](../_img/p0439-03.png){width=720px}

<span id="page-440"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x6181</td><td>4981</td><td>Invalid Digital Output se-lection</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4982</td><td>Invalid Analog Input se-lection</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4983</td><td>Invalid Analog Output se-lection</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4984</td><td>Digital Output occupied</td><td>A digital output is in use by an other function or fieldbus. If a fieldbus has taken control of a terminal, it has priority over parameter selec-tion.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4985</td><td>Analog Output occupied</td><td>An analog output is in use by another func-tion or fieldbus. If a fieldbus has taken con-trol of a terminal, it has priority over parame-ter selection.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4986</td><td>Digital Input missing</td><td>The slot and terminal selected by the input are valid, but the value for the terminal is not yet available.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4987</td><td>Digital Output missing</td><td>The slot and terminal selected by the input are valid, but the terminal is not yet being controlled.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4988</td><td>Analog Input missing</td><td>The slot and terminal selected by the input are valid, but the value for the terminal is not yet available.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4989</td><td>Analog Output missing</td><td>The slot and terminal selected by the input are valid, but the terminal is not yet being controlled.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4990</td><td>Digital Input stopped</td><td>The slot and terminal selected by the input are valid and the value for the terminal has previously been received, but the terminal value is no longer being reported. The value is frozen at the last known measurement.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4991</td><td>Digital Output stopped</td><td>The slot and terminal selected by the output are valid, and the terminal was previously functioning, but control has been lost.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4992</td><td>Analog Input stopped</td><td>The slot and terminal selected by the input are valid and the value for the terminal has previously been received, but the terminal value is no longer being reported. The value is frozen at the last known measurement.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-441"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x6181</td><td>4993</td><td>Analog Output stopped</td><td>The slot and terminal selected by the output are valid, and the terminal was previously functioning, but control has been lost.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4994</td><td>Invalid Temperature Input selection</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4995</td><td>Temperature Input miss-ing</td><td>The slot and terminal selected by the input are valid, but the value for the terminal is not yet available.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4996</td><td>Temperature Input stopped</td><td>The slot and terminal selected by the input are valid and the value for the terminal has previously been received, but the terminal value is no longer being reported. The value is frozen at the last known measurement.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61F7</td><td>4800</td><td>Low Storage Space</td><td>The available storage space for the file sys-tem is low.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61F7</td><td>4801</td><td>Data Logger Storage</td><td>Volume restriction limits are preventing ad-ditional data logger capture files from being stored.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61F7</td><td>4802</td><td>Event Logger Storage</td><td>Volume restriction limits are preventing ad-ditional event log capture files from being stored.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FB</td><td>4600</td><td>Option Communication Fault</td><td>A fault in the communication with an option is detected. Cycle power, check that the op-tion is properly installed, contact the Dan-foss supplier or the service department if the fault persists. Note the event number for fur-ther troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4601</td><td>Internal Communication Fault</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, contact the service provider if the fault per-sists. Note the event number for further trou-bleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4602</td><td>Option Communication Fault</td><td>A fault in the communication with an option is detected. Cycle power, check that the op-tion is properly installed, contact the Dan-foss supplier or the service department if the fault persists. Note the event number for fur-ther troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-442"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x61FB</td><td>4607</td><td>Internal Communication Fault</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting di-rections.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4631</td><td>Internal Communication Fault</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting di-rections.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4632</td><td>Internal Communication Fault</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, contact the service provider if the fault per-sists. Note the event number for further trou-bleshooting directions.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FB</td><td>4654</td><td>Control Node Discon-nected</td><td>Internal communication route to one or more control nodes is disconnected.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FC</td><td>4605</td><td>Internal Communication Fault</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, contact the service provider if the fault per-sists. Note the event number for further trou-bleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4606</td><td>Internal Communication Fault</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting di-rections.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4639</td><td>High Speed Bus Sync Error</td><td>Internal error detected with high-speed bus connection to parallel control unit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4648</td><td>High Speed Bus Error</td><td>Internal error detected with high-speed bus connection to parallel control unit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4858</td><td>Internal Fault</td><td>An internal fault is detected. The power sys-tem has not received the required refer-ence for modulation. Cycle power, check the wiring if applicable, contact the Danfoss sup-plier or the service department if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-443"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x61FC</td><td>4859</td><td>Internal Fault</td><td>An internal fault (connection from power sys-tem) is detected. Cycle power, check the in-ternal wiring, contact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x61FC</td><td>4860</td><td>Unexpected Time Adjust</td><td>An internal fault (unexpected time adjust-ment) is detected. Cycle power, check the in-ternal wiring, contact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4861</td><td>Synchronization Fault</td><td>An internal fault (time synchronization er-ror between controller and power system)<br>is detected. Cycle power, check the internal wiring, contact the service provider if the fault persists. Note the event number for fur-ther troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4862</td><td>PDS</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, and contact the Danfoss supplier or the ser-vice department if the fault persists. Note the event number for further troubleshooting di-rections.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4863</td><td>Internal Fault</td><td>An internal fault (connection with power sys-tem) is detected. Cycle power, check the in-ternal wiring, contact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FF</td><td>4608</td><td>Internal Failure detected</td><td>An Internal Failure was detected.</td><td></td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>0x61FF</td><td>4609</td><td>IO Failure detected</td><td>An IO Failure was detected.</td><td></td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>0x6320</td><td>4350</td><td>Configuration Error</td><td>An invalid system configuration is detected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6320</td><td>5301</td><td>Invalid Control Config.</td><td>An invalid control configuration is prevent-ing operation.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x6320</td><td>5302</td><td>Start Blocked</td><td>Start of the motor is blocked. Check the Mo-tor Ctrl. Ready Status Word for the cause.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x6320</td><td>6002</td><td>Invalid State Error</td><td>Motion command cannot be started due to current state.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6320</td><td>6003</td><td>Invalid Input Error</td><td>Motion command cannot be executed be-cause atleast 1 of the parameter is out of range.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-444"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x7012</td><td>5604</td><td>Motor Feedback Inversed</td><td>The feedback signal was running in the neg-ative direction whereas the motor was run-ning in the positive direction.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7012</td><td>5605</td><td>No Motor Feedback</td><td>Feedback signal is 0 or very low.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7080</td><td>5220</td><td>Brake Feedback Wrong State</td><td>Mechanical brake feedback is in a wrong state. Feedback state should reflect state<br>of brake, except during opening or closing phases.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7080</td><td>5221</td><td>Brake Priming Timeout</td><td>Brake priming has timed out. The drive could not produce the configured priming torque to open the brake safely.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7080</td><td>5222</td><td>Brake Feedback Timeout</td><td>Brake feedback has timed out. The feedback signal is indicating that the mechanical brake has not opened or closeed within the config-ured time.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7080</td><td>5225</td><td>Brake Slip Error</td><td>A higher slip than the defined limit is de-tected in the mechanical brake. Check the condition of the mechanical brake.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4128</td><td>Control Fan Failure</td><td>The control board cooling fan is not running at the commanded speed.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4129</td><td>Main Fan Failure</td><td>The main cooling fan is not following its ref-erence speed. Check the wiring of the fan and whether its blocked or polluted. Replace the fan if necessary.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4130</td><td>Internal Fan Failure</td><td>The internal fan is running below its refer-ence speed. Check the wiring of the fan and whether its blocked or polluted. Replace the fan if necessary.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4133</td><td>LCL Fan Speed Fault</td><td>LCL cooling fan not tracking commanded output.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7110</td><td>5204</td><td>Brake Resistor Test Active</td><td>The Brake Resistor Test is active. Normal run of the drive is not possible.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7110</td><td>5205</td><td>Brake Resistor Test Failed</td><td>The Brake Resistor Test was unsuccessful. Check the brake resistor and its connections.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7110</td><td>5206</td><td>Brake Resistor Test Suc-cessful</td><td>The test of the brake resistor is performed successfully.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7111</td><td>4403</td><td>Brake Ch. Switch Shorted</td><td>A short circuit of the brake chopper switch is detected, which can be dangerous. Discon-nect power. Service is required.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-445"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x7113</td><td>4400</td><td>Brake Chopper Overload</td><td>A brake chopper overcurrent is detected. Re-duce the brake voltage level and check the rating of the brake resistor.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x7113</td><td>4401</td><td>Brake Resistor Temp. High</td><td>The brake resistor temperature is too high. Check the rating of the brake resistor and cooling conditions. Reduce the generated re-generative power.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7113</td><td>4402</td><td>Brake Resistor Missing</td><td>The brake resistor or its connection is miss-ing.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7113</td><td>4404</td><td>Brake Failure</td><td>A brake failure is detected, further testing will clarify the failure source. Coast first to run the test.</td><td></td><td>X</td><td></td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4177</td><td>Motor Thermal Overload</td><td>A thermal overload of the motor is detected. Check if the shaft torque is too high.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4178</td><td>Motor Speed High</td><td>The motor speed is above the normal operat-ing range.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4179</td><td>AMA Current Low</td><td>The nominal current of the motor is too low for accurate results of automatic motor adap-tation (AMA).</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>4180</td><td>Rotor Angle Detection Er-ror</td><td>Rotor angle detection has failed. This might be as the motor is not suited to the drive or the motor is missing.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4181</td><td>Low Motor Saliency For High Frequency Injection Mode</td><td>Motor saliency is too low for HF injection mode.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4184</td><td>Estimated Motor Temper-ature</td><td>The estimated motor temperature has ex-ceeded the limit for the selected insulation class.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4382</td><td>Blocked Rotor</td><td>The rotor is blocked.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>5200</td><td>AMA Active</td><td>The AMA (Automatic Motor Adaptation) is active. Normal run of the motor is not possi-ble. Apply a start signal to run the AMA.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>5201</td><td>AMA Motor Data</td><td>The motor data measurement of the AMA (Automatic Motor Adaptation) was unsuc-cessful.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5202</td><td>AMA Motor Type</td><td>The motor type detection of the AMA (Auto-matic Motor Adaptation) was unsuccessful.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5203</td><td>AMA Successful</td><td>The AMA (Automatic Motor Adaptation) was performed successfully.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

![](../_img/p0445-03.png){width=720px}

<span id="page-446"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x7120</td><td>5300</td><td>Invalid Motor Data</td><td>Invalid motor data is preventing operation. Check the motor data settings.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>5600</td><td>Feedback Test Active</td><td>Normal running is suppressed for a motor feedback test run.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>5601</td><td>Feedback Test Successful</td><td>The motor feedback test was able to verify the motor feedback signal.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>5602</td><td>Feedback Resolution/Poles High</td><td>Feedback signal was slower than expected.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5603</td><td>Feedback Resolution/Poles Low</td><td>Feedback signal was faster than expected.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5606</td><td>Feedback Unstable</td><td>Feedback signal was inconsistent.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7122</td><td>4182</td><td>Motor Sync Loss</td><td>Select the drive response if the synchroniza-tion between motor and drive is lost. This is only relevant when using a permanent mag-net or synchronous reluctance motor.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x72FF</td><td>4417</td><td>Feedback Option Fault</td><td>The Feedback Option is indicating a fault condition.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7300</td><td>4207</td><td>Sensor Configuration</td><td>A sensor configuration error is detected. A sensor is either missing, not expected, or in-correctly connected.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x7310</td><td>4418</td><td>Bad Speed Feedback</td><td>Speed Feedback value is not reliable.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7380</td><td>5500</td><td>Touch Probe not config-ured</td><td>Touch Probe Positioning ist not started due to missing configuration.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7380</td><td>5501</td><td>Touch Probe invalid mode</td><td>Operation mode is not valid to start Touch Probe Positioning.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7380</td><td>6006</td><td>Touch Probe Timeout Er-ror</td><td>No touch probe event is detected during the set time limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7500</td><td>4638</td><td>Drive to Drive Connection Lost</td><td>Drive to drive connection is lost.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7580</td><td>5141</td><td>Control Panel Connection Lost</td><td>The connection to the control panel is lost. Control via control panel is released.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7580</td><td>5142</td><td>PC Connection Lost</td><td>The connection to the PC tool is lost. PC con-trol is released.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4256</td><td>Address Conflict</td><td>The fieldbus has identified an Address Con-flict on the network which made the device back off.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-447"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x8100</td><td>4257</td><td>Ethernet Cable Fault</td><td>When no link is present, a measurement is done to measure the distance to the far end of the cable. This warning occurs at mea-sured distances &gt; 4 m. This can occur when the device at the far end is turned off, discon-nected, or the cable is broken. Check the ca-ble at the distance provided in the detailed info.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4258</td><td>Invalid Fieldbus Configu-ration</td><td>An issue due to an invalid configuration of the fieldbus connection is detected. Features not supported by the device, mismatch be-tween configured and actually available fea-tures or modules not available in the device. See additional detail info.</td><td>X</td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4260</td><td>Redundant Controller Missing</td><td>One or more of the expected fieldbus con-trollers are missing.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4261</td><td>Fieldbus Topology Mis-match</td><td>The current fieldbus topology does not match the topology provided at commis-sioning time.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4263</td><td>Ethernet Link Status Changed</td><td>A change of the Ethernet link status is de-tected. Additional info has details about which port and state.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4265</td><td>Ethernet Redundancy Er-ror</td><td>Primary or backup physical path is missing.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4266</td><td>X1 Cable Redundancy</td><td>Indicates that physical path from X1 interface to the controller is missing or wrongly con-figured.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4267</td><td>X2 Cable Redundancy</td><td>Indicates that physical path from X2 interface to the controller is missing or wrongly con-figured.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4268</td><td>FieldbusStartUp</td><td>Internal occurrence to mask away Topolo-gyMismatch occurrence during startup</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4269</td><td>Network Time Protocol</td><td>Information of Network Time Protocol server. See detailed info.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4280</td><td>Controller Not in Run</td><td>Controller not in RUN state.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4281</td><td>Interface Configuration Change</td><td>Interface configuration for an ethernet port has changed. See detailed info.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>5162</td><td>Alternative Control Place due to Fieldbus Timeout</td><td>Fieldbus process data timeout caused a change to the alternative control place.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

![](../_img/p0447-03.png){width=720px}

<span id="page-448"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x81FD</td><td>4270</td><td>No Modbus TCP Connec-tion</td><td>No Modbus TCP communication is currently established. This happens before the first connection is established, or if all connec-tions have stopped (gracefully or disrup-tively).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4271</td><td>No PROFINET Connection</td><td>No PROFINET I/O communication is currently established. This happens before the first connection is established, or if all connec-tions have stopped (gracefully or disrup-tively ).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4272</td><td>No EtherNet/IP Connec-tion</td><td>No EtherNet/IP communication is currently established. This happens before the first connection is established, or if all connec-tions have stopped (gracefully or disrup-tively).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4273</td><td>No EtherCAT Connection</td><td>No EtherCAT communication is currently es-tablished. This happens during start-up be-fore the first connection is established, or if all connections has stopped (gracefully or disruptively).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4282</td><td>No Modbus RTU Connec-tion</td><td>No Modbus RTU communication is currently established. This event occurs during start-up until the first connection is established, or if all connections have stopped (gracefully or disruptively).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4284</td><td>NoBacnetMstpConnec-tion</td><td>No BACnet MS/TP communication is cur-rently established. Will happen during startup until first connection is established. Or if all connections has stopped.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4274</td><td>Loss of Modbus TCP I/O</td><td>One or more of the Fieldbus I/O connections has failed. This can happen when an estab-lished Fieldbus I/O Connection is disrupted by for example a cable break, or a power cut of the PLC or other infrastructure compo-nents.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4275</td><td>Loss of PROFINET I/O</td><td>One or more of the Fieldbus I/O connections have failed. This can happen when an estab-lished Fieldbus I/O connection is disrupted by for example a cable break, or a power cut of the PLC or other infrastructure compo-nents.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-449"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x81FE</td><td>4276</td><td>Loss of EtherNet/IP I/O</td><td>One or more of the Fieldbus I/O connections have failed. This can happen when an estab-lished Fieldbus I/O Connection is disrupted by for example a cable break, or a power cut of the PLC or other infrastructure compo-nents.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4277</td><td>Loss of EtherCAT Connec-tion</td><td>One or more of the fieldbus I/O connections has failed. This can happen when an estab-lished fieldbus I/O connection is disrupted by for example a cable break, or a power cut of the PLC or other infrastructure components.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4283</td><td>Loss of Modbus RTU Con-nection</td><td>One or more of the fieldbus I/O connections has failed. This can happen when an estab-lished fieldbus I/O connection is disrupted by for example a cable break or a power cut of the PLC or other infrastructure components.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4285</td><td>BacnetConnectionTime-out</td><td>Drive is not receiving any read/write request from the client within BacnetConnTimeout-Value</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FF</td><td>4278</td><td>Primary Process Data Timeout</td><td>The fieldbus I/O data has not been updat-ing any of the process data monitored by the primary process data monitor (Watchdog1). This can happen when the fieldbus has lost control or the current transferred I/O data is not valid.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x81FF</td><td>4279</td><td>Secondary Process Data Timeout</td><td>The fieldbus I/O Data has not been updat-ing any of the process data monitored by the secondary process data monitor (Watch-dog2). This can happen when the fieldbus has lost control or the current transferred I/O data is not valid.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8331</td><td>5171</td><td>Torque Limit Timeout Mo-toring</td><td>The drive exceeded the allowed time in torque limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x8331</td><td>5172</td><td>Torque Limit Timeout Re-generative</td><td>The drive exceeded the allowed time in torque limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x8400</td><td>5210</td><td>Below Min. Speed</td><td>The Speed Monitor has detected that the speed is below the configured minimum speed.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8400</td><td>5211</td><td>Below Min. Speed</td><td>The Speed Monitor has detected that the speed is below the configured minimum speed.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-450"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x8400</td><td>5290</td><td>Speed Too High</td><td>The speed monitor has detected that the speed is above the configured maximum.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8400</td><td>5291</td><td>Speed Too High</td><td>The speed monitor has detected that the speed is above the configured maximum.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8400</td><td>5292</td><td>Start Below Min. Speed</td><td>The start took too long. The speed has not reached the minimum speed within the time frame configured.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8611</td><td>4192</td><td>Position Following Error</td><td>The actual position is outside the allowed range of the position error window around<br>a position demand value for longer than the position error delay.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8612</td><td>4193</td><td>Positive Position Limit</td><td>Motor position is outside the allowed posi-tive range (PositionMax).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4194</td><td>Position Command Re-jected</td><td>Position command was rejected because of position software end limit.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8612</td><td>4195</td><td>Positive Hardware End Limit</td><td>The positioning controller detected that the drive is exceeding the positive hardware end limits.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4196</td><td>Negative Position Limit</td><td>Motor position is outside the allowed nega-tive range (PositionMin).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4197</td><td>Negative Hardware End Limit</td><td>The positioning controller detected that the drive is exceeding the negative hardware end Limits.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4198</td><td>ZeroPulseError</td><td>Homing on the zero pulse is not possible with the selected feedback type.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8613</td><td>6004</td><td>Homing Error</td><td>Homing could not be completed due to an error during the execution of the homing procedure.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8615</td><td>4385</td><td>AuditLogStopped</td><td>This shows that drive is not able to send the Audit logs</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8700</td><td>6005</td><td>Superimposed Error</td><td>Drive signaled a superimposed error during the run.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x9080</td><td>5230</td><td>Lost Load Detected</td><td>Drive is not detecting any load on the motor shaft.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xF004</td><td>5270</td><td>Inertia Estimation Active</td><td>The drive is ready for performing the Inertia Estimation. A start command is required.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xF004</td><td>5271</td><td>Inertia Estimation Failed</td><td>The Inertia Estimation failed.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-451"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Number (Hex)</strong></th><th><strong>Num-ber (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverte r</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0xF004</td><td>5272</td><td>Inertia Estimation Suc-cessful</td><td>Inertia Estimation was performed success-fully.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF01</td><td>5123</td><td>External Exception 1</td><td>External Exception 1.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0xFF01</td><td>5124</td><td>External Exception 2</td><td>External Exception 2.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0xFF02</td><td>5701</td><td>Preventive Maintenance 1</td><td>Preventive Maintenance Service Request 1.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5702</td><td>Preventive Maintenance 2</td><td>Preventive Maintenance Service Request 2.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5703</td><td>Preventive Maintenance 3</td><td>Preventive Maintenance Service Request 3.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5704</td><td>Preventive Maintenance 4</td><td>Preventive Maintenance Service Request 4.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5705</td><td>Preventive Maintenance 5</td><td>Preventive Maintenance Service Request 5.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5706</td><td>Preventive Maintenance 6</td><td>Preventive Maintenance Service Request 6.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5707</td><td>Preventive Maintenance 7</td><td>Preventive Maintenance Service Request 7.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5708</td><td>Preventive Maintenance 8</td><td>Preventive Maintenance Service Request 8.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5709</td><td>Preventive Maintenance 9</td><td>Preventive Maintenance Service Request 9.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5710</td><td>Preventive Maintenance 10</td><td>Preventive Maintenance Service Request 10.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5901</td><td>Logic Input Error</td><td>Configured input function reports an error.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5902</td><td>Logic Output Error</td><td>Configured output function reports an error.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5903</td><td>Logic Block Configuration Error</td><td>Logic block configuration is incorrect.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5904</td><td>Logic State Error</td><td>Logic state handling reports an error.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

* indicates that the event's response can be configured using a parameter.

<span id="page-452"></span>
