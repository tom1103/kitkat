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

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter a**<br>**Chopper**|**nd Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x0000|5159|Valve<br>Fault De-<br>tected|A valve fault has been detected. The setpoint and<br>feedback signals indicate the valve is not responding<br>correctly.||||||
|0x20FF|4372|Short<br>term<br>current<br>injection|Short Term Current Injection has started. The Grid<br>Converter might trip if the time limit is exceeded.|X|X||C||

<span id="page-366"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x2110|4379|CM Cur-<br>rent<br>High|An excessive common mode current is detected in<br>the LCL-filter.|X|X||C||
|0x2110|4701|Input<br>Current<br>High 1|The input current of the drive has exceeded its nor-<br>mal range.|X|X||C||
|0x2212|4374|DC-link<br>Reso-<br>nance|A resonance on the DC link with excessive RMS cur-<br>rent values is detected.|X|X||C||
|0x2221|4384|Thermal<br>Over-<br>load<br>Rectifier|The rectifier is thermally overloaded. Mission profile<br>is too demanding.|X|X||C||
|0x2222|4373|DC-link<br>Overcur-<br>rent|An overcurrent on the main DC-link capacitors is de-<br>tected.|X|X||C||
|0x2310|5170|Current<br>Limit|The drive has reached the current limit.||X||C||
|0x2311|4097|Inverter<br>Over-<br>load|Thermal overload is detected in the inverter of the<br>drive. Reduce the output load.|X|X||C||
|0x2311|4367|Demag-<br>netiza-<br>tion Pro-<br>tection<br>PM Mo-<br>tor|The motor current is higher than the set threshold<br>for the demagnetization protection.|X|X||C||
|0x2311|4368|Output<br>Current<br>High 0|The output current of the drive has exceeded its nor-<br>mal range at low speed. Shock load or too fast accel-<br>eration with high-inertia loads can cause this fault.<br>Check that the motor size matches the drive and the<br>motor data is correct. Check that the motor shaft can<br>be turned.|X|X||C||
|0x2311|4369|Output<br>Current<br>High 1|The output current of the drive has exceeded its nor-<br>mal range. Shock load or too fast acceleration with<br>high-inertia loads can cause this fault. Check that the<br>motor size matches the drive and the motor data is<br>correct. Check that the motor shaft can be turned.|X|X||C||
|0x2311|4375|Exces-<br>sive Cur-<br>rent<br>Limiting|The output current of the drive has exceeded the<br>current limit multiple times. Check that the motor<br>size matches the drive and the motor data is correct.<br>Check that the motor shaft can be turned.|X|X||C||

<span id="page-367"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x2311|4377|Smart<br>Derating<br>Fault|A Smart Derating fault is detected. The load is too<br>demanding for the current derating level. Lower the<br>switching frequency if possible.|X|X||C||
|0x2311|4380|Current<br>Limit<br>Setting<br>Fault|The actual current limit setting is too high relative<br>to the selected constant control frequency level. Re-<br>duce the control frequency setting or reduce the<br>current limit setting.||X||C|C|
|0x2330|4352|Ground<br>Fault 0|A high-impedance ground fault is detected on the<br>output. Check the insulation of motor cable and mo-<br>tor.|X|X||C||
|0x2330|4353|Ground<br>Fault 1|A high-impedance ground fault is detected on the<br>output. Check the insulation of motor cable and mo-<br>tor.|X|X||C||
|0x2330|4354|Ground<br>Fault 2|A low-impedance ground fault is detected on the<br>output. Check the insulation of motor cable and mo-<br>tor.|X||X|C||
|0x2330|4355|Ground<br>Fault 21|A high or low-impedance ground fault is detected<br>on the output. Check the insulation of motor cable<br>and motor.|X||X|C||
|0x2330|4732|Iearth2S<br>d|Low-impedance earth fault.|X|X||C|C|
|0x2340|4356|Inverter<br>Short<br>Circuit|A short circuit at the inverter output is detected.<br>Check the motor and motor cable.|X||X|C||
|0x2340|4370|Output<br>Current<br>High 2|A critical output overcurrent is detected. Check for<br>short circuits on the output.|X||X|C||
|0x2340|4649|Desat<br>Gate Dri-<br>ver|The gate driver has detected a desaturation condi-<br>tion.|||X|C|C|
|0x2340|4731|Imax2Ga<br>teDriver|Inverter output fast overcurrent.||X||C|C|
|0x23FE|4371|Current<br>Imbal-<br>ance|A current imbalance between paralleled power units<br>is detected.|X|||||
|0x23FF|4175|Motor<br>Discon-<br>nected|The motor is disconnected.|X|X||C||
|0x23FF|4176|Missing<br>Motor<br>Phase|A missing motor phase is detected. Check motor,<br>motor cables, and connections.|X|X||C||

<span id="page-368"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter a**<br>**Chopper**|**nd Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x3110|4162|Grid<br>Voltage<br>Spikes|Excessive spikes on the grid voltage have been de-<br>tected.|X|X||C||
|0x3110|4164|Grid<br>Voltage<br>High|Grid voltage exceeded the high voltage limit. The<br>limit depends on the voltage class configured in pa-<br>rameter "2.2.1.1 Unit Voltage Class".|X|X||C|C|
|0x3120|4165|Grid<br>Voltage<br>Low|Grid voltage dropped below the low voltage limit.<br>The limit depends on the voltage class configured in<br>parameter "2.2.1.1 Unit Voltage Class".|X|X||C||
|0x3120|4714|Grid<br>Voltage<br>Tran-<br>sient|A grid voltage transient is detected that the drive<br>cannot continue to run through.|X|X||C||
|0x3130|4160|Miss-<br>ing Grid<br>Phase|A missing phase is detected on the grid side. Check<br>the grid supply, cables, connections, and fuses.|X|X||C||
|0x3130|4163|Grid Im-<br>balance|A large imbalance of the grid voltages is detected.<br>Check for uneven loads on the grid.|X|X||C||
|0x3140|4161|Grid Fre-<br>quency<br>Out of<br>Range|Grid frequency is outside of the operating range.|X|X||C||
|0x3140|4166|Grid<br>Synchro-<br>nization<br>Error|The converter is unable to maintain the synchro-<br>nization to the grid voltage. This error is only applic-<br>able if the converter is in one of the grid following<br>modes.|X|X||C||
|0x3140|4716|Grid<br>Synchro-<br>nization<br>Error|The converter is unable to maintain the synchroniza-<br>tion to the grid voltage. Grid frequency out of range<br>can also trigger this fault.|X|X||C||
|0x3211|4144|DC-link<br>Voltage<br>High 2|The voltage of the DC link is above the normal oper-<br>ating range and has reached a critical level. Can be<br>caused by too fast motor braking or grid transients.<br>Increase deceleration time, enable the overvoltage<br>controller, use AC brake, or use a brake resistor while<br>braking.|X|X||C|C|
|0x3211|4710|DC-link<br>Voltage<br>High<br>AFE|The voltage of the DC link, measured by the AFE, is<br>above the normal operating range and has reached<br>a critical level.|X|X||C|C|

<span id="page-369"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x3211|4726|Grid<br>Distur-<br>bance<br>De-<br>tected|AFE DC-link destruction protection is active due to<br>the detection of grid disturbance when the drive is<br>at coast. AFE is forced to run to prevent excessive<br>boosting of DC-link voltage.|X|||||
|0x3212|4145|DC-link<br>Voltage<br>High 1|The voltage of the DC link is above the normal oper-<br>ating range. Can be caused by too fast motor brak-<br>ing or grid transients. Increase deceleration time, en-<br>able the overvoltage controller, use AC brake, or use<br>a brake resistor while braking.|X|X||C||
|0x3221|4146|DC-link<br>Voltage<br>Low|The DC-link voltage is below the normal operat-<br>ing range. Try to enable undervoltage protection to<br>keep the drive running as long as possible.|X|X||C|C|
|0x32FF|4147|DC-link<br>Voltage<br>Ripple|Excessive voltage ripple is detected on the main DC-<br>link capacitors. This can be caused by an imbalance<br>of the grid. Reduce the output power.|X|X||C||
|0x32FF|4148|DC-link<br>Imbal-<br>ance|An imbalance across the DC-link capacitors is de-<br>tected. The imbalance can be caused by a compo-<br>nent fault of the DC link. If the fault remains after re-<br>setting the drive, service is required.|X|X||C||
|0x4110|4099|Ambient<br>Temp.<br>High|The ambient temperature is too high. Check the<br>temperature and cooling conditions. Lower the tem-<br>perature or improve the cooling conditions.|X|||||
|0x4210|4107|Brake<br>Chopper<br>Temp.<br>Limit|The temperatute of the brake chopper heat sink is<br>at the upper limit of the normal temperature range.<br>Check cooling and heat sink conditions. Reduce the<br>generated regenerative power.|X|||||
|0x4210|4108|Brake<br>Chopper<br>Temp.<br>High 1|The temperature of the brake chopper heat sink<br>has exceeded the normal temperature range. Check<br>cooling and heat sink conditions. Reduce the gener-<br>ated regenerative power.|X|X||C|C|
|0x4210|4109|Brake<br>Chopper<br>Temp.<br>High 2|The temperature of the brake chopper heat sink<br>has reached a critical level. Check cooling and heat<br>sink conditions. Reduce the generated regenerative<br>power.|X|X||C|C|
|0x4220|4106|Brake<br>Chopper<br>Temp.<br>Low|The temperature of the brake chopper heat sink is<br>too low. Check the ambient temperature. Increase<br>the ambient temperature or consider an external<br>heater to increase the temperature around the drive.|X|X||C|C|
|0x4280|5132|Temp.<br>Protec-<br>tion 1|Temperature protection 1 is triggered. The tempera-<br>ture has exceeded the configured value.|X|X||RC||

<span id="page-370"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x4280|5133|Temp.<br>Protec-<br>tion 2|Temperature protection 2 is triggered. The tempera-<br>ture has exceeded the configured value.|X|X||RC||
|0x4280|5134|Temp.<br>Protec-<br>tion 3|Temperature protection 3 is triggered. The tempera-<br>ture has exceeded the configured value.|X|X||RC||
|0x4280|5135|Temp.<br>Protec-<br>tion 4|Temperature protection 4 is triggered. The tempera-<br>ture has exceeded the configured value.|X|X||RC||
|0x4280|5136|Temp.<br>Protec-<br>tion 5|Temperature protection 5 is triggered. The tempera-<br>ture has exceeded the configured value.|X|X||RC||
|0x4280|5137|Temp.<br>Protec-<br>tion 6|Temperature protection 6 is triggered. The tempera-<br>ture has exceeded the configured value.|X|X||RC||
|0x4280|5158|Motor<br>Temper-<br>ature|The analog temperature sensor has exceeded the<br>configured value.|X|X||RC|C|
|0x4281|5157|Motor<br>Thermis-<br>tor|The motor thermistor is too hot.||X||C||
|0x42FE|4136|Tmax1Lc<br>l|LCL temperature above normal operating range.|X|X||RC||
|0x42FF|4200|Power<br>Option<br>Temp.<br>High 1|The temperature of a power option has exceeded<br>the normal temperature range. Check the cooling<br>conditions. Reduce the load or the ambient temper-<br>ature.|X|X||RC|C|
|0x42FF|4201|Power<br>Option<br>Temp.<br>High 2|The temperature of a power option has reached a<br>critical level. Check the cooling conditions. Reduce<br>the load or the ambient temperature.|X|X||RC|C|
|0x42FF|4202|Power<br>Option<br>Temp.<br>Low|The temperature of a power option component is to<br>low. Check the ambient temperature. Increase the<br>ambient temperature or consider an external heater<br>to increase the temperature around the power op-<br>tion.|X|X||RC|C|
|0x42FF|4203|Power<br>Option<br>Temp.<br>Limit|The temperature of a power option component is<br>at the upper limit of the normal temperature. Check<br>the cooling conditions. Reduce the load or the ambi-<br>ent temperature.|X|||||

<span id="page-371"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x42FF|4204|Power<br>Option<br>Temp.<br>Imbal. 1|The thermal imbalance between the power option<br>components exceeds the normal operating range.|X|X||RC|C|
|0x42FF|4205|Power<br>Option<br>Temp.<br>Imbal. 2|An excessive thermal imbalance between power op-<br>tion components is detected.|X|X||RC|C|
|0x42FF|4206|Power<br>Option<br>Temp.<br>Imbal.<br>Limit|The thermal imbalance between the power option<br>components is at the upper limit of the normal oper-<br>ating range.|X|||||
|0x4310|4103|Inverter<br>Temp.<br>Limit|The temperature of the inverter heat sink is at the<br>upper limit of the normal temperature range. Check<br>cooling and heat sink conditions. Reduce the output<br>current or ambient temperature. The drive may der-<br>ate if the temperature is not lowered.|X|||||
|0x4310|4104|Inverter<br>Temp.<br>High 1|The temperature of the inverter heat sink has ex-<br>ceeded the normal temperature level. Check cooling<br>and heat sink conditions. Reduce the output current<br>or ambient temperature.|X|X||C|C|
|0x4310|4105|Inverter<br>Temp.<br>High 2|The temperature of the inverter heat sink has<br>reached a critical level. Check cooling and heat sink<br>conditions. Reduce the output current to avoid a<br>protected fault.|X|X||C|C|
|0x4310|4110|IGBT<br>Temp.<br>High|An inverter IGBT overtemperature is detected. Re-<br>duce the ambient temperature, the output current<br>and/or the switching frequency. Check the cooling<br>and the condition of the heat sink.||X||C|C|
|0x4310|4113|Rectifier<br>Temp.<br>Limit|The temperature of the rectifier heat sink is at the<br>upper limit of the normal temperature range. Check<br>cooling and heat sink conditions. Reduce the output<br>power (torque, speed) or the ambient temperature.|X|||||
|0x4310|4114|Rectifier<br>Temp.<br>High 1|The temperature of the rectifier heat sink has ex-<br>ceeded the normal temperature range. Check cool-<br>ing and heat sink conditions. Reduce the output<br>power (torque, speed) or the ambient temperature.|X|X||C|C|
|0x4310|4115|Rectifier<br>Temp.<br>High 2|The temperature of the rectifier heat sink has<br>reached a critical level. Check cooling and heat<br>sink conditions. Reduce the output power (torque,<br>speed) or the ambient temperature.|X|X||C|C|

<span id="page-372"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x4310|4117|Power<br>Unit<br>Temp.<br>Limit|The internal air temperature of the drive is at the up-<br>per limit of the normal temperature range. Check<br>cooling and heat sink conditions. Reduce the output<br>power (torque, speed) or the ambient temperature.|X|||||
|0x4310|4118|Power<br>Unit<br>Temp.<br>High 1|The internal air temperature of the drive has ex-<br>ceeded its normal temperature range. Check cooling<br>and heat sink conditions. Reduce the output power<br>(torque, speed) or the ambient temperature.|X|X||C|C|
|0x4310|4119|Power<br>Unit<br>Temp.<br>High 2|The internal air temperature of the drive has reached<br>a critical value. Check cooling and heat sink condi-<br>tions. Reduce the output power (torque, speed) or<br>the ambient temperature.|X|X||C|C|
|0x4310|4125|IGBT<br>Temp.<br>High|An inverter IGBT temperature has reached a critical<br>value. Reduce the output current of the drive if pos-<br>sible to avoid a protected fault.||X||C|C|
|0x4320|4102|Heat<br>Sink<br>Temper-<br>ature<br>Low|Heat sink temperature is below normal operating<br>range. Check the ambient temperature. Increase the<br>ambient temperature or consider an external heater<br>to increase the temperature around the product.|X|X||C|C|
|0x4320|4112|Rectifier<br>Temp.<br>Low|The temperature of the rectifier heat sink is too low.<br>Check the ambient temperature. Increase the ambi-<br>ent temperature or consider an external heater to in-<br>crease the temperature around the drive.|X|X||C|C|
|0x4320|4116|Power<br>Unit<br>Temp.<br>Low|The internal air temperature of the drive is below the<br>normal operating range. The drive is operated at a<br>too low ambient temperature. Consider an external<br>heater to avoid this warning or fault.|X|X||C|C|
|0x4380|5240|Cooling<br>Monitor|The cooling signal is missing.|X|X||C|C|
|0x43FE|4120|Control<br>Board<br>Temp.<br>Low|The temperature of the control board is below the<br>normal temperature range. The drive is operated at<br>a too low ambient temperature. Check the ambient<br>temperature. Increase the ambient temperature or<br>consider an external heater to increase the tempera-<br>ture at the drive.|X|X||C|C|
|0x43FE|4121|Control<br>Board<br>Temp.<br>Limit|The temperature of the control board is at the upper<br>limit of the normal temperature range. Check cool-<br>ing conditions and load of the control board. Reduce<br>the load on the control board or the ambient tem-<br>perature.|X|||||

<span id="page-373"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x43FE|4122|Control<br>Board<br>Temp.<br>High 1|The temperature of the control board has exceeded<br>its normal temperature range. Check cooling condi-<br>tions and load of the control board. Reduce the load<br>on the control board or the ambient temperature.|X|X||C|C|
|0x43FE|4123|Control<br>Board<br>Temp.<br>High 2|The temperature of the control board has reached<br>a critical level. Check cooling conditions and load of<br>the control board. Reduce the load on the control<br>board or the ambient temperature.|X|X||C|C|
|0x43FF|4124|Brake<br>Chop-<br>per Tem-<br>perature<br>Imbal-<br>ance|There is a temperature imbalance between 1 or<br>more brake chopper IGBTs.|X|||||
|0x43FF|4126|IGBT<br>Temper-<br>ature<br>Imbal-<br>ance|There is a temperature imbalance between 1 or<br>more IGBTs.|X|||||
|0x43FF|4127|IGBT<br>Temper-<br>ature<br>Imbal-<br>ance|An excessive thermal imbalance between the IGBT<br>modules is detected. Check the condition of IGBT<br>modules their connections the cooling and the dri-<br>ver boards.|X|||||
|0x43FF|4131|Temper-<br>ature<br>Imbal-<br>ance<br>Brake<br>IGBT|There is a temperature imbalance between 1 or<br>more brake chopper IGBTs.|X|X||C|C|
|0x43FF|4132|IGBT<br>temper-<br>ature<br>delta|There is a temperature imbalance between 1 or<br>more IGBTs.|X|X||C|C|
|0x43FF|4840|Rectifier<br>Temp.<br>Maxi-<br>mum<br>Imbal-<br>ance|There is an imbalance between one or more of the<br>rectifier power module temperatures.|X|X||C|C|

<span id="page-374"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x43FF|4841|Rectifier<br>Temp.<br>Imbal-<br>ance|There is an imbalance between one or more of the<br>rectifier power module temperatures.|X|||||
|0x4480|5400|AHF<br>High<br>Temp.<br>Derate|A too high temperature is detected in the connected<br>AHF (Advanced Harmonic Filter). Output is derated<br>to 50%.||X||||
|0x4480|5401|AHF<br>High<br>Temp.<br>Stop|A too high temperature is detected in the connected<br>AHF (Advanced Harmonic Filter). Operation of the<br>drive is stopped.||X||RC||
|0x5100|4208|Service<br>Mode<br>Exit|The drive has left service mode. A power cycle is re-<br>quired to reset the drive.|||X|C|C|
|0x5100|4641|24V<br>Backup<br>Mode|The drive is in 24V backup mode. The control section<br>(including parameter configurations) and installed<br>options are kept operational.|X|||||
|0x5100|4803|Service<br>Mode<br>Active|Drive is in service mode.|X|||||
|0x5112|4640|24V Sup-<br>ply Fault|The 24V supply is outside its normal operating<br>range.|||X|C|C|
|0x5114|4642|3.3V<br>Supply<br>Low|The voltage of the internal 3.3V supply is below its<br>normal operating range.||X||C|C|
|0x5118|4643|28V Sup-<br>ply Low|The voltage of the internal 28V supply is below its<br>normal operating range.||X||C|C|
|0x51FE|4644|Gate<br>Driver<br>Voltage<br>Fault|The gate driver supply voltage is outside its normal<br>operating range.|||X|C|C|
|0x51FE|4653|Gate Dri-<br>ver Fault|A gate driver fault is detected or a link to the gate<br>driver is broken.||X||C|C|
|0x51FF|4645|Power<br>Board<br>Supply<br>Fault|A power supply fault on the power board is de-<br>tected.|||X|C|C|
|0x51FF|4646|Power<br>Supply<br>Voltage|A power supply voltage is outside its normal operat-<br>ing range.|||X|C|C|

<span id="page-375"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x5210|4378|Current<br>Sensor<br>Fault|A defective current sensor or an error in the calibra-<br>tion of the current sensors is detected.||X||C|C|
|0x5400|5173|Power<br>Limit Re-<br>genera-<br>tive|The drive has reached the regenerative power limit.||X||C||
|0x5400|5174|Power<br>Limit|The drive has reached the power limit.||X||C||
|0x5480|4152|Shoot<br>Through<br>Fault In<br>Afe|Converter shoot through detected.||X||C||
|0x54FD|4647|Function<br>Disabled|The protection logic keeps the trip active until the<br>configuration of the power unit protection levels is<br>ready.||X||C|C|
|0x54FE|4628|STO Ac-<br>tivated|The Safe Torque-Off (STO) is activated and an unin-<br>tended restart is prevented until the STO-request is<br>reset.|X|||C||
|0x54FE|4629|STO<br>Fault Ch.<br>A|The Safe Torque-Off (STO) is activated due to a dis-<br>crepancy fault: Channel A is not activated, while<br>channel B is activated.||X||C|C|
|0x54FE|4630|STO<br>Fault Ch.<br>B|The Safe Torque-Off (STO) is activated due to a dis-<br>crepancy fault: Channel B is not activated, while<br>channel A is activated.||X||C|C|
|0x54FF|4149|DC-link<br>Short<br>Circuit|An internal short circuit is detected in the DC link.<br>Service is required.|||X|C|C|
|0x54FF|4150|DC Ca-<br>pacitor<br>Short<br>Circuit|A short circuit in a DC-link capacitor is detected. Ser-<br>vice is required.||X||C|C|
|0x54FF|4151|DC-link<br>Short<br>Circuit 2|A short circuit in the DC-link capacitor is detected.<br>Service is required.|X||X|C||
|0x5530|4790|Control<br>Data Er-<br>ror|A data error is detected in the control data database<br>EEPROM.|X|||||
|0x5530|4791|Invalid<br>PUD|A data error is detected in the power unit database<br>EEPROM.||X||C||

<span id="page-376"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x6100|4134|System<br>Time Ad-<br>just|System time is adjusted.|X|||||
|0x6100|4135|Real<br>Time<br>Clock<br>Hard-<br>ware Er-<br>ror|A hardware error is detected in the real time clock.|X|||||
|0x6100|4304|License<br>Missing|A required license is missing.|X|||||
|0x6100|4349|Authen-<br>ticity Er-<br>ror|Files authenticity verification error occurred.||X||RC|C|
|0x6100|4351|System<br>Fault|A system fault is detected. See additional informa-<br>tion for details.||X||C|C|
|0x6100|4357|Firmwar<br>e Crash|A firmware crash occurred and detailed information<br>is provided.||X||C|C|
|0x6100|4567|Restore<br>Status|Provides information about the restore operation of<br>a setting.|X|||||
|0x6100|4568|Auto-<br>matic<br>Reset|All event conditions have cleared, and the triggered<br>events are automatically reset.|X|||||
|0x6100|4816|PLC Task<br>Overrun|The high CPU load is inhibiting normal operation of<br>the application (PLC task overrun).|X|||||
|0x6100|4817|PLC Run-<br>time Er-<br>ror|The PLC runtime has stopped responding. The appli-<br>cation is halted.||X||C|C|
|0x6100|4832|NodeDis-<br>covery|Node discovery and configuration in progress. Mod-<br>ulation is inhibited.|X|||RC|C|
|0x6100|4833|Node<br>Commis-<br>sioning|Nodes are being commissioned.|X|||C|C|
|0x6100|4834|Node<br>Missing|A previously commissioned node is no longer avail-<br>able. The drive is waiting for the node to be avail-<br>able. If the node has been removed, recommission<br>the drive.|X|||||
|0x6100|4851|Restart<br>Re-<br>quired|A configuration change requires a soft-cycle or<br>power-cycle to take effect. Modulation is inhibited.|X|||C|C|

<span id="page-377"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x6100|4853|Star-<br>tupOc-<br>currence|This occurrence masks over various occurrences that<br>might be active during startup, that we dont want to<br>show the end user|X|||||
|0x6100|4854|ResetBy-<br>Demand|Drive reset is requested by user, and will be per-<br>formed shortly|X|||C||
|0x6100|4855|Internal<br>Fault|An internal fault is detected. Cycle power, check the<br>wiring if applicable, contact the service provider if<br>the fault persists. Note the event number for further<br>troubleshooting directions.||X||RC|C|
|0x6100|4856|Internal<br>Fault|An internal fault is detected (connection from con-<br>troller). Cycle power, check the internal wiring, con-<br>tact the service provider if the fault persists. Note the<br>event number for further troubleshooting directions.||X||C|C|
|0x6100|4857|Software<br>Update|The drive is currently performing an update of the<br>software.|X|||||
|0x6180|5260|Event<br>Simula-<br>tion|The event with the number 5260 is simulated.|X|X||C|C|
|0x6180|5264|Event<br>Simula-<br>tion SS2<br>Inst 1|Event simulation SS2 Instance 1.|X|||C|C|
|0x6180|5265|Event<br>Simula-<br>tion SS2<br>Inst 2|Event simulation SS2 Instance 2.|X|||C|C|
|0x6181|4980|Invalid<br>Digital<br>Input<br>Selec-<br>tion|The selected slot and/or terminal is not valid.|X|||||
|0x6181|4981|Invalid<br>Digital<br>Output<br>Selec-<br>tion|The selected slot and/or terminal is not valid.|X|||||
|0x6181|4982|Invalid<br>Analog<br>Input<br>Selec-<br>tion|The selected slot and/or terminal is not valid.|X|||||

<span id="page-378"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x6181|4983|Invalid<br>Analog<br>Output<br>Selec-<br>tion|The selected slot and/or terminal is not valid.|X|||||
|0x6181|4984|Digital<br>Output<br>Occu-<br>pied|A digital output is in use by another function or<br>fieldbus. If a fieldbus has taken control of a terminal,<br>it has priority over parameter selection.|X|||||
|0x6181|4985|Analog<br>Output<br>Occu-<br>pied|An analog output is in use by another function or<br>fieldbus. If a fieldbus has taken control of a terminal,<br>it has priority over parameter selection.|X|||||
|0x6181|4986|Digital<br>Input<br>Missing|The slot and terminal selected by the input are valid,<br>but the value for the terminal is not yet available.|X|||||
|0x6181|4987|Digital<br>Output<br>Missing|The slot and terminal selected by the input are valid,<br>but the terminal is not yet being controlled.|X|||||
|0x6181|4988|Analog<br>Input<br>Missing|The slot and terminal selected by the input are valid,<br>but the value for the terminal is not yet available.|X|||||
|0x6181|4989|Analog<br>Output<br>Missing|The slot and terminal selected by the input are valid,<br>but the terminal is not yet being controlled.|X|||||
|0x6181|4990|Digital<br>Input<br>Stopped|The slot and terminal selected by the input are valid<br>and the value for the terminal has previously been<br>received, but the terminal value is no longer being<br>reported. The value is frozen at the last known mea-<br>surement.|X|||||
|0x6181|4991|Digital<br>Output<br>Stopped|The slot and terminal selected by the output are<br>valid, and the terminal was previously functioning,<br>but control has been lost.|X|||||
|0x6181|4992|Analog<br>Input<br>Stopped|The slot and terminal selected by the input are valid<br>and the value for the terminal has previously been<br>received, but the terminal value is no longer being<br>reported. The value is frozen at the last known mea-<br>surement.|X|||||
|0x6181|4993|Analog<br>Output<br>Stopped|The slot and terminal selected by the output are<br>valid, and the terminal was previously functioning,<br>but control has been lost.|X|||||

<span id="page-379"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x6181|4994|Invalid<br>Temper-<br>ature<br>Input<br>Selec-<br>tion|The selected slot and/or terminal is not valid.|X|||||
|0x6181|4995|Temper-<br>ature<br>Input<br>Missing|The slot and terminal selected by the input are valid,<br>but the value for the terminal is not yet available.|X|||||
|0x6181|4996|Temper-<br>ature<br>Input<br>Stopped|The slot and terminal selected by the input are valid<br>and the value for the terminal has previously been<br>received, but the terminal value is no longer being<br>reported. The value is frozen at the last known mea-<br>surement.|X|||||
|0x61F7|4800|Low<br>Storage<br>Space|The available storage space for the file system is low.|X|||||
|0x61F7|4801|Data<br>Logger<br>Storage|Volume restriction limits are preventing additional<br>data logger capture files from being stored.|X|||||
|0x61F7|4802|Event<br>Logger<br>Storage|Volume restriction limits are preventing additional<br>event log capture files from being stored.|X|||||
|0x61FB|4600|Option<br>Commu-<br>nication<br>Fault|A fault in the communication with an option is de-<br>tected. Cycle power, check that the option is prop-<br>erly installed, contact the Danfoss supplier or the<br>service department if the fault persists. Note the<br>event number for further troubleshooting directions.||X||RC|C|
|0x61FB|4601|Internal<br>Commu-<br>nication<br>Fault|An internal communication fault is detected. Cycle<br>power, check the wiring if applicable, contact the<br>service provider if the fault persists. Note the event<br>number for further troubleshooting directions.||X||RC|C|
|0x61FB|4602|Option<br>Commu-<br>nication<br>Fault|A fault in the communication with an option is de-<br>tected. Cycle power, check that the option is prop-<br>erly installed, contact the Danfoss supplier or the<br>service department if the fault persists. Note the<br>event number for further troubleshooting directions.||X||C|C|
|0x61FB|4607|Internal<br>Commu-<br>nication<br>Fault|An internal communication fault is detected. Cy-<br>cle power, check the wiring if applicable, contact<br>the Danfoss supplier or the service department if<br>the fault persists. Note the event number for further<br>troubleshooting directions.||X||C|C|

<span id="page-380"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x61FB|4631|Internal<br>Commu-<br>nication<br>Fault|An internal communication fault is detected. Cy-<br>cle power, check the wiring if applicable, contact<br>the Danfoss supplier or the service department if<br>the fault persists. Note the event number for further<br>troubleshooting directions.||X||RC|C|
|0x61FB|4632|Internal<br>Commu-<br>nication<br>Fault|An internal communication fault is detected. Cycle<br>power, check the wiring if applicable, contact the<br>service provider if the fault persists. Note the event<br>number for further troubleshooting directions.|X|||||
|0x61FB|4654|Control<br>Node<br>Discon-<br>nected|Internal communication route to one or more con-<br>trol nodes is disconnected.|X|||||
|0x61FC|4605|Internal<br>Commu-<br>nication<br>Fault|An internal communication fault is detected. Cycle<br>power, check the wiring if applicable, contact the<br>service provider if the fault persists. Note the event<br>number for further troubleshooting directions.||X||C|C|
|0x61FC|4606|Internal<br>Commu-<br>nication<br>Fault|An internal communication fault is detected. Cy-<br>cle power, check the wiring if applicable, contact<br>the Danfoss supplier or the service department if<br>the fault persists. Note the event number for further<br>troubleshooting directions.||X||C|C|
|0x61FC|4639|High<br>Speed<br>Bus Sync<br>Error|Internal error detected with high-speed bus connec-<br>tion to parallel control unit.||X||C|C|
|0x61FC|4648|High<br>Speed<br>Bus Error|Internal error detected with high-speed bus connec-<br>tion to parallel control unit.||X||C|C|
|0x61FC|4858|Internal<br>Fault|An internal fault is detected. The power system has<br>not received the required reference for modulation.<br>Cycle power, check the wiring if applicable, contact<br>the Danfoss supplier or the service department if<br>the fault persists. Note the event number for further<br>troubleshooting directions.|X|X||C||
|0x61FC|4859|Internal<br>Fault|An internal fault (connection from power system)<br>is detected. Cycle power, check the internal wiring,<br>contact the service provider if the fault persists. Note<br>the event number for further troubleshooting direc-<br>tions.|X|X||C||

<span id="page-381"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x61FC|4860|Unex-<br>pected<br>Time Ad-<br>just|An internal fault (unexpected time adjustment) is<br>detected. Cycle power, check the internal wiring,<br>contact the service provider if the fault persists. Note<br>the event number for further troubleshooting direc-<br>tions.||X||C|C|
|0x61FC|4861|Synchro-<br>nization<br>Fault|An internal fault (time synchronization error be-<br>tween controller and power system) is detected.<br>Cycle power, check the internal wiring, contact the<br>service provider if the fault persists. Note the event<br>number for further troubleshooting directions.||X||C|C|
|0x61FC|4862|PDS|An internal communication fault is detected. Cycle<br>power, check the wiring if applicable, and contact<br>the Danfoss supplier or the service department if<br>the fault persists. Note the event number for further<br>troubleshooting directions.||X||C|C|
|0x61FC|4863|Internal<br>Fault|An internal fault (connection with power system)<br>is detected. Cycle power, check the internal wiring,<br>contact the service provider if the fault persists. Note<br>the event number for further troubleshooting direc-<br>tions.||X||C|C|
|0x61FE|4681|Emer-<br>gency<br>Mode|Emergency Mode is active. Faults will not prevent<br>operation of the drive.|X|||||
|0x61FE|4682|Emer-<br>gency<br>Mode<br>Was Ac-<br>tive|Emergency Mode was activated and is now inactive.|X|||||
|0x61FF|4608|Internal<br>Failure<br>detected|An Internal Failure was detected.||X||||
|0x61FF|4609|IO Fail-<br>ure de-<br>tected|An IO Failure was detected.||X||||
|0x6320|4350|Config-<br>uration<br>Error|An invalid system configuration is detected.|X|X||C|C|
|0x6320|5301|Invalid<br>Control<br>Config.|An invalid control configuration is preventing opera-<br>tion.|X|X||C||
|0x6320|5302|Start<br>Blocked|Start of the motor is blocked. Check the Motor Ctrl.<br>Ready Status Word for the cause.|X|X||C||

![](../_img/p0381-03.png){width=720px}

<span id="page-382"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter a**<br>**Chopper**|**nd Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x7080|5220|Brake<br>Feed-<br>back<br>Wrong<br>State|Mechanical brake feedback is in a wrong state. Feed-<br>back state should reflect state of brake, except dur-<br>ing opening or closing phases.|X|||||
|0x7080|5221|Brake<br>Priming<br>Timeout|Brake priming has timed out. The drive could not<br>produce the configured priming torque to open the<br>brake safely.|X|||||
|0x7080|5222|Brake<br>Feed-<br>back<br>Timeout|Brake feedback has timed out. The feedback sig-<br>nal is indicating that the mechanical brake has not<br>opened or closeed within the configured time.|X|||||
|0x70FF|4128|Control<br>Fan Fail-<br>ure|The control board cooling fan is not running at the<br>commanded speed.|X|||||
|0x70FF|4129|Main<br>Fan Fail-<br>ure|The main cooling fan is not following its reference<br>speed. Check the wiring of the fan and whether its<br>blocked or polluted. Replace the fan if necessary.|X|||||
|0x70FF|4130|Internal<br>Fan Fail-<br>ure|The internal fan is running below its reference<br>speed. Check the wiring of the fan and whether its<br>blocked or polluted. Replace the fan if necessary.|X|||||
|0x70FF|4133|LCL Fan<br>Speed<br>Fault|LCL cooling fan not tracking commanded output.||X||C|C|
|0x7110|5204|Brake<br>Resistor<br>Test Ac-<br>tive|The Brake Resistor Test is active. Normal run of the<br>drive is not possible.|X|||||
|0x7110|5205|Brake<br>Resis-<br>tor Test<br>Failed|The Brake Resistor Test was unsuccessful. Check the<br>brake resistor and its connections.||X||C|C|
|0x7110|5206|Brake<br>Resistor<br>Test Suc-<br>cessful|The test of the brake resistor is performed success-<br>fully.|X|||||
|0x7111|4403|Brake<br>Ch.<br>Switch<br>Shorted|A short circuit of the brake chopper switch is de-<br>tected, which can be dangerous. Disconnect power.<br>Service is required.|X|X||C||

<span id="page-383"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x7113|4400|Brake<br>Chopper<br>Over-<br>load|A brake chopper overcurrent is detected. Reduce the<br>brake voltage level and check the rating of the brake<br>resistor.|X||X|C|C|
|0x7113|4401|Brake<br>Resistor<br>Temp.<br>High|The brake resistor temperature is too high. Check<br>the rating of the brake resistor and cooling condi-<br>tions. Reduce the generated regenerative power.|X|X||C|C|
|0x7113|4402|Brake<br>Resistor<br>Missing|The brake resistor or its connection is missing.|X|X||C||
|0x7113|4404|Brake<br>Failure|A brake failure is detected, further testing will clarify<br>the failure source. Coast first to run the test.|X|||C||
|0x7120|4177|Motor<br>Thermal<br>Over-<br>load|A thermal overload of the motor is detected. Check if<br>the shaft torque is too high.|X|X||C||
|0x7120|4178|Motor<br>Speed<br>High|The motor speed is above the normal operating<br>range.|X|X||C||
|0x7120|4179|AMA<br>Current<br>Low|The nominal current of the motor is too low for accu-<br>rate results of automatic motor adaptation (AMA).|X|||||
|0x7120|4180|Rotor<br>Angle<br>Detec-<br>tion Er-<br>ror|Rotor angle detection has failed. This might be as<br>the motor is not suited to the drive or the motor is<br>missing.|X|X||C||
|0x7120|4181|Low<br>Motor<br>Saliency<br>For High<br>Fre-<br>quency<br>Injection<br>Mode|Motor saliency is too low for HF injection mode.|X|X||C||
|0x7120|4184|Estimat-<br>edMo-<br>torTem-<br>perature|Estimated Motor Temperature|X|X||C||
|0x7120|4382|Blocked<br>Rotor|The rotor is blocked.|X|X||C||

![](../_img/p0383-03.png){width=720px}

<span id="page-384"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**<br>**I**<br>**W**|**vent**<br>**F**|**PF**|**Inverter a**<br>**Chopper**<br>**Inverter**|**nd Brake**<br>**Action**<br>**Brake**|
|---|---|---|---|---|---|---|---|---|
|0x7120|5200|AMA Ac-<br>tive|The AMA (Automatic Motor Adaptation) is active.<br>Normal run of the motor is not possible. Apply a<br>start signal to run the AMA.|X|||||
|0x7120|5201|AMA<br>Motor<br>Data|The motor data measurement of the AMA (Auto-<br>matic Motor Adaptation) was unsuccessful.||X||C|C|
|0x7120|5202|AMA<br>Motor<br>Type|The motor type detection of the AMA (Automatic<br>Motor Adaptation) was unsuccessful.||X||C|C|
|0x7120|5203|AMA<br>success-<br>ful|The AMA (Automatic Motor Adaptation) was per-<br>formed successfully.|X|||||
|0x7120|5300|Invalid<br>Motor<br>Data|Invalid motor data is preventing operation. Check<br>the motor data settings.|X|X||C||
|0x7122|4182|Motor<br>Sync<br>Loss|Select the drive response if the synchronization be-<br>tween motor and drive is lost. This is only relevant<br>when using a permanent magnet or synchronous re-<br>luctance motor.|X|X||C||
|0x72FF|4417|Feed-<br>back<br>Option<br>Fault|The Feedback Option is indicating a fault condition.||X||C|C|
|0x7300|4207|Sensor<br>Configu-<br>ration|A sensor configuration error is detected. A sensor<br>is either missing, not expected, or incorrectly con-<br>nected.||X||RC||
|0x7310|4418|Bad<br>Speed<br>Feed-<br>back|Speed Feedback value is not reliable.||X||C||
|0x7500|4638|Drive<br>to Drive<br>Connec-<br>tion Lost|Drive to drive connection is lost.|X|X||C|C|
|0x7580|5141|Control<br>Panel<br>Connec-<br>tion Lost|The connection to the control panel is lost. Control<br>via control panel is released.||||||
|0x7580|5142|PC Con-<br>nection<br>Lost|The connection to the PC tool is lost. PC control is re-<br>leased.||||||

<span id="page-385"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter a**<br>**Chopper**|**nd Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x8081|5155|No-Flow|A no-flow situation is detected. Check the outlet side<br>of the pump.||||||
|0x8081|5156|Dry-Run|A dry-run situation is detected, indicating that there<br>is no water in the pump. Check the inlet side of the<br>pump.||||||
|0x8082|4888|Flow<br>Confir-<br>mation|Flow was not confirmed within the defined time lim-<br>its.||||||
|0x8082|6111|End of<br>Curve|The end of the pump curve is reached. This can indi-<br>cate a broken pipe in the system on the outlet side<br>of the pump.||||||
|0x8100|4256|Address<br>Conflict|The fieldbus has identified an Address Conflict on<br>the network which made the device back off.|X|||||
|0x8100|4257|Ethernet<br>Cable<br>Fault|When no link is present, a measurement is done to<br>measure the distance to the far end of the cable. This<br>warning occurs at measured distances > 4 m. This<br>can occur when the device at the far end is turned<br>off, disconnected, or the cable is broken. Check the<br>cable at the distance provided in the detailed info.|X|||||
|0x8100|4258|Invalid<br>Fieldbus<br>Configu-<br>ration|An issue due to an invalid configuration of the field-<br>bus connection is detected. Features not supported<br>by the device, mismatch between configured and<br>actually available features or modules not available<br>in the device. See additional detail info.|X<br>X|||||
|0x8100|4260|Redun-<br>dant<br>Con-<br>troller<br>Missing|One or more of the expected fieldbus controllers are<br>missing.|X|||||
|0x8100|4261|Fieldbus<br>Topol-<br>ogy Mis-<br>match|The current fieldbus topology does not match the<br>topology provided at commissioning time.|X|||||
|0x8100|4263|Ether-<br>net Link<br>Status<br>Change<br>d|A change of the Ethernet link status is detected. Ad-<br>ditional info has details about which port and state.|X|||||
|0x8100|4265|Ethernet<br>Redun-<br>dancy<br>Error|Primary or backup physical path is missing.|X|||||

<span id="page-386"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type**|**of Event**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverter**|**Brake**|
|0x8100|4266|X1 Cable<br>Redun-<br>dancy|Indicates that physical path from X1 interface to the<br>controller is missing or wrongly configured.||X||||
|0x8100|4267|X2 Cable<br>Redun-<br>dancy|Indicates that physical path from X2 interface to the<br>controller is missing or wrongly configured.||X||||
|0x8100|4268|Field-<br>busS-<br>tartUp|Internal occurrence to mask away TopologyMis-<br>match occurrence during startup|X|||||
|0x8100|4269|Network<br>Time<br>Protocol|Information of Network Time Protocol server. See<br>detailed info.|X|||||
|0x8100|4280|Con-<br>troller<br>Not in<br>Run|Controller not in RUN state.||X||||
|0x8100|4281|Interface<br>Config-<br>uration<br>Change|Interface configuration for an ethernet port has<br>changed. See detailed info.|X|||||
|0x8100|5162|Alter-<br>native<br>Control<br>Place<br>due to<br>Fieldbus<br>Timeout|Fieldbus process data timeout caused a change to<br>the alternative control place.||X||||
|0x81FD|4270|No Mod-<br>bus TCP<br>Connec-<br>tion|No Modbus TCP communication is currently estab-<br>lished. This happens before the first connection is es-<br>tablished, or if all connections have stopped (grace-<br>fully or disruptively).|X|||||
|0x81FD|4271|No<br>PROFINE<br>T Con-<br>nection|No PROFINET I/O communication is currently estab-<br>lished. This happens before the first connection is es-<br>tablished, or if all connections have stopped (grace-<br>fully or disruptively ).|X|||||
|0x81FD|4272|No Eth-<br>erNet/IP<br>Connec-<br>tion|No EtherNet/IP communication is currently estab-<br>lished. This happens before the first connection is es-<br>tablished, or if all connections have stopped (grace-<br>fully or disruptively).|X|||||

<span id="page-387"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**<br>**I**<br>**W**|**vent**<br>**F**|**PF**|**Inverter**<br>**Chopper**<br>**Inverter**|**and Brake**<br>**Action**<br>**Brake**|
|---|---|---|---|---|---|---|---|---|
|0x81FD|4273|No<br>Ether-<br>CAT<br>Connec-<br>tion|No EtherCAT communication is currently estab-<br>lished. This happens during start-up before the first<br>connection is established, or if all connections has<br>stopped (gracefully or disruptively).|X|||||
|0x81FD|4282|No Mod-<br>bus RTU<br>Connec-<br>tion|No Modbus RTU communication is currently estab-<br>lished. This event occurs during start-up until the<br>first connection is established, or if all connections<br>have stopped (gracefully or disruptively).|X|||||
|0x81FD|4284|NoBac-<br>netMst-<br>pCon-<br>nection|No BACnet MS/TP communication is currently estab-<br>lished. Will happen during startup until first connec-<br>tion is established. Or if all connections has stopped.|X|||||
|0x81FE|4274|Loss of<br>Modbus<br>TCP I/O|One or more of the Fieldbus I/O connections has<br>failed. This can happen when an established Field-<br>bus I/O Connection is disrupted by for example a ca-<br>ble break, or a power cut of the PLC or other infra-<br>structure components.|X|||||
|0x81FE|4275|Loss of<br>PROFINE<br>T I/O|One or more of the Fieldbus I/O connections have<br>failed. This can happen when an established Field-<br>bus I/O connection is disrupted by for example a ca-<br>ble break, or a power cut of the PLC or other infra-<br>structure components.|X|||||
|0x81FE|4276|Loss of<br>EtherNet<br>/IP I/O|One or more of the Fieldbus I/O connections have<br>failed. This can happen when an established Field-<br>bus I/O Connection is disrupted by for example a ca-<br>ble break, or a power cut of the PLC or other infra-<br>structure components.|X|||||
|0x81FE|4277|Loss of<br>Ether-<br>CAT<br>Connec-<br>tion|One or more of the fieldbus I/O connections has<br>failed. This can happen when an established fieldbus<br>I/O connection is disrupted by for example a cable<br>break, or a power cut of the PLC or other infrastruc-<br>ture components.|X|||||
|0x81FE|4283|Loss of<br>Mod-<br>bus RTU<br>Connec-<br>tion|One or more of the fieldbus I/O connections has<br>failed. This can happen when an established fieldbus<br>I/O connection is disrupted by for example a cable<br>break or a power cut of the PLC or other infrastruc-<br>ture components.|X|||||
|0x81FE|4285|Bacnet-<br>Con-<br>nection-<br>Timeout|Drive is not receiving any read/write request from<br>the client within BacnetConnTimeoutValue|X|||||

<span id="page-388"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x81FF|4278|Primary<br>Process<br>Data<br>Timeout|The fieldbus I/O data has not been updating any of<br>the process data monitored by the primary process<br>data monitor (Watchdog1). This can happen when<br>the fieldbus has lost control or the current trans-<br>ferred I/O data is not valid.||X||C|C|
|0x81FF|4279|Se-<br>condary<br>Process<br>Data<br>Timeout|The fieldbus I/O Data has not been updating any<br>of the process data monitored by the secondary<br>process data monitor (Watchdog2). This can hap-<br>pen when the fieldbus has lost control or the current<br>transferred I/O data is not valid.||X||C|C|
|0x8331|5171|Torque<br>Limit|The drive has reached the torque limit.||X||C||
|0x8331|5172|Torque<br>Limit Re-<br>genera-<br>tive|The drive has reached the regenerative torque limit.||X||C||
|0x8400|5210|Below<br>Min.<br>Speed|The Speed Monitor has detected that the speed is<br>below the configured minimum speed.||X||C|C|
|0x8400|5211|Below<br>Min.<br>Speed|The Speed Monitor has detected that the speed is<br>below the configured minimum speed.|X|||||
|0x8400|5290|Speed<br>Too High|The speed monitor has detected that the speed is<br>above the configured maximum.||X||C|C|
|0x8400|5291|Speed<br>Too High|The speed monitor has detected that the speed is<br>above the configured maximum.|X|||||
|0x8400|5292|Start Be-<br>low Min.<br>Speed|The start took too long. The speed has not reached<br>the minimum speed within the time frame config-<br>ured.||X||C|C|
|0x8611|4192|Position<br>Follow-<br>ing Error|The actual position is outside the allowed range of<br>the position error window around a position de-<br>mand value for longer than the position error delay.|X|||||
|0x8612|4193|Positive<br>Position<br>Limit|Motor position is outside the allowed positive range<br>(PositionMax).|X|X||C|C|
|0x8612|4194|Position<br>Com-<br>mand<br>Rejected|Position command was rejected because of position<br>software end limit.|X|||||

<span id="page-389"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of E**|**vent**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**|**PF**|**Inverter**|**Brake**|
|0x8612|4195|Positive<br>Hard-<br>ware<br>End<br>Limit|The positioning controller detected that the drive is<br>exceeding the positive hardware end limits.|X|X||C|C|
|0x8612|4196|Negative<br>Position<br>Limit|Motor position is outside the allowed negative<br>range (PositionMin).|X|X||C|C|
|0x8612|4197|Negative<br>Hard-<br>ware<br>End<br>Limit|The positioning controller detected that the drive is<br>exceeding the negative hardware end Limits.|X|X||C|C|
|0x8612|4198|ZeroPuls<br>eError|Homing on the zero pulse is not possible with the<br>selected feedback type.||X||C|C|
|0x8615|4385|Audit-<br>LogS-<br>topped|This shows that drive is not able to send the Audit<br>logs|X|||||
|0x9080|5230|Lost<br>Load De-<br>tected|Drive is not detecting any load on the motor shaft.||||||
|0xF004|5270|Inertia<br>Estima-<br>tion Ac-<br>tive|The drive is ready for performing the Inertia Estima-<br>tion. A start command is required.|X|||||
|0xF004|5271|Iner-<br>tia Esti-<br>mation<br>Failed|The Inertia Estimation failed.||X||C|C|
|0xF004|5272|Inertia<br>Estima-<br>tion Suc-<br>cessful|Inertia Estimation was performed successfully.|X|||||
|0xFF01|5123|External<br>Interlock<br>1|The external signal as configured with parameters<br>5.2.2.* caused interlock 1. Check the external equip-<br>ment.||X||C||
|0xFF01|5124|External<br>Interlock<br>2|The external signal as configured with parameters<br>5.2.2.* caused interlock 2. Check the external equip-<br>ment.||X||C||

<span id="page-390"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of Event**||**Inverter**<br>**Chopper**|**and Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**<br>**F**|**PF**|**Inverter**|**Brake**|
|0xFF02|5701|Pre-<br>ventive<br>Mainte-<br>nance 1|Preventive Maintenance Service Request 1.|X||||
|0xFF02|5702|Pre-<br>ventive<br>Mainte-<br>nance 2|Preventive Maintenance Service Request 2.|X||||
|0xFF02|5703|Pre-<br>ventive<br>Mainte-<br>nance 3|Preventive Maintenance Service Request 3.|X||||
|0xFF02|5704|Pre-<br>ventive<br>Mainte-<br>nance 4|Preventive Maintenance Service Request 4.|X||||
|0xFF02|5705|Pre-<br>ventive<br>Mainte-<br>nance 5|Preventive Maintenance Service Request 5.|X||||
|0xFF02|5706|Pre-<br>ventive<br>Mainte-<br>nance 6|Preventive Maintenance Service Request 6.|X||||
|0xFF02|5707|Pre-<br>ventive<br>Mainte-<br>nance 7|Preventive Maintenance Service Request 7.|X||||
|0xFF02|5708|Pre-<br>ventive<br>Mainte-<br>nance 8|Preventive Maintenance Service Request 8.|X||||
|0xFF02|5709|Pre-<br>ventive<br>Mainte-<br>nance 9|Preventive Maintenance Service Request 9.|X||||
|0xFF02|5710|Pre-<br>ventive<br>Mainte-<br>nance<br>10|Preventive Maintenance Service Request 10.|X||||
|0xFF06|5901|Logic In-<br>put Error|Configured input function reports an error.|X||||

<span id="page-391"></span>

|**Group Num-**<br>**ber (Hex)**|**Number**<br>**(Deci-**<br>**mal)**|**Display**<br>**Name**|**Description**|**Type of Event**||**Inverter a**<br>**Chopper**|**nd Brake**<br>**Action**|
|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**<br>**F**|**PF**|**Inverter**|**Brake**|
|0xFF06|5902|Logic<br>Output<br>Error|Configured output function reports an error.|X||||
|0xFF06|5903|Logic<br>Block<br>Config-<br>uration<br>Error|Logic block configuration is incorrect.|X||||
|0xFF06|5904|Logic<br>State Er-<br>ror|Logic state handling reports an error.|X||||

<span id="page-392"></span>
