# 9.5 Event Groups

The event group numbers are based on the standardized codes as stated in IEC 61800-7-201 with some additions. The groups cover the following categories:

**Table 111: Event Groups**

|**Group number**|**Category**|
|---|---|
|20FFh|Short-term current injection|
|2110h|Short circuit/earth leakage|
|2212h|Short circuit|
|2221h, 2222h|Overcurrent (mains side)|
|2310h, 2311h|Overcurrent (motor side)|
|2330h|Earth leakage (motor side)|
|2340h|Short circuit (motor side)|
|23FEh|Current imbalance between units|
|23FFh|Motor disconnected|
|3110h|Mains undervoltage|
|3120h|Mains overvoltage|
|3130h|Mains phase missing|
|3140h|Mains frequency|
|3211h, 3212h|DC-link undervoltage|
|32FFh|DC-link imbalance|
|4110h|Temperature - Ambient high|
|4210h, 4220h|Temperature - Brake chopper|
|4280h, 4281h, 42FFh|Temperature - External component|

<span id="page-426"></span>

**Table 111: Event Groups -** (continued)

|**Group number**|**Category**|
|---|---|
|4310h|Temperature - Unit - High|
|4320h|Temperature - Unit - Low|
|4380h|Temperature - Cooling module|
|43FEh|Temperature - Control board|
|43FFh|Temperature - Imbalance|
|4480h|Temperature - External filter|
|5100h|External 24 V supply|
|5112h, 5114h, 5118h|Supply voltage - Low|
|51FEh, 51FFh|Gate driver fault|
|5210h|Measurement circuit|
|5400h|Power section|
|5480h|AFE fault|
|54FEh|STO activated or fault|
|54FFh|DC link fault|
|5530h|Hardware memory - EEPROM|
|6100h|Internal software|
|6180h|Event simulation|
|6181h|Unknown I/O selection|
|61F7h|Low storage space|
|61FBh|Internal communication error|
|61FCh|High-speed bus fault|
|61FFh|Functional safety fault|
|6320h|Parameter error|
|7012h|Motor feedback|
|7080h|Mechanical brake|
|70FFh|Fan fault|
|7110h|Brake chopper|
|7113h|Brake chopper - Protection|
|7120h|Motor|
|7122h|Motor - Fault|
|72FFh|Feedback option fault|
|7310h|Sensor - Speed|
|7500h|Communication|
|7580h|Lost connection|
|8100h|Fieldbus communication|
|81FDh|Missing fieldbus connection|

<span id="page-427"></span>

**Table 111: Event Groups -** (continued)

|**Group number**|**Category**|
|---|---|
|81FEh|Fieldbus connection lost|
|81FFh|Fieldbus process data timeout|
|8331h|Torque fault|
|8400h|Speed controller|
|8611h|Positioning controller - Following error|
|8612h|Positioning controller - Reference limit|
|9080h|Lost load|
|F004h|Inertia estimation|
|FF01h|External exception|
|FF02h|Preventive maintenance|
|FF06h|Logic|

Multiple fault codes can be assigned in each group. The fault codes are identified with a unique number. More details on each event are found in the events summary table.
