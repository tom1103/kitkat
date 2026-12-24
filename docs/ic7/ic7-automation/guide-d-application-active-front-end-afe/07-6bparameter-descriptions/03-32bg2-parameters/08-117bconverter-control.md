# 7.3.8 117BConverter Control

<span id="page-117"></span>

![](../../_img/p0117-02.png){width=92px}

## 7.3.8 Converter Control

This group holds settings related to the converter’s modulation, advanced grid- and DC-link control, power unit, fan control, and LCL-Filter.

## 7.3.8.1 Modulation

This group contains parameters for fine-tuning modulation settings.

## P2.8.1.1 Switching Frequency No. 2920

Set the switching frequency. The actual switching frequency is regulated by the converter itself, and it may be derated by some protections function.

## P2.8.1.2 Modulator Options No. 5093 Advanced modulator options.

|**Bit. No.**|**Name**|**Description**|
|---|---|---|
|0|Disable compensation of non-linearities||
|1|Disable deadtime compensation based on<br>feedback||
|2|Use filtered DC voltage over the whole speed<br>range||
|3|Prohibit pulse dropping when reaching voltage<br>ceiling||
|4|Optimized minimum pulse logic for carrier<br>synchronization||

## P2.8.1.3 Modulator Type No. 5100 Select the modulator type.

|**No.**|**Name**|**Description**|
|---|---|---|
|1|SVPWM|Standard Space Vector Pulse Width Modulation.<br>Use in special applications, where automatic change of PWM<br>carrier frequency and modulation pattern can cause issues<br>Drive deratingis required.|
|4|CMRPWM|The CMR modulator optimizes the common-mode voltage<br>waveform.<br>Can be useful with certain drive configurations to minimize<br>motor or generator voltage spikes.<br>The modulator does not support independent paralleling. If<br>paralleling sync. is enabled (with parameter**No. 9654**) the<br>modulator type is internally forced to Grid Converter.<br>Recommended selection for Active Front-End drives.|
|5|Grid Converter|The modulator optimizes the trade-off between losses and<br>harmonics.<br>Recommended selection for most power conversion<br>applications.<br>Modulationparameters are automaticallyset.|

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

|**Bit. No.**|**Name**|**Description**|
|---|---|---|
|0|Disable observer in control||
|1|Enable LCL filterpre-charge||
|2|Enable AFE current control voltage feedforward<br>based on an external voltage measurement||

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
