# 7.3.8 Converter Control

This group holds settings related to the converter’s modulation, advanced grid- and DC-link control, power unit, fan control, and LCL-Filter.

## 7.3.8.1 Modulation

This group contains parameters for fine-tuning modulation settings.

## P2.8.1.1 Switching Frequency No. 2920

Set the switching frequency. The actual switching frequency is regulated by the converter itself, and it may be derated by some protections function.

## P2.8.1.2 Modulator Options No. 5093 Advanced modulator options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit. No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disable compensation of non-linearities</td><td></td></tr>
<tr><td>1</td><td>Disable deadtime compensation based on feedback</td><td></td></tr>
<tr><td>2</td><td>Use filtered DC voltage over the whole speed range</td><td></td></tr>
<tr><td>3</td><td>Prohibit pulse dropping when reaching voltage ceiling</td><td></td></tr>
<tr><td>4</td><td>Optimized minimum pulse logic for carrier synchronization</td><td></td></tr>
</table>
</div>

## P2.8.1.3 Modulator Type No. 5100 Select the modulator type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>SVPWM</td><td>Standard Space Vector Pulse Width Modulation.<br>Use in special applications, where automatic change of PWM carrier frequency and modulation pattern can cause issues Drive derating is required.</td></tr>
<tr><td>4</td><td>CMRPWM</td><td>The CMR modulator optimizes the common-mode voltage waveform.<br>Can be useful with certain drive configurations to minimize motor or generator voltage spikes.<br>The modulator does not support independent paralleling. If paralleling sync. is enabled (with parameter <strong>No. 9654</strong>) the modulator type is internally forced to Grid Converter. Recommended selection for Active Front-End drives.</td></tr>
<tr><td>5</td><td>Grid Converter</td><td>The modulator optimizes the trade-off between losses and harmonics.<br>Recommended selection for most power conversion applications.<br>Modulation parameters are automatically set.</td></tr>
</table>
</div>

<span id="page-118"></span>

![](../../_img/p0118-02.png){width=92px}

## 7.3.8.2 Advanced Grid Control

This group contains parameters for fine-tuning grid control settings.

**P2.8.2.1 Active Current Kp No. 2868**

Set scaling of internally computed active current controller proportional gain.

## P2.8.2.2 Active Current Ti No. 2869

Set scaling of internally computed active current controller integral time.

**P2.8.2.3 Grid PLL Tc No. 9659**

Time constant defining the bandwidth of the grid synchronization PLL.

## P2.8.2.4 Active Damping Kp No. 2871

Scaling of internally computed active damping gain used to control LCL filter resonance.

**P2.8.2.5 Reactive Current Kp No. 2849**

Scaling of internally computed reactive current controller proportional gain.

## P2.8.2.6 Reactive Current Ti No. 2850

Scaling of internally computed reactive current controller integral time.

## P2.8.2.7 Grid Control Options No. 9658 Set the grid control options word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit. No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disable observer in control</td><td></td></tr>
<tr><td>1</td><td>Enable LCL filter pre-charge</td><td></td></tr>
<tr><td>2</td><td>Enable AFE current control voltage feedforward based on an external voltage measurement</td><td></td></tr>
</table>
</div>

## P2.8.2.8 Paralleling Sync. Run Kp No. 9655 Proportional gain of the PWM carrier synchronization control in run state.

**P2.8.2.9 Paralleling Sync. Stop Kp No. 9656** Proportional gain of the PWM carrier synchronization control in stop state.

**P2.8.2.10 Paralleling Sync. Shift Kp No. 9657** Proportional gain of the common mode current control.

## P2.8.2.11 Harmonic Current Control Gain No. 6519

Integrator gain of the Harmonic current control.

## 7.3.8.3 Advanced DC-Link Control

This group contains parameters for fine-tuning DC-link voltage control settings.

**P2.8.3.1 DC-link Voltage Ctrl. Kp No. 2902** Scaling of internally computed DC voltage control proportional gain.

<span id="page-119"></span>

![](../../_img/p0119-02.png){width=92px}

**P2.8.3.2 DC-link Voltage Ctrl. Ti No. 2903** Scaling of internally computed DC-link voltage control integral time.

**P2.8.3.3 DC-link Voltage Ctrl. Td No. 2907** Scaling of internally computed DC-link voltage control differential time.

**P2.8.3.4 DC-link Voltage Droop. Tc No. 5095**

Filtering time constant of active current when DC-link voltage drooping is used. Check chapter 2.1.1 General Features and the subchapter Paralleling AFEs for additional information regarding DC-link voltage drooping.

## 7.3.8.4 Power Unit Settings

This group contains parameters for setting up the power units of the converter.

## P2.8.4.1 Power Unit Enable Mask No. 2835

Select which of the commissioned power units are enabled.

The value is given bitwise per each unit. Bit 0 corresponds to the first port in the star coupler board, and bit 15 to the 16th port and so on. An active bit enables the corresponding power unit, and an inactive bit disables it.

This parameter is relevant only for drives with multiple power units, connected to the control board with the star coupler board. Faulty or redundant power units can be disabled temporarily to allow running with reduced capacity. All internal protection functions adjust to the number of enabled power units.

**WARNING**

Depending on the system’s hardware configuration, it can be necessary to galvanically isolate the disabled units and all associated filters from the system. Failing to do so can increase the risk of resonance and damage the rest of the system. Contact Danfoss technical support for further instructions before using this functionality.

**NOTICE**

This parameter cannot be edited when the drive is running.

**NOTICE**

After Factory Reset or Node Commissioning, the drive automatically sets this parameter to activate the nominal number of power units starting sequentially from the first port of the star coupler board. If the drive has several power units, but this parameter does not have the correct value at initial start, it is recommended to run Factory Reset and power-cycle the drive. This operation resets the Power Unit Enable Mask to correspond with the nominal number of power units.

**P2.8.4.2 DC-link Voltage Measurement Corr. Gain No. 6535** Set the DC-link voltage measurement correction gain for parallel units.

**P2.8.4.3 DC-link Voltage Measurement Corr. Offset No. 6534** Set the DC-link voltage measurement correction offset for parallel units.

**P2.8.4.4 HF DC-link Filter Mode No. 2944**

Select the mode of the high-frequency filter in the DC link.

<span id="page-120"></span>

![](../../_img/p0120-01.png){width=92px}

## Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit. No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Filter inactive</td><td></td></tr>
<tr><td>1</td><td>Filter active</td><td></td></tr>
</table>
</div>

## 7.3.8.5 Cooling Fan Control

This group contains parameters for setting up the control of the cooling fans of the converter. These parameters are relevant only for air-cooled units.

## P2.8.5.1 Main Fan Minimum Speed No. 2932

Set the minimum speed of the main cooling fan. The main cooling fans handle the cooling demand for the power modules and passive components placed in the cooling channel. The actual speed of a fan depends on the operating conditions of the drive.

## P2.8.5.2 Internal Fan Minimum Speed No. 2928

Set the minimum speed of the internal cooling fan. The internal fan handles the cooling demand for electronic equipment in the power module. The actual speed of a fan depends on the operating conditions of the drive.

## P2.8.5.3 Main Fan Operating Mode Select the main cooling fan operating mode.

## No. 2949

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Standard operation</td><td>Default mode.</td></tr>
<tr><td>1</td><td>Reduced acoustics</td><td>Fan speed is reduced to achieve quieter operation.</td></tr>
<tr><td>2</td><td>Cooler operation</td><td>Fan speed is increased to boost the cooling effect.</td></tr>
</table>
</div>

## 7.3.8.6 LCL-Filter

This group contains parameters for the LCL-Filter inductors and capacitors.

**P2.8.6.1 LCL Filter L1 No. 2904**

Set the converter side filter inductance.

**P2.8.6.2 LCL Filter Cf No. 2905** Set the filter capacitance.

**P2.8.6.3 LCL Filter L2 No. 2906** Set the input filter inductance.
