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

|**Group**|**Num-**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**|**Inverter**|**and**|
|---|---|---|---|---|---|---|---|---|
|**Number**<br>**(Hex)**|**ber**<br>**(Deci-**<br>**mal)**||||||**Brake Ch**<br>**Action**|**opper**|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x20FF|4372|Short term current injec-<br>tion|Short Term Current Injection has started. The<br>Grid Converter might trip if the time limit is<br>exceeded.||X<br>X||C||
|0x2110|4379|CM Current High|An excessive common mode current is de-<br>tected in the LCL-filter.||X<br>X||C||
|0x2110|4701|Imax1IntAfe|Inverter input over-current (integrated AFE).||X<br>X||C||
|0x2212|4374|DC-link Resonance|A resonance on the DC link with excessive<br>RMS current values is detected.||X<br>X||C||
|0x2221|4384|Thermal Overload Recti-<br>fier|The rectifier is thermally overloaded. Mission<br>profile is too demanding.||X<br>X||C||
|0x2222|4373|DC-link Overcurrent|An overcurrent on the main DC-link capaci-<br>tors is detected.||X<br>X||C||
|0x2310|5170|Current Limit Timeout|The drive has exceeded the allowed time in<br>current limit.||X||C||
|0x2311|4097|Inverter Overload|Thermal overload is detected in the inverter<br>of the drive. Reduce the output load.||X<br>X||C||
|0x2311|4367|Demagnetization Protec-<br>tion PM Motor|The motor current is higher than the set<br>threshold for the demagnetization protec-<br>tion.||X<br>X||C||
|0x2311|4368|Output Current High 0|The output current of the drive has exceeded<br>its normal range at low speed. Shock load or<br>too fast acceleration with high-inertia loads<br>can cause this fault. Check that the motor<br>size matches the drive and the motor data<br>is correct. Check that the motor shaft can be<br>turned.||X<br>X||C||
|0x2311|4369|Output Current High 1|The output current of the drive has exceeded<br>its normal range. Shock load or too fast ac-<br>celeration with high-inertia loads can cause<br>this fault. Check that the motor size matches<br>the drive and the motor data is correct.<br>Check that the motor shaft can be turned.||X<br>X||C||
|0x2311|4375|Excessive Current Limiting|The output current of the drive has exceeded<br>the current limit multiple times. Check that<br>the motor size matches the drive and the<br>motor data is correct. Check that the motor<br>shaft can be turned.||X<br>X||C||

<span id="page-430"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**T**|**ype of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x2311|4377|Smart Derating Fault|A Smart Derating fault is detected. The load<br>is too demanding for the current derating<br>level. Lower the switching frequency if possi-<br>ble.||X<br>X||C||
|0x2311|4380|Current Limit Setting Fault|The actual current limit setting is too high<br>relative to the selected constant control fre-<br>quency level. Reduce the control frequency<br>setting or reduce the current limit setting.||X||C|C|
|0x2330|4352|Ground Fault 0|A high-impedance ground fault is detected<br>on the output. Check the insulation of motor<br>cable and motor.||X<br>X||C||
|0x2330|4353|Ground Fault 1|A high-impedance ground fault is detected<br>on the output. Check the insulation of motor<br>cable and motor.||X<br>X||C||
|0x2330|4354|Ground Fault 2|A low-impedance ground fault is detected<br>on the output. Check the insulation of motor<br>cable and motor.||X|X|C||
|0x2330|4355|Ground Fault 21|A high or low-impedance ground fault is de-<br>tected on the output. Check the insulation of<br>motor cable and motor.||X|X|C||
|0x2330|4732|Iearth2Sd|Low-impedance earth fault.||X<br>X||C|C|
|0x2340|4356|Inverter Short Circuit|A short circuit at the inverter output is de-<br>tected. Check the motor and motor cable.||X|X|C||
|0x2340|4370|Output Current High 2|A critical output overcurrent is detected.<br>Check for short circuits on the output.||X|X|C||
|0x2340|4649|Desat Gate Driver|The gate driver has detected a desaturation<br>condition.|||X|C|C|
|0x2340|4731|Imax2GateDriver|Inverter output fast overcurrent.||X||C|C|
|0x23FE|4371|Current Imbalance|A current imbalance between paralleled<br>power units is detected.||X||||
|0x23FF|4175|Motor Disconnected|The motor is disconnected.||X<br>X||C||
|0x23FF|4176|Missing Motor Phase|A missing motor phase is detected. Check<br>motor, motor cables, and connections.||X<br>X||C||
|0x3110|4162|Grid Voltage Spikes|Excessive spikes on the grid voltage have<br>been detected.||X<br>X||C||
|0x3110|4164|Grid Voltage High|Grid voltage exceeded the high voltage limit.<br>The limit depends on the voltage class con-<br>figured in parameter "2.2.1.1 Unit Voltage<br>Class".||X<br>X||C|C|

<span id="page-431"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Ty**<br>**I**|**pe of Even**<br>**W**<br>**F**|**t**<br>**Inverter**<br>**Brake C**<br>**Action**<br>**PF**<br>**Inverte**<br>**r**|**and**<br>**hopper**<br>**Brake**|
|---|---|---|---|---|---|---|---|
|0x3120|4165|Grid Voltage Low|Grid voltage dropped below the low voltage<br>limit. The limit depends on the voltage class<br>configured in parameter "2.2.1.1 Unit Voltage<br>Class".||X<br>X|C||
|0x3120|4714|LineRmsUnderVolt-<br>ageIntAfe|Grid voltage (RMS) below normal operating<br>range (integrated AFE).||X<br>X|C||
|0x3130|4160|Missing Grid Phase|A missing phase is detected on the grid side.<br>Check the grid supply, cables, connections,<br>and fuses.||X<br>X|C||
|0x3130|4163|Grid Imbalance|A large imbalance of the grid voltages is de-<br>tected. Check for uneven loads on the grid.||X<br>X|C||
|0x3140|4161|Grid Frequency Out of<br>Range|Grid frequency is outside of the operating<br>range.||X<br>X|C||
|0x3140|4166|Grid Synchronization Error|The converter is unable to maintain the syn-<br>chronization to the grid voltage. This error is<br>only applicable if the converter is in one of<br>the grid following modes.||X<br>X|C||
|0x3140|4716|LinePllLockIntAfe|Unable to maintain PLL lock on grid fre-<br>quency (integrated AFE).||X<br>X|C||
|0x3211|4144|DC-link Voltage High 2|The voltage of the DC link is above the nor-<br>mal operating range and has reached a crit-<br>ical level. Can be caused by too fast motor<br>braking or grid transients. Increase decelera-<br>tion time, enable the overvoltage controller,<br>use AC brake, or use a brake resistor while<br>braking.||X<br>X|C|C|
|0x3211|4710|UdcOverVoltIntAfe|DC-link voltage above normal operating<br>range. Detected by high-speed spike protec-<br>tion method (integrated AFE).||X<br>X|C|C|
|0x3211|4726|GridDisturbanceDetected|Excessive DC-link voltage at coast. Force in-<br>tegrated front end to run to reduce DC-link<br>voltage.||X|||
|0x3212|4145|DC-link Voltage High 1|The voltage of the DC link is above the nor-<br>mal operating range. Can be caused by too<br>fast motor braking or grid transients. In-<br>crease deceleration time, enable the over-<br>voltage controller, use AC brake, or use a<br>brake resistor while braking.||X<br>X|C||

<span id="page-432"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Ty**|**pe of Even**|**t**<br>**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**<br>**Inverte**<br>**r**|**Brake**|
|0x3221|4146|DC-link Voltage Low|The DC-link voltage is below the normal op-<br>erating range. Try to enable undervoltage<br>protection to keep the drive running as long<br>as possible.||X<br>X|C|C|
|0x32FF|4147|DC-link Voltage Ripple|Excessive voltage ripple is detected on the<br>main DC-link capacitors. This can be caused<br>by an imbalance of the grid. Reduce the out-<br>put power.||X<br>X|C||
|0x32FF|4148|DC-link Imbalance|An imbalance across the DC-link capacitors<br>is detected. The imbalance can be caused by<br>a component fault of the DC link. If the fault<br>remains after resetting the drive, service is re-<br>quired.||X<br>X|C||
|0x4110|4099|Ambient Temp. High|The ambient temperature is too high. Check<br>the temperature and cooling conditions.<br>Lower the temperature or improve the cool-<br>ing conditions.||X|||
|0x4210|4107|Brake Chopper Temp.<br>Limit|The temperatute of the brake chopper heat<br>sink is at the upper limit of the normal tem-<br>perature range. Check cooling and heat sink<br>conditions. Reduce the generated regenera-<br>tive power.||X|||
|0x4210|4108|Brake Chopper Temp.<br>High 1|The temperature of the brake chopper heat<br>sink has exceeded the normal temperature<br>range. Check cooling and heat sink condi-<br>tions. Reduce the generated regenerative<br>power.||X<br>X|C|C|
|0x4210|4109|Brake Chopper Temp.<br>High 2|The temperature of the brake chopper heat<br>sink has reached a critical level. Check cool-<br>ing and heat sink conditions. Reduce the<br>generated regenerative power.||X<br>X|C|C|
|0x4220|4106|Brake Chopper Temp. Low|The temperature of the brake chopper heat<br>sink is too low. Check the ambient temper-<br>ature. Increase the ambient temperature or<br>consider an external heater to increase the<br>temperature around the drive.||X<br>X|C|C|
|0x4280|5132|Temp. Protection 1|Temperature protection 1 is triggered. The<br>temperature has exceeded the configured<br>value.||X<br>X|RC||

<span id="page-433"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Type of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x4280|5133|Temp. Protection 2|Temperature protection 2 is triggered. The<br>temperature has exceeded the configured<br>value.|X<br>X||RC||
|0x4280|5134|Temp. Protection 3|Temperature protection 3 is triggered. The<br>temperature has exceeded the configured<br>value.|X<br>X||RC||
|0x4280|5135|Temp. Protection 4|Temperature protection 4 is triggered. The<br>temperature has exceeded the configured<br>value.|X<br>X||RC||
|0x4280|5136|Temp. Protection 5|Temperature protection 5 is triggered. The<br>temperature has exceeded the configured<br>value.|X<br>X||RC||
|0x4280|5137|Temp. Protection 6|Temperature protection 6 is triggered. The<br>temperature has exceeded the configured<br>value.|X<br>X||RC||
|0x4280|5158|Motor Temperature|The analog temperature sensor has ex-<br>ceeded the configured value.|X<br>X||RC|C|
|0x4281|5157|Motor Thermistor|The motor thermistor is too hot.|X||C||
|0x42FE|4136|High LCL Temperature|LCL temperature is above the normal operat-<br>ing range.|X<br>X||RC||
|0x42FF|4200|Power Option Temp. High<br>1|The temperature of a power option has<br>exceeded the normal temperature range.<br>Check the cooling conditions. Reduce the<br>load or the ambient temperature.|X<br>X||RC|C|
|0x42FF|4201|Power Option Temp. High<br>2|The temperature of a power option has<br>reached a critical level. Check the cooling<br>conditions. Reduce the load or the ambient<br>temperature.|X<br>X||RC|C|
|0x42FF|4202|Power Option Temp. Low|The temperature of a power option compo-<br>nent is to low. Check the ambient tempera-<br>ture. Increase the ambient temperature or<br>consider an external heater to increase the<br>temperature around the power option.|X<br>X||RC|C|
|0x42FF|4203|Power Option Temp. Limit|The temperature of a power option compo-<br>nent is at the upper limit of the normal tem-<br>perature. Check the cooling conditions. Re-<br>duce the load or the ambient temperature.|X||||
|0x42FF|4204|Power Option Temp. Im-<br>bal. 1|The thermal imbalance between the power<br>option components exceeds the normal op-<br>erating range.|X<br>X||RC|C|

<span id="page-434"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**T**|**ype of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x42FF|4205|Power Option Temp. Im-<br>bal. 2|An excessive thermal imbalance between<br>power option components is detected.||X<br>X||RC|C|
|0x42FF|4206|Power Option Temp. Im-<br>bal. Limit|The thermal imbalance between the power<br>option components is at the upper limit of<br>the normal operating range.||X||||
|0x4310|4103|Inverter Temp. Limit|The temperature of the inverter heat sink<br>is at the upper limit of the normal tempera-<br>ture range. Check cooling and heat sink con-<br>ditions. Reduce the output current or ambi-<br>ent temperature. The drive may derate if the<br>temperature is not lowered.||X||||
|0x4310|4104|Inverter Temp. High 1|The temperature of the inverter heat sink<br>has exceeded the normal temperature level.<br>Check cooling and heat sink conditions. Re-<br>duce the output current or ambient temper-<br>ature.||X<br>X||C|C|
|0x4310|4105|Inverter Temp. High 2|The temperature of the inverter heat sink has<br>reached a critical level. Check cooling and<br>heat sink conditions. Reduce the output cur-<br>rent to avoid a protected fault.||X<br>X||C|C|
|0x4310|4110|IGBT Temp. High|An inverter IGBT overtemperature is de-<br>tected. Reduce the ambient temperature,<br>the output current and/or the switching fre-<br>quency. Check the cooling and the condition<br>of the heat sink.||X||C|C|
|0x4310|4113|Rectifier Temp. Limit|The temperature of the rectifier heat sink is<br>at the upper limit of the normal tempera-<br>ture range. Check cooling and heat sink con-<br>ditions. Reduce the output power (torque,<br>speed) or the ambient temperature.||X||||
|0x4310|4114|Rectifier Temp. High 1|The temperature of the rectifier heat sink has<br>exceeded the normal temperature range.<br>Check cooling and heat sink conditions. Re-<br>duce the output power (torque, speed) or<br>the ambient temperature.||X<br>X||C|C|
|0x4310|4115|Rectifier Temp. High 2|The temperature of the rectifier heat sink<br>has reached a critical level. Check cooling<br>and heat sink conditions. Reduce the output<br>power (torque, speed) or the ambient tem-<br>perature.||X<br>X||C|C|

<span id="page-435"></span>

|**Group**|**Num-**|**Display Name**|**Description**|**T**|**ype of Even**|**t**|**Inverter**|**and**|
|---|---|---|---|---|---|---|---|---|
|**Number**<br>**(Hex)**|**ber**<br>**(Deci-**<br>**mal)**||||||**Brake C**<br>**Action**|**hopper**|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x4310|4117|Power Unit Temp. Limit|The internal air temperature of the drive is<br>at the upper limit of the normal tempera-<br>ture range. Check cooling and heat sink con-<br>ditions. Reduce the output power (torque,<br>speed) or the ambient temperature.||X||||
|0x4310|4118|Power Unit Temp. High 1|The internal air temperature of the drive has<br>exceeded its normal temperature range.<br>Check cooling and heat sink conditions. Re-<br>duce the output power (torque, speed) or<br>the ambient temperature.||X<br>X||C|C|
|0x4310|4119|Power Unit Temp. High 2|The internal air temperature of the drive<br>has reached a critical value. Check cooling<br>and heat sink conditions. Reduce the output<br>power (torque, speed) or the ambient tem-<br>perature.||X<br>X||C|C|
|0x4310|4125|IGBT Temp. High|An inverter IGBT temperature has reached<br>a critical value. Reduce the output current<br>of the drive if possible to avoid a protected<br>fault.||X||C|C|
|0x4320|4102|Heat Sink Temperature<br>Low|Heat sink temperature is below normal oper-<br>ating range. Check the ambient temperature.<br>Increase the ambient temperature or con-<br>sider an external heater to increase the tem-<br>perature around the product.||X<br>X||C|C|
|0x4320|4112|Rectifier Temp. Low|The temperature of the rectifier heat sink is<br>too low. Check the ambient temperature. In-<br>crease the ambient temperature or consider<br>an external heater to increase the tempera-<br>ture around the drive.||X<br>X||C|C|
|0x4320|4116|Power Unit Temp. Low|The internal air temperature of the drive is<br>below the normal operating range. The drive<br>is operated at a too low ambient tempera-<br>ture. Consider an external heater to avoid<br>this warning or fault.||X<br>X||C|C|
|0x4380|5240|Cooling Monitor|The cooling signal is missing.||X<br>X||C|C|

<span id="page-436"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Ty**<br>**I**|**pe of Even**<br>**W**<br>**F**|**t**<br>**Inverter**<br>**Brake C**<br>**Action**<br>**PF**<br>**Inverte**<br>**r**|**and**<br>**hopper**<br>**Brake**|
|---|---|---|---|---|---|---|---|
|0x43FE|4120|Control Board Temp. Low|The temperature of the control board is be-<br>low the normal temperature range. The drive<br>is operated at a too low ambient temper-<br>ature. Check the ambient temperature. In-<br>crease the ambient temperature or consider<br>an external heater to increase the tempera-<br>ture at the drive.||X<br>X|C|C|
|0x43FE|4121|Control Board Temp. Limit|The temperature of the control board is at<br>the upper limit of the normal temperature<br>range. Check cooling conditions and load of<br>the control board. Reduce the load on the<br>control board or the ambient temperature.||X|||
|0x43FE|4122|Control Board Temp. High<br>1|The temperature of the control board has ex-<br>ceeded its normal temperature range. Check<br>cooling conditions and load of the control<br>board. Reduce the load on the control board<br>or the ambient temperature.||X<br>X|C|C|
|0x43FE|4123|Control Board Temp. High<br>2|The temperature of the control board has<br>reached a critical level. Check cooling condi-<br>tions and load of the control board. Reduce<br>the load on the control board or the ambient<br>temperature.||X<br>X|C|C|
|0x43FF|4124|Brake Chopper Tempera-<br>ture Imbalance|There is a temperature imbalance between 1<br>or more brake chopper IGBTs.||X|||
|0x43FF|4126|IGBT Temperature Imbal-<br>ance|There is a temperature imbalance between 1<br>or more IGBTs.||X|||
|0x43FF|4127|IGBT Temperature Imbal-<br>ance|An excessive thermal imbalance between<br>the IGBT modules is detected. Check the con-<br>dition of IGBT modules their connections the<br>cooling and the driver boards.||X|||
|0x43FF|4131|Temperature Imbalance<br>Brake IGBT|There is a temperature imbalance between 1<br>or more brake chopper IGBTs.||X<br>X|C|C|
|0x43FF|4132|IGBT temperature delta|There is a temperature imbalance between 1<br>or more IGBTs.||X<br>X|C|C|
|0x43FF|4840|Rectifier Temp. Maximum<br>Imbalance|There is an imbalance between one or more<br>of the rectifier power module temperatures.||X<br>X|C|C|
|0x43FF|4841|Rectifier Temp. Imbalance|There is an imbalance between one or more<br>of the rectifier power module temperatures.||X|||

<span id="page-437"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x4480|5400|AHF High Temp. Derate|A too high temperature is detected in the<br>connected AHF (Advanced Harmonic Filter).<br>Output is derated to 50%.||X||||
|0x4480|5401|AHF High Temp. Stop|A too high temperature is detected in the<br>connected AHF (Advanced Harmonic Filter).<br>Operation of the drive is stopped.||X||RC||
|0x5100|4208|Service Mode Exit|The drive has left service mode. A power cy-<br>cle is required to reset the drive.|||X|C|C|
|0x5100|4641|24V Backup Mode|The drive is in 24V backup mode. The control<br>section (including parameter configurations)<br>and installed options are kept operational.|X|||||
|0x5100|4803|Service Mode Active|Drive is in service mode.||X||||
|0x5112|4640|24V Supply Fault|The 24V supply is outside its normal operat-<br>ing range.|||X|C|C|
|0x5114|4642|3.3V Supply Low|The voltage of the internal 3.3V supply is be-<br>low its normal operating range.||X||C|C|
|0x5118|4643|28V Supply Low|The voltage of the internal 28V supply is be-<br>low its normal operating range.||X||C|C|
|0x51FE|4644|Gate Driver Voltage Fault|The gate driver supply voltage is outside its<br>normal operating range.|||X|C|C|
|0x51FE|4653|Gate Driver Fault|A gate driver fault is detected or a link to the<br>gate driver is broken.||X||C|C|
|0x51FF|4645|Power Board Supply Fault|A power supply fault on the power board is<br>detected.|||X|C|C|
|0x51FF|4646|Power Supply Voltage|A power supply voltage is outside its normal<br>operating range.|||X|C|C|
|0x5210|4378|Current Sensor Fault|A defective current sensor or an error in the<br>calibration of the current sensors is detected.||X||C|C|
|0x5400|5173|Power Limit Timeout Re-<br>generative|The drive has exceeded the allowed time in<br>power limit.||X||C||
|0x5400|5174|Power Limit Timeout Mo-<br>toring|The drive has exceeded the allowed time in<br>power limit.||X||C||
|0x5480|4152|Shoot Through Fault In<br>Afe|Converter shoot through detected.||X||C||
|0x54FD|4647|Function Disabled|The protection logic keeps the trip active un-<br>til the configuration of the power unit pro-<br>tection levels is ready.||X||C|C|

<span id="page-438"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x54FE|4628|STO Activated|The Safe Torque-Off (STO) is activated and<br>an unintended restart is prevented until the<br>STO-request is reset.||X||C||
|0x54FE|4629|STO Fault Ch. A|The Safe Torque-Off (STO) is activated due<br>to a discrepancy fault: Channel A is not acti-<br>vated, while channel B is activated.||X||C|C|
|0x54FE|4630|STO Fault Ch. B|The Safe Torque-Off (STO) is activated due<br>to a discrepancy fault: Channel B is not acti-<br>vated, while channel A is activated.||X||C|C|
|0x54FF|4149|DC-link Short Circuit|An internal short circuit is detected in the DC<br>link. Service is required.|||X|C|C|
|0x54FF|4150|DC Capacitor Short Circuit|A short circuit in a DC-link capacitor is de-<br>tected. Service is required.||X||C|C|
|0x54FF|4151|DC-link Short Circuit 2|A short circuit in the DC-link capacitor is de-<br>tected. Service is required.|X||X|C||
|0x5530|4790|Control Data Error|A data error is detected in the control data<br>database EEPROM.|X|||||
|0x5530|4791|Invalid PUD|A data error is detected in the power unit<br>database EEPROM.||X||C||
|0x6100|4134|System Time Adjust|System time is adjusted.|X|||||
|0x6100|4135|Real Time Clock Hardware<br>Error|A hardware error is detected in the real time<br>clock.||X||||
|0x6100|4304|License Missing|A required license is missing.||X||||
|0x6100|4349|Authenticity Error|Files authenticity verification error occurred.||X||RC|C|
|0x6100|4351|System Fault|A system fault is detected. See additional in-<br>formation for details.||X||C|C|
|0x6100|4357|Firmware Crash|A firmware crash occurred and detailed infor-<br>mation is provided.||X||C|C|
|0x6100|4567|Restore Status|Provides information about the restore oper-<br>ation of a setting.|X|||||
|0x6100|4568|Automatic Reset|All event conditions have cleared, and the<br>triggered events are automatically reset.|X|||||
|0x6100|4816|PLC Task Overrun|The high CPU load is inhibiting normal oper-<br>ation of the application (PLC task overrun).||X||||
|0x6100|4817|PLC Runtime Error|The PLC runtime has stopped responding.<br>The application is halted.||X||C|C|
|0x6100|4832|NodeDiscovery|Node discovery and configuration in<br>progress. Modulation is inhibited.|X|||RC|C|

<span id="page-439"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x6100|4833|Node Commissioning|Nodes are being commissioned.||X||C|C|
|0x6100|4834|Node Missing|A previously commissioned node is no<br>longer available. The drive is waiting for the<br>node to be available. If the node has been re-<br>moved, recommission the drive.|X|||||
|0x6100|4851|Restart Required|A configuration change requires a soft-cycle<br>or power-cycle to take effect. Modulation is<br>inhibited.||X||C|C|
|0x6100|4853|StartupOccurrence|This occurrence masks over various occur-<br>rences that might be active during startup,<br>that we dont want to show the end user|X|||||
|0x6100|4854|ResetByDemand|Drive reset is requested by user, and will be<br>performed shortly|X|||C||
|0x6100|4855|Internal Fault|An internal fault is detected. Cycle power,<br>check the wiring if applicable, contact the<br>service provider if the fault persists. Note the<br>event number for further troubleshooting di-<br>rections.||X||RC|C|
|0x6100|4856|Internal Fault|An internal fault is detected (connection<br>from controller). Cycle power, check the in-<br>ternal wiring, contact the service provider if<br>the fault persists. Note the event number for<br>further troubleshooting directions.||X||C|C|
|0x6100|4857|Software Update|The drive is currently performing an update<br>of the software.|X|||||
|0x6100|6000|Motion Internal Fb Error|Motion command is not executed due to In-<br>ternal Error.||X||C|C|
|0x6100|6001|Drive Disabled Error|Motion command is rejected when drive is<br>disabled. Please Start the Drive.||X||||
|0x6100|6007|Motion License Missing|Motion License for the feature is not present.|||X|C|C|
|0x6180|5260|Event Simulation|The event with the number 5260 is simu-<br>lated.||X<br>X||C|C|
|0x6180|5264|Event Simulation SS2 Inst<br>1|Event simulation SS2 Instance 1.||X||C|C|
|0x6180|5265|Event Simulation SS2 Inst<br>2|Event simulation SS2 Instance 2.||X||C|C|
|0x6181|4980|Invalid Digital Input selec-<br>tion|The selected slot and/or terminal is not valid.||X||||

![](../_img/p0439-03.png){width=720px}

<span id="page-440"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Ty**|**pe of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x6181|4981|Invalid Digital Output se-<br>lection|The selected slot and/or terminal is not valid.||X||||
|0x6181|4982|Invalid Analog Input se-<br>lection|The selected slot and/or terminal is not valid.||X||||
|0x6181|4983|Invalid Analog Output se-<br>lection|The selected slot and/or terminal is not valid.||X||||
|0x6181|4984|Digital Output occupied|A digital output is in use by an other function<br>or fieldbus. If a fieldbus has taken control of a<br>terminal, it has priority over parameter selec-<br>tion.||X||||
|0x6181|4985|Analog Output occupied|An analog output is in use by another func-<br>tion or fieldbus. If a fieldbus has taken con-<br>trol of a terminal, it has priority over parame-<br>ter selection.||X||||
|0x6181|4986|Digital Input missing|The slot and terminal selected by the input<br>are valid, but the value for the terminal is not<br>yet available.||X||||
|0x6181|4987|Digital Output missing|The slot and terminal selected by the input<br>are valid, but the terminal is not yet being<br>controlled.||X||||
|0x6181|4988|Analog Input missing|The slot and terminal selected by the input<br>are valid, but the value for the terminal is not<br>yet available.||X||||
|0x6181|4989|Analog Output missing|The slot and terminal selected by the input<br>are valid, but the terminal is not yet being<br>controlled.||X||||
|0x6181|4990|Digital Input stopped|The slot and terminal selected by the input<br>are valid and the value for the terminal has<br>previously been received, but the terminal<br>value is no longer being reported. The value<br>is frozen at the last known measurement.||X||||
|0x6181|4991|Digital Output stopped|The slot and terminal selected by the output<br>are valid, and the terminal was previously<br>functioning, but control has been lost.||X||||
|0x6181|4992|Analog Input stopped|The slot and terminal selected by the input<br>are valid and the value for the terminal has<br>previously been received, but the terminal<br>value is no longer being reported. The value<br>is frozen at the last known measurement.||X||||

<span id="page-441"></span>

|**Group**|**Num-**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**<br>**Inverter**|**and**|
|---|---|---|---|---|---|---|---|
|**Number**<br>**(Hex)**|**ber**<br>**(Deci-**<br>**mal)**|||||**Brake C**<br>**Action**|**hopper**|
|||||**I**|**W**<br>**F**|**PF**<br>**Inverte**<br>**r**|**Brake**|
|0x6181|4993|Analog Output stopped|The slot and terminal selected by the output<br>are valid, and the terminal was previously<br>functioning, but control has been lost.||X|||
|0x6181|4994|Invalid Temperature Input<br>selection|The selected slot and/or terminal is not valid.||X|||
|0x6181|4995|Temperature Input miss-<br>ing|The slot and terminal selected by the input<br>are valid, but the value for the terminal is not<br>yet available.||X|||
|0x6181|4996|Temperature Input<br>stopped|The slot and terminal selected by the input<br>are valid and the value for the terminal has<br>previously been received, but the terminal<br>value is no longer being reported. The value<br>is frozen at the last known measurement.||X|||
|0x61F7|4800|Low Storage Space|The available storage space for the file sys-<br>tem is low.|X||||
|0x61F7|4801|Data Logger Storage|Volume restriction limits are preventing ad-<br>ditional data logger capture files from being<br>stored.||X|||
|0x61F7|4802|Event Logger Storage|Volume restriction limits are preventing ad-<br>ditional event log capture files from being<br>stored.||X|||
|0x61FB|4600|Option Communication<br>Fault|A fault in the communication with an option<br>is detected. Cycle power, check that the op-<br>tion is properly installed, contact the Dan-<br>foss supplier or the service department if the<br>fault persists. Note the event number for fur-<br>ther troubleshooting directions.||X|RC|C|
|0x61FB|4601|Internal Communication<br>Fault|An internal communication fault is detected.<br>Cycle power, check the wiring if applicable,<br>contact the service provider if the fault per-<br>sists. Note the event number for further trou-<br>bleshooting directions.||X|RC|C|
|0x61FB|4602|Option Communication<br>Fault|A fault in the communication with an option<br>is detected. Cycle power, check that the op-<br>tion is properly installed, contact the Dan-<br>foss supplier or the service department if the<br>fault persists. Note the event number for fur-<br>ther troubleshooting directions.||X|C|C|

<span id="page-442"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Ty**|**pe of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x61FB|4607|Internal Communication<br>Fault|An internal communication fault is detected.<br>Cycle power, check the wiring if applicable,<br>contact the Danfoss supplier or the service<br>department if the fault persists. Note the<br>event number for further troubleshooting di-<br>rections.||X||C|C|
|0x61FB|4631|Internal Communication<br>Fault|An internal communication fault is detected.<br>Cycle power, check the wiring if applicable,<br>contact the Danfoss supplier or the service<br>department if the fault persists. Note the<br>event number for further troubleshooting di-<br>rections.||X||RC|C|
|0x61FB|4632|Internal Communication<br>Fault|An internal communication fault is detected.<br>Cycle power, check the wiring if applicable,<br>contact the service provider if the fault per-<br>sists. Note the event number for further trou-<br>bleshooting directions.||X||||
|0x61FB|4654|Control Node Discon-<br>nected|Internal communication route to one or<br>more control nodes is disconnected.||X||||
|0x61FC|4605|Internal Communication<br>Fault|An internal communication fault is detected.<br>Cycle power, check the wiring if applicable,<br>contact the service provider if the fault per-<br>sists. Note the event number for further trou-<br>bleshooting directions.||X||C|C|
|0x61FC|4606|Internal Communication<br>Fault|An internal communication fault is detected.<br>Cycle power, check the wiring if applicable,<br>contact the Danfoss supplier or the service<br>department if the fault persists. Note the<br>event number for further troubleshooting di-<br>rections.||X||C|C|
|0x61FC|4639|High Speed Bus Sync Error|Internal error detected with high-speed bus<br>connection to parallel control unit.||X||C|C|
|0x61FC|4648|High Speed Bus Error|Internal error detected with high-speed bus<br>connection to parallel control unit.||X||C|C|
|0x61FC|4858|Internal Fault|An internal fault is detected. The power sys-<br>tem has not received the required refer-<br>ence for modulation. Cycle power, check the<br>wiring if applicable, contact the Danfoss sup-<br>plier or the service department if the fault<br>persists. Note the event number for further<br>troubleshooting directions.||X<br>X||C||

<span id="page-443"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Ty**|**pe of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x61FC|4859|Internal Fault|An internal fault (connection from power sys-<br>tem) is detected. Cycle power, check the in-<br>ternal wiring, contact the service provider if<br>the fault persists. Note the event number for<br>further troubleshooting directions.||X<br>X||C||
|0x61FC|4860|Unexpected Time Adjust|An internal fault (unexpected time adjust-<br>ment) is detected. Cycle power, check the in-<br>ternal wiring, contact the service provider if<br>the fault persists. Note the event number for<br>further troubleshooting directions.||X||C|C|
|0x61FC|4861|Synchronization Fault|An internal fault (time synchronization er-<br>ror between controller and power system)<br>is detected. Cycle power, check the internal<br>wiring, contact the service provider if the<br>fault persists. Note the event number for fur-<br>ther troubleshooting directions.||X||C|C|
|0x61FC|4862|PDS|An internal communication fault is detected.<br>Cycle power, check the wiring if applicable,<br>and contact the Danfoss supplier or the ser-<br>vice department if the fault persists. Note the<br>event number for further troubleshooting di-<br>rections.||X||C|C|
|0x61FC|4863|Internal Fault|An internal fault (connection with power sys-<br>tem) is detected. Cycle power, check the in-<br>ternal wiring, contact the service provider if<br>the fault persists. Note the event number for<br>further troubleshooting directions.||X||C|C|
|0x61FF|4608|Internal Failure detected|An Internal Failure was detected.||X||||
|0x61FF|4609|IO Failure detected|An IO Failure was detected.||X||||
|0x6320|4350|Configuration Error|An invalid system configuration is detected.||X<br>X||C|C|
|0x6320|5301|Invalid Control Config.|An invalid control configuration is prevent-<br>ing operation.||X<br>X||C||
|0x6320|5302|Start Blocked|Start of the motor is blocked. Check the Mo-<br>tor Ctrl. Ready Status Word for the cause.||X<br>X||C||
|0x6320|6002|Invalid State Error|Motion command cannot be started due to<br>current state.||X||||
|0x6320|6003|Invalid Input Error|Motion command cannot be executed be-<br>cause atleast 1 of the parameter is out of<br>range.||X||||

<span id="page-444"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x7012|5604|Motor Feedback Inversed|The feedback signal was running in the neg-<br>ative direction whereas the motor was run-<br>ning in the positive direction.||X||C|C|
|0x7012|5605|No Motor Feedback|Feedback signal is 0 or very low.||X||C|C|
|0x7080|5220|Brake Feedback Wrong<br>State|Mechanical brake feedback is in a wrong<br>state. Feedback state should reflect state<br>of brake, except during opening or closing<br>phases.||X||||
|0x7080|5221|Brake Priming Timeout|Brake priming has timed out. The drive could<br>not produce the configured priming torque<br>to open the brake safely.||X||||
|0x7080|5222|Brake Feedback Timeout|Brake feedback has timed out. The feedback<br>signal is indicating that the mechanical brake<br>has not opened or closeed within the config-<br>ured time.||X||||
|0x7080|5225|Brake Slip Error|A higher slip than the defined limit is de-<br>tected in the mechanical brake. Check the<br>condition of the mechanical brake.||X||||
|0x70FF|4128|Control Fan Failure|The control board cooling fan is not running<br>at the commanded speed.||X||||
|0x70FF|4129|Main Fan Failure|The main cooling fan is not following its ref-<br>erence speed. Check the wiring of the fan<br>and whether its blocked or polluted. Replace<br>the fan if necessary.||X||||
|0x70FF|4130|Internal Fan Failure|The internal fan is running below its refer-<br>ence speed. Check the wiring of the fan and<br>whether its blocked or polluted. Replace the<br>fan if necessary.||X||||
|0x70FF|4133|LCL Fan Speed Fault|LCL cooling fan not tracking commanded<br>output.||X||C|C|
|0x7110|5204|Brake Resistor Test Active|The Brake Resistor Test is active. Normal run<br>of the drive is not possible.||X||||
|0x7110|5205|Brake Resistor Test Failed|The Brake Resistor Test was unsuccessful.<br>Check the brake resistor and its connections.||X||C|C|
|0x7110|5206|Brake Resistor Test Suc-<br>cessful|The test of the brake resistor is performed<br>successfully.|X|||||
|0x7111|4403|Brake Ch. Switch Shorted|A short circuit of the brake chopper switch is<br>detected, which can be dangerous. Discon-<br>nect power. Service is required.||X<br>X||C||

<span id="page-445"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x7113|4400|Brake Chopper Overload|A brake chopper overcurrent is detected. Re-<br>duce the brake voltage level and check the<br>rating of the brake resistor.||X|X|C|C|
|0x7113|4401|Brake Resistor Temp. High|The brake resistor temperature is too high.<br>Check the rating of the brake resistor and<br>cooling conditions. Reduce the generated re-<br>generative power.||X<br>X||C|C|
|0x7113|4402|Brake Resistor Missing|The brake resistor or its connection is miss-<br>ing.||X<br>X||C||
|0x7113|4404|Brake Failure|A brake failure is detected, further testing<br>will clarify the failure source. Coast first to run<br>the test.||X||C||
|0x7120|4177|Motor Thermal Overload|A thermal overload of the motor is detected.<br>Check if the shaft torque is too high.||X<br>X||C||
|0x7120|4178|Motor Speed High|The motor speed is above the normal operat-<br>ing range.||X<br>X||C||
|0x7120|4179|AMA Current Low|The nominal current of the motor is too low<br>for accurate results of automatic motor adap-<br>tation (AMA).||X||||
|0x7120|4180|Rotor Angle Detection Er-<br>ror|Rotor angle detection has failed. This might<br>be as the motor is not suited to the drive or<br>the motor is missing.||X<br>X||C||
|0x7120|4181|Low Motor Saliency For<br>High Frequency Injection<br>Mode|Motor saliency is too low for HF injection<br>mode.||X<br>X||C||
|0x7120|4184|Estimated Motor Temper-<br>ature|The estimated motor temperature has ex-<br>ceeded the limit for the selected insulation<br>class.||X<br>X||C||
|0x7120|4382|Blocked Rotor|The rotor is blocked.||X<br>X||C||
|0x7120|5200|AMA Active|The AMA (Automatic Motor Adaptation) is<br>active. Normal run of the motor is not possi-<br>ble. Apply a start signal to run the AMA.||X||||
|0x7120|5201|AMA Motor Data|The motor data measurement of the AMA<br>(Automatic Motor Adaptation) was unsuc-<br>cessful.||X||C|C|
|0x7120|5202|AMA Motor Type|The motor type detection of the AMA (Auto-<br>matic Motor Adaptation) was unsuccessful.||X||C|C|
|0x7120|5203|AMA Successful|The AMA (Automatic Motor Adaptation) was<br>performed successfully.|X|||||

![](../_img/p0445-03.png){width=720px}

<span id="page-446"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**<br>**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**<br>**Inverte**<br>**r**|**Brake**|
|0x7120|5300|Invalid Motor Data|Invalid motor data is preventing operation.<br>Check the motor data settings.||X<br>X|C||
|0x7120|5600|Feedback Test Active|Normal running is suppressed for a motor<br>feedback test run.||X|||
|0x7120|5601|Feedback Test Successful|The motor feedback test was able to verify<br>the motor feedback signal.|X||||
|0x7120|5602|Feedback Resolution/<br>Poles High|Feedback signal was slower than expected.||X|C|C|
|0x7120|5603|Feedback Resolution/<br>Poles Low|Feedback signal was faster than expected.||X|C|C|
|0x7120|5606|Feedback Unstable|Feedback signal was inconsistent.||X|C|C|
|0x7122|4182|Motor Sync Loss|Select the drive response if the synchroniza-<br>tion between motor and drive is lost. This is<br>only relevant when using a permanent mag-<br>net or synchronous reluctance motor.||X<br>X|C||
|0x72FF|4417|Feedback Option Fault|The Feedback Option is indicating a fault<br>condition.||X|C|C|
|0x7300|4207|Sensor Configuration|A sensor configuration error is detected. A<br>sensor is either missing, not expected, or in-<br>correctly connected.||X|RC||
|0x7310|4418|Bad Speed Feedback|Speed Feedback value is not reliable.||X|C||
|0x7380|5500|Touch Probe not config-<br>ured|Touch Probe Positioning ist not started due<br>to missing configuration.||X|||
|0x7380|5501|Touch Probe invalid mode|Operation mode is not valid to start Touch<br>Probe Positioning.||X|||
|0x7380|6006|Touch Probe Timeout Er-<br>ror|No touch probe event is detected during the<br>set time limit.||X|C|C|
|0x7500|4638|Drive to Drive Connection<br>Lost|Drive to drive connection is lost.||X<br>X|C|C|
|0x7580|5141|Control Panel Connection<br>Lost|The connection to the control panel is lost.<br>Control via control panel is released.|||||
|0x7580|5142|PC Connection Lost|The connection to the PC tool is lost. PC con-<br>trol is released.|||||
|0x8100|4256|Address Conflict|The fieldbus has identified an Address Con-<br>flict on the network which made the device<br>back off.||X|||

<span id="page-447"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Typ**<br>**I**|**e of Even**<br>**W**<br>**F**|**t**<br>**PF**|**Inverter**<br>**Brake Ch**<br>**Action**<br>**Inverte**<br>**r**|**and**<br>**opper**<br>**Brake**|
|---|---|---|---|---|---|---|---|---|
|0x8100|4257|Ethernet Cable Fault|When no link is present, a measurement is<br>done to measure the distance to the far end<br>of the cable. This warning occurs at mea-<br>sured distances > 4 m. This can occur when<br>the device at the far end is turned off, discon-<br>nected, or the cable is broken. Check the ca-<br>ble at the distance provided in the detailed<br>info.||X||||
|0x8100|4258|Invalid Fieldbus Configu-<br>ration|An issue due to an invalid configuration of<br>the fieldbus connection is detected. Features<br>not supported by the device, mismatch be-<br>tween configured and actually available fea-<br>tures or modules not available in the device.<br>See additional detail info.|X|X||||
|0x8100|4260|Redundant Controller<br>Missing|One or more of the expected fieldbus con-<br>trollers are missing.||X||||
|0x8100|4261|Fieldbus Topology Mis-<br>match|The current fieldbus topology does not<br>match the topology provided at commis-<br>sioning time.||X||||
|0x8100|4263|Ethernet Link Status<br>Changed|A change of the Ethernet link status is de-<br>tected. Additional info has details about<br>which port and state.|X|||||
|0x8100|4265|Ethernet Redundancy Er-<br>ror|Primary or backup physical path is missing.||X||||
|0x8100|4266|X1 Cable Redundancy|Indicates that physical path from X1 interface<br>to the controller is missing or wrongly con-<br>figured.||X||||
|0x8100|4267|X2 Cable Redundancy|Indicates that physical path from X2 interface<br>to the controller is missing or wrongly con-<br>figured.||X||||
|0x8100|4268|FieldbusStartUp|Internal occurrence to mask away Topolo-<br>gyMismatch occurrence during startup|X|||||
|0x8100|4269|Network Time Protocol|Information of Network Time Protocol server.<br>See detailed info.|X|||||
|0x8100|4280|Controller Not in Run|Controller not in RUN state.||X||||
|0x8100|4281|Interface Configuration<br>Change|Interface configuration for an ethernet port<br>has changed. See detailed info.|X|||||
|0x8100|5162|Alternative Control Place<br>due to Fieldbus Timeout|Fieldbus process data timeout caused a<br>change to the alternative control place.||X||||

![](../_img/p0447-03.png){width=720px}

<span id="page-448"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Ty**<br>**I**|**pe of Even**<br>**W**<br>**F**|**t**<br>**PF**|**Inverter**<br>**Brake C**<br>**Action**<br>**Inverte**<br>**r**|**and**<br>**hopper**<br>**Brake**|
|---|---|---|---|---|---|---|---|---|
|0x81FD|4270|No Modbus TCP Connec-<br>tion|No Modbus TCP communication is currently<br>established. This happens before the first<br>connection is established, or if all connec-<br>tions have stopped (gracefully or disrup-<br>tively).|X|||||
|0x81FD|4271|No PROFINET Connection|No PROFINET I/O communication is currently<br>established. This happens before the first<br>connection is established, or if all connec-<br>tions have stopped (gracefully or disrup-<br>tively ).|X|||||
|0x81FD|4272|No EtherNet/IP Connec-<br>tion|No EtherNet/IP communication is currently<br>established. This happens before the first<br>connection is established, or if all connec-<br>tions have stopped (gracefully or disrup-<br>tively).|X|||||
|0x81FD|4273|No EtherCAT Connection|No EtherCAT communication is currently es-<br>tablished. This happens during start-up be-<br>fore the first connection is established, or if<br>all connections has stopped (gracefully or<br>disruptively).|X|||||
|0x81FD|4282|No Modbus RTU Connec-<br>tion|No Modbus RTU communication is currently<br>established. This event occurs during start-<br>up until the first connection is established, or<br>if all connections have stopped (gracefully or<br>disruptively).|X|||||
|0x81FD|4284|NoBacnetMstpConnec-<br>tion|No BACnet MS/TP communication is cur-<br>rently established. Will happen during<br>startup until first connection is established.<br>Or if all connections has stopped.|X|||||
|0x81FE|4274|Loss of Modbus TCP I/O|One or more of the Fieldbus I/O connections<br>has failed. This can happen when an estab-<br>lished Fieldbus I/O Connection is disrupted<br>by for example a cable break, or a power cut<br>of the PLC or other infrastructure compo-<br>nents.||X||||
|0x81FE|4275|Loss of PROFINET I/O|One or more of the Fieldbus I/O connections<br>have failed. This can happen when an estab-<br>lished Fieldbus I/O connection is disrupted<br>by for example a cable break, or a power cut<br>of the PLC or other infrastructure compo-<br>nents.||X||||

<span id="page-449"></span>

|**Group**<br>**Number**<br>**(Hex)**|**Num-**<br>**ber**<br>**(Deci-**<br>**mal)**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**|**Inverter**<br>**Brake C**<br>**Action**|**and**<br>**hopper**|
|---|---|---|---|---|---|---|---|---|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x81FE|4276|Loss of EtherNet/IP I/O|One or more of the Fieldbus I/O connections<br>have failed. This can happen when an estab-<br>lished Fieldbus I/O Connection is disrupted<br>by for example a cable break, or a power cut<br>of the PLC or other infrastructure compo-<br>nents.||X||||
|0x81FE|4277|Loss of EtherCAT Connec-<br>tion|One or more of the fieldbus I/O connections<br>has failed. This can happen when an estab-<br>lished fieldbus I/O connection is disrupted by<br>for example a cable break, or a power cut of<br>the PLC or other infrastructure components.||X||||
|0x81FE|4283|Loss of Modbus RTU Con-<br>nection|One or more of the fieldbus I/O connections<br>has failed. This can happen when an estab-<br>lished fieldbus I/O connection is disrupted by<br>for example a cable break or a power cut of<br>the PLC or other infrastructure components.||X||||
|0x81FE|4285|BacnetConnectionTime-<br>out|Drive is not receiving any read/write request<br>from the client within BacnetConnTimeout-<br>Value|X|||||
|0x81FF|4278|Primary Process Data<br>Timeout|The fieldbus I/O data has not been updat-<br>ing any of the process data monitored by the<br>primary process data monitor (Watchdog1).<br>This can happen when the fieldbus has lost<br>control or the current transferred I/O data is<br>not valid.||X||C|C|
|0x81FF|4279|Secondary Process Data<br>Timeout|The fieldbus I/O Data has not been updat-<br>ing any of the process data monitored by<br>the secondary process data monitor (Watch-<br>dog2). This can happen when the fieldbus<br>has lost control or the current transferred I/O<br>data is not valid.||X||C|C|
|0x8331|5171|Torque Limit Timeout Mo-<br>toring|The drive exceeded the allowed time in<br>torque limit.||X||C||
|0x8331|5172|Torque Limit Timeout Re-<br>generative|The drive exceeded the allowed time in<br>torque limit.||X||C||
|0x8400|5210|Below Min. Speed|The Speed Monitor has detected that the<br>speed is below the configured minimum<br>speed.||X||C|C|
|0x8400|5211|Below Min. Speed|The Speed Monitor has detected that the<br>speed is below the configured minimum<br>speed.||X||||

<span id="page-450"></span>

|**Group**|**Num-**|**Display Name**|**Description**|**Type of Even**|**t**|**Inverter**|**and**|
|---|---|---|---|---|---|---|---|
|**Number**<br>**(Hex)**|**ber**<br>**(Deci-**<br>**mal)**|||||**Brake C**<br>**Action**|**hopper**|
|||||**I**<br>**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0x8400|5290|Speed Too High|The speed monitor has detected that the<br>speed is above the configured maximum.|X||C|C|
|0x8400|5291|Speed Too High|The speed monitor has detected that the<br>speed is above the configured maximum.|X||||
|0x8400|5292|Start Below Min. Speed|The start took too long. The speed has not<br>reached the minimum speed within the time<br>frame configured.|X||C|C|
|0x8611|4192|Position Following Error|The actual position is outside the allowed<br>range of the position error window around<br>a position demand value for longer than the<br>position error delay.|X||||
|0x8612|4193|Positive Position Limit|Motor position is outside the allowed posi-<br>tive range (PositionMax).|X<br>X||C|C|
|0x8612|4194|Position Command Re-<br>jected|Position command was rejected because of<br>position software end limit.|X||||
|0x8612|4195|Positive Hardware End<br>Limit|The positioning controller detected that the<br>drive is exceeding the positive hardware end<br>limits.|X<br>X||C|C|
|0x8612|4196|Negative Position Limit|Motor position is outside the allowed nega-<br>tive range (PositionMin).|X<br>X||C|C|
|0x8612|4197|Negative Hardware End<br>Limit|The positioning controller detected that the<br>drive is exceeding the negative hardware<br>end Limits.|X<br>X||C|C|
|0x8612|4198|ZeroPulseError|Homing on the zero pulse is not possible<br>with the selected feedback type.|X||C|C|
|0x8613|6004|Homing Error|Homing could not be completed due to an<br>error during the execution of the homing<br>procedure.|X||C|C|
|0x8615|4385|AuditLogStopped|This shows that drive is not able to send the<br>Audit logs|X||||
|0x8700|6005|Superimposed Error|Drive signaled a superimposed error during<br>the run.|X||C|C|
|0x9080|5230|Lost Load Detected|Drive is not detecting any load on the motor<br>shaft.|||||
|0xF004|5270|Inertia Estimation Active|The drive is ready for performing the Inertia<br>Estimation. A start command is required.|X||||
|0xF004|5271|Inertia Estimation Failed|The Inertia Estimation failed.|X||C|C|

<span id="page-451"></span>

|**Group**|**Num-**|**Display Name**|**Description**|**Typ**|**e of Even**|**t**|**Inverter**|**and**|
|---|---|---|---|---|---|---|---|---|
|**Number**<br>**(Hex)**|**ber**<br>**(Deci-**<br>**mal)**||||||**Brake C**<br>**Action**|**hopper**|
|||||**I**|**W**<br>**F**|**PF**|**Inverte**<br>**r**|**Brake**|
|0xF004|5272|Inertia Estimation Suc-<br>cessful|Inertia Estimation was performed success-<br>fully.|X|||||
|0xFF01|5123|External Exception 1|External Exception 1.||X||C||
|0xFF01|5124|External Exception 2|External Exception 2.||X||C||
|0xFF02|5701|Preventive Maintenance 1|Preventive Maintenance Service Request 1.||X||||
|0xFF02|5702|Preventive Maintenance 2|Preventive Maintenance Service Request 2.||X||||
|0xFF02|5703|Preventive Maintenance 3|Preventive Maintenance Service Request 3.||X||||
|0xFF02|5704|Preventive Maintenance 4|Preventive Maintenance Service Request 4.||X||||
|0xFF02|5705|Preventive Maintenance 5|Preventive Maintenance Service Request 5.||X||||
|0xFF02|5706|Preventive Maintenance 6|Preventive Maintenance Service Request 6.||X||||
|0xFF02|5707|Preventive Maintenance 7|Preventive Maintenance Service Request 7.||X||||
|0xFF02|5708|Preventive Maintenance 8|Preventive Maintenance Service Request 8.||X||||
|0xFF02|5709|Preventive Maintenance 9|Preventive Maintenance Service Request 9.||X||||
|0xFF02|5710|Preventive Maintenance<br>10|Preventive Maintenance Service Request 10.||X||||
|0xFF06|5901|Logic Input Error|Configured input function reports an error.||X||||
|0xFF06|5902|Logic Output Error|Configured output function reports an error.||X||||
|0xFF06|5903|Logic Block Configuration<br>Error|Logic block configuration is incorrect.||X||||
|0xFF06|5904|Logic State Error|Logic state handling reports an error.||X||||

* indicates that the event's response can be configured using a parameter.

<span id="page-452"></span>
