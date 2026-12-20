# 8 Troubleshooting

<span id="page-163"></span>

![](_img/p0163-02.png){width=92px}

## 8.3 Events Summary for Active Front End

|**Group**|**Number**|**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
|0x2110|4379|CM Current High|An excessive common<br>mode current has been<br>detected in the LCL-<br>filter.|Faulty components.<br>Loose cable connection.<br>Faulty cables.|Check the components,<br>cables, and connections.|
|0x2212|4374|DC-link Resonance|A resonance on the DC<br>link with excessive RMS<br>current values has been<br>detected.|Switching frequency or<br>its 2nd multiple is in the<br>range of system<br>resonance frequency.|Contact Danfoss service.|
|0x2221|4384|Thermal Overload<br>Rectifier|The rectifier is thermally<br>overloaded. Mission<br>profile is too<br>demanding.|Too high loading on the<br>rectifier.|Check the load profile.|
|0x2222|4373|DC-link Overcurrent|An overcurrent on the<br>main DC-link capacitors<br>has been detected.|Faulty DC-link capacitor.|Contact Danfoss service.|
|0x2311|4097|Inverter Overload|Thermal overload is<br>detected in the inverter<br>of the drive.|Too high loading of the<br>inverter.|Reduce the output load.<br>Consider applying<br>limits.|
||4368|Output Current High 0|The output current of<br>the drive has exceeded<br>its normal range at low<br>speed.|Shock load or too fast<br>acceleration with high-<br>inertia loads can cause<br>this fault.|Check that the motor<br>size matches the drive,<br>and the motor data is<br>correct.|
||4369|Output Current High 1|The output current of<br>the drive has exceeded<br>its normal range.||Check that the motor<br>shaft can be turned.|
||4375|Excessive Current<br>Limiting|The output current of<br>the drive has exceeded<br>the current limit<br>multiple times.|Motor and drive<br>mismatch.<br>Motor misconfiguration.<br>Too high loading of the<br>inverter.<br>Blocked motor shaft.|Check that the motor<br>size matches the drive,<br>and the motor data is<br>correct.<br>Check that the motor<br>shaft can be turned.|
||4377|Smart Derating Fault|A Smart Derating fault is<br>detected.|The load is too<br>demanding for the<br>current deratinglevel.|Lower the switching<br>frequency if possible.|
||4380|Current Limit Setting<br>Fault|The actual current limit<br>setting is too high<br>relative to the selected<br>constant control<br>frequencylevel.|Incorrect current limit or<br>modulation settings.|Reduce the control<br>frequency setting or<br>reduce the current limit<br>setting.|
||5129|Overload Event|Overload is detected<br>based on motor current,<br>torque, or power.|Too high loading of the<br>inverter.|Reduce the output load.<br>Consider applying<br>limits.|
|0x2330|4352<br>4353|Ground Fault 0<br>Ground Fault 1|A high-impedance<br>ground fault is detected<br>on the output.|Damaged motor cable<br>or motor.|Check the insulation of<br>motor cable and motor.|
||4354|Ground Fault 2|A low-impedance<br>ground fault is detected<br>on the output.||Power cycle is required.<br>Check the insulation of|

<span id="page-164"></span>

![](_img/p0164-02.png){width=92px}

|**Group**|**Number**|<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
||4355|Ground Fault 21|A high or low-<br>impedance ground fault<br>is detected on the<br>output.||motor cable and motor.|
|0x2340|4356|Inverter Short Circuit|A short circuit at the<br>inverter output is<br>detected.|Damaged motor cable<br>or motor.|Power cycle is required.<br>Check the motor and<br>motor cable.|
||4370|Output Current High 2|A critical output<br>overcurrent has been<br>detected.|Damaged motor cable<br>or motor.|Power cycle is required.<br>Check for short circuits<br>on the output.|
||4649|Desat Gate Driver|The gate driver has<br>detected desaturation<br>condition.|Faulty component.<br>Extremely high<br>overcurrent.|Power cycle is required.<br>Contact the local<br>Danfoss service.<br>If the fault occurs the<br>same time as<br>Overcurrent fault, check<br>installations and<br>components from AC<br>output to load.|
|0x23fe|4371|Current Imbalance|A current imbalance<br>between paralleled<br>power units has been<br>detected.|Faulty current<br>measurement.<br>Impedance mismatch<br>from parallel modules<br>to point of common<br>coupling.<br>Transistor switching<br>time compensation<br>disabled.|Check installation<br>connections.<br>Contact the local<br>Danfoss distributor.|
|0x3110|4162|Grid Voltage Spikes|Excessive spikes on the<br>grid voltage have been<br>detected.|Faulty grid supply.<br>Loose cable connection.<br>Faultycables or fuses.|Check the grid supply,<br>cables, connections, and<br>fuses.|
||4164|Grid Voltage High|Grid voltage (RMS)<br>above the normal<br>operating range is<br>detected.|Faulty grid supply.<br>Loose cable connection.<br>Faulty cables or fuses.<br>Wrong unit voltage<br>class selection.|Check unit voltage class<br>selection.<br>Check the grid supply,<br>cables, connections, and<br>fuses.|
|0x3120|4165|Grid Voltage Low|A grid voltage (RMS)<br>below the normal<br>operating range is<br>detected.|Faulty grid supply.<br>Loose cable connection.<br>Faulty cables or fuses.<br>Wrong unit voltage<br>class selection.|Check unit voltage class<br>selection.<br>Check the grid supply,<br>cables, connections, and<br>fuses.|
|0x3130|4160|Missing Grid Phase|A missing phase is<br>detected on the grid<br>side.|Faulty grid supply.<br>Loose cable connection.<br>|Check the grid supply,<br>cables, connections, and<br>fuses.|
||4163|Grid Imbalance|A large imbalance of the<br>grid voltages is<br>detected.|Faulty cables or fuses.<br>||
|0x3140|4161|Grid Frequency Out of<br>Range|A grid frequency<br>outside the normal|Input line phase is<br>missing.|Check the grid supply,<br>cables,connections,and|

<span id="page-165"></span>

![](_img/p0165-02.png){width=92px}

|**Group**|**Number**|<br>**Name**|**Description**<br>|**Possible causes**|**Mitigation Actions**<br>|
|---|---|---|---|---|---|
||||operating range is<br>detected.|Rated current of supply<br>is too low compared to|fuses.|
||4166|Grid Synchronization<br>Error|The drive is unable to<br>maintain the<br>synchronization to the<br>grid voltage.|the AFE unit.<br>Grid frequency is too<br>high or too low.<br>Main Circuit Breaker is<br>open.||
|0x3211|4145|DC-link Voltage High 1|The voltage of the DC<br>link is above the normal<br>operating range and has<br>reached a critical level.|<br>Too fast motor braking.<br>Grid transients.|Increase deceleration<br>time, enable the<br>overvoltage controller,<br>use AC brake, or use a<br>|
|0x3212|4144|DC-link Voltage High 2|The voltage of the DC<br>link is above the normal<br>operating range and has<br>reached a critical level.||brake resistor while<br>braking.|
|0x3221|4146|DC-link Voltage Low|The DC-link voltage is<br>below the normal<br>operating range.|Fault in DC-voltage<br>supply (rectifier or front-<br>end converter).|Check the DC-supply<br>unit.<br>Try to enable<br>undervoltage<br>protection to keep the<br>drive running as long as<br>possible.|
|0x32ff|4147|DC-link Voltage Ripple|Excessive voltage ripple<br>has been detected on<br>the main DC-link<br>capacitors.|Grid voltage imbalance.|Reduce the output<br>power.|
||4148|DC-link Imbalance|An imbalance across the<br>DC-link capacitors is<br>detected. If the fault<br>remains after resetting<br>the drive, service is<br>required.|<br>The imbalance can be<br>caused by a component<br>fault of the DC link.|Try resetting the drive.<br>Inspect the drive.<br>Service the drive.<br>Contact Danfoss service.|
|0x4110|4099|Ambient Temp. High|The ambient<br>temperature is too high.|Excessive heating or<br>insufficient cooling of<br>the drive’s ambient<br>temperature.|Check the temperature<br>and cooling conditions.<br>Lower the temperature<br>or improve the cooling<br>conditions.|
|0x4280|5132|Temp. Protection 1|Temperature protection<br>1 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|The device under<br>measurement is heating<br>up.<br>The probe connection is<br>faulty.|Check the status of the<br>monitored device.<br>Check the probe<br>connection.|
||5133|Temp. Protection 2|Temperature protection<br>2 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|||
||5134|Temp. Protection 3|Temperature protection<br>3 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|||

<span id="page-166"></span>

![](_img/p0166-02.png){width=92px}

|**Group**|**Numbe**|**r**<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
||5135|Temp. Protection 4|Temperature protection<br>4 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|||
||5136|Temp. Protection 5|Temperature protection<br>5 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|||
||5137|Temp. Protection 6|Temperature protection<br>6 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|||
||5147|Temp. Protection 7|Temperature protection<br>7 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|||
||5148|Temp. Protection 8|Temperature protection<br>8 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|||
||5149|Temp. Protection 9|Temperature protection<br>9 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|||
||5154|Temp. Protection 10|Temperature protection<br>10 is triggered. The<br>temperature has<br>exceeded the<br>configured value.|||
||5138|Temperature Sensor<br>Out of Range|One of the temperature<br>sensor readings is<br>outside of set range.|The temperature probe<br>is faulty.<br>The connection to the<br>probe is faulty.|Check the status and<br>connection of the<br>probe.|
||5241|Input Section<br>Overtemperature|An overtemperature is<br>detected in the mains<br>input section of the<br>enclosure.|Insufficient enclosure<br>cooling.<br>Converter overloading.<br>Faulty overtemperature<br>signal wiring or<br>connection.|Check the enclosure<br>cooling.<br>Reduce converter load.<br>Check the signal wiring<br>and connection.|
|0x4281|<br>5143|Thermistor Monitor 1|The input of thermistor<br>monitor 1 has exceeded<br>the 4 kilo ohm<br>threshold.|The device under<br>measurement is heating<br>up.<br>The thermistor|<br>Check the status of the<br>monitored device.<br>Check the thermistor<br>connection.|
||5144|Thermistor Monitor 2|The input of thermistor<br>monitor 2 has exceeded<br>the 4 kilo ohm|connection is faulty.||

<span id="page-167"></span>

![](_img/p0167-02.png){width=92px}

|**Group**|**Numbe**|**r**<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
||||threshold.|||
||5145|Thermistor Monitor 3|The input of thermistor<br>monitor 3 has exceeded<br>the 4 kilo ohm<br>threshold.|||
|0x42ff|4200|Power Option Temp.<br>High 1|The temperature of a<br>power option has<br>exceeded the normal<br>temperature range.|Excessive loading of the<br>power option.<br>Insufficient cooling of<br>the ambient|Check the cooling<br>conditions. Reduce the<br>load or the ambient<br>temperature.|
||4201|Power Option Temp.<br>High 2|The temperature of a<br>power option has<br>reached a critical level.|temperature around the<br>power option.||
||4202|Power Option Temp.<br>Low|The temperature of a<br>power option<br>component is too low.|Excessive heating or<br>insufficient cooling of<br>the ambient<br>temperature around the<br>power option.|Check the ambient<br>temperature. Increase<br>the ambient<br>temperature around the<br>power option.|
||4203|Power Option Temp.<br>Limit|The temperature of a<br>power option<br>component is at the<br>upper limit of the<br>normal temperature.|Excessive loading of the<br>power option.<br>Insufficient cooling of<br>the ambient<br>temperature around the<br>power option.|Check the cooling<br>conditions. Reduce the<br>load or the ambient<br>temperature.|
||4204|Power Option Temp.<br>Imbal. 1|The thermal imbalance<br>between the power<br>option components<br>exceeds the normal<br>operatingrange.|Faulty installation of the<br>power option or its<br>thermal measurement<br>components.<br>Defective power option|Check the power option<br>component for<br>installation errors or<br>defects.<br>Check the option’s|
||4205|Power Option Temp.<br>Imbal. 2|An excessive thermal<br>imbalance between<br>power option<br>components has been<br>detected.|<br>or its thermal<br>measurement<br>components.|<br>thermal measurement<br>components for<br>installation errors,<br>connection issues, or<br>defects.|
||4206|Power Option Temp.<br>Imbal. Limit|The thermal imbalance<br>between the power<br>option components is at<br>the upper limit of the<br>normal operatingrange.|<br>||
|0x4310|<br>4103|Inverter Temp. Limit|The temperature of the<br>inverter heat sink is at<br>the upper limit of the<br>normal temperature<br>range.|High ambient<br>temperature.<br>Insufficient cooling.<br>Overloading of the<br>drive.|Check cooling and heat<br>sink conditions. Reduce<br>the output current or<br>ambient temperature.<br>The drive may derate if<br>the temperature is not<br>lowered.|
||4104|Inverter Temp. High 1|The temperature of the<br>inverter heat sink has<br>exceeded the normal<br>temperature level.<br>Check cooling and heat<br>sink conditions. Reduce<br>the output current or<br>ambient temperature.|High ambient<br>temperature.<br>Insufficient cooling.<br>Overloading of the<br>drive.|Check cooling and heat<br>sink conditions. Reduce<br>the output current to<br>avoid a protected fault.|

<span id="page-168"></span>

![](_img/p0168-02.png){width=92px}

|**Group**|**Numbe**|**r**<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
||4105|Inverter Temp. High 2|The temperature of the<br>inverter heat sink has<br>reached a critical level.|||
||4110|IGBT Temp. High|An inverter IGBT<br>overtemperature has<br>been detected.|High ambient<br>temperature.<br>Insufficient cooling.<br>Overloading of the<br>drive.|Reduce the ambient<br>temperature, the output<br>current and/or the<br>switching frequency.<br>Check the cooling and<br>the condition of the<br>heat sink.|
||4113|Rectifier Temp. Limit|The temperature of the<br>rectifier heat sink is at<br>the upper limit of the<br>normal temperature<br>range.|High ambient<br>temperature.<br>Insufficient cooling.<br>Overloading of the<br>|Check cooling and heat<br>sink conditions. Reduce<br>the output power<br>(torque, speed) or the<br>ambient temperature.|
||4114|Rectifier Temp. High 1|The temperature of the<br>rectifier heat sink has<br>exceeded the normal<br>temperature range.|drive.||
||4115|Rectifier Temp. High 2|The temperature of the<br>rectifier heat sink has<br>reached a critical level.|||
||4117|Power Unit Temp. Limit|The internal air<br>temperature of the<br>drive is at the upper<br>limit of the normal<br>temperature range.|||
||4118|Power Unit Temp. High<br>1|The internal air<br>temperature of the<br>drive has exceeded its<br>normal temperature<br>range.|High ambient<br>temperature.<br>Insufficient cooling.<br>Overloading of the<br>drive|Check cooling and heat<br>sink conditions. Reduce<br>the output power<br>(torque, speed) or the<br>ambient temperature.|
||4119|Power Unit Temp. High<br>2|The internal air<br>temperature of the<br>drive has reached a<br>critical value.|.||
||4125|IGBT Temp. High|An inverter IGBT<br>temperature has<br>reached a critical value.|High ambient<br>temperature.<br>Insufficient cooling.<br>Overloading of the<br>drive.|Reduce the drive's<br>output current if<br>possible to avoid a<br>protected fault.|
|0x4320|<br>4102|Ambient Temp. Low|The drive is operated at<br>a too low ambient<br>temperature.|Low ambient<br>temperature.<br>Insufficient heating or<br>excessive cooling.|Check the ambient<br>temperature. Increase<br>the ambient<br>temperature or consider<br>an external heater to<br>increase the<br>temperature around the<br>drive.|
||4112|Rectifier Temp. Low|The temperature of the<br>rectifier heat sink is too<br>low.|Low ambient<br>temperature.<br>Insufficient heating or|Check the ambient<br>temperature. Increase<br>the ambient<br>temperature or consider|

<span id="page-169"></span>

![](_img/p0169-02.png){width=92px}

|**Group**|**Numbe**|**r**<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
|||||excessive cooling.|an external heater to<br>increase the<br>temperature around the<br>drive.|
||4116|Power Unit Temp. Low|The internal air<br>temperature of the<br>drive is below the<br>normal operating range.|<br>Low ambient<br>temperature.<br>Insufficient heating or<br>excessive cooling.|The drive is operated at<br>a too low ambient<br>temperature. Consider<br>an external heater to<br>avoid this warning or<br>fault.|
|0x4380|5240|Cooling Monitor|The cooling signal to an<br>external cooling unit is<br>missing.|Faulty external cooling<br>unit.<br>Faulty external cooling<br>unit signal.|Check the external<br>cooling unit.<br>Check the signal wiring<br>and connections to the<br>coolingunit.|
|0x43fe|4120|Control Board Temp.<br>Low|The temperature of the<br>control board is below<br>the normal temperature<br>range.|Low ambient<br>temperature.<br>Insufficient heating or<br>excessive cooling.|Check the ambient<br>temperature. Increase<br>the ambient<br>temperature or consider<br>an external heater to<br>increase the<br>temperature at the<br>drive.|
||4121|Control Board Temp.<br>Limit|The temperature of the<br>control board is at the<br>upper limit of the<br>normal temperature<br>range.|High ambient<br>temperature.<br>Insufficient cooling.<br>Overloading of the<br>l bd|Check cooling<br>conditions and load of<br>the control board.<br>Reduce the load on the<br>control board or the<br>|
||4122|Control Board Temp.<br>High 1|The temperature of the<br>control board has<br>exceeded its normal<br>temperature range.|contro oar.|ambient temperature.<br>To reduce load, consider<br>reducing switching<br>frequency or number of<br>ti ftr|
||4123|Control Board Temp.<br>High 2|The temperature of the<br>control board has<br>reached a critical level.||acve eaues.|
||4126|IGBT Temperature<br>Imbalance|There is a temperature<br>imbalance between 1 or<br>more IGBTs.|Defective IGBTs.<br>Insufficient cooling.<br>f d bd|<br>Check the condition of<br>IGBT modules and their<br>connections.|
||4127|IGBT Temperature<br>Imbalance|An excessive thermal<br>imbalance between the<br>IGBT modules has been<br>detected.|Deective river oars.|<br>Check the cooling of the<br>power unit.<br>Check the driver boards.|
|0x5100|4641|24V Backup Mode|The drive is in 24 V<br>backup mode. The<br>control section<br>(including parameter<br>configurations) and<br>installed options are<br>kept operational.|No connection to the<br>power unit.|Establish or inspect the<br>connection to the<br>power unit.|
|0x5110|4224|Analog Input Overload|Analog input overload<br>detected.|High input voltage or<br>current from external<br>source.<br>Short circuit.|Check the input voltage<br>supply and prefer using<br>the I/O option’s own 10<br>V source for analog<br>inputs.|

<span id="page-170"></span>

![](_img/p0170-02.png){width=92px}

|**Group**|**Number**|<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
||||||Check the connections.|
|0x5112|4640|24V Supply Fault|The 24 V supply is<br>outside its normal<br>operating range for the<br>control board.|Faulty supply,<br>connection, or cables in<br>the control board +24 V<br>external power supply.|Cycle Power.<br>Inspect the supply<br>source.<br>Inspect the supply<br>connections and cables.|
||4226|Supply Overload 24V|24 V supply overload<br>detected in an I/O<br>option board.|Short circuit in the<br>digital I/O +24 V control<br>voltage terminal.|Check the connections.|
|0x5114|4642|3.3V Supply Low|The voltage of the<br>power board internal<br>3.3 V supply is below its<br>normal operatingrange.|<br>Faulty or insufficient<br>supply voltage for the<br>power board.<br>Defective power board|Check the power board<br>power supply.<br>Check the power board.<br>Ctt Df i|
|0x5118|4643|28V Supply Low|The voltage of the<br>power board internal 28<br>V supply is below its<br>normal operatingrange.|<br>components.<br>|onac anoss servce.|
|0x511a|4227|Supply Overload 10V|10 V supply overload<br>detected in an I/O<br>option.|Short circuit in the<br>analog I/O +10 V<br>reference voltage<br>terminal.|Check the connections.|
|0x5160|4225|Digital Output Overload|Digital output overload<br>detected.|Overcurrent in the<br>output due to low<br>resistive loading or<br>short circuit.|Inspect the output<br>connections.<br>Consider adding pull-<br>down resistors to<br>reduce the current.|
|0x51fe|4644|Gate Driver Voltage<br>Fault|The gate driver supply<br>voltage is outside its<br>normal operatingrange.|<br>Faulty IGBT driver<br>board.|Power cycle is required.<br>Contact Danfoss service.|
||4653|Gate Driver Fault|A gate driver fault is<br>detected or a link to the<br>gate driver is broken.|Faulty IGBT driver board<br>or its connection|Contact Danfoss service.|
|0x51ff|4645|Power Board Supply<br>Fault|A power supply fault on<br>the power board has<br>been detected.|Faulty supply,<br>connection, or cables in<br>the power board +24 V<br>|A power cycle is<br>required.<br>Inspect the supply|
||4646|Power Supply Voltage|A power supply voltage<br>is outside its normal<br>operatingrange.|auxiliary power supply.|<br>source.<br>Inspect the supply<br>connections and cables.|
|0x5210|4378|Current Sensor Fault|A defective current<br>sensor or an error in the<br>calibration of the<br>current sensors has<br>been detected.|A defective current<br>sensor.<br>Sensor calibration error.|Service the drive.<br>Contact Danfoss service.|
|0x54fd|4647|Function Disabled|The protection logic<br>keeps the trip active<br>until the configuration<br>of the power unit<br>protection levels is<br>ready.|The Functional Safety<br>module is<br>misconfigured.|Check the Functional<br>Safety Settings.|

<span id="page-171"></span>

![](_img/p0171-02.png){width=92px}

|**Group**|**Number**|<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
|0x54fe|4628|STO Activated|The Safe Torque-Off<br>(STO) is activated and<br>an unintended restart is<br>prevented until the<br>STO-request has been<br>reset.|An STO command was<br>given to the drive.<br>The STO signal or its<br>connection is faulty.<br>Functional Safety<br>l  fl|Check the validity of the<br>command from its<br>source.<br>Check the health and<br>connection of the STO<br>signal and the|
||4629|STO Fault Ch. A|The Safe Torque-Off<br>(STO) is activated due to<br>a discrepancy fault:<br>Channel A is not<br>activated, while channel<br>B is activated.|modue is auty or<br>installed incorrectly.|<br>Functional Safety<br>module.|
||4630|STO Fault Ch. B|The Safe Torque-Off<br>(STO) is activated due to<br>a discrepancy fault:<br>Channel B is not<br>activated, while channel<br>A is activated.|||
|0x54ff|4149|DC-link Short Circuit|An internal short circuit<br>is detected in the DC<br>link.|Faulty DC-link<br>components.|A power cycle is<br>required.<br>Service the drive.|
||4150|DC Capacitor Short<br>Circuit|A short circuit in a DC-<br>link capacitor is<br>detected.||Contact Danfoss service.|
||4151|DC-link Short Circuit 2|A short circuit in the DC-<br>link capacitor is<br>detected.|||
|0x5530|4790|Control Data Error|A data error is detected<br>in the control data<br>database EEPROM.|Control Data does not<br>match what the current<br>version of the control<br>software expects.|Contact Danfoss service.|
||4791|Invalid PUD|A data error has been<br>detected in the power<br>unit database EEPROM.|Power Unit Data does<br>not match what the<br>current version of the<br>control software<br>expects.|Contact Danfoss service.|
|0x6100|4134|System Time Adjust|System time has been<br>adjusted.|Event for logging.|No action.|
||4135|Real Time Clock<br>Hardware Error|Hardware error has<br>been detected in real-<br>time clock.|RTC battery missing or<br>with low charge.|Install or replace the<br>RTC battery.|
||4304|License Missing|A required license is<br>missing.|A fieldbus connection<br>from an unlicensed<br>protocol was<br>attempted.|Use a licensed protocol.<br>Acquire a license.|
||4349|Authenticity Error|Files authenticity<br>verification error<br>occurred.|The application within<br>the drive is either<br>missing or<br>unauthenticated.|Upload an<br>authenticated<br>application.|
||4351|System Fault|A system fault has been<br>detected. See additional<br>information for details.|<br>Software issue.|Cycle power.|

<span id="page-172"></span>

![](_img/p0172-02.png){width=92px}

|**Group**<br>**Number**|<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|
|4357|Firmware Crash|A firmware crash<br>occurred and detailed<br>information is provided.|Control board<br>overloading.<br>Faulty connection to<br>one or more nodes.<br>Faulty circuit boards.|Check that all boards<br>are properly powered,<br>installed, connected,<br>and wired together.<br>Check the condition of<br>all circuit boards.<br>Reduce control board<br>loading.<br>Contact the Danfoss<br>supplier or the service<br>department if the fault<br>persists.|
|4567|Restore Status|Provides information<br>about the restore<br>operation of a setting.|Event for logging.|No action.|
|4568|Automatic Reset|All event conditions<br>have cleared and<br>triggered events have<br>been automatically<br>reset.|Event for logging.|No action.|
|4816|PLC Task Overrun|The high CPU load is<br>inhibiting normal<br>operation of the<br>application (PLC task<br>overrun).|Software issue.<br>Control board<br>overloading.<br>Faulty connection to<br>one or more nodes.|Cycle power.<br>Check that all boards<br>are properly powered,<br>installed, connected,<br>and wired together.|
|4817|PLC Runtime Error|The PLC runtime has<br>stopped responding.<br>The application has<br>been halted.|Faulty circuit boards.|Check the condition of<br>all circuit boards.<br>Reduce control board<br>loading.<br>Contact the Danfoss<br>supplier or the service<br>department if the fault<br>persists.|
|4832|Node Discovery|Node discovery and<br>configuration are in<br>progress. The<br>modulation is inhibited.|Event for logging.|No action.|
|4833|Node Commissioning|Nodes are being<br>commissioned.|Event for logging.|No action.|
|4834|Node Missing|A previously<br>commissioned node is<br>no longer available. The<br>drive is waiting for the<br>node to be available.|The node is without<br>power.<br>Connection to the node<br>is faulty.|Check that the node is<br>powered on.<br>Check the connection to<br>the node.<br>If the node has been<br>intentionally removed,<br>recommission the drive.|
|4851|Restart Required|A configuration change<br>requires a soft-cycle or<br>power-cycle to take<br>effect. Modulation is<br>inhibited.|Configuration change.|Soft- or power-cycle the<br>drive.|

<span id="page-173"></span>

![](_img/p0173-02.png){width=92px}

|**Group**|**Numbe**|**r**<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
||4855|Internal Fault|An internal fault has<br>been detected related<br>to temporal operations.<br>Note the occurrence<br>number for further<br>troubleshooting<br>directions.|Software issue.<br>Control board<br>overloading.<br>Faulty connection to<br>one or more nodes.<br>Faulty circuit boards.|Cycle power.<br>Check that all boards<br>are properly powered,<br>installed, connected,<br>and wired together.<br>Check the condition of<br>all circuit boards|
||4856|Internal Fault|An internal fault has<br>been detected related<br>to asynchronous<br>operations. Note the<br>occurrence number for<br>further troubleshooting<br>directions.||.<br>Reduce control board<br>loading.<br>Contact the Danfoss<br>supplier or the service<br>department if the fault<br>persists.|
||4857|Software Update|The drive is currently<br>performing an update<br>of the software.|Event for logging.|No action.|
||5130|Quick Stop Event|A quick stop has been<br>requested.|The user has requested<br>a quick stop, or the<br>quick stop signal is<br>faulty.|Check why a quick stop<br>was requested.<br>Check the fieldbus or<br>digital input signal<br>health and connection.|
|0x6180|<br>5260|Event Simulation|The event with the<br>number 5260 is<br>simulated.|The event simulator was<br>activated with its<br>dedicated test event.|<br>No action.|
|0x6181|<br>4980|A Digital Input terminal<br>is unknown by system|A digital input terminal<br>has been selected that<br>is unknown by the<br>system.|An I/O option has been<br>moved or removed.|Check I/O options.<br>Reconfigure the<br>function that is using<br>the terminal in question.|
||4981|A Digital Output<br>terminal is unknown by<br>system|A digital output<br>terminal has been<br>selected that is<br>unknown bythe system.|||
||4982|An Analog Input<br>terminal is unknown by<br>system|An analog input<br>terminal has been<br>selected that is<br>unknown bythe system.|||
||4983|An Analog Output<br>terminal is unknown by<br>system|An analog output<br>terminal has been<br>selected that is<br>unknown bythe system.|||
||4984|A Digital Output<br>occupied|A digital output is in use<br>by another function or<br>fieldbus. If a Fieldbus<br>has taken control over a<br>terminal, it has priority<br>over parameter<br>selection.|<br>Several entities (fieldbus<br>or I/O) have been<br>configured to use the<br>same terminal.|<br>Reconfigure I/O and<br>fieldbus functions to<br>use their individual<br>terminals.|
||4985|An Analog Output<br>occupied|An analog output is in<br>use by another function<br>or fieldbus. If a Fieldbus<br>has taken control over a<br>terminal,it haspriority|||

<span id="page-174"></span>

![](_img/p0174-02.png){width=92px}

|**Group**|**Numbe**|**r**<br>**Name**|**Description**<br>over parameter<br>selection.|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
|0x61f7|4800|Low Storage Space|The available storage<br>space for the file system<br>is low.|Too many parameter<br>backups, datalogger, or<br>event log files within<br>the drive’s file system.|Transfer parameter<br>backups, logs and or<br>datalogger files to<br>external memory to free<br>upspace.|
||4801|Data Logger Storage|Volume restriction limits<br>are preventing<br>additional datalogger<br>capture files from being<br>stored.|<br>Low storage space.<br>Demanding datalogger<br>settings.|Transfer files to external<br>memory to free up<br>space.<br>Reduce the sampling<br>time, logging window<br>or number of signals.|
||4802|Event Logger Storage|Volume restriction limits<br>are preventing<br>additional event log<br>capture files from being<br>stored.|<br>Low storage space.|Transfer files to external<br>memory to free up<br>space.|
|0x61fb|4600|Option Communication<br>Fault|A fault of the<br>communication with an<br>option or other node<br>has been detected. Note<br>the occurrence number<br>for further<br>troubleshooting<br>directions.|<br>Faulty connection to the<br>node.<br>Faulty circuit boards.|<br>Cycle power.<br>Check that all boards<br>are properly powered,<br>installed, connected,<br>and wired together.<br>Check the condition of<br>all circuit boards.|
||4601|Internal Communication<br>Fault|<br>An internal<br>communication fault<br>has been detected in<br>the auxiliary bus. Note<br>the occurrence number<br>for further<br>troubleshooting<br>directions.||Contact the Danfoss<br>supplier or the service<br>department if the fault<br>persists.|
||4602|Option Communication<br>Fault|A fault of the<br>communication with an<br>option has been<br>detected.|||
||4607|Internal Communication<br>Fault|<br>An internal<br>communication fault<br>has been detected<br>between different<br>nodes. Note the<br>occurrence number for<br>further troubleshooting<br>directions.|||
||4631<br>4632|Internal Communication<br>Fault<br>Internal Communication|<br>An internal<br>communication fault to<br>a power node has been<br>detected. Note the<br>occurrence number for<br>further troubleshooting<br>directions.<br> <br>An internal|||

<span id="page-175"></span>

![](_img/p0175-02.png){width=92px}

|**Group**|**Numbe**|**r**<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
|||Fault|communication fault to<br>an optional node has<br>been detected. Note the<br>occurrence number for<br>further troubleshooting<br>directions.|||
||4654|Control Node<br>Disconnected|Internal communication<br>route to one or more<br>control nodes have<br>been disconnected in a<br>drive-to-drive system.|Control board or<br>extender board is not<br>powered.<br>Faulty connection.<br>Faulty control node or<br>extender board.|Check the control board<br>and associated extender<br>board for power,<br>connection, or defect<br>issues.|
|0x61fc|4605|Internal Communication<br>Fault|<br>An internal<br>communication fault<br>has been detected with<br>high-speed bus to<br>power system. Note the<br>occurrence number for<br>further troubleshooting<br>directions.|Faulty connection to the<br>node.<br>Faulty circuit boards.|<br>Cycle power.<br>Check that all boards<br>are properly powered,<br>installed, connected,<br>and wired together.<br>Check the condition of<br>all circuit boards.|
||4606|Internal Communication<br>Fault|<br>An internal<br>communication fault<br>has been detected.<br>Cycle power, check the<br>wiring if applicable,<br>contact the Danfoss<br>supplier or the service<br>department if the fault<br>persists. Note the<br>occurrence number for<br>further troubleshooting<br>directions.||Contact the Danfoss<br>supplier or the service<br>department if the fault<br>persists.|
||4639|High Speed Bus Sync<br>Error|Internal synchronization<br>error detected with<br>high-speed bus<br>connection to parallel<br>control unit.|||
||4648|High Speed Bus Error|Internal error detected<br>with high-speed bus<br>connection to parallel<br>control unit.<br>Unexpected time<br>adjustment.|||
||4858|Internal Fault|An internal fault has<br>been detected. The<br>power system has not<br>received the required<br>reference for<br>modulation. Note the<br>occurrence number for<br>further troubleshooting<br>directions.|||
||4859|Internal Fault|An internal fault<br>(connection from power<br>system)has been|||

<span id="page-176"></span>

![](_img/p0176-02.png){width=92px}

|**Group**|**Number**|<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
||||detected. Note the<br>occurrence number for<br>further troubleshooting<br>directions.|||
||4860|Unexpected Time<br>Adjust|An internal fault<br>(unexpected time<br>adjustment) has been<br>detected. Note the<br>occurrence number for<br>further troubleshooting<br>directions.|||
||4861|Synchronization Fault|An internal fault (time<br>synchronization error<br>between controller and<br>power system) has been<br>detected. Note the<br>occurrence number for<br>further troubleshooting<br>directions.|||
||4862|PDS|Internal error detected<br>with high-speed bus<br>connection from<br>controller.|||
||4863|Internal Fault|An internal fault<br>(connection with power<br>system) has been<br>detected. Note the<br>occurrence number for<br>further troubleshooting<br>directions.|||
|0x6320|<br>4350|Configuration Error|An invalid system<br>configuration has been<br>detected.|Incompatible motor<br>type and control<br>principle.|Check motor type and<br>motor control principle.<br>Check DC-link voltage|
||5301|Invalid Control Config.|An invalid control<br>configuration is<br>preventingoperation.|Too narrow DC-link<br>voltage bandwidth.|controller levels.|
|0x7180|<br>5380|Pre-Charge Failed|DC-link voltage failed to<br>reach the minimum<br>level within the allowed<br>pre-charge time|Fault in the pre-charge<br>circuit.<br>Faulty wiring or<br>connection in the pre-<br>charge command.<br>Timing issue.|Check the pre-charge<br>circuit.<br>Check the pre-charge<br>command wiring and<br>connection.<br>Adjust the pre-charge<br>time.|
||5250|Filter energization<br>failure|The filter failed to<br>energize within the<br>timeout period.|Faulty filter components<br>or connections.<br>Timing issue.|<br>Check the filter and its<br>connections.<br>Adjust the filter<br>energization time.|
||5381|External Pre-Charge<br>Failed|DC-link is expected to<br>be externally pre-<br>charged, but the<br>voltage level failed to<br>rise within the timeout<br>period.|Faulty in the external<br>charging system.<br>Timing issue.|Check the external<br>system.<br>Adjust the pre-charge<br>time.|

<span id="page-177"></span>

![](_img/p0177-02.png){width=92px}

|**Group**|**Number**|<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
|0x7082|5378|Main Circuit Breaker<br>Tripped|An external main circuit<br>breaker tripping signal<br>is active.|Fault in the circuit<br>breaker.<br>Tripping signal’s wiring<br>or connection is faulty.|Check the circuit<br>breaker.<br>Check the tripping<br>signal’s wiring and<br>connection.|
||5377|Main Circuit Breaker<br>Feedback Conflict|The two main circuit<br>breaker feedback<br>signals conflict with<br>each other.|Fault in the circuit<br>breaker.<br>One or both feedback<br>signals have faulty<br>wiring or connections.<br>Signal timing issue.|Check the circuit<br>breaker.<br>Check the feedback<br>signals’ wiring and<br>connection.<br>Adjust the feedback<br>fault delay.|
||5376|Main Circuit Breaker<br>Feedback Failure|The main circuit breaker<br>feedback was not<br>received within the<br>timeout limit, or it was<br>lost during operation.|Fault in the circuit<br>breaker.<br>Feedback signal has<br>faulty wiring or<br>connections.<br>Signal timing issue.|Check the circuit<br>breaker.<br>Check the feedback<br>signal’s wiring and<br>connection.<br>Adjust the feedback<br>fault delay.|
|0x70ff|4128|Control Fan Failure|The control board<br>cooling fan is not<br>running at the<br>commanded speed.|Blocked or faulty fan.<br>Faulty fan wiring.|Check the fan's wiring<br>and whether its blocked<br>or polluted. Replace the<br>fan if necessary.|
||4129|Main Fan Failure|The main cooling fan is<br>not following its<br>reference speed.|||
||4130|Internal Fan Failure|The internal fan is<br>running below its<br>reference speed. Check<br>the fan's wiring and<br>whether its blocked or<br>polluted. Replace the<br>fan if necessary.|||
||4133|LCL Fan Speed Fault|LCL cooling fan not<br>tracking commanded<br>output.|||
|0x7500|4638|Drive to Drive<br>Connection Lost|Drive to drive<br>connection is lost.|Fault in the connection<br>between drives.<br>Fault in the extender<br>board.|Check the connection<br>between the drives.<br>Check the status of the<br>extender boards.|
|0x7502|4416|Analog Input Live Zero|A live zero event<br>detected in an analog<br>input terminal.|A faulty wire or<br>connection.|Check the analog input<br>wiring or connections.|
|0x7580|5141|Control Panel<br>Connection Lost|The connection to the<br>control panel was lost.<br>Panel control has been<br>released.|Fault in the panel<br>connection.<br>Error in the panel.|Check the connection to<br>the panel.<br>Check the panel.|
||5142|PC Tool Connection Lost|<br>The connection to the<br>PC tool was lost. PC<br>control has been<br>released.|Fault in the PC<br>connection.<br>Error in the PC software<br>or software was closed.|Check the connection to<br>the PC.<br>Check the status of the<br>PC software.|

<span id="page-178"></span>

![](_img/p0178-02.png){width=92px}

|**Group**|**Number**|<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
|0x8080|<br>5125|Limit Supervision Event<br>1|A user define signal is<br>over/under a<br>|The drive is in an<br>undesirable operating<br>|Check the operating<br>point.|
||5126|Limit Supervision Event<br>2|supervision limit.|point.|Consider applying<br>speed, current, torque,<br>liit|
||5127|Limit Supervision Event<br>3|||or power ms.|
|0x8100|<br>4256|Address Conflict|The fieldbus has<br>identified an Address<br>Conflict on the network<br>which made the device<br>back off.|Two or more devices in<br>the service or fieldbus<br>networks have the same<br>address.|Change the address of<br>the conflicting devices.|
||4257|Ethernet Cable Fault|At link down a<br>measurement is done to<br>measure the distance to<br>the far end of the cable,<br>indicating where the<br>fault has occurred. This<br>warning occurs at<br>distances > 4 m and<br>Link State Change<br>Down. Actual distance<br>shown in detailed info.|<br>The service or fieldbus<br>ethernet connection is<br>faulty due to cable or<br>connection issues.|Check the cables and<br>connections. Utilize the<br>detailed event info.|
||4258|Invalid Fieldbus<br>Configuration|An issue due to an<br>invalid configuration of<br>the fieldbus connection<br>has been detected. See<br>additional detail info.|Features not supported<br>by the device.<br>Mismatch between<br>configured and<br>available features.<br>Modules not available in<br>the device.|<br>Depending on the<br>protocol:<br>Check the custom<br>Modbus®mapping.<br>Check for mismatches in<br>the used device and<br>device description files.|
||4260|Redundant Controller<br>Missing|One or more of the<br>expected fieldbus<br>controllers are missing.||Check the fieldbus<br>connection or the status<br>of the fieldbus master.|
||4261|Fieldbus Topology<br>Mismatch|The current fieldbus<br>topology does not<br>match the topology<br>provided at<br>commissioningtime.|Wiring mistake.<br>Fieldbus master<br>configuration mistake.|Reconfigure the<br>fieldbus master or<br>change the connection<br>between X1/X2 ports.|
||4263|Ethernet Link Status<br>Changed|There has been<br>detected a change of<br>the Ethernet link status.<br>Additional info has<br>details about which port<br>and state.|<br>Event for logging.|No action.|
||4265|Ethernet Redundancy<br>Error|Primary or backup<br>physicalpath is missing.|Connection or cable<br>fault.|Check the connection.<br>Check the interface|
||4266|X1 Cable Redundancy|Indicates that physical<br>path from X1 interface<br>to the controller is<br>missing or wrongly<br>configured.|Wrong interface<br>settings|<br>settings.|
||4267|X2 Cable Redundancy|Indicates that physical<br>path from X2 interface|||

<span id="page-179"></span>

![](_img/p0179-02.png){width=92px}

|**Group**|**Number**|<br>**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
||||to the controller is<br>missing or wrongly<br>configured.|||
||4269|Network Time Protocol|Information of Network<br>Time Protocol server.<br>See detailed info.|Event for logging.|No action.|
||4280|Controller Not in Run|Controller not in RUN<br>state.|Event for logging.|No action.|
||4281|Interface Configuration<br>Change|Interface configuration<br>changed. See detailed<br>info.|Event for logging.|No action.|
|0x8100|5161|Fieldbus Watchdog<br>Supervision|Fieldbus watchdog<br>supervision has<br>detected too long delay<br>between fieldbus data<br>updates.|Fieldbus master has lost<br>control, or the current<br>transferred I/O data<br>from the master is not<br>valid.<br>The fieldbus master is<br>not updatingthe data.|Check the fieldbus<br>connection, the status<br>of any Ethernet switches<br>or the status of the<br>fieldbus master.|
|0x8100|5163|Primary Process Data<br>Timeout|The fieldbus I/O data<br>has not been updating<br>any of the process data<br>monitored by the<br>primary process data<br>monitor(Watchdog1).|This can happen when<br>the direct fieldbus<br>connection to the drive<br>has lost control, or the<br>current received I/O<br>data is not valid.|Check the fieldbus<br>connection directly to<br>the drive or the status of<br>the fieldbus master.|
|0x8100|5165|Fieldbus Faulted|One or more of the<br>Fieldbus I/O<br>connections has failed<br>from any protocol.|An established Fieldbus<br>I/O Connection has<br>been disrupted by, for<br>example, a cable break<br>or power cut of PLC or<br>other infrastructure<br>components.|Check the fieldbus<br>connection or the status<br>of the fieldbus master.|
|0x81fd|4270|No Modbus®TCP<br>Connection|No Modbus®TCP<br>communication is<br>currentlyestablished.|Can happen during<br>startup until first<br>connection is<br>|Establish a connection.|
||4271|No PROFINET®<br>Connection|No PROFINET®I/O<br>communication is<br>currentlyestablished.|established or if all<br>connections have<br>stopped (gracefully or<br>disruptive).||
||4272|No EtherNet/IP®<br>Connection|No EtherNet/IP®<br>communication is<br>currentlyestablished.|||
||4273|No EtherCAT®<br>Connection|No EtherCAT®<br>communication is<br>currentlyestablished.|||
||4282|No Modbus®TCP<br>Connection|No Modbus®RTU<br>communication is<br>currentlyestablished.|||
|0x81fe|4274<br>4275|Loss of Modbus TCP I/O<br>Loss of PROFINET®I/O|One or more of the<br>Fieldbus I/O<br>connections has failed.|Event for logging.|No action.|
||4276|Loss of EtherNet/IP®I/O||||
||4277|Loss of EtherCAT®<br>Connection||||

<span id="page-180"></span>

![](_img/p0180-01.png){width=92px}

## Application Guide

|**Group**|**Number**|**Name**|**Description**|**Possible causes**|**Mitigation Actions**|
|---|---|---|---|---|---|
||4283|Loss of Modbus®RTU<br>Connection||||
|0x81ff|4278<br>4279|Primary Process Data<br>Timeout<br>Secondary Process Data<br>Timeout|The fieldbus I/O data<br>has not been updating<br>any of the process data<br>monitored by the<br>primary process data<br>monitor(Watchdog1/2).|Event for logging.|No action.|
|0xff01|5123|External Event 1|An external signal has<br>activated an event.|An external system is<br>requesting for the drive|Check the external<br>system.|
||5124|External Event 2||to log an event or to<br>stop running.<br>The event triggering<br>signal is faulty.|Check the health of the<br>signal.|
|0xff06|5901|Logic Input Error|Configured input<br>function reports an<br>error.|Warning event. There is<br>an issue with one or<br>more input signals of<br>one or more logic<br>function blocks.|Change the logic<br>configuration.<br>Check theMyDrive®<br>Insight Logic Feature<br>Application Guidefor|
||5902|Logic Output Error|Configured output<br>function reports an<br>error.|Warning event. There is<br>an issue with one or<br>more output signals of<br>one or more logic<br>function blocks.|<br>more information.|
||5903|Logic Block<br>Configuration Error|Logic block<br>configuration is<br>incorrect.|Warning event. One or<br>more logic function<br>blocks have been<br>configured incorrectly.||
||5904|Logic State Error|Logic state handling<br>reports an error.|Warning event. One or<br>more logic states have<br>been configured<br>incorrectly.||

<span id="page-181"></span>

<span id="page-182"></span>

![](_img/p0182-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
