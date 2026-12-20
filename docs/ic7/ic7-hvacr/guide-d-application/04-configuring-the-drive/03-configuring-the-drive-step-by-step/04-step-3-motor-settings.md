# Step 3: Motor Settings

Parameter group 4 Motor is used to specify the motor type and nameplate data, motor control settings, and methods to protect the motor. The required configuration steps depend on the motor type selected. The drive supports these motor types:

- Induction motors

- Permanent magnet (PM) motors

- Synchronous reluctance motors

**NOTICE**

The parameters specified in the motor configuration cannot be adjusted when the motor is running.

1. Configure basic motor data. Go to parameter group 4.2 Motor Data and specify the following:

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.2.1.1|Motor Type|Induction motor, permanent magnet<br>motor, or synchronous reluctance mo-<br>tor.|407|
|4.2.2.1|Nominal Power|See motor nameplate.|405|
|4.2.2.2|Nominal Current|See motor nameplate.|400|
|4.2.2.3|Nominal Speed|See motor nameplate.|402|
|4.2.2.4|Nominal Frequency|See motor nameplate.|403|
|4.2.2.5|Nominal Voltage|See motor nameplate.|401|

<span id="page-50"></span>

NOTE: Changing the product label data causes a reset of the advanced motor data to default values, and the loss of AMA results.

2. Perform Automatic Motor Adaptation (AMA).

The advanced motor data, which are needed for optimal motor control performance and which are described in step 3, can be entered manually or measured and calculated based on AMA. The data measurement must be conducted in standstill with the following parameter:

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.2.1.3|AMA Mode|Motor data|420|

NOTE: AMA requires an active start signal for execution. After AMA is performed, the setting of AMA Mode automatically switches to Off, and a notification must be confirmed. A new start signal is required for starting the motor. This is to avoid an unintended start caused by the active start signal. Consult the _iC7 Series Frequency Converters Installation Safety Guide_ for safety information on unintended start.

NOTE: Running AMA for most motors takes a few seconds, but for synchronous reluctance motors it takes longer (up to 20 minutes for very large motors).

NOTE: If a sine-wave filter is connected to the output of the drive, set parameter 4.2.1.3 AMA Mode to Reduced Motor Data (Rs).

3. Configure the advanced motor data if AMA is not performed. Setting these parameters is recommended for optimal motor control performance.

**Table 10: Asynchronous Induction Motors**

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**<br>**ber**|
|---|---|---|---|
|4.2.3.1|Stator Resistance Rs|AMA result or as on motor nameplate.|408|
|4.2.3.2|Rotor Resistance Rr|AMA result or as on motor nameplate.|409|
|4.2.3.3|Iron Loss Resistance Rfe|AMA result or as on motor nameplate.|413|
|4.2.3.4|Stator Leakage Reactance Xls|AMA result or as on motor nameplate.|440|
|4.2.3.5|Rotor Leakage Resistance Xlr|AMA result or as on motor nameplate.|441|
|4.2.3.6|Magnetizing Reactance Xm|AMA result or as on motor nameplate.|442|

**Table 11: Permanent Magnet Motors**

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.2.4.2|Stator Resistance Rs|AMA result or as on motor nameplate.|408|
|4.2.4.3|d-axis Inductance Ld|AMA result or as on motor nameplate.|417|
|4.2.4.4|d-axis Inductance LdSat|AMA result or as on motor nameplate.|418|

<span id="page-51"></span>

**Table 11: Permanent Magnet Motors -** (continued)

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**<br>**ber**|
|---|---|---|---|
|4.2.4.5|Ld Saturation Point|AMA result or as on motor nameplate.|426|
|4.2.4.6|q-axis Inductance Lq|AMA result or as on motor nameplate.|427|
|4.2.4.7|q-axis Inductance LqSat|AMA result or as on motor nameplate.|422|
|4.2.4.8|Lq Saturation Point|AMA result or as on motor nameplate.|424|
|4.2.4.1|Back EMF|Only for Permanent Magnet Motors.<br>As on motor data sheet, as specified at<br>1000 RPM.|415|

**Table 12: Synchronous Reluctance Motors**

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**<br>**ber**|
|---|---|---|---|
|4.2.5.1|Back EMF|AMA result or as on motor nameplate.|415|
|4.2.5.2|Stator Resistance Rs|AMA result or as on motor nameplate.|408|
|4.2.5.3|d-axis Inductance Ld|AMA result or as on motor nameplate.|417|
|4.2.5.4|d-axis Inductance LdSat|AMA result or as on motor nameplate.|418|
|4.2.5.5|Ld Saturation Point|AMA result or as on motor nameplate.|426|
|4.2.5.6|q-axis Inductance Lq|AMA result or as on motor nameplate.|427|
|4.2.5.7|q-axis Inductance LqSat|AMA result or as on motor nameplate.|422|
|4.2.5.8|Lq Saturation Point|AMA result or as on motor nameplate.|424|

4. Configure motor control.

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.3.1.1|Motor Control Principle|VVC+ Control|2503|
|4.3.3.1|Continuous Rs Estimation|Enabled|428|

NOTE: For motor control principles VVC+ and U/f, the following applies:

- ¢ Configure compensations for slip and different application conditions in parameter group 4.3.4 VVC+ & U/f Settings.

- ¢ Enable and configure Automatic Energy Optimization (AEO) in parameter group 5.3.3 Torque & AEO.

- ¢ For U/f, define the voltage and frequency points in parameter group 4.3.2 U/f Settings as required for the application.

NOTE: Synchronous Reluctance Motors can only operate in Flux Vector Control (FVC+). When the motor type is changed, the control principle is adjusted automatically:

- ¢ **Switching to SynRM** (from IM or PM): the control principle is set to FVC+.

- ¢ **Switching away from SynRM** (to IM or PM): the control principle is set to VVC+.

<span id="page-52"></span>

5. Configure motor thermal protection and other protections.

The Electronic Thermal Relay (ETR) function protects the motor from thermal overload without connecting an external device by estimating the motor temperature based on present load and time. The ETR function meets the relevant requirements of UL 61800-5-1, including the Thermal Memory Retention requirement, and ensures a class 20 protection level. ETR can be configured and the motor thermal load can be viewed using the following parameters:

|**Index**|**Parameter name**|**Parameter setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.5.4|ETR Overtemperature Response|Fault, ramp to coast|2825|
|4.1.16|Motor Thermal Load (ETR)|Varies (Readout)|2951|

The fault 0x7120-4177 Motor Thermal Overload is issued when the motor thermal load reaches 100%.

6. Check motor rotation and perform a test run.

The purpose of the rotation check is to run the motor with a low frequency (5 Hz) and visually inspect the rotation direction.

Perform the check:

- a. Switch the operation of the drive to local mode by pressing the [ _REM/LOC_ ] button of the control panel or by controlling the drive with MyDrive® Insight, in the view _Open device control_ .

- b. Set parameter 4.2.1.7 Motor Rotation Check to On.

The check begins. Messages appearing on the control panel or MyDrive® Insight provide instructions through the process.

The motor keeps rotating until stopped by the [ _Stop_ ] button on the control panel or _STOP_ button in MyDrive® Insight. Once the motor is stopped, the drive asks if the rotation direction must be changed. If necessary, the rotation direction is changed in the background by swapping the output phase sequence in parameter 4.2.1.6 Output Phase Sequence.
