# 8.7.3 Group 5.2 Protection

## 8.7.3.1 Group 5.2.1 Cooling Monitor

### P 5.2.1.1 Cooling Monitor Input

Select the input for the negated cooling monitor signal.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2400|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

#### <u>8.2.5 I/O Addressing.</u>

### P 5.2.1.2 Cooling Monitor Fault Delay

Set a delay before the cooling monitor issues a fault. Only valid if fault is selected.

|**Default Value:**<br>3|**Parameter Type:**|Range (0 — 100)|
|---|---|---|
|**Parameter Number:**<br>2401|**Unit:**|s|

![](../../_img/p0184-15.png){width=701px}

<span id="page-185"></span>

|**Data Type:**<br>REAL<br>**Access Type:**|Read/Write|
|---|---|

### P 5.2.1.3 Cooling Monitor Response

Select the response to a missing cooling monitor signal. The response is selected for both stopped and running states.

|**Default Value:**|2 (Warning, Fault after Timeout while|**Parameter Type:**|Selection|
|---|---|---|---|
||running)|||
|**Parameter Number:**|2402|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Warning while running|The drive issues a warning if the drive is in running state.|
|1|Warning|Drive issues a warning immediately.|
|2|Warning, Fault after Timeout while running|Drive issues a warning immediately, and if the drive is running, the<br>warning escalates into a fault after a timeout.|
|3|Warning and Fault after Timeout while<br>running|When stopped, no response is given. When running, the drive<br>issues a warning immediately. The warning escalates into a fault<br>after a timeout.|

## 8.7.3.2 Group 5.2.2 External Event

Events can be issued via an external signal with the parameters of the External Event parameter group. The event can be delayed with parameters 5.2.2.9 External Event 1 Delay and 5.2.2.10 External Event 2 Delay.

### P 5.2.2.1 External Event 1 Input

Select an input for the external event.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4557|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.2.3 External Event 1 Response

Select the response to an external event.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4559|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|

![](../../_img/p0185-18.png){width=720px}

<span id="page-186"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 5.2.2.4 External Event 2 Input

Select an input for the external event.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4560|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.2.6 External Event 2 Response

Select the response to an external event.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4562|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 5.2.2.7 External Event Active Output

Select an output indicating an external event.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5184|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.2.9 External Event 1 Delay

Set the time delay before external event 1 is raised.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 600)|
|---|---|---|

<span id="page-187"></span>

|**Parameter Number:**<br>4592|**Unit:**|s|
|---|---|---|
|**Data Type:**<br>REAL<br>5.2.2.10 External Event 2 Delay<br>et the time delay before external event 2 is raised.|**Access Type:**|Read/Write|
|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 600)|
|**Parameter Number:**<br>4593|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.2.2.10 External Event 2 Delay

Set the time delay before external event 2 is raised.

## 8.7.3.3 Group 5.2.3 Measured Temp. Protection

### 8.7.3.3.1 Group 5.2.3.1 Measured Temp. Protection Status

### P 5.2.3.1.1 Protection 1 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5200|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.2 Protection 2 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5201|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.3 Protection 3 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5202|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.4 Protection 4 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5203|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.5 Protection 5 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**<br>NA|**Parameter Type:**|Range|(-300 — 300)|
|---|---|---|---|
|**Parameter Number:**<br>5204|**Unit:**|°C||

<span id="page-188"></span>

|**Data Type:**<br>5.2.3.1.6 Protection<br>hows the temperatur|REAL<br>6 Temp.<br>e measured for the temperature protection.|**Access Type:**|Read Only|
|---|---|---|---|
|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|**Parameter Number:**|5205|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.6 Protection 6 Temp.

Shows the temperature measured for the temperature protection.

### 8.7.3.3.2 Group 5.2.3.2 Temp. 1 Protection

### P 5.2.3.2.1 Temp. 1 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5206|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.2.2 Temp. 1 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5207|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.2.3 Temp. 1 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5208|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.2.4 Temp. 1 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5209|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-189"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### 8.7.3.3.3 Group 5.2.3.3 Temp. 2 Protection

### P 5.2.3.3.1 Temp. 2 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5210|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.3.2 Temp. 2 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5211|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.3.3 Temp. 2 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5212|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 5.2.3.3.4 Temp. 2 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5213|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

<span id="page-190"></span>

### 8.7.3.3.4 Group 5.2.3.4 Temp. 3 Protection

### P 5.2.3.4.1 Temp. 3 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5214|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.4.2 Temp. 3 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5215|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.4.3 Temp. 3 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5216|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.4.4 Temp. 3 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5217|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### 8.7.3.3.5 Group 5.2.3.5 Temp. 4 Protection

### P 5.2.3.5.1 Temp. 4 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5218|**Unit:**|–|

![](../../_img/p0190-21.png){width=701px}

<span id="page-191"></span>

|**Data Type:**<br>UINT|**Access Type:**|Read/Write|
|---|---|---|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.5.2 Temp. 4 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5219|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.5.3 Temp. 4 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5220|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.5.4 Temp. 4 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5221|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### 8.7.3.3.6 Group 5.2.3.6 Temp. 5 Protection

### P 5.2.3.6.1 Temp. 5 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5222|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

P 5.2.3.6.2 Temp. 5 Limit 1

<span id="page-192"></span>

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5223|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.6.3 Temp. 5 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5224|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.6.4 Temp. 5 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5225|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### 8.7.3.3.7 Group 5.2.3.7 Temp. 6 Protection

### P 5.2.3.7.1 Temp. 6 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5226|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.7.2 Temp. 6 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5227|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.7.3 Temp. 6 Limit 2

<span id="page-193"></span>

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5228|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.7.4 Temp. 6 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5229|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

## 8.7.3.4 Group 5.2.4 Motor Temperature Estimation

### P 5.2.4.1 Motor Temperature Estimate

Enables the estimated motor temperature calculation. The temperature is calculated by the drive’s thermal model based on motor current, speed, and the following parameters.

|**Default Value:**|false|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1015|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.2.4.2 Motor Ambient Temperature

Set the ambient temperature at the installation location of the motor. This value is used for the motor thermal model calculation.

|**Default Value:**|40|**Parameter Type:**|Range (-60 — 80)|
|---|---|---|---|
|**Parameter Number:**|1009|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.4.3 Motor Insulation Class

Set the insulation class of the motor. The insulation class determines the maximum permissible winding temperature of the motor.

|**Default Value:**<br>4 (Class F)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-194"></span>

|**Parameter Number:**|1010|**Unit:**<br>–|
|---|---|---|
|**Data Type:**<br>he following are the s|UINT<br>elections for the parameter.|**Access Type:**<br>Read/Write|
|**Selection Number**|**Selection Name**|**Selection Description**|
|1|Class A|The fault level is set according to the requirements for insulation<br>class A, based on the configured ambient temperature.|
|2|Class B|The fault level is set according to the requirements for insulation<br>class B, based on the configured ambient temperature.|
|3|Class E|The fault level is set according to the requirements for insulation<br>class E, based on the configured ambient temperature.|
|4|Class F|The fault level is set according to the requirements for insulation<br>class F, based on the configured ambient temperature.|
|5|Class H|The fault level is set according to the requirements for insulation<br>class H, based on the configured ambient temperature.|

The following are the selections for the parameter.

### P 5.2.4.4 Motor Duty Factor

Set the thermal duty factor of the motor. For example, if set to 130%, the motor reaches its nominal temperature at 130% of the rated motor current.

|**Default Value:**|100|**Parameter Type:**|Range (5 — 200)|
|---|---|---|---|
|**Parameter Number:**|1011|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.4.5 Zero-Speed Cooling Factor

Set the motor cooling factor at zero speed (standstill). The default value corresponds to a motor without external forced cooling. If the motor is equipped with an external cooling fan, this value must be increased accordingly.

|**Default Value:**|40|**Parameter Type:**|Range (1 — 150)|
|---|---|---|---|
|**Parameter Number:**|1012|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.4.6 Motor Thermal Time Constant

Set the motor thermal time constant. This value represents the time required for the motor temperature to reach approximately 63% of its final steady-state value following a step change in load.

|**Default Value:**|40|**Parameter Type:**|Range (1 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1013|**Unit:**|min|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.4.7 Estimated Motor Temperature Response

Set the drive response when the estimated motor temperature reaches the fault level. The fault level is determined by the configured motor insulation class.

|**Default Value:**<br>0 (No response)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-195"></span>

|**Parameter Number:**|1016|**Unit:**<br>–|
|---|---|---|
|**Data Type:**<br>he following are the s|UINT<br>elections for the parameter.|**Access Type:**<br>Read/Write|
|**Selection Number**|**Selection Name**|**Selection Description**|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

The following are the selections for the parameter.

## 8.7.3.5 Group 5.2.6 Blocked Rotor Detection

Use the blocked rotor detection function to detect if the rotor is blocked by the application. This feature can protect the motor or application and identify if something is preventing the drive from ramping up the motor to the desired speed reference. If the motor is running in either torque or current limit for the set detection time, the blocked rotor function triggers an event. The function only is active in the speed range from 0 up to the set blocked rotor maximum speed.

### P 5.2.6.1 Blocked Rotor Response

Select how the drive responds when detecting a blocked rotor.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2370|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|3|Warning|The drive issues a warning.|
|1|Fault|The drive issues a fault and coasts the motor.|

### P 5.2.6.2 Blocked Rotor Max. Speed

Set the maximum speed for checking for a blocked rotor.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2371|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.6.3 Blocked Rotor Detection Time

Set the duration that the rotor can be blocked before a response is triggered.

|**Default Value:**|0.5|**Parameter Type:**|Range (0.1 — 100)|
|---|---|---|---|
|**Parameter Number:**|2372|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-196"></span>

## 8.7.3.6 Group 5.2.7 Lost Load Detection

### P 5.2.7.1 Lost-load Response

Select an action for the lost-load detection. The lost-load detection is active if the motor speed is above 15 Hz.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9072|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 5.2.7.2 Lost-load Detection Torque Level

Set the minimum allowed torque level in % of nominal motor torque. The lost-load detection can be activated below the set level.

|**Default Value:**|10|**Parameter Type:**|Range (5 — 100)|
|---|---|---|---|
|**Parameter Number:**|9070|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.7.3 Lost-load Detection Delay

Set the minimum duration that the torque has to be below the detection limit before activating the lost-load exception.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|9071|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.3.7 Group 5.2.9 HMI Connection Loss

### P 5.2.9.1 HMI Connection Loss Response

Select the response after connection is lost to the control panel or PC tool while they are in control. The response occurs after the timeout defined with 5.2.9.2 HMI Connection Loss Delay. If Fault is selected, then the control place switches to REM when HMI connection loss happens.

|**Default Value:**|10 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5420|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-197"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|Event will raise a warning and be added to event history log.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 5.2.9.2 HMI Connection Loss Delay

Set the delay before the selected response is triggered after the drive loses connection to control panel or PC tool.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 120)|
|---|---|---|---|
|**Parameter Number:**|5421|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.3.8 Group 5.2.15 Live Zero

### P 5.2.15.2 Live Zero Response

Select the drive response to a missing input signal (live zero).

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4555|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No Action|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|10|Fault|The drive issues a fault.|

## 8.7.3.9 Group 5.2.16 Feedback Handling

### P 5.2.16.1 Failure Handling Response

Select the drive response to an encoder/resolver failure.

|**Default Value:**|10 (Coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4600|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-198"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Switch to Open Loop and Continue|The drive switches to open loop operation and continues running.|
|9|Switch to Open Loop and Ramp to Stop|The drive switches to open loop operation and ramps down to|
|||stop.|
|10|Coast|The drive coasts the motor.|
