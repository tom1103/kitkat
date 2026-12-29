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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Auto</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines the application response. The default mode should be sufficient for most applications. If the relative application speed is known, it can be selected here. This decreases the time needed for carrying out PID autotuning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Auto</td><td></td></tr>
<tr><td>[1]</td><td>Fast pressure</td><td></td></tr>
<tr><td>[2]</td><td>Slow pressure</td><td></td></tr>
<tr><td>[3]</td><td>Fast temperature</td><td></td></tr>
<tr><td>[4]</td><td>Slow temperature</td><td></td></tr>
</table>
</div>

### 21-01 PID Performance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Convertion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Normal</td><td>Normal setting for this parameter is suitable for pressure control in fan systems.</td></tr>
<tr><td>[1]</td><td>Fast</td><td>Fast setting would generally be used in pumping systems where a faster control response is desirable.</td></tr>
</table>
</div>

### 21-02 PID Output Change

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.10</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 0.50</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter sets the magnitude of step change during auto tuning. The value is a percentage of full operating range. That is, if the maximum analog output voltage is set to 10 V, 0.10 is 10% of 10 V, which is 1 V. Set this parameter to a value resulting in feedback changes of 10–20% for best tuning accuracy.

<span id="page-443"></span>

### 21-03 Minimum Feedback Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>-999999.999</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 - par. 21-04</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the minimum allowable feedback level in user units as defined:

- Parameter 21-10 Ext. 1 Ref./Feedback Unit for EXT CL 1.

- Parameter 21-30 Ext. 2 Ref./Feedback Unit for EXT CL 2.

- Parameter 21-50 Ext. Ref./Feedback Unit EXT CL.

If the level drops below parameter 21-03 Minimum Feedback Level, PID auto tuning is aborted, and an error message appears in the display.

### 21-04 Maximum Feedback Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>999999.999</td><td><strong>Parameter type:</strong></td><td>Range, Par. 21-03 - 999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum allowable feedback level in user units as defined:

- Parameter 21-10 Ext. 1 Ref./Feedback Unit for EXT CL 1.

- Parameter 21-30 Ext. 2 Ref./Feedback Unit for EXT CL 2.

- Parameter 21-50 Ext. Ref./Feedback Unit EXT CL.

If the level rises above parameter 21-04 Maximum Feedback Level, PID autotuning is aborted, and an error message appears in the display.

### 21-09 PID Autotuning

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter enables selection of the extended PID controller to be autotuned and starts the PID autotuning for that controller. Once the autotuning has successfully completed, and the settings have been accepted or rejected with [ _OK_ ] or [ _Cancel_ ] when autotuning has ended, this parameter resets to [0] Disabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled EXT CL 1 PID</td><td></td></tr>
<tr><td>[2]</td><td>Enabled EXT CL 2 PID</td><td></td></tr>
<tr><td>[3]</td><td>Enabled EXT CL 3 PID</td><td></td></tr>
</table>
</div>

<span id="page-444"></span>

## 5.20.3 21-1* Closed Loop Ref/Feedback

![](../_img/p0444-02.png){width=684px}

### 21-10 Ext. 1 Ref./Feedback Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0444-05.png){width=362px}

Select the unit for the reference and feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>RPM</td><td></td></tr>
<tr><td>[12]</td><td>Pulse/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m <sup>3</sup> /s</td><td></td></tr>
<tr><td>[24]</td><td>m <sup>3</sup> /min</td><td></td></tr>
<tr><td>[25]</td><td>m <sup>3</sup> /h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
</table>
</div>

![](../_img/p0444-08.png){width=701px}

<span id="page-445"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft <sup>3</sup> /s</td><td></td></tr>
<tr><td>[126]</td><td>ft <sup>3</sup> /min</td><td></td></tr>
<tr><td>[127]</td><td>ft <sup>3</sup> /h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>ft/s</td><td></td></tr>
<tr><td>[141]</td><td>ft/min</td><td></td></tr>
<tr><td>[145]</td><td>ft</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/in <sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>in WG</td><td></td></tr>
<tr><td>[173]</td><td>ft WG</td><td></td></tr>
<tr><td>[174]</td><td>in HG</td><td></td></tr>
<tr><td>[180]</td><td>hp</td><td></td></tr>
</table>
</div>

<span id="page-446"></span>

### 21-11 Ext. 1 Minimum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID1Unit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 - par. 21-12 Ext.PID1Unit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the minimum reference for the closed-loop 1 controller.

### 21-12 Ext. Maximum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 ExtPID1Unit</td><td><strong>Parameter type:</strong></td><td>Range, par. 21-11 - 999999.999 Ext.PID1Unit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Set the value for parameter 21-12 Ext. 1 Maximum Reference before setting the values for the PID controller in parameter group 20-9* PID Controller.

Select the maximum reference for the closed-loop 1 controller. The dynamics of the PID controller depend on the value set in this parameter. See also parameter 21-21 Ext. 1 Proportional Gain.

### 21-13 Ext. 1 Reference Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** If feedback is not used, set its source to [0] No function. Parameter 20-20 Feedback Function determines how the PID controller uses the 3 possible feedbacks.

This parameter defines which input on the drive should be treated as the source of the reference signal for the closed-loop 1 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td>Use this selection if feedback is not used.</td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[11]</td><td>Local bus reference</td><td></td></tr>
<tr><td>[20]</td><td>Digital pot. meter</td><td></td></tr>
<tr><td>[21]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[23]</td><td>Analog input X42/1</td><td></td></tr>
</table>
</div>

![](../_img/p0446-13.png){width=701px}

<span id="page-447"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[24]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[31]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[32]</td><td>Ext. closed loop 3</td><td></td></tr>
<tr><td>[33]</td><td>PCD bus reference</td><td></td></tr>
<tr><td>[35]</td><td>Digital input select</td><td></td></tr>
<tr><td>[37]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

### 21-14 Ext. 1 Feedback Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines which input on the drive should be treated as the source of the feedback signal for the closed-loop 1 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[3]</td><td>Pulse input 29</td><td></td></tr>
<tr><td>[4]</td><td>Pulse input 33</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Bus feedback 1</td><td></td></tr>
<tr><td>[101]</td><td>Bus feedback 2</td><td></td></tr>
</table>
</div>

![](../_img/p0447-05.png){width=702px}

<span id="page-448"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[102]</td><td>Bus feedback 3</td><td></td></tr>
<tr><td>[104]</td><td>Sensorless flow</td><td>Requires setup by VLT® Motion Control Tool MCT 10 with sensorless plug-in.</td></tr>
<tr><td>[105]</td><td>Sensorless pressure</td><td>Requires setup by VLT® Motion Control Tool MCT 10 with sensorless plug-in.</td></tr>
<tr><td>[200]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[201]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[202]</td><td>Ext. closed loop 3</td><td></td></tr>
</table>
</div>

### 21-15 Ext. 1 Setpoint

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID1Unit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999 Ext.PID1Unit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The setpoint reference is used in extended 1 closed loop. Ext. 1 setpoint is added to the value from the Ext. 1 reference source selected in parameter 21-13 Ext. 1 Reference Source.

### 21-17 Ext. Reference [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID1Unit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the reference value for the closed-loop 1 controller.

### 21-18 Ext. 1 Feedback [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID1Unit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the feedback value for the closed-loop 1 controller.

### 21-19 Ext. 1 Output [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the output value for the closed-loop 1 controller.

## 5.20.4 21-2* Closed Loop 1 PID

### 21-20 Ext. 1 Normal/Inverse Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0448-17.png){width=701px}

<span id="page-449"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Normal</td><td>Reduces the output when feedback is higher than the reference.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Increases the output when feedback is higher than the reference.</td></tr>
</table>
</div>

### 21-21 Ext. 1 Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.50</td><td><strong>Parameter type:</strong></td><td>Range, 0=Off - 10</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The proportional gain indicates the number of times the error between the setpoint and the feedback signal is to be applied.

If (error x gain) jumps with a value equal to what is set in parameter 20-14 Maximum Reference/Feedb., the PID controller tries to change the output speed equal to what is set in parameter 4-13 Motor Speed High Limit [RPM]/parameter 4-14 Motor Speed High Limit [Hz]. However, the output speed is limited by this setting. The proportional band (error causing output to change from 0–100%) can be calculated with this formula:

### 21-22 Ext. 1 Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>20 s</td><td><strong>Parameter type:</strong></td><td>0.01 - 10000=Off s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Over time, the integrator accumulates a contribution to the output from the PID controller as long as there is a deviation between the reference/setpoint and feedback signals. The contribution is proportional to the size of the deviation. This ensures that the deviation (error) approaches 0. Quick response on any deviation is obtained when the integral time is set to a low value. Setting it too low, however, may cause the control to become unstable. The value set is the time needed for the integrator to add the same contribution as the proportional for a certain deviation. If the value is set to 10000, the controller acts as a pure proportional controller with a P- band based on the value set in parameter 20-93 PID Proportional Gain. When no deviation is present, the output from the proportional controller is 0.

### 21-23 Ext. 1 Differentiation Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0=Off - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The differentiator does not react to a constant error. It only provides a gain when the feedback changes. The quicker the feedback changes, the stronger the gain from the differentiator is.

### 21-24 Ext. 1 Dif. Gain Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 50</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-450"></span>

Set a limit for the differentiator gain (DG). The DG increases if there are fast changes. Limit the DG to obtain a pure differentiator gain when changes are slow and a constant differentiator gain when quick changes occur.

### 21-26 Ext. 1 On Reference Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the on-reference bandwidth. When the PID control error (the difference between the reference and the feedback) is less than the value of this parameter, the on-reference status bit is high.

## 5.20.5 21-3* Closed Loop 2 Ref/Fb

### 21-30 Ext. 2 Ref./Feedback Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0450-08.png){width=362px}

Select the unit for the reference and feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>RPM</td><td></td></tr>
<tr><td>[12]</td><td>Pulse/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m <sup>3</sup> /s</td><td></td></tr>
<tr><td>[24]</td><td>m <sup>3</sup> /min</td><td></td></tr>
<tr><td>[25]</td><td>m <sup>3</sup> /h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
</table>
</div>

![](../_img/p0450-11.png){width=702px}

<span id="page-451"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft <sup>3</sup> /s</td><td></td></tr>
<tr><td>[126]</td><td>ft <sup>3</sup> /min</td><td></td></tr>
<tr><td>[127]</td><td>ft <sup>3</sup> /h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>ft/s</td><td></td></tr>
<tr><td>[141]</td><td>ft/min</td><td></td></tr>
<tr><td>[145]</td><td>ft</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/in <sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>in WG</td><td></td></tr>
<tr><td>[173]</td><td>ft WG</td><td></td></tr>
<tr><td>[174]</td><td>in HG</td><td></td></tr>
<tr><td>[180]</td><td>hp</td><td></td></tr>
</table>
</div>

### 21-31 Ext. 2 Minimum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID2Unit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 - par. 21-32 Ext.PID2Unit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the minimum reference for the closed-loop 2 controller.

<span id="page-452"></span>

### 21-32 Ext. 2 Maximum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 ExtPID2Unit</td><td><strong>Parameter type:</strong></td><td>Range, par. 21-31 - 999999.999 Ext.PID1Unit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Set the value for parameter 21-32 Ext. 2 Maximum Reference before setting the values for the PID controller in parameter group 20-9* PID Controller.

Select the maximum reference for the closed-loop 1 controller. The dynamics of the PID controller depend on the value set in this parameter. See also parameter 21-41 Ext. 2 Proportional Gain.

### 21-33 Ext. 2 Reference Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** If feedback is not used, set its source to [0] No function. Parameter 20-20 Feedback Function determines how the PID controller uses the 3 possible feedbacks.

This parameter defines which input on the drive should be treated as the source of the reference signal for the closed-loop 2 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td>Use this selection if feedback is not used.</td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[11]</td><td>Local bus reference</td><td></td></tr>
<tr><td>[20]</td><td>Digital pot. meter</td><td></td></tr>
<tr><td>[21]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[23]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[31]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[32]</td><td>Ext. closed loop 3</td><td></td></tr>
<tr><td>[33]</td><td>PCD bus reference</td><td></td></tr>
</table>
</div>

![](../_img/p0452-10.png){width=702px}

<span id="page-453"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[35]</td><td>Digital input select</td><td></td></tr>
<tr><td>[37]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

### 21-34 Ext. 2 Feedback Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines which input on the drive should be treated as the source of the feedback signal for the closed-loop 3 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[3]</td><td>Pulse input 29</td><td></td></tr>
<tr><td>[4]</td><td>Pulse input 33</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Bus feedback 1</td><td></td></tr>
<tr><td>[101]</td><td>Bus feedback 2</td><td></td></tr>
<tr><td>[102]</td><td>Bus feedback 3</td><td></td></tr>
<tr><td>[104]</td><td>Sensorless flow</td><td>Requires setup by VLT® Motion Control Tool MCT 10 with sensorless plug-in.</td></tr>
<tr><td>[105]</td><td>Sensorless pressure</td><td>Requires setup by VLT® Motion Control Tool MCT 10 with sensorless plug-in.</td></tr>
<tr><td>[200]</td><td>Ext. closed loop 1</td><td></td></tr>
</table>
</div>

<span id="page-454"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[201]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[202]</td><td>Ext. closed loop 3</td><td></td></tr>
</table>
</div>

### 21-35 Ext. 2 Setpoint

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID2Unit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999 Ext.PID1Unit</td></tr>
<tr><td><strong>Setpoint:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The setpoint reference is used in extended 2 closed loop. Ext. 1 setpoint is added to the value from the Ext. 1 reference source selected in parameter 21-33 Ext. 2 Reference Source.

### 21-37 Ext. 2 Reference [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID2Unit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the reference value for the closed-loop 2 controller.

### 21-38 Ext. 2 Feedback [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID2Unit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the feedback value for the closed-loop 2 controller.

### 21-39 Ext. 2 Output [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the output value for the closed-loop 2 controller.

## 5.20.6 21-4* Closed Loop 2 PID

### 21-40 Ext. 2 Normal/Inverse Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Normal</td><td>Reduces the output when feedback is higher than the reference.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Increases the output when feedback is higher than the reference.</td></tr>
</table>
</div>

<span id="page-455"></span>

### 21-41 Ext. 2 Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.50</td><td><strong>Parameter type:</strong></td><td>Range, 0=Off - 10</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The proportional gain indicates the number of times the error between the setpoint and the feedback signal is to be applied.

### 21-42 Ext. 2 Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>20 s</td><td><strong>Parameter type:</strong></td><td>0.01 - 10000=Off s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Over time, the integrator accumulates a contribution to the output from the PID controller as long as there is a deviation between the reference/setpoint and feedback signals. The contribution is proportional to the size of the deviation. This ensures that the deviation (error) approaches 0. Quick response on any deviation is obtained when the integral time is set to a low value. Setting it too low, however, may cause the control to become unstable. The value set is the time needed for the integrator to add the same contribution as the proportional for a certain deviation. If the value is set to 10000, the controller acts as a pure proportional controller with a P- band based on the value set in parameter 20-93 PID Proportional Gain. When no deviation is present, the output from the proportional controller is 0.

### 21-43 Ext. 2 Differentiation Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0=Off - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The differentiator does not react to a constant error. It only provides a gain when the feedback changes. The quicker the feedback changes, the stronger the gain from the differentiator.

### 21-44 Ext. 2 Dif. Gain Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 50</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set a limit for the differentiator gain (DG). The DG increases if there are fast changes. Limit the DG to obtain a pure differentiator gain when changes are slow, and a constant differentiator gain when changes are quick.

### 21-46 Ext. 2 On Reference Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the on-reference bandwidth. When the PID control error (the difference between the reference and the feedback) is less than the value of this parameter, the on-reference status bit is high.

<span id="page-456"></span>

## 5.20.7 21-5* Closed Loop 3 Ref/Fb

### 21-50 Ext. 3 Ref./Feedback Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0456-04.png){width=362px}

Select the unit for the reference and feedback.

- **Option Name Description** [0]* None [1] % [5] PPM [10] 1/min [11] RPM [12] Pulse/s [20] l/s [21] l/min [22] l/h [23] m<sup>3</sup> /s [24] m<sup>3</sup> /min [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m [60] °C [70] mbar [71] bar [72] Pa [73] kPa [74] m WG [75] mm Hg [80] kW [120] GPM

![](../_img/p0456-07.png){width=702px}

<span id="page-457"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft <sup>3</sup> /s</td><td></td></tr>
<tr><td>[126]</td><td>ft <sup>3</sup> /min</td><td></td></tr>
<tr><td>[127]</td><td>ft <sup>3</sup> /h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>ft/s</td><td></td></tr>
<tr><td>[141]</td><td>ft/min</td><td></td></tr>
<tr><td>[145]</td><td>ft</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/in <sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>in WG</td><td></td></tr>
<tr><td>[173]</td><td>ft WG</td><td></td></tr>
<tr><td>[174]</td><td>in HG</td><td></td></tr>
<tr><td>[180]</td><td>hp</td><td></td></tr>
</table>
</div>

### 21-51 Ext. 3 Minimum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID3Unit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 - par. 21-52 Ext.PID3Unit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the minimum reference for the closed-loop 3 controller.

### 21-52 Ext. 3 Maximum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 ExtPID3Unit</td><td><strong>Parameter type:</strong></td><td>Range, par. 21-51 - 999999.999 Ext.PID3Unit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Set the value for parameter 21-52 Ext. 3 Maximum Reference before setting the values for the PID controller in parameter group 20-9* PID Controller.

<span id="page-458"></span>

Select the maximum reference for the closed-loop 3 controller. The dynamics of the PID controller depend on the value set in this parameter. See also parameter 21-61 Ext. 3 Proportional Gain.

### 21-53 Ext. 3 Reference Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** If feedback is not used, set its source to [0] No function. Parameter 20-20 Feedback Function determines how the PID controller uses the 3 possible feedback.

This parameter defines which input on the drive should be treated as the source of the reference signal for the closed-loop 3 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td>Use this selection if feedback is not used.</td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[11]</td><td>Local bus reference</td><td></td></tr>
<tr><td>[20]</td><td>Digital pot. meter</td><td></td></tr>
<tr><td>[21]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[23]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[31]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[32]</td><td>Ext. closed loop 3</td><td></td></tr>
<tr><td>[33]</td><td>PCD bus reference</td><td></td></tr>
<tr><td>[35]</td><td>Digital input select</td><td></td></tr>
<tr><td>[37]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

![](../_img/p0458-07.png){width=362px}

### 21-54 Ext. 3 Feedback Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0458-10.png){width=701px}

<span id="page-459"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines which input on the drive should be treated as the source of the feedback signal for the closed-loop 3 controller. Analog input X30/11 and analog input X30/12 refer to inputs on the VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[3]</td><td>Pulse input 29</td><td></td></tr>
<tr><td>[4]</td><td>Pulse input 33</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Bus feedback 1</td><td></td></tr>
<tr><td>[101]</td><td>Bus feedback 2</td><td></td></tr>
<tr><td>[102]</td><td>Bus feedback 3</td><td></td></tr>
<tr><td>[104]</td><td>Sensorless flow</td><td>Requires setup by VLT® Motion Control Tool MCT 10 with sensorless plug-in.</td></tr>
<tr><td>[105]</td><td>Sensorless pressure</td><td>Requires setup by VLT® Motion Control Tool MCT 10 with sensorless plug-in.</td></tr>
<tr><td>[200]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[201]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[202]</td><td>Ext. closed loop 3</td><td></td></tr>
</table>
</div>

### 21-55 Ext. 3 Setpoint

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID3Unit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999 Ext.PID3Unit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The setpoint reference is used in extended 1 closed loop. Ext. 1 setpoint is added to the value from the Ext. 3 reference source selected in parameter 21-53 Ext. 3 Reference Source.

<span id="page-460"></span>

### 21-57 Ext. 3 Reference [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID3Unit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the reference value for the closed-loop 3 controller.

### 21-58 Ext. 3 Feedback [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ExtPID3Unit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the feedback value for the closed-loop 3 controller.

### 21-59 Ext. 3 Output [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the output value for the closed-loop 3 controller.

## 5.20.8 21-6* Closed Loop 3 PID

### 21-60 Ext. 3 Normal/Inverse Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Normal</td><td>Reduces the output when feedback is higher than the reference.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Increases the output when feedback is higher than the reference.</td></tr>
</table>
</div>

### 21-61 Ext. 3 Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.50</td><td><strong>Parameter type:</strong></td><td>Range, 0=Off - 10</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The proportional gain indicates the number of times the error between the setpoint and the feedback signal is to be applied.

### 21-62 Ext. 3 Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>20 s</td><td><strong>Parameter type:</strong></td><td>0.01 - 10000=Off s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-461"></span>

Over time, the integrator accumulates a contribution to the output from the PID controller as long as there is a deviation between the reference/setpoint and feedback signals. The contribution is proportional to the size of the deviation. This ensures that the deviation (error) approaches 0. Quick response on any deviation is obtained when the integral time is set to a low value. Setting it too low, however, may cause the control to become unstable. The value set is the time needed for the integrator to add the same contribution as the proportional for a certain deviation. If the value is set to 10000, the controller acts as a pure proportional controller with a P- band based on the value set in parameter 20-93 PID Proportional Gain. When no deviation is present, the output from the proportional controller is 0.

### 21-63 Ext. 3 Differentiation Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0=Off - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The differentiator does not react to a constant error. It only provides a gain when the feedback changes. The quicker the feedback changes, the stronger the gain from the differentiator.

### 21-64 Ext. 3 Dif. Gain Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 50</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0461-07.png){width=191px}

### 21-66 Ext. 3 On Reference Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the on-reference bandwidth. When the PID control error (the difference between the reference and the feedback) is less than the value of this parameter, the on-reference status bit is high.
