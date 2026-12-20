# 5.20 Parameter Group 21- Extended Closed Loop

## 5.20.1 Introduction to Extended Closed Loop

The FC 202 offers 3 extended closed-loop PID controllers in addition to the PID controller. These can be configured independently either to control external actuators (valves, dampers, and so on) or to be used with the internal PID controller to improve the dynamic responses to setpoint changes or load disturbances.

The extended closed-loop PID controllers may be interconnected or connected to the PID closed-loop controller to form a dual-loop configuration.

To control a modulating device, for example a valve motor, that device must be a positioning servo motor with built-in electronics accepting either a 0–10 V (signal from VLT® Analog I/O Option MCB 109) or a 0/4–20 mA (signal from control card and/or VLT® General Purpose I/O MCB 101) control signal. The output function can be programmed in the following parameters:

- Control card, terminal 42: Parameter 6-50 Terminal 42 Output (settings [113]...[115] or [149]...[151], Ext. Closed Loop 1/2/3)

- VLT® General Purpose I/O MCB 101, terminal X30/8: Parameter 6-60 Terminal X30/8 Output (settings [113]...[115] or [149]...[151], Ext. Closed Loop 1/2/3)

- VLT® Analog I/O Option MCB 109, terminal X42/7....11: Parameter 26-40 Terminal X42/7 Output, parameter 26-50 Terminal X42/9 Output, parameter 26-60 Terminal X42/11 Output (settings [113]...[115], Ext. Closed Loop 1/2/3)

VLT® General Purpose I/O MCB 101 and VLT® Analog I/O Option MCB 109 are optional cards.

## 5.20.2 21-0* Extended CL Autotuning

The extended closed-loop PID controllers can each be autotuned, which simplifies and saves time during commissioning, while ensuring accurate PID control adjustment.

To use PID autotuning, configure the relevant extended PID controller for the application.

Use a graphical LCP to react to messages during the autotuning sequence.

When enabling autotuning, parameter 21-09 PID Autotuning puts the relevant PID controller into PID autotuning mode. The LCP then provides on-screen instructions.

PID autotuning introduces step changes and then monitors the feedback. Based on the feedback response, the following required values are calculated:

- PID proportional gain

   - ¢ Parameter 21-21 Ext. 1 Proportional Gain for EXT CL 1.

   - ¢ Parameter 21-41 Ext. 2 Proportional Gain for EXT CL 2.

   - ¢ Parameter 21-61 Ext. 3 Proportional Gain for EXT CL 3.

- Integral time

   - ¢ Parameter 21-22 Ext. 1 Integral Time for EXT CL 1.

   - ¢ Parameter 21-42 Ext. 2 Integral Time for EXT CL 2.

   - ¢ Parameter 21-62 Ext. 3 Integral Time for EXT CL 3.

The PID differentiation time is set to 0 in the following parameters:

- Parameter 21-23 Ext. 1 Differentiation Time for EXT CL 1.

- Parameter 21-43 Ext. 2 Differentiation Time for EXT CL 2.

- Parameter 21-63 Ext. 3 Differentiation Time for EXT CL 3.

- Parameter 21-20 Ext. 1 Normal/Inverse Control for EXT CL 1.

- Parameter 21-40 Ext. 2 Normal/Inverse Control for EXT CL 2.

<span id="page-442"></span>

- Parameter 21-60 Ext. 3 Normal/Inverse Control for EXT CL 3.

These calculated values are presented on the LCP and can either be accepted or rejected. Once accepted, the values are written to the relevant parameters, and PID autotuning mode is disabled in parameter 21-09 PID Autotuning.

Depending on the system being controlled, the time required to carry out PID autotuning could be several minutes.

Before activating the PID autotuning, remove excessive feedback sensor noise by using the input filter (parameter groups 5-5* Pulse Input, 6-** Analog In/Out, and 26-** Analog I/O Option MCB 109, terminal 53/54 filter time constant, and pulse filter time constant #29/33).

### 21-00 Closed Loop Type

|**Default value:**|[0] Auto|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter defines the application response. The default mode should be sufficient for most applications. If the relative application speed is known, it can be selected here. This decreases the time needed for carrying out PID autotuning.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0*]|Auto||
|[1]|Fast pressure||
|[2]|Slow pressure||
|[3]|Fast temperature||
|[4]|Slow temperature||

### 21-01 PID Performance

|**Default value:**|[0] Normal|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|2 setups|**Convertion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0*]|Normal|Normal setting for this parameter is suitable for pressure control in<br>fan systems.|
|[1]|Fast|Fast setting would generally be used in pumping systems where a<br>faster control response is desirable.|

### 21-02 PID Output Change

|**Default value:**|0.10|**Parameter type:**|Range, 0.01 - 0.50|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter sets the magnitude of step change during auto tuning. The value is a percentage of full operating range. That is, if the maximum analog output voltage is set to 10 V, 0.10 is 10% of 10 V, which is 1 V. Set this parameter to a value resulting in feedback changes of 10–20% for best tuning accuracy.

<span id="page-443"></span>

### 21-03 Minimum Feedback Level

|**Default value:**|-999999.999|**Parameter type:**|Range, -999999.999 - par. 21-04|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the minimum allowable feedback level in user units as defined:

- Parameter 21-10 Ext. 1 Ref./Feedback Unit for EXT CL 1.

- Parameter 21-30 Ext. 2 Ref./Feedback Unit for EXT CL 2.

- Parameter 21-50 Ext. Ref./Feedback Unit EXT CL.

If the level drops below parameter 21-03 Minimum Feedback Level, PID auto tuning is aborted, and an error message appears in the display.

### 21-04 Maximum Feedback Level

|**Default value:**|999999.999|**Parameter type:**|Range, Par. 21-03 - 999999.999|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the maximum allowable feedback level in user units as defined:

- Parameter 21-10 Ext. 1 Ref./Feedback Unit for EXT CL 1.

- Parameter 21-30 Ext. 2 Ref./Feedback Unit for EXT CL 2.

- Parameter 21-50 Ext. Ref./Feedback Unit EXT CL.

If the level rises above parameter 21-04 Maximum Feedback Level, PID autotuning is aborted, and an error message appears in the display.

### 21-09 PID Autotuning

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter enables selection of the extended PID controller to be autotuned and starts the PID autotuning for that controller. Once the autotuning has successfully completed, and the settings have been accepted or rejected with [ _OK_ ] or [ _Cancel_ ] when autotuning has ended, this parameter resets to [0] Disabled.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0*]|Disabled||
|[1]|Enabled EXT CL 1 PID||
|[2]|Enabled EXT CL 2 PID||
|[3]|Enabled EXT CL 3 PID||

<span id="page-444"></span>

## 5.20.3 21-1* Closed Loop Ref/Feedback

![](../_img/p0444-02.png){width=684px}

### 21-10 Ext. 1 Ref./Feedback Unit

|**Default value:**|[0] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0444-05.png){width=362px}

Select the unit for the reference and feedback.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[1]|%||
|[5]|PPM||
|[10]|1/min||
|[11]|RPM||
|[12]|Pulse/s||
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||
|[25]|m<sup>3</sup>/h||
|[30]|kg/s||
|[31]|kg/min||
|[32]|kg/h||

![](../_img/p0444-08.png){width=701px}

<span id="page-445"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[33]|t/min||
|[34]|t/h||
|[40]|m/s||
|[41]|m/min||
|[45]|m||
|[60]|°C||
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||
|[75]|mm Hg||
|[80]|kW||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|ft/s||
|[141]|ft/min||
|[145]|ft||
|[160]|°F||
|[170]|psi||
|[171]|lb/in<sup>2</sup>||
|[172]|in WG||
|[173]|ft WG||
|[174]|in HG||
|[180]|hp||

<span id="page-446"></span>

### 21-11 Ext. 1 Minimum Reference

|**Default value:**|0 ExtPID1Unit|**Parameter type:**|Range, -999999.999 - par. 21-12|
|---|---|---|---|
||||Ext.PID1Unit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Select the minimum reference for the closed-loop 1 controller.

### 21-12 Ext. Maximum Reference

|**Default value:**|100 ExtPID1Unit|**Parameter type:**|Range, par. 21-11 - 999999.999|
|---|---|---|---|
||||Ext.PID1Unit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

**NOTE:** Set the value for parameter 21-12 Ext. 1 Maximum Reference before setting the values for the PID controller in parameter group 20-9* PID Controller.

Select the maximum reference for the closed-loop 1 controller. The dynamics of the PID controller depend on the value set in this parameter. See also parameter 21-21 Ext. 1 Proportional Gain.

### 21-13 Ext. 1 Reference Source

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** If feedback is not used, set its source to [0] No function. Parameter 20-20 Feedback Function determines how the PID controller uses the 3 possible feedbacks.

This parameter defines which input on the drive should be treated as the source of the reference signal for the closed-loop 1 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function|Use this selection if feedback is not used.|
|[1]|Analog input 53||
|[2]|Analog input 54||
|[7]|Analog input X30/11||
|[8]|Analog input X30/12||
|[11]|Local bus reference||
|[20]|Digital pot. meter||
|[21]|Analog input X30/11||
|[22]|Analog input X30/12||
|[23]|Analog input X42/1||

![](../_img/p0446-13.png){width=701px}

<span id="page-447"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[24]|Analog input X42/3|||
|[25]|Analog input X42/5|||
|[29]|Analog input X48/2|||
|[30]|Ext. closed loop 1|||
|[31]|Ext. closed loop 2|||
|[32]|Ext. closed loop 3|||
|[33]|PCD bus reference|||
|[35]|Digital input select|||
|[37]|Analog input X49/1|||
|[38]|Analog input X49/3|||
|[39]|Analog input X49/5|||
|[133]<br>**1-14 Ext. 1 Feed**|Fieldbus REF 1<br>**back Source**|||
|**Default value:**|[0] No function|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 21-14 Ext. 1 Feedback Source

This parameter defines which input on the drive should be treated as the source of the feedback signal for the closed-loop 1 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[1]|Analog input 53||
|[2]|Analog input 54||
|[3]|Pulse input 29||
|[4]|Pulse input 33||
|[7]|Analog input X30/11||
|[8]|Analog input X30/12||
|[9]|Analog input X42/1||
|[10]|Analog input X42/3||
|[11]|Analog input X42/5||
|[15]|Analog input X48/2||
|[16]|Analog input X49/1||
|[17]|Analog input X49/3||
|[18]|Analog input X49/5||
|[99]|Normal feedback||
|[100]|Bus feedback 1||
|[101]|Bus feedback 2||

![](../_img/p0447-05.png){width=702px}

<span id="page-448"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[102]|Bus feedback 3||
|[104]|Sensorless flow|Requires setup by VLT® Motion Control Tool MCT 10 with<br>sensorless plug-in.|
|[105]|Sensorless pressure|Requires setup by VLT® Motion Control Tool MCT 10 with<br>sensorless plug-in.|
|[200]|Ext. closed loop 1||
|[201]|Ext. closed loop 2||
|[202]|Ext. closed loop 3||

### 21-15 Ext. 1 Setpoint

|**Default value:**|0 ExtPID1Unit|**Parameter type:**|Range, -999999.999 -|
|---|---|---|---|
||||999999.999 Ext.PID1Unit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

The setpoint reference is used in extended 1 closed loop. Ext. 1 setpoint is added to the value from the Ext. 1 reference source selected in parameter 21-13 Ext. 1 Reference Source.

### 21-17 Ext. Reference [Unit]

|**Default value:**|0 ExtPID1Unit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the reference value for the closed-loop 1 controller.

### 21-18 Ext. 1 Feedback [Unit]

|**Default value:**|0 ExtPID1Unit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the feedback value for the closed-loop 1 controller.

### 21-19 Ext. 1 Output [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the output value for the closed-loop 1 controller.

## 5.20.4 21-2* Closed Loop 1 PID

### 21-20 Ext. 1 Normal/Inverse Control

|**Default value:**|[0] Normal|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../_img/p0448-17.png){width=701px}

<span id="page-449"></span>

|**Data type:**|Uint8|**Change during operation:**|True|
|---|---|---|---|
|**Option**|**Name**|**Description**||
|[0*]|Normal|Reduces the output when feed|back is higher than the reference.|
|[1]<br>**1-21 Ext. 1 Prop**|Inverse<br>**ortional Gain**|Increases the output when fee|dback is higher than the reference.|
|**Default value:**|0.50|**Parameter type:**|Range, 0=Off - 10|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

### 21-21 Ext. 1 Proportional Gain

The proportional gain indicates the number of times the error between the setpoint and the feedback signal is to be applied.

If (error x gain) jumps with a value equal to what is set in parameter 20-14 Maximum Reference/Feedb., the PID controller tries to change the output speed equal to what is set in parameter 4-13 Motor Speed High Limit [RPM]/parameter 4-14 Motor Speed High Limit [Hz]. However, the output speed is limited by this setting. The proportional band (error causing output to change from 0–100%) can be calculated with this formula:

### 21-22 Ext. 1 Integral Time

|**Default value:**|20 s|**Parameter type:**|0.01 - 10000=Off s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Over time, the integrator accumulates a contribution to the output from the PID controller as long as there is a deviation between the reference/setpoint and feedback signals. The contribution is proportional to the size of the deviation. This ensures that the deviation (error) approaches 0. Quick response on any deviation is obtained when the integral time is set to a low value. Setting it too low, however, may cause the control to become unstable. The value set is the time needed for the integrator to add the same contribution as the proportional for a certain deviation. If the value is set to 10000, the controller acts as a pure proportional controller with a P- band based on the value set in parameter 20-93 PID Proportional Gain. When no deviation is present, the output from the proportional controller is 0.

### 21-23 Ext. 1 Differentiation Time

|**Default value:**|0 s|**Parameter type:**|Range, 0=Off - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The differentiator does not react to a constant error. It only provides a gain when the feedback changes. The quicker the feedback changes, the stronger the gain from the differentiator is.

### 21-24 Ext. 1 Dif. Gain Limit

|**Default value:**|5|**Parameter type:**|Range, 1 - 50|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-450"></span>

Set a limit for the differentiator gain (DG). The DG increases if there are fast changes. Limit the DG to obtain a pure differentiator gain when changes are slow and a constant differentiator gain when quick changes occur.

### 21-26 Ext. 1 On Reference Bandwidth

|**Default value:**|5%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the on-reference bandwidth. When the PID control error (the difference between the reference and the feedback) is less than the value of this parameter, the on-reference status bit is high.

## 5.20.5 21-3* Closed Loop 2 Ref/Fb

### 21-30 Ext. 2 Ref./Feedback Unit

|**Default value:**|[0] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0450-08.png){width=362px}

Select the unit for the reference and feedback.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[1]|%||
|[5]|PPM||
|[10]|1/min||
|[11]|RPM||
|[12]|Pulse/s||
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||
|[25]|m<sup>3</sup>/h||
|[30]|kg/s||
|[31]|kg/min||
|[32]|kg/h||
|[33]|t/min||
|[34]|t/h||
|[40]|m/s||
|[41]|m/min||
|[45]|m||
|[60]|°C||

![](../_img/p0450-11.png){width=702px}

<span id="page-451"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||
|[75]|mm Hg||
|[80]|kW||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|ft/s||
|[141]|ft/min||
|[145]|ft||
|[160]|°F||
|[170]|psi||
|[171]|lb/in<sup>2</sup>||
|[172]|in WG||
|[173]|ft WG||
|[174]|in HG||
|[180]|hp||

### 21-31 Ext. 2 Minimum Reference

|**Default value:**|0 ExtPID2Unit|**Parameter type:**|Range, -999999.999 - par. 21-32|
|---|---|---|---|
||||Ext.PID2Unit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Select the minimum reference for the closed-loop 2 controller.

<span id="page-452"></span>

### 21-32 Ext. 2 Maximum Reference

|**Default value:**|100 ExtPID2Unit|**Parameter type:**|Range, par. 21-31 - 999999.999|
|---|---|---|---|
||||Ext.PID1Unit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

**NOTE:** Set the value for parameter 21-32 Ext. 2 Maximum Reference before setting the values for the PID controller in parameter group 20-9* PID Controller.

Select the maximum reference for the closed-loop 1 controller. The dynamics of the PID controller depend on the value set in this parameter. See also parameter 21-41 Ext. 2 Proportional Gain.

### 21-33 Ext. 2 Reference Source

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** If feedback is not used, set its source to [0] No function. Parameter 20-20 Feedback Function determines how the PID controller uses the 3 possible feedbacks.

This parameter defines which input on the drive should be treated as the source of the reference signal for the closed-loop 2 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function|Use this selection if feedback is not used.|
|[1]|Analog input 53||
|[2]|Analog input 54||
|[7]|Analog input X30/11||
|[8]|Analog input X30/12||
|[11]|Local bus reference||
|[20]|Digital pot. meter||
|[21]|Analog input X30/11||
|[22]|Analog input X30/12||
|[23]|Analog input X42/1||
|[24]|Analog input X42/3||
|[25]|Analog input X42/5||
|[29]|Analog input X48/2||
|[30]|Ext. closed loop 1||
|[31]|Ext. closed loop 2||
|[32]|Ext. closed loop 3||
|[33]|PCD bus reference||

![](../_img/p0452-10.png){width=702px}

<span id="page-453"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[35]|Digital input select|||
|[37]|Analog input X49/1|||
|[38]|Analog input X49/3|||
|[39]|Analog input X49/5|||
|[133]<br>**1-34 Ext. 2 Feed**|Fieldbus REF 1<br>**back Source**|||
|**Default value:**|[0] No function|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 21-34 Ext. 2 Feedback Source

This parameter defines which input on the drive should be treated as the source of the feedback signal for the closed-loop 3 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[1]|Analog input 53||
|[2]|Analog input 54||
|[3]|Pulse input 29||
|[4]|Pulse input 33||
|[7]|Analog input X30/11||
|[8]|Analog input X30/12||
|[9]|Analog input X42/1||
|[10]|Analog input X42/3||
|[11]|Analog input X42/5||
|[15]|Analog input X48/2||
|[16]|Analog input X49/1||
|[17]|Analog input X49/3||
|[18]|Analog input X49/5||
|[99]|Normal feedback||
|[100]|Bus feedback 1||
|[101]|Bus feedback 2||
|[102]|Bus feedback 3||
|[104]|Sensorless flow|Requires setup by VLT® Motion Control Tool MCT 10 with<br>sensorless plug-in.|
|[105]|Sensorless pressure|Requires setup by VLT® Motion Control Tool MCT 10 with<br>sensorless plug-in.|
|[200]|Ext. closed loop 1||

<span id="page-454"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[201]|Ext. closed loop 2||
|[202]|Ext. closed loop 3||

### 21-35 Ext. 2 Setpoint

|**Default value:**|0 ExtPID2Unit|**Parameter type:**|Range, -999999.999 -|
|---|---|---|---|
||||999999.999 Ext.PID1Unit|
|**Setpoint:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

The setpoint reference is used in extended 2 closed loop. Ext. 1 setpoint is added to the value from the Ext. 1 reference source selected in parameter 21-33 Ext. 2 Reference Source.

### 21-37 Ext. 2 Reference [Unit]

|**Default value:**|0 ExtPID2Unit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the reference value for the closed-loop 2 controller.

### 21-38 Ext. 2 Feedback [Unit]

|**Default value:**|0 ExtPID2Unit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the feedback value for the closed-loop 2 controller.

### 21-39 Ext. 2 Output [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the output value for the closed-loop 2 controller.

## 5.20.6 21-4* Closed Loop 2 PID

### 21-40 Ext. 2 Normal/Inverse Control

|**Default value:**|[0] Normal|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0*]|Normal|Reduces the output when feedback is higher than the reference.|
|[1]|Inverse|Increases the output when feedback is higher than the reference.|

<span id="page-455"></span>

### 21-41 Ext. 2 Proportional Gain

|**Default value:**|0.50|**Parameter type:**|Range, 0=Off - 10|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The proportional gain indicates the number of times the error between the setpoint and the feedback signal is to be applied.

### 21-42 Ext. 2 Integral Time

|**Default value:**|20 s|**Parameter type:**|0.01 - 10000=Off s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Over time, the integrator accumulates a contribution to the output from the PID controller as long as there is a deviation between the reference/setpoint and feedback signals. The contribution is proportional to the size of the deviation. This ensures that the deviation (error) approaches 0. Quick response on any deviation is obtained when the integral time is set to a low value. Setting it too low, however, may cause the control to become unstable. The value set is the time needed for the integrator to add the same contribution as the proportional for a certain deviation. If the value is set to 10000, the controller acts as a pure proportional controller with a P- band based on the value set in parameter 20-93 PID Proportional Gain. When no deviation is present, the output from the proportional controller is 0.

### 21-43 Ext. 2 Differentiation Time

|**Default value:**|0 s|**Parameter type:**|Range, 0=Off - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The differentiator does not react to a constant error. It only provides a gain when the feedback changes. The quicker the feedback changes, the stronger the gain from the differentiator.

### 21-44 Ext. 2 Dif. Gain Limit

|**Default value:**|5|**Parameter type:**|Range, 1 - 50|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Set a limit for the differentiator gain (DG). The DG increases if there are fast changes. Limit the DG to obtain a pure differentiator gain when changes are slow, and a constant differentiator gain when changes are quick.

### 21-46 Ext. 2 On Reference Bandwidth

|**Default value:**|5%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the on-reference bandwidth. When the PID control error (the difference between the reference and the feedback) is less than the value of this parameter, the on-reference status bit is high.

<span id="page-456"></span>

## 5.20.7 21-5* Closed Loop 3 Ref/Fb

### 21-50 Ext. 3 Ref./Feedback Unit

|**Default value:**|[0] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0456-04.png){width=362px}

Select the unit for the reference and feedback.

- **Option Name Description** [0]* None [1] % [5] PPM [10] 1/min [11] RPM [12] Pulse/s [20] l/s [21] l/min [22] l/h [23] m<sup>3</sup> /s [24] m<sup>3</sup> /min [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m [60] °C [70] mbar [71] bar [72] Pa [73] kPa [74] m WG [75] mm Hg [80] kW [120] GPM

![](../_img/p0456-07.png){width=702px}

<span id="page-457"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|ft/s||
|[141]|ft/min||
|[145]|ft||
|[160]|°F||
|[170]|psi||
|[171]|lb/in<sup>2</sup>||
|[172]|in WG||
|[173]|ft WG||
|[174]|in HG||
|[180]|hp||

### 21-51 Ext. 3 Minimum Reference

|**Default value:**|0 ExtPID3Unit|**Parameter type:**|Range, -999999.999 - par. 21-52|
|---|---|---|---|
||||Ext.PID3Unit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Select the minimum reference for the closed-loop 3 controller.

### 21-52 Ext. 3 Maximum Reference

|**Default value:**|100 ExtPID3Unit|**Parameter type:**|Range, par. 21-51 - 999999.999|
|---|---|---|---|
||||Ext.PID3Unit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

**NOTE:** Set the value for parameter 21-52 Ext. 3 Maximum Reference before setting the values for the PID controller in parameter group 20-9* PID Controller.

<span id="page-458"></span>

Select the maximum reference for the closed-loop 3 controller. The dynamics of the PID controller depend on the value set in this parameter. See also parameter 21-61 Ext. 3 Proportional Gain.

### 21-53 Ext. 3 Reference Source

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** If feedback is not used, set its source to [0] No function. Parameter 20-20 Feedback Function determines how the PID controller uses the 3 possible feedback.

This parameter defines which input on the drive should be treated as the source of the reference signal for the closed-loop 3 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function|Use this selection if feedback is not used.|
|[1]|Analog input 53||
|[2]|Analog input 54||
|[7]|Analog input X30/11||
|[8]|Analog input X30/12||
|[11]|Local bus reference||
|[20]|Digital pot. meter||
|[21]|Analog input X30/11||
|[22]|Analog input X30/12||
|[23]|Analog input X42/1||
|[24]|Analog input X42/3||
|[25]|Analog input X42/5||
|[29]|Analog input X48/2||
|[30]|Ext. closed loop 1||
|[31]|Ext. closed loop 2||
|[32]|Ext. closed loop 3||
|[33]|PCD bus reference||
|[35]|Digital input select||
|[37]|Analog input X49/1||
|[38]|Analog input X49/3||
|[39]|Analog input X49/5||
|[133]|Fieldbus REF 1||

![](../_img/p0458-07.png){width=362px}

### 21-54 Ext. 3 Feedback Source

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../_img/p0458-10.png){width=701px}

<span id="page-459"></span>

|**Data type:**<br>Uint8|**Change during operation:**|True|
|---|---|---|

This parameter defines which input on the drive should be treated as the source of the feedback signal for the closed-loop 3 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[1]|Analog input 53||
|[2]|Analog input 54||
|[3]|Pulse input 29||
|[4]|Pulse input 33||
|[7]|Analog input X30/11||
|[8]|Analog input X30/12||
|[9]|Analog input X42/1||
|[10]|Analog input X42/3||
|[11]|Analog input X42/5||
|[15]|Analog input X48/2||
|[16]|Analog input X49/1||
|[17]|Analog input X49/3||
|[18]|Analog input X49/5||
|[99]|Normal feedback||
|[100]|Bus feedback 1||
|[101]|Bus feedback 2||
|[102]|Bus feedback 3||
|[104]|Sensorless flow|Requires setup by VLT® Motion Control Tool MCT 10 with<br>sensorless plug-in.|
|[105]|Sensorless pressure|Requires setup by VLT® Motion Control Tool MCT 10 with<br>sensorless plug-in.|
|[200]|Ext. closed loop 1||
|[201]|Ext. closed loop 2||
|[202]|Ext. closed loop 3||

### 21-55 Ext. 3 Setpoint

|**Default value:**|0 ExtPID3Unit|**Parameter type:**|Range, -999999.999 -|
|---|---|---|---|
||||999999.999 Ext.PID3Unit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

The setpoint reference is used in extended 1 closed loop. Ext. 1 setpoint is added to the value from the Ext. 3 reference source selected in parameter 21-53 Ext. 3 Reference Source.

<span id="page-460"></span>

### 21-57 Ext. 3 Reference [Unit]

|**Default value:**|0 ExtPID3Unit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the reference value for the closed-loop 3 controller.

### 21-58 Ext. 3 Feedback [Unit]

|**Default value:**|0 ExtPID3Unit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the feedback value for the closed-loop 3 controller.

### 21-59 Ext. 3 Output [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the output value for the closed-loop 3 controller.

## 5.20.8 21-6* Closed Loop 3 PID

### 21-60 Ext. 3 Normal/Inverse Control

|**Default value:**|[0] Normal|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0*]|Normal|Reduces the output when feedback is higher than the reference.|
|[1]|Inverse|Increases the output when feedback is higher than the reference.|

### 21-61 Ext. 3 Proportional Gain

|**Default value:**|0.50|**Parameter type:**|Range, 0=Off - 10|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The proportional gain indicates the number of times the error between the setpoint and the feedback signal is to be applied.

### 21-62 Ext. 3 Integral Time

|**Default value:**|20 s|**Parameter type:**|0.01 - 10000=Off s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-461"></span>

Over time, the integrator accumulates a contribution to the output from the PID controller as long as there is a deviation between the reference/setpoint and feedback signals. The contribution is proportional to the size of the deviation. This ensures that the deviation (error) approaches 0. Quick response on any deviation is obtained when the integral time is set to a low value. Setting it too low, however, may cause the control to become unstable. The value set is the time needed for the integrator to add the same contribution as the proportional for a certain deviation. If the value is set to 10000, the controller acts as a pure proportional controller with a P- band based on the value set in parameter 20-93 PID Proportional Gain. When no deviation is present, the output from the proportional controller is 0.

### 21-63 Ext. 3 Differentiation Time

|**Default value:**|0 s|**Parameter type:**|Range, 0=Off - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The differentiator does not react to a constant error. It only provides a gain when the feedback changes. The quicker the feedback changes, the stronger the gain from the differentiator.

### 21-64 Ext. 3 Dif. Gain Limit

|**Default value:**|5|**Parameter type:**|Range, 1 - 50|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

![](../_img/p0461-07.png){width=191px}

### 21-66 Ext. 3 On Reference Bandwidth

|**Default value:**|5%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the on-reference bandwidth. When the PID control error (the difference between the reference and the feedback) is less than the value of this parameter, the on-reference status bit is high.
