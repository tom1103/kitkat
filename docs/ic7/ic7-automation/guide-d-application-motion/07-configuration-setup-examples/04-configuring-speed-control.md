# 7.4 Configuring Speed Control

This section describes the basic configuration for speed control in open loop.

The following procedure describes the additional steps to control the speed according to the following wiring diagram.

<span id="page-88"></span>

![](../_img/p0088-01.png){width=682px}

**Figure 85: Wiring Diagram Example - Speed Control with Basic I/O**

1. Perform the steps in <u>7.2 Basic Setup of a Drive.</u>

2. Perform the steps in 7.3 <u>Configuring the Motor, Motor Control, and Motor Thermal Protection.</u>

3. Configure the operation mode for speed control.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.4.2.16|Operation Mode|Speed control|2500|
|4.3.1.5|Motor Feedback Mode|Open loop|2502|

4. Configure the type of speed reference used for the Advanced Control Place.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.5.6.2.1|Adv. Speed Reference|Fieldbus reference, Reference 1 input|1915|
|5.5.6.2.2|Adv. Speed Reference Logic|Sum|1916|

5. Configure speed limit settings.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.8.3.1|Positive Speed Limit|1500 RPM|1729|
|5.8.3.2|Negative Speed Limit|-1500 RPM|1728|
|5.8.3.3|Minimum Speed Limit|0 RPM|1722|

<span id="page-89"></span>

6. Configure the ramp.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.8.6.1.1|Ramp Selector|Ramp 1|1100|
|5.8.6.2.1|Ramp 1 Type|Linear ramp|1125|
|5.8.6.2.2|Ramp 1 Accel. Time|5 s.|1101|
|5.8.6.2.3|Ramp 1 Decel. Time|5 s.|1105|

7. Configure the reference and input settings according to the selected reference type.

**Table 21: Reference Settings**

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.8.4.1|Speed Reference 1 Input|Basic I/O T33|501|
|5.8.4.3|Speed Reference 1 Maximum|1500 RPM|1724|
|5.8.4.4|Speed Reference 1 Minimum|0 RPM|1725|

**Table 22: Basic I/O Settings**

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|9.5.2.1|T33 Terminal Mode|Analog input|2020|
|9.5.2.2|T33 Terminal Type|Voltage|2273|
|9.5.2.3|T33 Minimum Value|0 V|2272|
|9.5.2.4|T33 Maximum Value|10 V|2271|

8. Optional: Configure the settings for the Auto Tuning of the speed controller.

For achieving optimal motor control performance, perform an Inertia Estimation or, if the inertia is known, enter the inertia manually with parameter 5.3.2.3 System Inertia.

Also perform an Auto Tuning of the speed controller settings. Auto tuning requires an inertia estimation value. Besides the settings already described, adjust the following:

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.8.11.1|Speed Controller Auto Tuning|Enabled|4546|
|5.3.2.1|Inertia Estimation Mode|Without load profile|668|

NOTE: The recommended setting for parameter 5.3.2.1 Inertia Estimation Mode depends on the torque characteristic configured with parameter 5.3.3.1 Torque Characteristic. Select Without load profile if there is a constant torque load, and With profile for a variable torque load.

9. To start the tuning process, apply a start signal to terminal 13 of the Basic I/O.

<span id="page-90"></span>
