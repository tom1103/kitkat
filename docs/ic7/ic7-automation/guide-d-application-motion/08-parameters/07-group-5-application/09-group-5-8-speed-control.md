# 8.7.9 Group 5.8 Speed Control

## 8.7.9.1 Speed Control Overview

Parameter group 5.8 Speed Controlcontains the settings and the readout values related to the speed controller.

The gray background of a parameter in the illustration denotes a read-only parameter.

<span id="page-226"></span>

![](../../_img/p0226-01.png){width=682px}

**Figure 123: Reference Handling for Speed Control**

## 8.7.9.2 Group 5.8.1 Speed Control Status

## P 5.8.1.2 Motor Speed

Shows the actual motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9011</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## P 5.8.1.3 Output Frequency

Shows the output frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9015</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.1.4 Feedback Speed

Shows the feedback speed.

<span id="page-227"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-10000 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9007</td><td><strong>Unit:</strong></td><td>rpm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## P 5.8.1.5 Feedback Electrical Angle

Shows the feedback device angle in the electrical domain. Its value is needed for manually tuning the feedback angle offset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 360)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9016</td><td><strong>Unit:</strong></td><td>°</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## P 5.8.1.6 Speed Error

Shows the difference between speed reference after ramp and motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4023</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## P 5.8.1.7 Speed Reference

Shows the speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1718</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.1.8 Speed Reference Before Ramp

Shows the value of speed reference before the ramp generator.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6049</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## P 5.8.1.9 Speed Reference After Ramp

Shows the value of the speed reference after the ramp generator.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6150</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## P 5.8.1.10 Final Speed Reference

Shows the value of the speed reference before feeding it to the speed controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6151</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

![](../../_img/p0227-20.png){width=720px}

<span id="page-228"></span>

## P 5.8.1.11 Control Panel Speed Reference

Shows the value of the speed reference given from the control panel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6153</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.1.12 Absolute Output Frequency Output

Select an output terminal for the output frequency scaled between 0 Hz and positive speed limits in Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2300</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.1.13 Absolute Speed Reference Output

Select an output terminal for the absolute speed reference, scaled between 0 and positive speed limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2304</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

### <u>8.2.5 I/O Addressing.</u>

## P 5.8.1.14 Output Frequency Output

Select an output terminal for the output frequency scaled between minimum speed limit and positive speed limits in Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2308</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

<span id="page-229"></span>

## P 5.8.1.16 Load Drooping Speed

Shows the load drooping speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>674</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## P 5.8.1.17 Logic Speed Reference

Shows Logic speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21110</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.9.3 Group 5.8.2 Speed Controller

### 8.7.9.3.1 Group 5.8.2.1 Basic Settings

## P 5.8.2.1.1 Speed Controller Type

Select the speed controller type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (PI-Controller)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5005</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>P-Controller</td><td>Select P-controller (proportional control).</td></tr>
<tr><td>1</td><td>PI-Controller</td><td>Select PI-controller (proportional and integration control).</td></tr>
</table>
</div>

## P 5.8.2.1.2 Speed Controller Kp FVC+

Set the proportional gain of the speed controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>15</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4020</td><td><strong>Unit:</strong></td><td>PercentPerHertz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.1.3 Speed Controller Ti FVC+

Set the integration time of the speed controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4021</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0229-21.png){width=720px}

<span id="page-230"></span>

## P 5.8.2.1.4 Acceleration Feedforward Gain

Set the acceleration feedforward gain. It bypasses the speed controller by adding torque reference based on requested acceleration and system inertia. Improves tracking of speed reference changes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4022</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.1.5 Acceleration Feedforward Filter Tc

Set the acceleration feedforward filter time constant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4039</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.1.7 Speed Controller Kp VVC+

Set the proportional gain of the speed controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.015</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4080</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.1.8 Speed Controller Ti VVC+

Set the integration time of the speed controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.008</td><td><strong>Parameter Type:</strong></td><td>Range (0.001 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4081</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.7.9.3.2 Group 5.8.2.2 Advanced Settings

## P 5.8.2.2.1 Virtual Friction Gain

Set the virtual friction gain, adding friction to the speed control loop to increase damping and stability. It is automatically adjusted when the system inertia is changed and parameter "5.8.11.1 Speed Controller Auto Tuning" is enabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4549</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.2 Low-speed Controller

Enables the low-speed controller. It should be enabled if fast torque reaction at low speed references is needed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4070</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-231"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

## P 5.8.2.2.3 Low-speed Controller Gain

Set the proportional part of the low-speed controller. A higher value leads to higher dynamics.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (\* — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4071</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.4 Kp Ratio at Low Speed

Set the gain ratio for the proportional part of the speed controller at frequencies below the value set in "5.8.2.2.5 Kp Adaptation Low Speed".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4072</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.5 Kp Adaptation Low Speed

Set the speed below which the speed controller proportional gain is fully using the value set in "5.8.2.2.4 Kp Ratio at Low Speed".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4073</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.6 Kp Adaptation High Speed

Set the speed above which the speed controller proportional gain is fully using the value set in "5.8.2.1.2 Speed Controller Kp FVC+".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4074</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.7 Kp Ratio at Low Torque

Set the gain ratio for the proportional part of the speed controller at a torque level below the lower torque limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4075</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.8 Kp Adaptation Low Torque

Set the torque level below which the speed controller proportional gain is fully using the value set in "5.8.2.2.7 Kp Ratio at Low Torque".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4077</td><td><strong>Unit:</strong></td><td>%</td></tr>
</table>
</div>

![](../../_img/p0231-20.png){width=720px}

<span id="page-232"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.9 Kp Adaptation High Torque

Set the torque level above which the speed controller proportional gain is fully using the value set in "5.8.2.1.2 Speed Controller Kp FVC +".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4078</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.10 Kp Adaptation Min at Low Flux

Set the gain ratio for the proportional part, if flux is reduced by field weakening or Automatic Energy Optimization (AEO).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>40</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4079</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.11 Zero-speed Damping Gain

Set the zero-speed damping gain. It dampens speed fluctuations when the speed reference is 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5434</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.2.2.12 Additional Torque Feedforward

Enables additional torque feedforward using the torque reference chain. An extra torque can be added to the speed controller output by using the normal torque reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5020</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

## 8.7.9.4 Group 5.8.3 Speed Limits and Monitor

## P 5.8.3.1 Positive Speed Limit

Set the speed limit for positive direction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1729</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-233"></span>

## P 5.8.3.2 Negative Speed Limit

Set the speed limit for negative direction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-50</td><td><strong>Parameter Type:</strong></td><td>Range (\* — 0)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1728</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.3.3 Minimum Speed Limit

Set the minimum speed for positive and negative direction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1722</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.3.4 High Speed Warning

Set the speed value which activates the high speed warning. Activated after 1 s.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1200</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.3.5 High Speed Fault

Set the speed value which activates the high speed fault after a delay.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1201</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.3.6 High Speed Fault Delay

Set the delay time after which a fault is issued if the speed set for high speed fault is exceeded.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 360)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1202</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.3.7 Start Speed Fault

Set the speed which must be reached within the delay time after start. Otherwise a fault is issued.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1203</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.3.8 Start Speed Fault Delay

Set the time after which a fault is the issued if start speed fault value is not reached.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>20</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 360)</td></tr>
</table>
</div>

<span id="page-234"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>1204</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.3.9 Low Speed Monitor Limit

Set the speed value which activates the low speed fault after a delay.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1205</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.3.10 Low Speed Fault Delay

Set the delay after which a fault is issued if speed drops below the level set for low speed monitor limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>20</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 360)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1206</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.9.5 Group 5.8.4 Speed Reference

## P 5.8.4.1 Speed Reference 1 Input

Select the input terminal or a predefined fixed value for the speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>501</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.2 Speed Reference 2 Input

Select the input terminal or a predefined fixed value for the speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>502</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.3 Speed Reference 1 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1724</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-235"></span>

## P 5.8.4.4 Speed Reference 1 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1725</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.5 Speed Reference 2 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1726</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.6 Speed Reference 2 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1727</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.7 Preset Speed Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Preset 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>702</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Bit Selection</td><td>Use digital inputs to select the preset reference number.</td></tr>
<tr><td>1</td><td>Preset 1</td><td>Use preset 1.</td></tr>
<tr><td>2</td><td>Preset 2</td><td>Use preset 2.</td></tr>
<tr><td>3</td><td>Preset 3</td><td>Use preset 3.</td></tr>
<tr><td>4</td><td>Preset 4</td><td>Use preset 4.</td></tr>
<tr><td>5</td><td>Preset 5</td><td>Use preset 5.</td></tr>
<tr><td>6</td><td>Preset 6</td><td>Use preset 6.</td></tr>
<tr><td>7</td><td>Preset 7</td><td>Use preset 7.</td></tr>
<tr><td>8</td><td>Preset 8</td><td>Use preset 8.</td></tr>
</table>
</div>

## P 5.8.4.8 Preset Speed 1

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
</table>
</div>

<span id="page-236"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>703</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.9 Preset Speed 2

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>20</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>704</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.10 Preset Speed 3

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>30</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>705</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.11 Preset Speed 4

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>40</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>706</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.12 Preset Speed 5

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>707</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.13 Preset Speed 6

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>60</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>708</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.14 Preset Speed 7

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>70</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>709</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.15 Preset Speed 8

<span id="page-237"></span>

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>80</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>710</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.16 Preset Speed Reference Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>711</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.17 Preset Speed Reference Bit 1 Input

Select the digital input used as bit 1 for addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>712</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.18 Preset Speed Reference Bit 2 Input

Select the digital input used as bit 2 for addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>713</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.19 Fieldbus Speed Reference Scale

Set the fieldbus reference scale equal to 100% reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1723</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.4.21 Speed Ref. Filter Tc

Set the time constant of the reference filter. Set to 0 disables the filter.

<span id="page-238"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1719</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.9.6 Group 5.8.5 Reference Freeze

This feature makes it possible to freeze the active reference by a digital input to the actual output speed and to increase/decrease the reference by using 2 other digital inputs. Additionally, independent ramp times, delays, and speed steps can be configured.

When enabling the freeze reference feature, the reference is frozen to the actual output. If this reference is out of the allowed speed range, the frozen reference is set to the closest speed limit. After starting up or after cycling the power of the drive, the reference for the freeze feature is set to either the last freeze reference or to the minimum speed of the drive. See parameter 5.8.5.7 Freeze Initialization.

When reaching the upper speed limit or the lower speed limit of the drive, the freeze reference is not further increased or decreased in the limited direction. If the drive is configured for both rotation directions and a minimum speed has been defined, the reference bypasses the area between the positive and the negative minimum speed while Freeze Up or Freeze Down are used.

![](../../_img/p0238-06.png){width=682px}

**Figure 124: Reference Freeze Example**

- 1 Freeze Up/Down Ramp Time 2 Freeze Up/Down Ramp Delay

- 3 Freeze Up/Down Step Delta

## P 5.8.5.1 Freeze Input

Select the digital input for freezing the reference. Freezing is used to control the speed reference with 2 digital inputs, 1 increasing the reference and the other decreasing the reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1000</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.5.2 Freeze Up Input

<span id="page-239"></span>

Select the digital input for increasing the reference while reference freezing is activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1001</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.5.3 Freeze Down Input

Select the digital input for decreasing the reference while reference freezing is activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1002</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.5.4 Freeze Ramp Time

Set the ramp time for increasing/decreasing the reference while reference freeze is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1003</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.5.5 Freeze Ramp Delay

Set the delay before ramping the reference while reference freeze is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1004</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.5.6 Freeze Step Delta

Set the reference step for increasing/decreasing the reference while reference freeze is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1005</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.5.7 Freeze Initialization

Enable freeze initialization. If enabled, freeze reference is initialized to the minimum speed after start-up or a start signal is applied. If disabled, the latest value is used.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1006</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0239-20.png){width=720px}

<span id="page-240"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

## P 5.8.5.8 Freeze Ramp/Step Mode

Select how to increase or decrease the reference while reference freeze is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Step and Ramp)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1007</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Step and Ramp</td><td>Step increment and ramp thereafter.</td></tr>
<tr><td>1</td><td>Ramp</td><td>Ramp increment.</td></tr>
<tr><td>2</td><td>Step</td><td>Step increment.</td></tr>
</table>
</div>

## 8.7.9.7 Group 5.8.6 Speed Ramps

### 8.7.9.7.1 Speed Ramps Overview

Ramps are used for reaching the desired speed reference in a controlled manner. The parameters in the Speed Ramps parameter group is used to select the ramp type and to adjust their shapes.

Ramps 1–4 can be configured as linear or S-ramps. A linear ramp provides the motor a constant acceleration. The S-ramp allows the drive to compensate for jerk in the application and/or to reduce sway.

Anti-sway is a ramp type selection for cranes with a hanging load.

The following diagram illustrates how the ramp parameters are used for adjusting the ramp profiles.

![](../../_img/p0240-14.png){width=682px}

**Figure 125: Speed Ramps**

<span id="page-241"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Ramp acceleration time</td><td>2</td><td>Ramp deceleration time</td></tr>
<tr><td>3</td><td>Ramp acceleration increase time for S-ramps</td><td>4</td><td>Ramp acceleration decrease time for S-ramps</td></tr>
<tr><td>5</td><td>Ramp deceleration increase time for S-ramps</td><td>6</td><td>Ramp deceleration decrease time for S-ramps</td></tr>
</table>
</div>

Furthermore, the drive supports a variable ramp profile, which allows the changing of the acceleration and deceleration time dynamically with analog inputs.

## Anti-sway

The anti-sway ramp enables smooth starting and stopping without causing the load to swing excessively. Anti-sway is only meant to be used on the drive that moves the load horizontally.

Anti-sway can only be used with a linear ramp. If anti-sway is enabled when an S-ramp is selected, a linear ramp is applied instead of the S-ramp.

When anti-sway is enabled, the ramp time calculated in the anti-sway module is used during acceleration and deceleration from the actual speed to the set speed reference.

Anti-sway is enabled with parameter 5.8.6.1.7 Enable Anti-Sway, and configured with the parameters in parameter group 5.8.6.8 AntiSway.

### 8.7.9.7.2 Group 5.8.6.1 Speed Ramp Settings

## P 5.8.6.1.1 Ramp Selector

Select the speed ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Ramp 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1100</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>4</td><td>Bit Selection</td><td>Use digital inputs to select ramp.</td></tr>
<tr><td>0</td><td>Ramp 1</td><td>Use ramp 1.</td></tr>
<tr><td>1</td><td>Ramp 2</td><td>Use ramp 2.</td></tr>
<tr><td>2</td><td>Ramp 3</td><td>Use ramp 3.</td></tr>
<tr><td>3</td><td>Ramp 4</td><td>Use ramp 4.</td></tr>
<tr><td>5</td><td>Variable Ramp.</td><td></td></tr>
</table>
</div>

## P 5.8.6.1.2 Ramp Selection Bit 0 Input

Select the digital input used as bit 0 addressing the speed ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1130</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-242"></span>

## P 5.8.6.1.3 Ramp Selection Bit 1 Input

Select the digital input used as bit 1 addressing the speed ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1131</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.6.1.7 Enable Anti-Sway

Enable the anti-sway functionality.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1144</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### 8.7.9.7.3 Group 5.8.6.2 Ramp 1

## P 5.8.6.2.1 Ramp 1 Type

Select the ramp type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Linear Ramp)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1125</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Linear Ramp</td><td>Use linear ramp.</td></tr>
<tr><td>1</td><td>S-Ramp</td><td>Use S-ramp ramp reducing torque changes.</td></tr>
</table>
</div>

## P 5.8.6.2.2 Ramp 1 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1101</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.2.3 Ramp 1 Decel. Time

Set the deceleration time from nominal motor speed to 0.

<span id="page-243"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1105</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.2.4 S-Ramp 1 Accel. Increase Time

Set the ramp acceleration increase time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1109</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.2.5 S-Ramp 1 Accel. Decrease Time

Set the ramp acceleration decrease time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1113</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.2.6 S-Ramp 1 Decel. Increase Time

Set the ramp deceleration increase time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1117</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.2.7 S-Ramp 1 Decel. Decrease Time

Set the ramp deceleration decrease time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1121</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.7.9.7.4 Group 5.8.6.3 Ramp 2

## P 5.8.6.3.1 Ramp 2 Type

Select the ramp type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Linear Ramp)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1126</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Linear Ramp</td><td>Use linear ramp.</td></tr>
<tr><td>1</td><td>S-Ramp</td><td>Use S-ramp ramp reducing torque changes.</td></tr>
</table>
</div>

![](../../_img/p0243-20.png){width=720px}

<span id="page-244"></span>

## P 5.8.6.3.2 Ramp 2 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1106</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.3.3 Ramp 2 Decel. Time

Set the deceleration time from nominal motor speed to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1102</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.3.4 S-Ramp 2 Accel. Increase Time

Set the ramp acceleration increase time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1110</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.3.5 S-Ramp 2 Accel. Decrease Time

Set the ramp acceleration decrease time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1114</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.3.6 S-Ramp 2 Decel. Increase Time

Set the ramp deceleration increase time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1118</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.3.7 S-Ramp 2 Decel. Decrease Time

Set the ramp deceleration decrease time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1122</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.7.9.7.5 Group 5.8.6.4 Ramp 3

P 5.8.6.4.1 Ramp 3 Type

Select the ramp type.

<span id="page-245"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Linear Ramp)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1127</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Linear Ramp</td><td>Use linear ramp.</td></tr>
<tr><td>1</td><td>S-Ramp</td><td>Use S-ramp ramp reducing torque changes.</td></tr>
</table>
</div>

## P 5.8.6.4.2 Ramp 3 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1103</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.4.3 Ramp 3 Decel. Time

Set the deceleration time from nominal motor speed to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1107</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.4.4 S-Ramp 3 Accel. Increase Time

Set the ramp acceleration increase time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1111</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.4.5 S-Ramp 3 Accel. Decrease Time

Set the ramp acceleration decrease time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1115</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.4.6 S-Ramp 3 Decel. Increase Time

Set the ramp deceleration increase time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1119</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.8.6.4.7 S-Ramp 3 Decel. Decrease Time

<span id="page-246"></span>

Set the ramp deceleration decrease time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1123</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.7.9.7.6 Group 5.8.6.5 Ramp 4

## P 5.8.6.5.1 Ramp 4 Type

Select the ramp type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Linear Ramp)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1128</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Linear Ramp</td><td>Use linear ramp.</td></tr>
<tr><td>1</td><td>S-Ramp</td><td>Use S-ramp ramp reducing torque changes.</td></tr>
</table>
</div>

## P 5.8.6.5.2 Ramp 4 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1104</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.5.3 Ramp 4 Decel. Time

Set the deceleration time from nominal motor speed to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1108</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.5.4 S-Ramp 4 Accel. Increase Time

Set the ramp acceleration increase time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1112</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.5.5 S-Ramp 4 Accel. Decrease Time

Set the ramp acceleration decrease time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1116</td><td><strong>Unit:</strong></td><td>s</td></tr>
</table>
</div>

![](../../_img/p0246-21.png){width=701px}

<span id="page-247"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.5.6 S-Ramp 4 Decel. Increase Time

Set the ramp deceleration increase time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1120</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.5.7 S-Ramp 4 Decel. Decrease Time

Set the ramp deceleration decrease time for S-ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1124</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.7.9.7.7 Group 5.8.6.6 Variable Ramp

## P 5.8.6.6.1 Accel. Time Input

Select the input or a fixed value for adjusting the variable ramp acceleration time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1132</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.6.6.2 Accel. Time Maximum

Set the maximum of the acceleration time for the variable ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>120</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1134</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.6.3 Accel. Time Minimum

Set the minimum of the acceleration time for the variable ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1135</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.6.4 Decel. Time Input

Select the input or a fixed value for adjusting the variable ramp deceleration time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-248"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>1133</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.6.6.5 Decel. Time Maximum

Set the maximum of the deceleration time for the variable ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>120</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1136</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.6.6 Decel. Time Minimum

Set the minimum of the deceleration time for the variable ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1137</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.7.9.7.8 Group 5.8.6.8 Anti-sway

## P 5.8.6.8.1 Rope Length

Length of the cable. Used in the calculation of ramps in the anti-sway functionality.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.49</td><td><strong>Parameter Type:</strong></td><td>Range (0.50 — 24.91)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1140</td><td><strong>Unit:</strong></td><td>LengthInMeters</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.8.2 Swing Period

Swing period. Used in the calculation of ramps in the anti-sway functionality.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1141</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.8.3 Reference Change Limit

Limit of speed reference change for using the ramps calculated in the anti-sway functionality.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1142</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.6.8.4 Actual Ramp Time

Actual ramp time calculated in the anti-sway functionality.

<span id="page-249"></span>

iC7 Series Motion > Application Guide > Parameters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1143</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## 8.7.9.8 Group 5.8.7 Speed Feedback

## P 5.8.7.1 Speed Feedback Filter Tc

Set the speed feedback filter time constant (when the speed is controlled with speed sensor).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4544</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.7.2 Estimated Speed Filter Tc

Set the filter time constant for the estimated speed (when the speed is controlled without speed sensor).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10.00</td><td><strong>Parameter Type:</strong></td><td>Range (5.00 — 100000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4545</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.7.3 Feedback Angle Offset

Set the offset between permanent magnet (direct axis) angle and absolute feedback angle in the electrical domain. The offset value is summed with the feedback angle to attain the permanent magnet angle used in the control. Its correct setting is important when running FVC+ with synchronous motors in closed loop.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 360)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9017</td><td><strong>Unit:</strong></td><td>°</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The feedback angle offset can be identified by running AMA. After it has been identified, it can be fine-tuned.

The offset cannot be identified when a sine-filter is connected. Identify the value before connecting the sine-wave filter.

## 8.7.9.9 Group 5.8.8 Speed Bypass

Some systems call for some output frequencies to be avoided due to, for example, mechanical resonance problems. With the parameters of this group, a definition of the bandwidth around each of these parameters can be provided.

These parameters allow the setting of up to 4 speed bands that are avoided.

## P 5.8.8.1 Band 1, Low Limit

Set the bypass hysteresis speed band, low limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4520</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.8.2 Band 1, High Limit

Set the bypass hysteresis speed band, high limit.

<span id="page-250"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4521</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.8.3 Band 2, Low Limit

Set the bypass hysteresis speed band, low limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4522</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.8.4 Band 2, High Limit

Set the bypass hysteresis speed band, high limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4523</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.8.5 Band 3, Low Limit

Set the bypass hysteresis speed band, low limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4524</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.8.6 Band 3, High Limit

Set the bypass hysteresis speed band, high limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4525</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.8.7 Band 4, Low Limit

Set the bypass hysteresis speed band, low limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4526</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## P 5.8.8.8 Band 4, High Limit

Set the bypass hysteresis speed band, high limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4527</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0250-19.png){width=701px}

<span id="page-251"></span>

## 8.7.9.10 Group 5.8.9 Load Drooping

### P 5.8.9.1 Load Drooping Mode

Select the load drooping mode - Only available in FVC+ mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Static)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>670</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Static</td><td>Simple and robust drooping, but will result in a speed error depending on load.</td></tr>
<tr><td>1</td><td>Dynamic</td><td>This will run at correct speed independent of load, but requires syncroniced start stop to avoid torque deviation between drives.</td></tr>
<tr><td>2</td><td>Combined</td><td>This will run a mix of static and dynamic drooping at low speed, otherwise identical with dynamic.</td></tr>
</table>
</div>

### P 5.8.9.2 Load Drooping %

Set the load drooping amount in % of nominal motor speed at nominal load conditions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>671</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.9.3 Load Drooping LP Tc

Set the load drooping low pass filter time constant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>672</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.9.4 Load Drooping HP Tc

Set the load drooping high pass filter time constant. Only active in dynamic drooping mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1000.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 100000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>673</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.9.5 Drooping Removal Mode

Select the drooping removal mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Constant droop)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4581</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-252"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Constant droop</td><td>If Constant Droop is selected drooping removal functionality<br>is disabled. Speed could be even reduced to opposite speed direction.</td></tr>
<tr><td>1</td><td>Below removal frequency</td><td>Drooping gain is reduced from removal frequency to zero. This mode protects from running opposite speed direction.</td></tr>
<tr><td>2</td><td>Linear below nom. speed</td><td>Drooping gain is reduced linear from nominal motor frequency to zero.</td></tr>
</table>
</div>

### P 5.8.9.6 Drooping Removal Transition Speed

Set the drooping removal transition speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0.001 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4582</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.9.15 Enhanced Static Part

Set the % of static drooping at speeds lower than the value set in "5.8.9.16 Enhanced Lower Transition Speed". 0% means dynamic drooping only and 100% static drooping only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>675</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.9.16 Enhanced Lower Transition Speed

Set the speed at which transition from combined static and dynamic drooping to dynamic drooping only starts.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>589.999</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>676</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.9.17 Enhanced Higher Transition Speed

Set the speed at which the transition from combined static and dynamic drooping to dynamic drooping only is complete.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>590</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>677</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.9.11 Group 5.8.11 Auto Tuning

### P 5.8.11.1 Speed Controller Auto Tuning

Enables the auto tuning of the speed controller. Auto tuning is started when the value of the parameter "5.3.2.4 System Inertia" is changed and unequal to "0".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-253"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4546</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.8.11.2 Auto Tuning Bandwidth

Set the auto tuning bandwidth. A higher value leads to a faster response to speed or reference changes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4547</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.11.3 System Friction

Set the total system friction in % of the nominal motor torque at nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4548</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-254"></span>
