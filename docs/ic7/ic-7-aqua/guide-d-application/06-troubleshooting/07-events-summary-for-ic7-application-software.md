# Events Summary for iC7 Application Software

The following table lists the events that can occur in the iC7 application software. The table is structured in the following columns:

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

**Table 48: Summary Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x0000</td><td>5159</td><td>Valve Fault De-tected</td><td>A valve fault has been detected. The setpoint and feedback signals indicate the valve is not responding correctly.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x20FF</td><td>4372</td><td>Short term current injection</td><td>Short Term Current Injection has started. The Grid Converter might trip if the time limit is exceeded.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-366"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x2110</td><td>4379</td><td>CM Cur-rent High</td><td>An excessive common mode current is detected in the LCL-filter.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2110</td><td>4701</td><td>Input Current High 1</td><td>The input current of the drive has exceeded its nor-mal range.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2212</td><td>4374</td><td>DC-link Reso-nance</td><td>A resonance on the DC link with excessive RMS cur-rent values is detected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2221</td><td>4384</td><td>Thermal Over-load Rectifier</td><td>The rectifier is thermally overloaded. Mission profile is too demanding.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2222</td><td>4373</td><td>DC-link Overcur-rent</td><td>An overcurrent on the main DC-link capacitors is de-tected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2310</td><td>5170</td><td>Current Limit</td><td>The drive has reached the current limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4097</td><td>Inverter Over-load</td><td>Thermal overload is detected in the inverter of the drive. Reduce the output load.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4367</td><td>Demag-netiza-tion Pro-tection PM Mo-tor</td><td>The motor current is higher than the set threshold for the demagnetization protection.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4368</td><td>Output Current High 0</td><td>The output current of the drive has exceeded its nor-mal range at low speed. Shock load or too fast accel-eration with high-inertia loads can cause this fault. Check that the motor size matches the drive and the motor data is correct. Check that the motor shaft can be turned.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4369</td><td>Output Current High 1</td><td>The output current of the drive has exceeded its nor-mal range. Shock load or too fast acceleration with high-inertia loads can cause this fault. Check that the motor size matches the drive and the motor data is correct. Check that the motor shaft can be turned.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4375</td><td>Exces-sive Cur-rent Limiting</td><td>The output current of the drive has exceeded the current limit multiple times. Check that the motor size matches the drive and the motor data is correct. Check that the motor shaft can be turned.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-367"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x2311</td><td>4377</td><td>Smart Derating Fault</td><td>A Smart Derating fault is detected. The load is too demanding for the current derating level. Lower the switching frequency if possible.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4380</td><td>Current Limit Setting Fault</td><td>The actual current limit setting is too high relative to the selected constant control frequency level. Re-duce the control frequency setting or reduce the current limit setting.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x2330</td><td>4352</td><td>Ground Fault 0</td><td>A high-impedance ground fault is detected on the output. Check the insulation of motor cable and mo-tor.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4353</td><td>Ground Fault 1</td><td>A high-impedance ground fault is detected on the output. Check the insulation of motor cable and mo-tor.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4354</td><td>Ground Fault 2</td><td>A low-impedance ground fault is detected on the output. Check the insulation of motor cable and mo-tor.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4355</td><td>Ground Fault 21</td><td>A high or low-impedance ground fault is detected on the output. Check the insulation of motor cable and motor.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4732</td><td>Iearth2S d</td><td>Low-impedance earth fault.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x2340</td><td>4356</td><td>Inverter Short Circuit</td><td>A short circuit at the inverter output is detected. Check the motor and motor cable.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2340</td><td>4370</td><td>Output Current High 2</td><td>A critical output overcurrent is detected. Check for short circuits on the output.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2340</td><td>4649</td><td>Desat Gate Dri-ver</td><td>The gate driver has detected a desaturation condi-tion.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x2340</td><td>4731</td><td>Imax2Ga teDriver</td><td>Inverter output fast overcurrent.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x23FE</td><td>4371</td><td>Current Imbal-ance</td><td>A current imbalance between paralleled power units is detected.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x23FF</td><td>4175</td><td>Motor Discon-nected</td><td>The motor is disconnected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x23FF</td><td>4176</td><td>Missing Motor Phase</td><td>A missing motor phase is detected. Check motor, motor cables, and connections.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-368"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x3110</td><td>4162</td><td>Grid Voltage Spikes</td><td>Excessive spikes on the grid voltage have been de-tected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3110</td><td>4164</td><td>Grid Voltage High</td><td>Grid voltage exceeded the high voltage limit. The limit depends on the voltage class configured in pa-rameter "2.2.1.1 Unit Voltage Class".</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x3120</td><td>4165</td><td>Grid Voltage Low</td><td>Grid voltage dropped below the low voltage limit. The limit depends on the voltage class configured in parameter "2.2.1.1 Unit Voltage Class".</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3120</td><td>4714</td><td>Grid Voltage Tran-sient</td><td>A grid voltage transient is detected that the drive cannot continue to run through.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3130</td><td>4160</td><td>Miss-ing Grid Phase</td><td>A missing phase is detected on the grid side. Check the grid supply, cables, connections, and fuses.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3130</td><td>4163</td><td>Grid Im-balance</td><td>A large imbalance of the grid voltages is detected. Check for uneven loads on the grid.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3140</td><td>4161</td><td>Grid Fre-quency Out of Range</td><td>Grid frequency is outside of the operating range.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3140</td><td>4166</td><td>Grid Synchro-nization Error</td><td>The converter is unable to maintain the synchro-nization to the grid voltage. This error is only applic-able if the converter is in one of the grid following modes.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3140</td><td>4716</td><td>Grid Synchro-nization Error</td><td>The converter is unable to maintain the synchroniza-tion to the grid voltage. Grid frequency out of range can also trigger this fault.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3211</td><td>4144</td><td>DC-link Voltage High 2</td><td>The voltage of the DC link is above the normal oper-ating range and has reached a critical level. Can be caused by too fast motor braking or grid transients. Increase deceleration time, enable the overvoltage controller, use AC brake, or use a brake resistor while braking.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x3211</td><td>4710</td><td>DC-link Voltage High AFE</td><td>The voltage of the DC link, measured by the AFE, is above the normal operating range and has reached a critical level.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-369"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x3211</td><td>4726</td><td>Grid Distur-bance De-tected</td><td>AFE DC-link destruction protection is active due to the detection of grid disturbance when the drive is at coast. AFE is forced to run to prevent excessive boosting of DC-link voltage.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x3212</td><td>4145</td><td>DC-link Voltage High 1</td><td>The voltage of the DC link is above the normal oper-ating range. Can be caused by too fast motor brak-ing or grid transients. Increase deceleration time, en-able the overvoltage controller, use AC brake, or use a brake resistor while braking.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3221</td><td>4146</td><td>DC-link Voltage Low</td><td>The DC-link voltage is below the normal operat-<br>ing range. Try to enable undervoltage protection to keep the drive running as long as possible.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x32FF</td><td>4147</td><td>DC-link Voltage Ripple</td><td>Excessive voltage ripple is detected on the main DC-link capacitors. This can be caused by an imbalance of the grid. Reduce the output power.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x32FF</td><td>4148</td><td>DC-link Imbal-ance</td><td>An imbalance across the DC-link capacitors is de-tected. The imbalance can be caused by a compo-nent fault of the DC link. If the fault remains after re-setting the drive, service is required.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x4110</td><td>4099</td><td>Ambient Temp. High</td><td>The ambient temperature is too high. Check the temperature and cooling conditions. Lower the tem-perature or improve the cooling conditions.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4210</td><td>4107</td><td>Brake Chopper Temp. Limit</td><td>The temperatute of the brake chopper heat sink is at the upper limit of the normal temperature range. Check cooling and heat sink conditions. Reduce the generated regenerative power.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4210</td><td>4108</td><td>Brake Chopper Temp. High 1</td><td>The temperature of the brake chopper heat sink<br>has exceeded the normal temperature range. Check cooling and heat sink conditions. Reduce the gener-ated regenerative power.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4210</td><td>4109</td><td>Brake Chopper Temp. High 2</td><td>The temperature of the brake chopper heat sink<br>has reached a critical level. Check cooling and heat sink conditions. Reduce the generated regenerative power.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4220</td><td>4106</td><td>Brake Chopper Temp. Low</td><td>The temperature of the brake chopper heat sink is too low. Check the ambient temperature. Increase the ambient temperature or consider an external heater to increase the temperature around the drive.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4280</td><td>5132</td><td>Temp. Protec-tion 1</td><td>Temperature protection 1 is triggered. The tempera-ture has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
</table>
</div>

<span id="page-370"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x4280</td><td>5133</td><td>Temp. Protec-tion 2</td><td>Temperature protection 2 is triggered. The tempera-ture has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5134</td><td>Temp. Protec-tion 3</td><td>Temperature protection 3 is triggered. The tempera-ture has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5135</td><td>Temp. Protec-tion 4</td><td>Temperature protection 4 is triggered. The tempera-ture has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5136</td><td>Temp. Protec-tion 5</td><td>Temperature protection 5 is triggered. The tempera-ture has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5137</td><td>Temp. Protec-tion 6</td><td>Temperature protection 6 is triggered. The tempera-ture has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5158</td><td>Motor Temper-ature</td><td>The analog temperature sensor has exceeded the configured value.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x4281</td><td>5157</td><td>Motor Thermis-tor</td><td>The motor thermistor is too hot.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x42FE</td><td>4136</td><td>Tmax1Lc l</td><td>LCL temperature above normal operating range.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x42FF</td><td>4200</td><td>Power Option Temp. High 1</td><td>The temperature of a power option has exceeded the normal temperature range. Check the cooling conditions. Reduce the load or the ambient temper-ature.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4201</td><td>Power Option Temp. High 2</td><td>The temperature of a power option has reached a critical level. Check the cooling conditions. Reduce the load or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4202</td><td>Power Option Temp. Low</td><td>The temperature of a power option component is to low. Check the ambient temperature. Increase the ambient temperature or consider an external heater to increase the temperature around the power op-tion.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4203</td><td>Power Option Temp. Limit</td><td>The temperature of a power option component is<br>at the upper limit of the normal temperature. Check the cooling conditions. Reduce the load or the ambi-ent temperature.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-371"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x42FF</td><td>4204</td><td>Power Option Temp. Imbal. 1</td><td>The thermal imbalance between the power option components exceeds the normal operating range.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4205</td><td>Power Option Temp. Imbal. 2</td><td>An excessive thermal imbalance between power op-tion components is detected.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4206</td><td>Power Option Temp. Imbal. Limit</td><td>The thermal imbalance between the power option components is at the upper limit of the normal oper-ating range.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4103</td><td>Inverter Temp. Limit</td><td>The temperature of the inverter heat sink is at the upper limit of the normal temperature range. Check cooling and heat sink conditions. Reduce the output current or ambient temperature. The drive may der-ate if the temperature is not lowered.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4104</td><td>Inverter Temp. High 1</td><td>The temperature of the inverter heat sink has ex-ceeded the normal temperature level. Check cooling and heat sink conditions. Reduce the output current or ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4105</td><td>Inverter Temp. High 2</td><td>The temperature of the inverter heat sink has reached a critical level. Check cooling and heat sink conditions. Reduce the output current to avoid a protected fault.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4110</td><td>IGBT Temp. High</td><td>An inverter IGBT overtemperature is detected. Re-duce the ambient temperature, the output current and/or the switching frequency. Check the cooling and the condition of the heat sink.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4113</td><td>Rectifier Temp. Limit</td><td>The temperature of the rectifier heat sink is at the upper limit of the normal temperature range. Check cooling and heat sink conditions. Reduce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4114</td><td>Rectifier Temp. High 1</td><td>The temperature of the rectifier heat sink has ex-ceeded the normal temperature range. Check cool-ing and heat sink conditions. Reduce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4115</td><td>Rectifier Temp. High 2</td><td>The temperature of the rectifier heat sink has reached a critical level. Check cooling and heat<br>sink conditions. Reduce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-372"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x4310</td><td>4117</td><td>Power Unit Temp. Limit</td><td>The internal air temperature of the drive is at the up-per limit of the normal temperature range. Check cooling and heat sink conditions. Reduce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4118</td><td>Power Unit Temp. High 1</td><td>The internal air temperature of the drive has ex-ceeded its normal temperature range. Check cooling and heat sink conditions. Reduce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4119</td><td>Power Unit Temp. High 2</td><td>The internal air temperature of the drive has reached a critical value. Check cooling and heat sink condi-tions. Reduce the output power (torque, speed) or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4125</td><td>IGBT Temp. High</td><td>An inverter IGBT temperature has reached a critical value. Reduce the output current of the drive if pos-sible to avoid a protected fault.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4320</td><td>4102</td><td>Heat Sink Temper-ature Low</td><td>Heat sink temperature is below normal operating range. Check the ambient temperature. Increase the ambient temperature or consider an external heater to increase the temperature around the product.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4320</td><td>4112</td><td>Rectifier Temp. Low</td><td>The temperature of the rectifier heat sink is too low. Check the ambient temperature. Increase the ambi-ent temperature or consider an external heater to in-crease the temperature around the drive.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4320</td><td>4116</td><td>Power Unit Temp. Low</td><td>The internal air temperature of the drive is below the normal operating range. The drive is operated at a too low ambient temperature. Consider an external heater to avoid this warning or fault.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4380</td><td>5240</td><td>Cooling Monitor</td><td>The cooling signal is missing.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FE</td><td>4120</td><td>Control Board Temp. Low</td><td>The temperature of the control board is below the normal temperature range. The drive is operated at a too low ambient temperature. Check the ambient temperature. Increase the ambient temperature or consider an external heater to increase the tempera-ture at the drive.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FE</td><td>4121</td><td>Control Board Temp. Limit</td><td>The temperature of the control board is at the upper limit of the normal temperature range. Check cool-ing conditions and load of the control board. Reduce the load on the control board or the ambient tem-perature.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-373"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x43FE</td><td>4122</td><td>Control Board Temp. High 1</td><td>The temperature of the control board has exceeded its normal temperature range. Check cooling condi-tions and load of the control board. Reduce the load on the control board or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FE</td><td>4123</td><td>Control Board Temp. High 2</td><td>The temperature of the control board has reached<br>a critical level. Check cooling conditions and load of the control board. Reduce the load on the control board or the ambient temperature.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4124</td><td>Brake Chop-per Tem-perature Imbal-ance</td><td>There is a temperature imbalance between 1 or more brake chopper IGBTs.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FF</td><td>4126</td><td>IGBT Temper-ature Imbal-ance</td><td>There is a temperature imbalance between 1 or more IGBTs.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FF</td><td>4127</td><td>IGBT Temper-ature Imbal-ance</td><td>An excessive thermal imbalance between the IGBT modules is detected. Check the condition of IGBT modules their connections the cooling and the dri-ver boards.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FF</td><td>4131</td><td>Temper-ature Imbal-ance Brake IGBT</td><td>There is a temperature imbalance between 1 or more brake chopper IGBTs.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4132</td><td>IGBT temper-ature delta</td><td>There is a temperature imbalance between 1 or more IGBTs.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4840</td><td>Rectifier Temp. Maxi-mum Imbal-ance</td><td>There is an imbalance between one or more of the rectifier power module temperatures.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-374"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x43FF</td><td>4841</td><td>Rectifier Temp. Imbal-ance</td><td>There is an imbalance between one or more of the rectifier power module temperatures.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4480</td><td>5400</td><td>AHF High Temp. Derate</td><td>A too high temperature is detected in the connected AHF (Advanced Harmonic Filter). Output is derated to 50%.</td><td></td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>0x4480</td><td>5401</td><td>AHF High Temp. Stop</td><td>A too high temperature is detected in the connected AHF (Advanced Harmonic Filter). Operation of the drive is stopped.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x5100</td><td>4208</td><td>Service Mode Exit</td><td>The drive has left service mode. A power cycle is re-quired to reset the drive.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x5100</td><td>4641</td><td>24V Backup Mode</td><td>The drive is in 24V backup mode. The control section (including parameter configurations) and installed options are kept operational.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x5100</td><td>4803</td><td>Service Mode Active</td><td>Drive is in service mode.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x5112</td><td>4640</td><td>24V Sup-ply Fault</td><td>The 24V supply is outside its normal operating range.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x5114</td><td>4642</td><td>3.3V Supply Low</td><td>The voltage of the internal 3.3V supply is below its normal operating range.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x5118</td><td>4643</td><td>28V Sup-ply Low</td><td>The voltage of the internal 28V supply is below its normal operating range.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x51FE</td><td>4644</td><td>Gate Driver Voltage Fault</td><td>The gate driver supply voltage is outside its normal operating range.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x51FE</td><td>4653</td><td>Gate Dri-ver Fault</td><td>A gate driver fault is detected or a link to the gate driver is broken.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x51FF</td><td>4645</td><td>Power Board Supply Fault</td><td>A power supply fault on the power board is de-tected.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x51FF</td><td>4646</td><td>Power Supply Voltage</td><td>A power supply voltage is outside its normal operat-ing range.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-375"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x5210</td><td>4378</td><td>Current Sensor Fault</td><td>A defective current sensor or an error in the calibra-tion of the current sensors is detected.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x5400</td><td>5173</td><td>Power Limit Re-genera-tive</td><td>The drive has reached the regenerative power limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x5400</td><td>5174</td><td>Power Limit</td><td>The drive has reached the power limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x5480</td><td>4152</td><td>Shoot Through Fault In Afe</td><td>Converter shoot through detected.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x54FD</td><td>4647</td><td>Function Disabled</td><td>The protection logic keeps the trip active until the configuration of the power unit protection levels is ready.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FE</td><td>4628</td><td>STO Ac-tivated</td><td>The Safe Torque-Off (STO) is activated and an unin-tended restart is prevented until the STO-request is reset.</td><td></td><td>X</td><td></td><td></td><td>C</td><td></td></tr>
<tr><td>0x54FE</td><td>4629</td><td>STO Fault Ch. A</td><td>The Safe Torque-Off (STO) is activated due to a dis-crepancy fault: Channel A is not activated, while channel B is activated.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FE</td><td>4630</td><td>STO Fault Ch. B</td><td>The Safe Torque-Off (STO) is activated due to a dis-crepancy fault: Channel B is not activated, while channel A is activated.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FF</td><td>4149</td><td>DC-link Short Circuit</td><td>An internal short circuit is detected in the DC link. Service is required.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x54FF</td><td>4150</td><td>DC Ca-pacitor Short Circuit</td><td>A short circuit in a DC-link capacitor is detected. Ser-vice is required.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FF</td><td>4151</td><td>DC-link Short Circuit 2</td><td>A short circuit in the DC-link capacitor is detected. Service is required.</td><td>X</td><td></td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x5530</td><td>4790</td><td>Control Data Er-ror</td><td>A data error is detected in the control data database EEPROM.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x5530</td><td>4791</td><td>Invalid PUD</td><td>A data error is detected in the power unit database EEPROM.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-376"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x6100</td><td>4134</td><td>System Time Ad-just</td><td>System time is adjusted.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4135</td><td>Real Time Clock Hard-ware Er-ror</td><td>A hardware error is detected in the real time clock.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4304</td><td>License Missing</td><td>A required license is missing.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4349</td><td>Authen-ticity Er-ror</td><td>Files authenticity verification error occurred.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x6100</td><td>4351</td><td>System Fault</td><td>A system fault is detected. See additional informa-tion for details.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4357</td><td>Firmwar e Crash</td><td>A firmware crash occurred and detailed information is provided.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4567</td><td>Restore Status</td><td>Provides information about the restore operation of a setting.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4568</td><td>Auto-matic Reset</td><td>All event conditions have cleared, and the triggered events are automatically reset.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4816</td><td>PLC Task Overrun</td><td>The high CPU load is inhibiting normal operation of the application (PLC task overrun).</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4817</td><td>PLC Run-time Er-ror</td><td>The PLC runtime has stopped responding. The appli-cation is halted.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4832</td><td>NodeDis-covery</td><td>Node discovery and configuration in progress. Mod-ulation is inhibited.</td><td>X</td><td></td><td></td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x6100</td><td>4833</td><td>Node Commis-sioning</td><td>Nodes are being commissioned.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4834</td><td>Node Missing</td><td>A previously commissioned node is no longer avail-able. The drive is waiting for the node to be avail-able. If the node has been removed, recommission the drive.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4851</td><td>Restart Re-quired</td><td>A configuration change requires a soft-cycle or power-cycle to take effect. Modulation is inhibited.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-377"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x6100</td><td>4853</td><td>Star-tupOc-currence</td><td>This occurrence masks over various occurrences that might be active during startup, that we dont want to show the end user</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4854</td><td>ResetBy-Demand</td><td>Drive reset is requested by user, and will be per-formed shortly</td><td>X</td><td></td><td></td><td></td><td>C</td><td></td></tr>
<tr><td>0x6100</td><td>4855</td><td>Internal Fault</td><td>An internal fault is detected. Cycle power, check the wiring if applicable, contact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x6100</td><td>4856</td><td>Internal Fault</td><td>An internal fault is detected (connection from con-troller). Cycle power, check the internal wiring, con-tact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4857</td><td>Software Update</td><td>The drive is currently performing an update of the software.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6180</td><td>5260</td><td>Event Simula-tion</td><td>The event with the number 5260 is simulated.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6180</td><td>5264</td><td>Event Simula-tion SS2 Inst 1</td><td>Event simulation SS2 Instance 1.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6180</td><td>5265</td><td>Event Simula-tion SS2 Inst 2</td><td>Event simulation SS2 Instance 2.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6181</td><td>4980</td><td>Invalid Digital Input Selec-tion</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4981</td><td>Invalid Digital Output Selec-tion</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4982</td><td>Invalid Analog Input Selec-tion</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-378"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x6181</td><td>4983</td><td>Invalid Analog Output Selec-tion</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4984</td><td>Digital Output Occu-pied</td><td>A digital output is in use by another function or fieldbus. If a fieldbus has taken control of a terminal, it has priority over parameter selection.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4985</td><td>Analog Output Occu-pied</td><td>An analog output is in use by another function or fieldbus. If a fieldbus has taken control of a terminal, it has priority over parameter selection.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4986</td><td>Digital Input Missing</td><td>The slot and terminal selected by the input are valid, but the value for the terminal is not yet available.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4987</td><td>Digital Output Missing</td><td>The slot and terminal selected by the input are valid, but the terminal is not yet being controlled.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4988</td><td>Analog Input Missing</td><td>The slot and terminal selected by the input are valid, but the value for the terminal is not yet available.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4989</td><td>Analog Output Missing</td><td>The slot and terminal selected by the input are valid, but the terminal is not yet being controlled.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4990</td><td>Digital Input Stopped</td><td>The slot and terminal selected by the input are valid and the value for the terminal has previously been received, but the terminal value is no longer being reported. The value is frozen at the last known mea-surement.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4991</td><td>Digital Output Stopped</td><td>The slot and terminal selected by the output are valid, and the terminal was previously functioning, but control has been lost.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4992</td><td>Analog Input Stopped</td><td>The slot and terminal selected by the input are valid and the value for the terminal has previously been received, but the terminal value is no longer being reported. The value is frozen at the last known mea-surement.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4993</td><td>Analog Output Stopped</td><td>The slot and terminal selected by the output are valid, and the terminal was previously functioning, but control has been lost.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-379"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x6181</td><td>4994</td><td>Invalid Temper-ature Input Selec-tion</td><td>The selected slot and/or terminal is not valid.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4995</td><td>Temper-ature Input Missing</td><td>The slot and terminal selected by the input are valid, but the value for the terminal is not yet available.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4996</td><td>Temper-ature Input Stopped</td><td>The slot and terminal selected by the input are valid and the value for the terminal has previously been received, but the terminal value is no longer being reported. The value is frozen at the last known mea-surement.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61F7</td><td>4800</td><td>Low Storage Space</td><td>The available storage space for the file system is low.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61F7</td><td>4801</td><td>Data Logger Storage</td><td>Volume restriction limits are preventing additional data logger capture files from being stored.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61F7</td><td>4802</td><td>Event Logger Storage</td><td>Volume restriction limits are preventing additional event log capture files from being stored.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FB</td><td>4600</td><td>Option Commu-nication Fault</td><td>A fault in the communication with an option is de-tected. Cycle power, check that the option is prop-erly installed, contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4601</td><td>Internal Commu-nication Fault</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, contact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4602</td><td>Option Commu-nication Fault</td><td>A fault in the communication with an option is de-tected. Cycle power, check that the option is prop-erly installed, contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4607</td><td>Internal Commu-nication Fault</td><td>An internal communication fault is detected. Cy-<br>cle power, check the wiring if applicable, contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-380"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x61FB</td><td>4631</td><td>Internal Commu-nication Fault</td><td>An internal communication fault is detected. Cy-<br>cle power, check the wiring if applicable, contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4632</td><td>Internal Commu-nication Fault</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, contact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FB</td><td>4654</td><td>Control Node Discon-nected</td><td>Internal communication route to one or more con-trol nodes is disconnected.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FC</td><td>4605</td><td>Internal Commu-nication Fault</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, contact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4606</td><td>Internal Commu-nication Fault</td><td>An internal communication fault is detected. Cy-<br>cle power, check the wiring if applicable, contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4639</td><td>High Speed Bus Sync Error</td><td>Internal error detected with high-speed bus connec-tion to parallel control unit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4648</td><td>High Speed Bus Error</td><td>Internal error detected with high-speed bus connec-tion to parallel control unit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4858</td><td>Internal Fault</td><td>An internal fault is detected. The power system has not received the required reference for modulation. Cycle power, check the wiring if applicable, contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x61FC</td><td>4859</td><td>Internal Fault</td><td>An internal fault (connection from power system)<br>is detected. Cycle power, check the internal wiring, contact the service provider if the fault persists. Note the event number for further troubleshooting direc-tions.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-381"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x61FC</td><td>4860</td><td>Unex-pected Time Ad-just</td><td>An internal fault (unexpected time adjustment) is detected. Cycle power, check the internal wiring, contact the service provider if the fault persists. Note the event number for further troubleshooting direc-tions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4861</td><td>Synchro-nization Fault</td><td>An internal fault (time synchronization error be-tween controller and power system) is detected. Cycle power, check the internal wiring, contact the service provider if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4862</td><td>PDS</td><td>An internal communication fault is detected. Cycle power, check the wiring if applicable, and contact the Danfoss supplier or the service department if the fault persists. Note the event number for further troubleshooting directions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4863</td><td>Internal Fault</td><td>An internal fault (connection with power system)<br>is detected. Cycle power, check the internal wiring, contact the service provider if the fault persists. Note the event number for further troubleshooting direc-tions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FE</td><td>4681</td><td>Emer-gency Mode</td><td>Emergency Mode is active. Faults will not prevent operation of the drive.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FE</td><td>4682</td><td>Emer-gency Mode Was Ac-tive</td><td>Emergency Mode was activated and is now inactive.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FF</td><td>4608</td><td>Internal Failure detected</td><td>An Internal Failure was detected.</td><td></td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>0x61FF</td><td>4609</td><td>IO Fail-ure de-tected</td><td>An IO Failure was detected.</td><td></td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>0x6320</td><td>4350</td><td>Config-uration Error</td><td>An invalid system configuration is detected.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6320</td><td>5301</td><td>Invalid Control Config.</td><td>An invalid control configuration is preventing opera-tion.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x6320</td><td>5302</td><td>Start Blocked</td><td>Start of the motor is blocked. Check the Motor Ctrl. Ready Status Word for the cause.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

![](../_img/p0381-03.png){width=720px}

<span id="page-382"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x7080</td><td>5220</td><td>Brake Feed-back Wrong State</td><td>Mechanical brake feedback is in a wrong state. Feed-back state should reflect state of brake, except dur-ing opening or closing phases.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7080</td><td>5221</td><td>Brake Priming Timeout</td><td>Brake priming has timed out. The drive could not produce the configured priming torque to open the brake safely.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7080</td><td>5222</td><td>Brake Feed-back Timeout</td><td>Brake feedback has timed out. The feedback sig-<br>nal is indicating that the mechanical brake has not opened or closeed within the configured time.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4128</td><td>Control Fan Fail-ure</td><td>The control board cooling fan is not running at the commanded speed.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4129</td><td>Main Fan Fail-ure</td><td>The main cooling fan is not following its reference speed. Check the wiring of the fan and whether its blocked or polluted. Replace the fan if necessary.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4130</td><td>Internal Fan Fail-ure</td><td>The internal fan is running below its reference speed. Check the wiring of the fan and whether its blocked or polluted. Replace the fan if necessary.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4133</td><td>LCL Fan Speed Fault</td><td>LCL cooling fan not tracking commanded output.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7110</td><td>5204</td><td>Brake Resistor Test Ac-tive</td><td>The Brake Resistor Test is active. Normal run of the drive is not possible.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7110</td><td>5205</td><td>Brake Resis-tor Test Failed</td><td>The Brake Resistor Test was unsuccessful. Check the brake resistor and its connections.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7110</td><td>5206</td><td>Brake Resistor Test Suc-cessful</td><td>The test of the brake resistor is performed success-fully.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7111</td><td>4403</td><td>Brake Ch. Switch Shorted</td><td>A short circuit of the brake chopper switch is de-tected, which can be dangerous. Disconnect power. Service is required.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-383"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x7113</td><td>4400</td><td>Brake Chopper Over-load</td><td>A brake chopper overcurrent is detected. Reduce the brake voltage level and check the rating of the brake resistor.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x7113</td><td>4401</td><td>Brake Resistor Temp. High</td><td>The brake resistor temperature is too high. Check the rating of the brake resistor and cooling condi-tions. Reduce the generated regenerative power.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7113</td><td>4402</td><td>Brake Resistor Missing</td><td>The brake resistor or its connection is missing.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7113</td><td>4404</td><td>Brake Failure</td><td>A brake failure is detected, further testing will clarify the failure source. Coast first to run the test.</td><td></td><td>X</td><td></td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4177</td><td>Motor Thermal Over-load</td><td>A thermal overload of the motor is detected. Check if the shaft torque is too high.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4178</td><td>Motor Speed High</td><td>The motor speed is above the normal operating range.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4179</td><td>AMA Current Low</td><td>The nominal current of the motor is too low for accu-rate results of automatic motor adaptation (AMA).</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>4180</td><td>Rotor Angle Detec-tion Er-ror</td><td>Rotor angle detection has failed. This might be as the motor is not suited to the drive or the motor is missing.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4181</td><td>Low Motor Saliency For High Fre-quency Injection Mode</td><td>Motor saliency is too low for HF injection mode.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4184</td><td>Estimat-edMo-torTem-perature</td><td>Estimated Motor Temperature</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4382</td><td>Blocked Rotor</td><td>The rotor is blocked.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

![](../_img/p0383-03.png){width=720px}

<span id="page-384"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x7120</td><td>5200</td><td>AMA Ac-tive</td><td>The AMA (Automatic Motor Adaptation) is active. Normal run of the motor is not possible. Apply a start signal to run the AMA.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>5201</td><td>AMA Motor Data</td><td>The motor data measurement of the AMA (Auto-matic Motor Adaptation) was unsuccessful.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5202</td><td>AMA Motor Type</td><td>The motor type detection of the AMA (Automatic Motor Adaptation) was unsuccessful.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5203</td><td>AMA success-ful</td><td>The AMA (Automatic Motor Adaptation) was per-formed successfully.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>5300</td><td>Invalid Motor Data</td><td>Invalid motor data is preventing operation. Check the motor data settings.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7122</td><td>4182</td><td>Motor Sync Loss</td><td>Select the drive response if the synchronization be-tween motor and drive is lost. This is only relevant when using a permanent magnet or synchronous re-luctance motor.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x72FF</td><td>4417</td><td>Feed-back Option Fault</td><td>The Feedback Option is indicating a fault condition.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7300</td><td>4207</td><td>Sensor Configu-ration</td><td>A sensor configuration error is detected. A sensor<br>is either missing, not expected, or incorrectly con-nected.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x7310</td><td>4418</td><td>Bad Speed Feed-back</td><td>Speed Feedback value is not reliable.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7500</td><td>4638</td><td>Drive<br>to Drive Connec-tion Lost</td><td>Drive to drive connection is lost.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7580</td><td>5141</td><td>Control Panel Connec-tion Lost</td><td>The connection to the control panel is lost. Control via control panel is released.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7580</td><td>5142</td><td>PC Con-nection Lost</td><td>The connection to the PC tool is lost. PC control is re-leased.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-385"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x8081</td><td>5155</td><td>No-Flow</td><td>A no-flow situation is detected. Check the outlet side of the pump.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8081</td><td>5156</td><td>Dry-Run</td><td>A dry-run situation is detected, indicating that there is no water in the pump. Check the inlet side of the pump.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8082</td><td>4888</td><td>Flow Confir-mation</td><td>Flow was not confirmed within the defined time lim-its.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8082</td><td>6111</td><td>End of Curve</td><td>The end of the pump curve is reached. This can indi-cate a broken pipe in the system on the outlet side of the pump.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4256</td><td>Address Conflict</td><td>The fieldbus has identified an Address Conflict on the network which made the device back off.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4257</td><td>Ethernet Cable Fault</td><td>When no link is present, a measurement is done to measure the distance to the far end of the cable. This warning occurs at measured distances &gt; 4 m. This can occur when the device at the far end is turned off, disconnected, or the cable is broken. Check the cable at the distance provided in the detailed info.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4258</td><td>Invalid Fieldbus Configu-ration</td><td>An issue due to an invalid configuration of the field-bus connection is detected. Features not supported by the device, mismatch between configured and actually available features or modules not available in the device. See additional detail info.</td><td>X</td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4260</td><td>Redun-dant Con-troller Missing</td><td>One or more of the expected fieldbus controllers are missing.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4261</td><td>Fieldbus Topol-ogy Mis-match</td><td>The current fieldbus topology does not match the topology provided at commissioning time.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4263</td><td>Ether-net Link Status Change d</td><td>A change of the Ethernet link status is detected. Ad-ditional info has details about which port and state.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4265</td><td>Ethernet Redun-dancy Error</td><td>Primary or backup physical path is missing.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-386"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x8100</td><td>4266</td><td>X1 Cable Redun-dancy</td><td>Indicates that physical path from X1 interface to the controller is missing or wrongly configured.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4267</td><td>X2 Cable Redun-dancy</td><td>Indicates that physical path from X2 interface to the controller is missing or wrongly configured.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4268</td><td>Field-busS-tartUp</td><td>Internal occurrence to mask away TopologyMis-match occurrence during startup</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4269</td><td>Network Time Protocol</td><td>Information of Network Time Protocol server. See detailed info.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4280</td><td>Con-troller Not in Run</td><td>Controller not in RUN state.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4281</td><td>Interface Config-uration Change</td><td>Interface configuration for an ethernet port has changed. See detailed info.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>5162</td><td>Alter-native Control Place due to Fieldbus Timeout</td><td>Fieldbus process data timeout caused a change to the alternative control place.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4270</td><td>No Mod-bus TCP Connec-tion</td><td>No Modbus TCP communication is currently estab-lished. This happens before the first connection is es-tablished, or if all connections have stopped (grace-fully or disruptively).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4271</td><td>No PROFINE T Con-nection</td><td>No PROFINET I/O communication is currently estab-lished. This happens before the first connection is es-tablished, or if all connections have stopped (grace-fully or disruptively ).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4272</td><td>No Eth-erNet/IP Connec-tion</td><td>No EtherNet/IP communication is currently estab-lished. This happens before the first connection is es-tablished, or if all connections have stopped (grace-fully or disruptively).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-387"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x81FD</td><td>4273</td><td>No Ether-CAT Connec-tion</td><td>No EtherCAT communication is currently estab-lished. This happens during start-up before the first connection is established, or if all connections has stopped (gracefully or disruptively).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4282</td><td>No Mod-bus RTU Connec-tion</td><td>No Modbus RTU communication is currently estab-lished. This event occurs during start-up until the first connection is established, or if all connections have stopped (gracefully or disruptively).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4284</td><td>NoBac-netMst-pCon-nection</td><td>No BACnet MS/TP communication is currently estab-lished. Will happen during startup until first connec-tion is established. Or if all connections has stopped.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4274</td><td>Loss of Modbus TCP I/O</td><td>One or more of the Fieldbus I/O connections has failed. This can happen when an established Field-bus I/O Connection is disrupted by for example a ca-ble break, or a power cut of the PLC or other infra-structure components.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4275</td><td>Loss of PROFINE T I/O</td><td>One or more of the Fieldbus I/O connections have failed. This can happen when an established Field-bus I/O connection is disrupted by for example a ca-ble break, or a power cut of the PLC or other infra-structure components.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4276</td><td>Loss of EtherNet /IP I/O</td><td>One or more of the Fieldbus I/O connections have failed. This can happen when an established Field-bus I/O Connection is disrupted by for example a ca-ble break, or a power cut of the PLC or other infra-structure components.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4277</td><td>Loss of Ether-CAT Connec-tion</td><td>One or more of the fieldbus I/O connections has failed. This can happen when an established fieldbus I/O connection is disrupted by for example a cable break, or a power cut of the PLC or other infrastruc-ture components.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4283</td><td>Loss of Mod-bus RTU Connec-tion</td><td>One or more of the fieldbus I/O connections has failed. This can happen when an established fieldbus I/O connection is disrupted by for example a cable break or a power cut of the PLC or other infrastruc-ture components.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4285</td><td>Bacnet-Con-nection-Timeout</td><td>Drive is not receiving any read/write request from the client within BacnetConnTimeoutValue</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-388"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x81FF</td><td>4278</td><td>Primary Process Data Timeout</td><td>The fieldbus I/O data has not been updating any of the process data monitored by the primary process data monitor (Watchdog1). This can happen when the fieldbus has lost control or the current trans-ferred I/O data is not valid.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x81FF</td><td>4279</td><td>Se-condary Process Data Timeout</td><td>The fieldbus I/O Data has not been updating any<br>of the process data monitored by the secondary process data monitor (Watchdog2). This can hap-pen when the fieldbus has lost control or the current transferred I/O data is not valid.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8331</td><td>5171</td><td>Torque Limit</td><td>The drive has reached the torque limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x8331</td><td>5172</td><td>Torque Limit Re-genera-tive</td><td>The drive has reached the regenerative torque limit.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x8400</td><td>5210</td><td>Below Min. Speed</td><td>The Speed Monitor has detected that the speed is below the configured minimum speed.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8400</td><td>5211</td><td>Below Min. Speed</td><td>The Speed Monitor has detected that the speed is below the configured minimum speed.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8400</td><td>5290</td><td>Speed Too High</td><td>The speed monitor has detected that the speed is above the configured maximum.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8400</td><td>5291</td><td>Speed Too High</td><td>The speed monitor has detected that the speed is above the configured maximum.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8400</td><td>5292</td><td>Start Be-low Min. Speed</td><td>The start took too long. The speed has not reached the minimum speed within the time frame config-ured.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8611</td><td>4192</td><td>Position Follow-ing Error</td><td>The actual position is outside the allowed range of the position error window around a position de-mand value for longer than the position error delay.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8612</td><td>4193</td><td>Positive Position Limit</td><td>Motor position is outside the allowed positive range (PositionMax).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4194</td><td>Position Com-mand Rejected</td><td>Position command was rejected because of position software end limit.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-389"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0x8612</td><td>4195</td><td>Positive Hard-ware End Limit</td><td>The positioning controller detected that the drive is exceeding the positive hardware end limits.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4196</td><td>Negative Position Limit</td><td>Motor position is outside the allowed negative range (PositionMin).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4197</td><td>Negative Hard-ware End Limit</td><td>The positioning controller detected that the drive is exceeding the negative hardware end Limits.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4198</td><td>ZeroPuls eError</td><td>Homing on the zero pulse is not possible with the selected feedback type.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8615</td><td>4385</td><td>Audit-LogS-topped</td><td>This shows that drive is not able to send the Audit logs</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x9080</td><td>5230</td><td>Lost Load De-tected</td><td>Drive is not detecting any load on the motor shaft.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xF004</td><td>5270</td><td>Inertia Estima-tion Ac-tive</td><td>The drive is ready for performing the Inertia Estima-tion. A start command is required.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xF004</td><td>5271</td><td>Iner-<br>tia Esti-mation Failed</td><td>The Inertia Estimation failed.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0xF004</td><td>5272</td><td>Inertia Estima-tion Suc-cessful</td><td>Inertia Estimation was performed successfully.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF01</td><td>5123</td><td>External Interlock 1</td><td>The external signal as configured with parameters 5.2.2.* caused interlock 1. Check the external equip-ment.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0xFF01</td><td>5124</td><td>External Interlock 2</td><td>The external signal as configured with parameters 5.2.2.* caused interlock 2. Check the external equip-ment.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-390"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0xFF02</td><td>5701</td><td>Pre-ventive Mainte-nance 1</td><td>Preventive Maintenance Service Request 1.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5702</td><td>Pre-ventive Mainte-nance 2</td><td>Preventive Maintenance Service Request 2.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5703</td><td>Pre-ventive Mainte-nance 3</td><td>Preventive Maintenance Service Request 3.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5704</td><td>Pre-ventive Mainte-nance 4</td><td>Preventive Maintenance Service Request 4.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5705</td><td>Pre-ventive Mainte-nance 5</td><td>Preventive Maintenance Service Request 5.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5706</td><td>Pre-ventive Mainte-nance 6</td><td>Preventive Maintenance Service Request 6.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5707</td><td>Pre-ventive Mainte-nance 7</td><td>Preventive Maintenance Service Request 7.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5708</td><td>Pre-ventive Mainte-nance 8</td><td>Preventive Maintenance Service Request 8.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5709</td><td>Pre-ventive Mainte-nance 9</td><td>Preventive Maintenance Service Request 9.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5710</td><td>Pre-ventive Mainte-nance 10</td><td>Preventive Maintenance Service Request 10.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5901</td><td>Logic In-put Error</td><td>Configured input function reports an error.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-391"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group Num-ber (Hex)</strong></th><th><strong>Number (Deci-mal)</strong></th><th><strong>Display Name</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type of Event</strong></th><th colspan="2"><strong>Inverter and Brake Chopper Action</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Inverter</strong></td><td><strong>Brake</strong></td></tr>
<tr><td>0xFF06</td><td>5902</td><td>Logic Output Error</td><td>Configured output function reports an error.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5903</td><td>Logic Block Config-uration Error</td><td>Logic block configuration is incorrect.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5904</td><td>Logic State Er-ror</td><td>Logic state handling reports an error.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-392"></span>
