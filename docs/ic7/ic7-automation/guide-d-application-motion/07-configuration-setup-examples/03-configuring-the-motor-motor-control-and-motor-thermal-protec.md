# 7.3 Configuring the Motor, Motor Control, and Motor Thermal Protection

The required configuration steps depend on the motor type selected in parameter 4.2.1.1 Motor Type.

**NOTICE**

The parameters specified in motor configuration cannot be adjusted when the motor is running.

1. Configure basic motor data. Go to Parameter group 4 and specify the following:

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.2.1.1|Motor Type|Induction motor, Permanent magnet<br>motor, or Synchronous reluctance motor|407|
|4.2.2.1|Nominal Power|As on motor product label.|405|
|4.2.2.2|Nominal Current|As on motor product label.|400|

<span id="page-85"></span>

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.2.2.3|Nominal Speed|As on motor product label.|402|
|4.2.2.4|Nominal Frequency|As on motor product label.|403|
|4.2.2.5|Nominal Voltage|As on motor product label.|401|

   - NOTE: Changing the product label data causes a reset of the advanced motor data to default values, and the loss of AMA results.

2. Perform Automatic Motor Adaptation (AMA).

The advanced motor data, which are needed for optimal motor control performance and which are described in step 3, can be entered manually or measured and calculated based on AMA. The data measurement must be conducted in standstill with the following parameter:

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.2.1.3|AMA Mode|Motor data|420|

NOTE: AMA requires an active start signal for execution. After AMA is performed, the setting of AMA Mode automatically switches to Off, and a notification must be confirmed. A new start signal is required for starting the motor. This is to avoid an unintended start caused by the active start signal. Consult the iC7 Series Frequency Converters Installation Safety Guide for safety information on unintended start.

NOTE: Running AMA for most motors takes a few seconds, but for synchronous reluctance motors of 11 kW or larger, it takes approximately 23 minutes.

3. Configure the advanced motor data if AMA is not performed. Setting these parameters is recommended for optimal motor control performance.

**Table 19: Asynchronous Induction Motors**

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**<br>**ber**|
|---|---|---|---|
|4.2.3.1|Stator Resistance Rs|Result of AMA or as on motor data<br>sheet.|408|
|4.2.3.2|Rotor Resistance Rr|Result of AMA or as on motor data<br>sheet.|409|
|4.2.3.3|Iron Loss Resistance Rfe|Result of AMA or as on motor data<br>sheet.|413|
|4.2.3.4|Stator Leakage Reactance Xls|Result of AMA or as on motor data<br>sheet.|440|
|4.2.3.5|Rotor Leakage Resistance Xlr|Result of AMA or as on motor data<br>sheet.|441|
|4.2.3.6|Magnetizing Reactance Xm|Result of AMA or as on motor data<br>sheet.|442|

<span id="page-86"></span>

**Table 20: Permanent Magnet Motors and Synchronous Reluctance Motors**

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**<br>**ber**|
|---|---|---|---|
|4.2.4.2|Stator Resistance Rs|Result of AMA or as on motor product<br>label.|408|
|4.2.4.3|d-axis Inductance Ld|Result of AMA or as on motor product<br>label.|417|
|4.2.4.4|d-axis Inductance LdSat|Result of AMA or as on motor product<br>label.|418|
|4.2.4.5|Ld Saturation Point|Result of AMA or as on motor product<br>label.|426|
|4.2.4.6|q-axis Inductance Lq|Result of AMA or as on motor product<br>label.|427|
|4.2.4.7|q-axis Inductance LqSat|Result of AMA or as on motor product<br>label.|422|
|4.2.4.8|Lq Saturation Point|Result of AMA or as on motor product<br>label.|424|
|4.2.4.1|Back EMF|Only for Permanent Magnet Motors. As<br>stated on motor data sheet, as specified<br>at 1000 RPM.|415|

NOTE:

For PM motors, once an AMA has been executed, the drive tries to calculate the back EMF constant for the motor. To improve motor control, it is advisable to replace the calculated value from the AMA with the value from the motor name plate or data sheet.

The back EMF constant must be typed in as line-line RMS voltage at 1000 RPM.

If the value is not available for the motor speed of 1000 RPM, calculate the correct value. For example, if the back EMF is 320 V at 1800 RPM, it can be calculated at 1000 RPM:

Back EMF = (Voltage/RPM)x1000 = (320/1800)x1000 = 178

It is also possible to measure the back EMF constant with the drive by operating the motor faster than 15% of the nominal speed and then applying a coast signal. The value can then be read out in parameter 4.1.29 Back EMF Measured Coast. The measured value can then be manually transferred to parameter 4.2.4.1 Back EMF.

4. Configure motor control.

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.3.1.1|Motor Control Principle|FVC+ Control|2503|
|4.3.3.1|Continuous Rs Estimation|Enabled|428|

To configure FVC+ control to a synchronous reluctance motor, additional parameters must be set. Setting 5.8.7.2 Estimated Speed Filter Tc and 5.8.2.1.2 Speed Controller Kp FVC+ stabilize the control, and setting 5.8.2.2.1 Virtual Friction Gain dampens the speed response.

<span id="page-87"></span>

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.3.3.5|Low-speed Mode|Low speed minimum current|2816|
|4.3.3.11|Minimum Current Speed Threshold|17700 RPM|2838|
|5.8.7.2|Estimated Speed Filter Tc|30 ms|4545|
|5.8.2.1.2|Speed Controller Kp FVC+|2.00 %/Hz|4020|
|5.8.2.2.1|Virtual Friction Gain|5.0|4549|

NOTE:  For motor control principles VVC+ and U/f, the following applies:

   - ¢ Configure compensations for slip and different application conditions in parameter group 4.3.4 VVC+ & U/f Settings.

   - ¢ Enable and configure Automatic Energy Optimization (AEO) in parameter group 5.3.3 Torque & AEO.

   - ¢ For U/f, define the voltage and frequency points in parameter group 4.3.2 U/f Settings as required for the application.

5. Configure motor thermal protection.

The Electronic Thermal Relay (ETR) function protects the motor from thermal overload without connecting an external device, by estimating the motor temperature based on present load and time. The ETR function meets the relevant requirements of UL 61800-5-1, including the Thermal Memory Retention requirement, and ensures a class 20 protection level. ETR can be configured and the motor thermal load can be viewed using the following parameters:

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.5.4|ETR Overtemperature Response|Fault, ramp to coast|2825|
|4.1.16|Motor Thermal Load (ETR)|Varies (Readout)|2951|

The fault 0x7120-4177 Motor Thermal Overload is issued when the motor thermal load has reached 100%.
