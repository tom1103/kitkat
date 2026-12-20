# 7.5 Configuring Torque Control

While the drive is in torque control, the motor speed is monitored but not controlled. Therefore, motor speed can reach the speed limits, when the load, application, or upper system are not within the speed limits. For this reason, it is important to set the limits of the output frequency as described in 7.4 <u>Configuring Speed Control. Since speed ramps can also be used as limiting factor, check the ramp settings</u> in step 6 of <u>7.4 Configuring Speed Control. Torque control is only available with the motor control principle FVC+.</u>

The procedure is described according to the following wiring diagram.

![](../_img/p0090-04.png){width=682px}

**Figure 86: Wiring Diagram Example - Torque Control with Basic I/O**

1. Perform the steps in <u>7.2 Basic Setup of a Drive.</u>

2. Perform the steps in 7.3 <u>Configuring the Motor, Motor Control, and Motor Thermal Protection.</u>

3. Configure the operation mode for torque control.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.4.2.16|Operation Mode|Torque control|2500|

4. Configure the type of torque reference used for the Advanced Control Place.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.5.6.2.4|Adv. Torque Reference|Fieldbus reference, Reference 1 input|1929|
|5.5.6.2.5|Adv. Torque Reference Logic|Sum|1919|

5. Configure the torque limit settings. The torque limits are active in all operation modes.

<span id="page-91"></span>

- ¢ For simple torque limit settings regardless of what quadrant is used, set the overall maximum allowed torque.

|**Index**|**Parameter name**|**Parameter number**|
|---|---|---|
|5.9.2.1|Maximum Torque Limit|1823|

- ¢ For more advanced torque limits, set each quadrant individually with the following parameters.

NOTE: If 4 quadrant torque adjustments are needed, the maximum torque limit parameter must be set to the maximum value.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.9.2.2|Positive Torque Limit|150%|1810|
|5.9.2.3|Negative Torque Limit|-150%|1811|
|5.9.2.4|Motoring Torque Limit|100%|1321|
|5.9.2.5|Regenerative Torque Limit|100%|1323|
|5.9.2.6|Speed Limit Mode Torque Ctrl.|Pos./Neg. speed limit|2332|

See more information about flexible limit modes in 6.6.9.3 Limits (Menu Index 5.9.2).

![](../_img/p0091-07.png){width=638px}

**Figure 87: Torque Control Limits**

6. Configure the reference settings and terminals used for the reference signal.

**Table 23: Reference Settings**

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.9.3.1|Torque Reference 1 Input|Basic I/O T33|4534|
|5.9.3.3|Torque Reference 1 Maximum|100%|4530|
|5.9.3.4|Torque Reference 1 Minimum|0%|4531|
|5.9.3.14|Torque Reference Ramp Time|10 s.|2330|

<span id="page-92"></span>

**Table 24: Basic I/O Settings**

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|9.5.2.1|T33 Terminal Mode|Analog input|2020|
|9.5.2.2|T33 Terminal Type|Voltage|2273|
|9.5.2.3|T33 Minimum Value|0 V|2272|
|9.5.2.4|T33 Maximum Value|10 V|2271|
