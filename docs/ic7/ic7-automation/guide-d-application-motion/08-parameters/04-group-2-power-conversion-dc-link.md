# 8.4 Group 2 Power Conversion & DC Link

## 8.4.1 Power Conversion & DC-Link Overview

This parameter group contains parameters for configuring, monitoring, and controlling the power conversion of the drive. The group lets the user configure protection settings of the power unit and settings for the rectifier, DC link, and inverter.

## 8.4.2 Group 2.1 Power Conversion & DC Link Status

#### P 2.1.1 Unit Nominal Voltage

Shows the nominal voltage setting as a result of the setting of parameter "2.2.1.1 Unit Voltage Class".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>400</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2830</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 2.1.2 Unit Nominal Current

Shows the nominal current of the unit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>23</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2831</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 2.1.3 DC-link Voltage

Shows the actual DC-link voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9044</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 2.1.7 DC-link Power

Shows the actual DC-link power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5117</td><td><strong>Unit:</strong></td><td>kW</td></tr>
</table>
</div>

![](../_img/p0128-22.png){width=701px}

<span id="page-129"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 2.1.14 Actual Relative Output Current Limit

Shows the actual output current limit relative to the nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2700</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.1.15 Heat Sink Temperature

Shows the temperature of the power unit heat sink.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-50 — 200)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2950</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 2.1.16 Main Fan Speed

Shows the speed of the main cooling fan.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 32767)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2931</td><td><strong>Unit:</strong></td><td>rpm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>INT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 2.1.17 Internal Fan Speed

Shows the speed of the internal cooling fan.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 32767)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2926</td><td><strong>Unit:</strong></td><td>rpm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>INT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 2.1.18 Power Capacity

Shows the power capacity of the drive as a percentage. The value is derived from the number of active power units compared to the nominal power unit count of the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2836</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 2.1.19 Heat Sink Temperature Output

Select the output indicating if the heat sink temperature is within the specified range.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-130"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>2312</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.1.20 Drive DC-link Voltage Output

Select the output indicating if the DC-link voltage is within the specified range.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2311</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.1.21 Drive Thermal Load

Shows the estimated thermal load of the inverter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6547</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## 8.4.3 Group 2.2 Power Unit Settings

### 8.4.3.1 Group 2.2.1 General Settings

#### P 2.2.1.1 Unit Voltage Class

Select the unit voltage class to optimize the performance of the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2832</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Low-voltage range</td><td>Class 1 - Low-voltage range.</td></tr>
<tr><td>2</td><td>Mid-voltage range</td><td>Class 2 - Mid-voltage range.</td></tr>
<tr><td>3</td><td>High-voltage range</td><td>Class 3 - High-voltage range.</td></tr>
</table>
</div>

<span id="page-131"></span>

This parameter specifies a focused voltage range within the input voltage rating of the power unit, for optimized drive control. Each power unit is rated for a wide input voltage range within which the drive can operate. This parameter is used to specify a narrower range within the wide range of input voltage, to determine optimized values for the nominal voltage and current of the power unit. The following table describes the selections available for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>Low Voltage Range</td><td>Unit nominal voltage and current are configured according to the lowest voltage of the power unit's voltage range. For example:<br>In 380–500 V (3N05) rated units, the range is 380–440 V AC.</td></tr>
<tr><td>Medium Voltage Range</td><td>Unit nominal voltage and current are configured according to the medium voltage level of the power unit's voltage range. For example:<br>In 380–500 V (3N05) rated units, the range is 441–480 V AC.</td></tr>
<tr><td>High Voltage Range</td><td>Unit nominal voltage and current are configured according to the highest voltage level of the power unit's voltage range. For example:<br>In 380–500 V (3N05) rated units, the range is 481–500 V AC.</td></tr>
</table>
</div>

#### P 2.2.1.2 Overload Mode

Select the overload mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2833</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Automatic</td><td>Combination of high and low overload. Drive will start at high overload, but switches to low overload for a period at too high load.</td></tr>
<tr><td>1</td><td>Low overload (LO)</td><td>Low overload (LO) operation. Provides overload current up to 110%.</td></tr>
<tr><td>2</td><td>High overload (HO1)</td><td>High overload (HO1) operation. Provides higher overload current up to 160% for acceleration.</td></tr>
<tr><td>3</td><td>High overload increased duty (HO2)</td><td>High overload with increaseed duty (HO2) operation. Provides higher overload current with shorter cycle times.</td></tr>
</table>
</div>

When configuring a drive, it is important to know the load characteristic and load cycle of the application, so that it is possible to get the most out of the drive. The available output current depends on the application load profile. In addition, derating of the output current may be needed, for example, if operational temperature is increased, or the drive is installed in an altitude above 1000 m (3300 ft).

iC7-Automation drives support 4 different overload modes:

- Low overload (LO): 110% load for a minimum of 1 minute every 10 minutes.

- High overload (HO1): Up to 160% load for 1 minute every 10 minutes, with a breakaway torque of up to 200%.

- High overload with increased duty (HO2): In drive parameters, this mode is called High overload (HO2). Up to 160% load for 1 minute every 5 minutes and with a breakaway torque of up to 200% in the start of the process.

<span id="page-132"></span>

l Automatic: In this mode, the drive automatically switches between LO and HO1 depending on the load conditions.

![](../_img/p0132-02.png){width=628px}

**Figure 111: Overload Modes**

**Table 79: Selection Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>Automatic Mode</td><td>Automatically switches between the modes Low Overload (LO) and High Overload (HO1).</td></tr>
<tr><td>Low Overload Mode (LO)</td><td>For applications running at a non-varying or slowly varying load, where a limited overload capability is required. This mode is typically used in applications with a variable torque load. The low overload profile allows the drive to run at 110% load for a minimum of 1 minute every 10 minutes. Typical ap-plications where the low overload profile is used are:<br>• Fans<br>• Centrifugal pumps<br>• Blowers and aerators<br>• Screw compressors</td></tr>
<tr><td>High Overload Mode (HO1)</td><td>For applications which require higher short-term overload and constant torque operations. Typical applications work with continuous motion. With high overload mode HO1, the drive can run with a load of up to 160% for 1 minute every 10 minutes, with a breakaway torque of up to 200%, depend-ing on size. Typical applications where high overload HO1 is used are:<br>• Conveyors<br>• Centrifuges<br>• Decanters<br>• Piston compressors<br>• Piston pumps<br>• Mixers<br>• Stirrers<br>• Escalators<br>• Extruders (continuous running)</td></tr>
<tr><td>High Overload Mode (HO2)</td><td>Used when the application has intermittent or continuous periodic duty. The resulting cyclic load re-quires more considerations on the use of the drive to ensure necessary performance and lifetime. In-creased short-term starting torque is often also required. To benefit from the increased dynamic per-formance and not compromising lifetime, the output current is downrated by one motor size com-pared to HO1. With the high overload profile with increased duty, the drive can run with up to 160% load for 1 minute every 5 minutes, with a breakaway torque of up to 200%, depending on the cur-rent rating. Typical applications where the high overload profile with increased duty is used are:<br>• Extruders<br>• Continuously accelerating conveyors<br>• Lifts and hoists<br>• Cranes<br>• Positioning applications<br>• Dosing pumps</td></tr>
</table>
</div>

<span id="page-133"></span>

#### P 2.2.1.3 Relative Output Current Limit

Set the output current limit relative to the motor nominal current from the nameplate.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>150</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 999)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1325</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.2.1.5 Supply Mode

Select the supply mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (AC)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1328</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>AC</td><td>Drive is supplied from AC grid.</td></tr>
<tr><td>1</td><td>DC</td><td>Drive is supplied from DC terminals.</td></tr>
</table>
</div>

#### P 2.2.1.6 Power Unit Enable Mask

Select which of the commissioned power units are enabled. The value is given bitwise per each unit. Bit 0 corresponds to the first port in the star coupler board, bit 15 to the 16th port, and so on.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>65535</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2835</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 2.2.1.7 HF DC-link Filter Mode

Select the mode of the high-frequency filter in the DC link.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2944</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Filter inactive</td><td>The filter is inactive.</td></tr>
<tr><td>1</td><td>Filter active</td><td>The filter is active.</td></tr>
<tr><td>2</td><td>Filter matches grid type selection</td><td>The filter is set according to the selected grid type.</td></tr>
</table>
</div>

#### P 2.2.1.8 Relative Power Limit Motor

<span id="page-134"></span>

Set the power limit in motor mode in % of nominal motor power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>300</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1814</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.2.1.9 Relative Power Limit Generator

Set the power limit in generator mode in % of nominal motor power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>300</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1815</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.2.1.12 Output Current Limit Scale Input

Select the input for scaling the output current limit between 0% and 100% of the defined current limit. Off equals 100%.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1322</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.2.1.13 Output Current Limit Response

Select the response for running at the current limit after the time delay set.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No response)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2359</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.2.1.14 Output Current Limit Delay

Set the delay before the selected response is triggered after the drive has reached the current limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2360</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../_img/p0134-19.png){width=701px}

<span id="page-135"></span>

#### P 2.2.1.15 Power Limit Motor Response

Select the response for running at the power limit after the time delay set.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No response)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2366</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

#### P 2.2.1.16 Power Limit Motor Delay

Set the delay before the selected response is triggered after the drive has reached the power limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2364</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.2.1.17 Power Limit Generator Response

Select the response for running at the power limit after the time delay set.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No response)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2367</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

#### P 2.2.1.18 Power Limit Generator Delay

Set the delay before the selected response is triggered after the drive has reached the power limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2365</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-136"></span>

### 8.4.3.2 Group 2.2.2 Cooling Fan Control

#### P 2.2.2.1 Main Fan Minimum Speed

Set the minimum speed of the main cooling fan.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2932</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.2.2.2 Internal Fan Minimum Speed

Set the minimum speed of the internal cooling fan.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2928</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.2.2.3 Main Fan Fail Response

Select the drive response to a main fan fail.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2939</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

#### P 2.2.2.4 Internal Fan Fail Response

Select the drive response to an internal fan fail.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2940</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

#### P 2.2.2.5 Main Fan Operating Mode

Select the main fan operating mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Standard Operation)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2949</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0136-21.png){width=701px}

<span id="page-137"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
<tr><td>The following are the selections for the parameter.</td><td></td><td></td></tr>
<tr><td><strong>Selection Number Selection Name</strong></td><td><strong>Selection Description</strong></td><td></td></tr>
<tr><td>0 Standard Operation</td><td></td><td></td></tr>
<tr><td>1 Reduced Acoustics</td><td></td><td></td></tr>
<tr><td>2 Cooler Operation</td><td></td><td></td></tr>
<tr><td>8.4.4 Group 2.3 Protection</td><td></td><td></td></tr>
<tr><td>8.4.4.1 Group 2.3.1 Settings</td><td></td><td></td></tr>
<tr><td>P 2.3.1.1 Retry after Fault</td><td></td><td></td></tr>
<tr><td>Enables retry functionality (ride-through) after fault.</td><td></td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2927</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

This parameter enables the retry functionality (fault ride-through) after 1 of the common power conversion protections has activated. The number of retries or the retrying window depends on the power unit type and rating. The protections that can utilize retry are:

- Output current ground leakage fault

- Output overcurrent faults

- DC-link overvoltage and undervoltage faults

- Brake resistor or switching element short circuit faults

#### P 2.3.1.2 Smart Derate Mode

Select the level of derating if the nominal operational limits of the drive have been exceeded.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Maximum derating)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2345</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Maximum derating</td><td>Drive derates as much as possible.</td></tr>
<tr><td>1</td><td>Minimum derating</td><td>Drive derates as little as possible.</td></tr>
</table>
</div>

<span id="page-138"></span>

This parameter selects a level for the derating of the switching frequency whenever it is needed. The drive features multiple protection functions that can derate the switching frequency of the drive, to avoid operating conditions that are harmful for the drive. This parameter can be used to influence the degree of derating. Following are the descriptions of the selections for this parameter:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>Maximum Derating Mode</td><td>When switching frequency derating is applied, the drive reduces the switching frequency to the maximum. This depends on the application scenario.</td></tr>
<tr><td>Minimum Derating Mode</td><td>When switching frequency derating is applied, the drive reduces the switching frequency to the min-imum. This depends on the application scenario.</td></tr>
</table>
</div>

#### P 2.3.1.3 DC-link Voltage Ripple Response

Select the mode of excessive DC-link voltage ripple protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2929</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the protection.</td></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault if excessive DC-link voltage ripple is detected.</td></tr>
</table>
</div>

This parameter selects a response for excessive DC-link voltage ripple protection. Excessive voltage ripples are detected when the peakto-peak amplitude of the DC voltage exceeds the internal limit of the drive for a long period. Both the limit and time depend on the power unit type and rating. Following are the selection descriptions for the parameter:

**Table 81: Selection Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>Disabled</td><td>No action is undertaken when excessive rippling is detected.</td></tr>
<tr><td>Trip</td><td>After detecting excessive ripples for a long period, the drive issues a fault and performs stop modula-tion.</td></tr>
</table>
</div>

#### P 2.3.1.4 DC-link Imbalance Response

Select a response to an imbalance across the DC-link capacitors' voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2346</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

![](../_img/p0138-17.png){width=701px}

<span id="page-139"></span>

#### P 2.3.1.5 Rectifier Thermal Overload Response

Select the mode of rectifier thermal overload protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2340</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault and stops.</td></tr>
<tr><td>2</td><td>Automatically derate</td><td>The drive continues operation with derated performance.</td></tr>
</table>
</div>

This parameter selects a response to the reaction of the drive for rectifier thermal overload protection. Rectifier thermal overload is detected when the drive operates for a long period at a specified rectifier current level. Specific current levels and trip times depend on the power unit type and rating. Following are the descriptions for the selections available for the parameter:

**Table 82: Selection Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>Trip</td><td>The drive issues a fault and stops modulation.</td></tr>
<tr><td>Automatically derate</td><td>The drive derates the rectifier current (DC-link current) to mitigate the cause of rectifier thermal over-load. When the drive exits from the overload operation window, derating is stopped.</td></tr>
</table>
</div>

#### P 2.3.1.6 Inverter Thermal Overload Response

Select the mode of inverter thermal overload protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2341</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault and stops.</td></tr>
<tr><td>2</td><td>Automatically derate</td><td>The drive continues operation with derated performance.</td></tr>
</table>
</div>

This parameter selects a response to the reaction of the drive for Inverter Thermal Overload protection. Inverter thermal overload is detected when the drive operates for a long period at a specified output current level. Specific current levels and trip times depend on the power unit type and rating. Following are the descriptions for the selections available for the parameter:

**Table 83: Selection Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>Trip</td><td>The drive issues a fault and stops modulation.</td></tr>
<tr><td>Automatically derate</td><td>The drive derates the rectifier current (DC-link current) to mitigate the cause of rectifier thermal over-load. When the drive exits from the overload operation window, derating is stopped.</td></tr>
</table>
</div>

#### P 2.3.1.7 Ground Fault 0 Response

<span id="page-140"></span>

Select a response if a high-impedance ground fault occurs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2347</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
</table>
</div>

#### P 2.3.1.8 Constant Loss Controller

Enables the constant-loss controller. The function maintains a constant temperature in the drive at low-load conditions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2355</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### 8.4.4.2 Group 2.3.2 Overvoltage Protection

#### P 2.3.2.1 Overvoltage Control

Enables the DC-link overvoltage controller. It is recommended to disable the overvoltage controller if brake is enabled, or the unit is supplied with a regulated DC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1802</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

<span id="page-141"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection name</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td>Disable</td><td>• The overvoltage controller does not affect motor speed in any manner.<br>• DC-link voltage is controlled with a brake chopper.<br>NOTE: A DC-link overvoltage fault is usually triggered when the DC-link voltage exceeds acceptable<br>levels.</td></tr>
<tr><td>Enable</td><td>When the DC-link voltage level exceeds the overvoltage level, motor speed or deceleration is limited by the controller.</td></tr>
</table>
</div>

#### P 2.3.2.2 Overvoltage Control Kp

Set the scaling of the overvoltage control proportional gain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1803</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.3.2.3 Overvoltage Control Ti

Set the scaling of the overvoltage control integral time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1804</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.3.2.4 Overvoltage Control Td

Set the scaling of the overvoltage control derivation time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1805</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.3.2.5 Overvoltage Control Upper Limit

Set the upper limit for the overvoltage control. However, the voltage can be limited further due to internal derating.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>796.5</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1816</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.4.4.3 Group 2.3.3 Power Loss

#### P 2.3.3.3 Power Loss Response

Select the response to an insufficient supply voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Undervoltage control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1818</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

![](../_img/p0141-19.png){width=720px}

<span id="page-142"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>The function is disabled.</td></tr>
<tr><td>1</td><td>Undervoltage control</td><td>Drive utilizes the kinetic energy in the system to maintain operation as long as possible.</td></tr>
<tr><td>2</td><td>Controlled ramp down</td><td>Drive utilizes the kinetic energy in the system to perform a controlled ramp down.</td></tr>
<tr><td>3</td><td>Coast</td><td>Drive coasts the motor.</td></tr>
</table>
</div>

This parameter sets the reaction of the drive when the drive has insufficient supply voltage (DC-link voltage). Insufficient voltage is detected when the actual voltage falls below the undervoltage limit.

**Table 85: Selection Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection name</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td>None</td><td>During a power loss scenario, the drive takes no action. The undervoltage controlled is disabled.</td></tr>
<tr><td>Undervoltage control</td><td>• When the voltage falls below the undervoltage level, the undervoltage controller is activated.<br>• The controller decelerates the motor speed to regenerate energy to DC-link.<br>• Use this selection for system module drives.</td></tr>
<tr><td>Controlled Ramp Down</td><td>When the voltage falls below the undervoltage level, the drive stops by ramping the motor speed to zero before stopping modulation.</td></tr>
<tr><td>Coast</td><td>When the voltage falls below the undervoltage level, the drive immediately stops modulating.</td></tr>
</table>
</div>

#### P 2.3.3.4 Power Recovery Response

Select the action to take when supply voltage returns after a power loss.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Ramp to reference)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1819</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Ramp to reference</td><td>Drive ramps to reference.</td></tr>
<tr><td>1</td><td>Ramp fast to reference</td><td>Drive ramps as fast as possible to reference.</td></tr>
<tr><td>2</td><td>Ramp to zero</td><td>Drive ramps down and coasts.</td></tr>
<tr><td>3</td><td>Flystart and ramp to reference</td><td>Drive executes a flystart and ramps to reference. This setting is only active if Power Loss Response is set to coast.</td></tr>
</table>
</div>

Sets the reaction of the drive when the supply voltage (DC-link voltage) returns after a power loss event. The reaction occurs when the actual voltage returns and exceeds the undervoltage limit.

<span id="page-143"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection name</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td>Ramp to Reference</td><td>This is the recommended selection for a system drive. The drive ramps from the actual speed to the reference.</td></tr>
<tr><td>Ramp Fast to Reference</td><td>The drive bypasses ramping and operates directly with the reference.<br>NOTE: This selection is only available with the flux motor control principle.</td></tr>
</table>
</div>

#### P 2.3.3.5 Undervoltage Control Kp

Set the scaling of the undervoltage control proportional gain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0.001 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1806</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.3.3.6 Undervoltage Control Ti

Set the scaling of the undervoltage control integral time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1807</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.3.3.7 Undervoltage Control Td

Set the scaling of the undervoltage control derivation time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1808</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.3.3.8 Undervoltage Control Activation Level

Set the level at which undervoltage control is activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1817</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.3.3.12 Deceleration Time Power Loss

Set the deceleration time from nominal speed to 0 when in power-loss mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.5</td><td><strong>Parameter Type:</strong></td><td>Range (0.02 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1139</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-144"></span>

## 8.4.5 Group 2.4 Modulation

#### P 2.4.1 Max. Switching Frequency

Set the maximum switching frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>16.00</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2924</td><td><strong>Unit:</strong></td><td>kHz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.4.2 Min. Switching Frequency

Set the minimum switching frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.00</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2925</td><td><strong>Unit:</strong></td><td>kHz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.4.3 Switching Frequency

Set the switching frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.00</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2920</td><td><strong>Unit:</strong></td><td>kHz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 2.4.4 Control Frequency Request

Set the requested control frequency. A constant control frequency is enabled by setting this value. If set to 0.0, constant control frequency is disabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2921</td><td><strong>Unit:</strong></td><td>kHz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 2.4.6 Overmodulation

Enables the modulation index to exceed 1.0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5094</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

<span id="page-145"></span>
