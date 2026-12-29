# 5.2 Parameter Group 0- Operation and Display

## 5.2.1 Introduction to Parameter Group 0- Operation and Display

Parameters related to the basic functions of the drive, function of the LCP keys, and configuration of the LCP display.

## 5.2.2 0-0* Basic Settings

#### 0-01 Language

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] English</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Defines the language to be used in the display. The drive is delivered with 4 different language packages. English and German are included in all packages. English cannot be erased or manipulated.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|English|Part of language packages 1–4.|
|[1]|Deutsch|Part of language packages 1–4.|
|[2]|Français|Part of language package 1.|
|[3]|Dansk|Part of language package 1.|
|[4]|Español|Part of language package 1.|
|[5]|Italiano|Part of language package 1.|
|[6]|Svenska|Part of language package 1.|
|[7]|Nederlands|Part of language package 1.|
|[10]|Chinese|Part of language package 2.|
|[20]|Suomi|Part of language package 1.|
|[22]|English US|Part of language package 4.|
|[27]|Greek|Part of language package 4.|
|[28]|Bras. Port|Part of language package 4.|
|[36]|Slovenian|Part of language package 3.|
|[39]|Korean|Part of language package 2.|

<span id="page-49"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[40]|Japanese|Part of language package 2.|
|[41]|Turkish|Part of language package 4.|
|[42]|Trad.Chinese|Part of language package 2.|
|[43]|Bulgarian|Part of language package 3.|
|[44]|Srpski|Part of language package 3.|
|[45]|Romanian|Part of language package 3.|
|[46]|Magyar|Part of language package 3.|
|[47]|Czech|Part of language package 3.|
|[48]|Polski|Part of language package 4.|
|[49]|Russian|Part of language package 3.|
|[50]|Thai|Part of language package 2.|
|[51]|Bahasa Indonesia|Part of language package 2.|
|[52]|Hrvatski|Part of language package 2.|

#### 0-02 Motor Speed Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] RPM</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

**NOTE:** Changing the motor speed unit resets certain parameters to their initial value. Select the motor speed unit before modifying other parameters.

The information shown in the display depends on the settings in parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings. The default settings of parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings depend on the region to which the drive is supplied.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>RPM</td><td>Select to show motor speed variables and parameters using motor speed (RPM).</td></tr>
<tr><td>[1]</td><td>Hz</td><td>Select to show motor speed variables and parameters using output frequency (Hz).</td></tr>
</table>
</div>

#### 0-03 Regional Setting

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-50"></span>

The display output depends on the settings in parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings. The default settings of parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings depend on which region of the world the frequency converter is supplied to. Reprogram the settings as required. The settings not used are made invisible.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>International</td><td>Activate parameter 1-20 Motor Power [kW] for setting the motor power in kW and set the default value of parameter 1-23 Motor Frequency to 50 Hz.</td></tr>
<tr><td>[1]</td><td>North America</td><td>Activate parameter 1-21 Motor Power [HP] for setting the motor power in hp and set the default value of parameter 1-23 Motor Frequency to 60 Hz.</td></tr>
</table>
</div>

#### 0-04 Operating State at Power-up (Hand)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Resume</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the operating mode upon reconnection of the drive to mains voltage after power-down in hand-on mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Resume</td><td>Restart the drive, maintaining the start/stop settings (applied by [Hand On]/[Off]) selected before the power-down of the drive.</td></tr>
<tr><td>[1]</td><td>Forced stop, ref=old</td><td>Restart the drive with a saved local reference after mains voltage reappears and after pressing [Hand On].</td></tr>
</table>
</div>

#### 0-05 Local Mode Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] As motor speed</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter defines if the local reference unit should be shown as the motor shaft speed (in RPM/Hz) or as percent.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>As motor speed unit</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
</table>
</div>

## 5.2.3 0-1* Set-up Operations

Define and control the individual parameter setups. The drive has 4 parameter setups that can be programmed independently of each other. This makes the drive flexible in use and able to meet the requirements of many different water system control schemes, often saving the cost of external control equipment. For example, the setups can be used to program the drive to operate according to 1 control scheme in 1 setup and another control scheme in another setup. Alternatively, they can be used by an air handling unit or an OEM unit to identically program all their factory-fitted drives for different equipment models within a range to have the same parameters. During production/commissioning, select a specific setup depending on the drive model. Select the active setup (the setup in which the drive is operating) in parameter 0-10 Active Set-up. The LCP then shows the selected active setup. Using multi

<span id="page-51"></span>

setup, it is possible to switch between setups when the drive running or stopped, via digital input, or serial communication commands (for example, for night setback). If it is necessary to change setups while running, ensure that parameter 0-12 This Set-up Linked to is programmed as required. For most water/wastewater applications, it is not necessary to program parameter 0-12 This Set-up Linked to even if change of setup is required when running. However, for complex applications using the full flexibility of the multiple setups, it may be required. Using parameter 0-11 Programming Set-up, it is possible to edit parameters within any of the setups while continuing the drive operation in the active setup. The active setup can be a different setup to the one being edited. Using parameter 0-51 Set-up Copy, it is possible to copy parameter settings between the setups to enable quicker commissioning if similar parameter settings are required in different setups.

## 0-10 Active Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Set-up 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the setup to control the drive functions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Factory setup</td><td>Cannot be changed. It contains the data set and can be used as a data source when returning the other setups to a known state.</td></tr>
<tr><td>[1]*</td><td>Set-up 1</td><td>[1] Set-up 1 to [4] Set-up 4 are the 4 separate parameter setups within which all parameters can be programmed.</td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td></td></tr>
<tr><td>[3]</td><td>Set-up 3</td><td></td></tr>
<tr><td>[4]</td><td>Set-up 4</td><td></td></tr>
<tr><td>[9]</td><td>Multi Set-up</td><td>Remote setup selections using digital inputs and the serial communication port. This setup used the settings from parameter 0-12 This Set-up Linked to. Stop the drive before making changes to open-loop and closed-loop functions.</td></tr>
</table>
</div>

## 0-11 Edit Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[9] Active set-up</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the setup to be edited (that is programmed) during operation, either the active setup or 1 of the inactive setups.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Factory setup</td><td>Cannot be edited, but it is useful as a data source to return the other setups to a known state.</td></tr>
<tr><td>[1]</td><td>Set-up 1</td><td>[1] Set-up 1 to [4] Set-up 4 can be edited freely during operation, independently of the active setup.</td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td></td></tr>
<tr><td>[3]</td><td>Set-up 3</td><td></td></tr>
<tr><td>[4]</td><td>Set-up 4</td><td></td></tr>
<tr><td>[9]*</td><td>Active Set-up</td><td>Can also be edited during operation. Edit the selected setup from a range of sources: LCP, FC RS-485, FC USB, or up to 5 fieldbus sites.</td></tr>
</table>
</div>

<span id="page-52"></span>

## 0-12 This Set-up Linked to

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Not linked</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

To enable conflict-free changes from 1 setup to another during operation, link setups containing parameters which are not changeable during operation. The link ensures synchronizing of the not changeable during operation-parameter values when moving from 1 setup to another during operation. Not changeable during operation-parameters can be identified by the label FALSE in the _Change during operation_ field. Parameter 0-12 This Set-up Linked to is used by [9] Multi set-up in parameter 0-10 Active Set-up. Multi setup is used to move from 1 setup to another during operation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Not linked</td><td></td></tr>
<tr><td>[1]</td><td>Set-up 1</td><td></td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td></td></tr>
<tr><td>[3]</td><td>Set-up 3</td><td></td></tr>
<tr><td>[4]</td><td>Set-up 4</td><td></td></tr>
</table>
</div>

![](../_img/p0052-05.png){width=362px}

## 0-13 Readout: Linked Set-ups

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [5]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View a list of all the setups linked by parameter 0-12 This Set-up Linked to. The parameter has 1 index for each parameter setup. The value for each index shows which setups are linked to that parameter setup.

**Table 12: Setup Link Example**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>LCP value</strong></th></tr>
<tr><td>0</td><td>{0}</td></tr>
<tr><td>1</td><td>{1,2}</td></tr>
<tr><td>2</td><td>{1,2}</td></tr>
<tr><td>3</td><td>{3}</td></tr>
<tr><td>4</td><td>{4}</td></tr>
</table>
</div>

## 0-14 Readout: Edit Set-ups/Channel

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the setting of parameter 0-11 Edit Set-up for each of the 4 different communication channels. When the number is shown as a hex number, as it is in the LCP, each number represents 1 channel. Numbers 1–4 represent a setup number; F means factory setting; and A means active setup. The channels are, from right to left: LCP, FC bus, USB, HPFB1-5.

<span id="page-53"></span>

## 0-15 Readout: Actual Setup

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Makes it possible to read out the active setup, also when [9] Multi Set-up is selected in parameter 0-10 Active Set-up.

## 0-17 Active Emergency Setup

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Read out the active emergency setup selected by either digital inputs or via fieldbus.

## 5.2.4 0-2* LCP Display

Define the variable shown in the LCP.

**NOTE:** For information on how to write display texts, refer to:

- Parameter 0-37 Display Text 1

- Parameter 0-38 Display Text 2

- Parameter 0-39 Display Text 3

## 0-20 Display Line 1.1 Small

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select a variable for display in line 1, left position.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td>No display value selected.</td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[17]</td><td>Active emergency setup</td><td></td></tr>
<tr><td>[37]</td><td>Display text 1</td><td>Enables an individual text string to be written for showing in the LCP or to be read via serial communication.</td></tr>
<tr><td>[38]</td><td>Display text 2</td><td>Enables an individual text string to be written for showing in the LCP or to be read via serial communication.</td></tr>
<tr><td>[39]</td><td>Display text 3</td><td>Enables an individual text string to be written for showing in the LCP or to be read via serial communication.</td></tr>
<tr><td>[89]</td><td>Date and time readout</td><td>Shows the current date and time.</td></tr>
<tr><td>[592]</td><td>Application bus control</td><td></td></tr>
<tr><td>[953]</td><td>PROFIBUS Warning Word</td><td>Shows the PROFIBUS communication warnings.</td></tr>
</table>
</div>

<span id="page-54"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1005]</td><td>Readout transmit error counter</td><td>Shows the number of CAN control transmission errors since the last power-up.</td></tr>
<tr><td>[1006]</td><td>Readout receive error counter</td><td>Shows the number of CAN control receipt errors since the last power-up.</td></tr>
<tr><td>[1007]</td><td>Readout bus off counter</td><td>Shows the number of bus off-events since the last power-up.</td></tr>
<tr><td>[1013]</td><td>Warning parameter</td><td>Shows a DeviceNet-specific warning word. One separate bit is assigned to every warning.</td></tr>
<tr><td>[1230]</td><td>Warning parameter</td><td>Shows the EtherNet/IP-specific status word.</td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td>Shows the alert alarm word in hex code.</td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td>Shows the alert warning word in hex code.</td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td>Shows the alert status word in hex code.</td></tr>
<tr><td>[1500]</td><td>Operating hours</td><td>Shows how many hours the drive has run. The value is saved when the drive is turned off.</td></tr>
<tr><td>[1501]</td><td>Running hours</td><td>Shows the number of running hours of the motor.</td></tr>
<tr><td>[1502]</td><td>kWh counter</td><td>Shows the mains power consumption in kWh.</td></tr>
<tr><td>[1580]</td><td>Fan running hours</td><td>Shows how many hours the external fan has run. The value is saved when the drive is turned off.</td></tr>
<tr><td>[1587]</td><td>kWh counter hires</td><td>Shows the motor power consumption in kWh as a mean value over 1 hour. Reset the counter in parameter 15-06 Reset kWh Counter. Decimal places are reset at power-up.</td></tr>
<tr><td>[1600]</td><td>Control word</td><td>Shows the control word sent from the drive via the serial communication port in hex code.</td></tr>
<tr><td>[1601]</td><td>Reference [Unit]</td><td>Total reference (sum of digital/analog/preset/bus/freeze reference/catch up and slow down) in selected unit.</td></tr>
<tr><td>[1602]</td><td>Reference %</td><td>Total reference (sum of digital/analog/preset/bus/freeze reference/catch up and slow down) in percent.</td></tr>
<tr><td>[1603]</td><td>Status word</td><td>Present status word.</td></tr>
<tr><td>[1605]</td><td>Main actual value [%]</td><td>Shows the 2-byte word sent with the status word to the bus master reporting the main actual value in %.</td></tr>
<tr><td>[1609]</td><td>Custom readout</td><td>Shows the user-defined readouts as defined in:<br>• Parameter 0-30 Custom Readout Unit<br>• Parameter 0-31 Custom Readout Min Value<br>• Parameter 0-32 Custom Readout Max Value</td></tr>
<tr><td>[1610]</td><td>Power [kW]</td><td>Actual power consumed by the motor in kW.</td></tr>
<tr><td>[1611]</td><td>Power [hp]</td><td>Actual power consumed by the motor in hp.</td></tr>
<tr><td>[1612]</td><td>Motor voltage</td><td>Voltage supplied to the motor.</td></tr>
<tr><td>[1613]</td><td>Frequency</td><td>Motor frequency, that is, the output frequency from the drive in Hz.</td></tr>
<tr><td>[1614]</td><td>Motor current</td><td>Phase current of the motor measured as effective value.</td></tr>
<tr><td>[1615]</td><td>Frequency [%]</td><td>Motor frequency, that is, the output frequency from the drive in percent.</td></tr>
</table>
</div>

<span id="page-55"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1616]</td><td>Torque [Nm]</td><td>Actual motor torque in Nm.</td></tr>
<tr><td>[1617]</td><td>Speed [RPM]</td><td>Speed in RPM (revolutions per minute), that is, the motor shaft speed in closed loop.</td></tr>
<tr><td>[1618]</td><td>Motor thermal</td><td>Thermal load on the motor calculated by the ETR function.</td></tr>
<tr><td>[1619]</td><td>Thermistor sensor temperature</td><td>Returning the actual temperature on a KTY/Pt 1000 thermistor sensor built in the motor.</td></tr>
<tr><td>[1620]</td><td>Motor angle</td><td>Shows the current encoder/resolver angle offset relative to the index position. The value range of 0–65535 corresponds to 0–2 x pi (radians).</td></tr>
<tr><td>[1622]</td><td>Torque [%]</td><td>Present motor load as a percentage of the rated motor torque.</td></tr>
<tr><td>[1623]</td><td>Motor shaft power [kW]</td><td>Shows the power applied to the motor shaft. This is an estimate based on the motor shaft torque and motor speed. The motor speed is estimated unless operating in a speed-closed-loop mode.</td></tr>
<tr><td>[1624]</td><td>Calibrated stator resistance</td><td>Shows the calibrated stator resistance.</td></tr>
<tr><td>[1626]</td><td>Power filtered [kW]</td><td></td></tr>
<tr><td>[1627]</td><td>Power filtered [hp]</td><td></td></tr>
<tr><td>[1630]</td><td>DC link voltage</td><td>DC-link voltage in the drive.</td></tr>
<tr><td>[1631]</td><td>System temp.</td><td>Shows the combined (highest) internal system temperature measurement.</td></tr>
<tr><td>[1632]</td><td>Brake energy /s</td><td>Present brake power transferred to an external brake resistor. Stated as an instant value.</td></tr>
<tr><td>[1633]</td><td>Brake energy average</td><td>Brake power transferred to an external brake resistor. The mean power is calculated continuously for the most recent 120 s.</td></tr>
<tr><td>[1634]</td><td>Heatsink temp.</td><td>Present heat sink temperature of the drive. The cutout limit is 95 ±5 °C (203 ±9 °F); cutting back in occurs at 70 ±5 °C (158 ±9 °F).</td></tr>
<tr><td>[1635]</td><td>Inverter thermal</td><td>Percentage load of the inverters.</td></tr>
<tr><td>[1636]</td><td>Inv. nom. current</td><td>Nominal current of the drive.</td></tr>
<tr><td>[1637]</td><td>Inv. max. current</td><td>Maximum current of the drive.</td></tr>
<tr><td>[1638]</td><td>SL controller state</td><td>State of the event executed by the control.</td></tr>
<tr><td>[1639]</td><td>Control card temp.</td><td>Temperature of the control card.</td></tr>
<tr><td>[1642]</td><td>Service log counter</td><td>Shows the number of logs stored in the Service Log file.</td></tr>
<tr><td>[1643]</td><td>Timed actions status</td><td>See parameter group 23-0* Timed Actions.</td></tr>
<tr><td>[1644]</td><td>Speed error [RPM]</td><td>Shows the speed error in RPM.</td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td>Shows the motor phase U current.</td></tr>
<tr><td>[1646]</td><td>Motor phase V current</td><td>Shows the motor phase V current.</td></tr>
<tr><td>[1647]</td><td>Motor phase W current</td><td>Shows the motor phase W current.</td></tr>
<tr><td>[1648]</td><td>Speed ref. after ramp [RPM]</td><td>Shows the reference given to the drive after the speed ramp in RPM.</td></tr>
<tr><td>[1650]</td><td>External reference</td><td>Sum of the external reference as a percentage, that is, the sum of analog/pulse/bus.</td></tr>
</table>
</div>

<span id="page-56"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1652]</td><td>Feedback [Unit]</td><td>Reference value from programmed digital inputs.</td></tr>
<tr><td>[1653]</td><td>Digi pot reference</td><td>Shows the contribution of the digital potentiometer to the actual reference feedback.</td></tr>
<tr><td>[1654]</td><td>Feedback 1 [Unit]</td><td></td></tr>
<tr><td>[1655]</td><td>Feedback 2 [Unit]</td><td></td></tr>
<tr><td>[1656]</td><td>Feedback 3 [Unit]</td><td></td></tr>
<tr><td>[1658]</td><td>PID output [%]</td><td></td></tr>
<tr><td>[1659]</td><td>Adjusted setpoint</td><td></td></tr>
<tr><td>[1660]</td><td>Digital input</td><td>Signal states from the 6 digital terminals (18, 19, 27, 29, 32, and 33). There are 16 bits in total, but only 6 of them are used. Input 18 corresponds to the far left of the used bits. Signal low=0; Signal high=1.</td></tr>
<tr><td>[1661]</td><td>Terminal 53 switch setting</td><td>Setting of input terminal 54. Current=0; Voltage=1.</td></tr>
<tr><td>[1662]</td><td>Analog input 53</td><td>Actual value at input 53 either as a reference or protection value.</td></tr>
<tr><td>[1663]</td><td>Terminal 54 switch setting</td><td>Setting of input terminal 54. Current=0; Voltage=1.</td></tr>
<tr><td>[1664]</td><td>Analog input 54</td><td>Actual value at input 54 either as reference or protection value.</td></tr>
<tr><td>[1665]</td><td>Analog output 42 [mA]</td><td>Actual value at output 42 in mA. Use parameter 6-50 Terminal 42 Output to select the value to be shown.</td></tr>
<tr><td>[1666]</td><td>Digital output [bin]</td><td>Binary value of all digital outputs.</td></tr>
<tr><td>[1667]</td><td>Pulse input #29 [Hz]</td><td>Actual value of the frequency applied at terminal 29 as an impulse input.</td></tr>
<tr><td>[1668]</td><td>Pulse input #33 [Hz]</td><td>Actual value of the frequency applied at terminal 33 as an impulse input.</td></tr>
<tr><td>[1669]</td><td>Pulse output #27 [Hz]</td><td>Actual value of impulses applied to terminal 27 in digital output mode.</td></tr>
<tr><td>[1670]</td><td>Pulse output #29 [Hz]</td><td>Actual value of impulses applied to terminal 29 in digital output mode.</td></tr>
<tr><td>[1671]</td><td>Relay output [bin]</td><td>Shows the settings of all relays.</td></tr>
<tr><td>[1672]</td><td>Counter A</td><td>Application-dependent (for example, SLC control).</td></tr>
<tr><td>[1673]</td><td>Counter B</td><td>Application-dependent( for example, SLC control).</td></tr>
<tr><td>[1675]</td><td>Analog in X30/11</td><td>Actual value at input X30/11 either as reference or protection value.</td></tr>
<tr><td>[1676]</td><td>Analog in X30/12</td><td>Actual value at input X30/12 either as reference or protection value.</td></tr>
<tr><td>[1677]</td><td>Analog out X30/8 [mA]</td><td>Actual value at output X30/8 in mA. Use parameter 6-60 Terminal X30/8 Output to select the value to be shown.</td></tr>
<tr><td>[1678]</td><td>Analog out X45/1 [mA]</td><td>Returns the output value on terminal X45/1.</td></tr>
<tr><td>[1679]</td><td>Analog out X45/3 [mA]</td><td>Returns the output value on terminal X45/3.</td></tr>
<tr><td>[1680]</td><td>Fieldbus CTW 1</td><td>Control word (CTW) received from the bus master.</td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td>Mains reference value sent with control word from the bus master.</td></tr>
</table>
</div>

![](../_img/p0056-02.png){width=701px}

<span id="page-57"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1684]</td><td>Comm. option STW</td><td>Extended fieldbus communication option status word.</td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td>Control word (CTW) received from the bus master.</td></tr>
<tr><td>[1686]</td><td>FC port REF 1</td><td>Status word (STW) sent to the bus master.</td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td>Shows the human-readable alarm and warning numbers in hex code as shown in the alarm log.</td></tr>
<tr><td>[1689]</td><td>Configurable alarm/warning word</td><td>Shows the configurable alarm and warning word.</td></tr>
<tr><td>[1690]</td><td>Alarm word</td><td>One or more alarms in a hex code.</td></tr>
<tr><td>[1691]</td><td>Alarm word 2</td><td>One or more alarms in a hex code.</td></tr>
<tr><td>[1692]</td><td>Warning word</td><td>One or more warnings in s hex code.</td></tr>
<tr><td>[1693]</td><td>Warning word 2</td><td>One or more warnings in a hex code.</td></tr>
<tr><td>[1694]</td><td>Ext. status word</td><td>One or more status conditions in a hex code.</td></tr>
<tr><td>[1695]</td><td>Ext. status word 2</td><td>One or more status conditions in a hex code.</td></tr>
<tr><td>[1696]</td><td>Maintenance word</td><td>The bits reflect the status for the programmed preventive maintenance events in parameter group 23-1* Maintenance.</td></tr>
<tr><td>[1697]</td><td>Alarm word 3</td><td>Shows alarm word 3 as a hexadecimal value.</td></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td>Shows warning word 3 as a hexadecimal value.</td></tr>
<tr><td>[1699]</td><td>Ext. status word 3</td><td>Shows extended status word 3 as a hexadecimal value.</td></tr>
<tr><td>[1830]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[1831]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[1832]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[1833]</td><td>Analog input X42/7 [V]</td><td></td></tr>
<tr><td>[1834]</td><td>Analog input X42/9 [V]</td><td></td></tr>
<tr><td>[1835]</td><td>Analog input X42/11</td><td></td></tr>
<tr><td>[1836]</td><td>Analog input X48/2 [mA]</td><td></td></tr>
<tr><td>[1837]</td><td>Temp. input X48/4</td><td></td></tr>
<tr><td>[1838]</td><td>Temp. input X48/7</td><td></td></tr>
<tr><td>[1839]</td><td>Temp. input X48/10</td><td></td></tr>
<tr><td>[1840]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[1841]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[1842]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[1843]</td><td>Analog out X49/7</td><td></td></tr>
<tr><td>[1844]</td><td>Analog out X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Analog out X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>X49 Digital output [bin]</td><td></td></tr>
<tr><td>[1847]</td><td>Last warning</td><td>Shows the last warning.</td></tr>
<tr><td>[1848]</td><td>Last warning count</td><td>Shows how many times the last warning has been active.</td></tr>
<tr><td>[1850]</td><td>Sensorless readout [Unit]</td><td></td></tr>
</table>
</div>

![](../_img/p0057-02.png){width=702px}

<span id="page-58"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1866]</td><td>Actual switching frequency</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[1870]</td><td>Mains voltage</td><td>Shows the mains voltage measurement.</td></tr>
<tr><td>[1871]</td><td>Mains frequency</td><td>Shows the mains frequency measurement.</td></tr>
<tr><td>[1872]</td><td>Mains imbalance</td><td>Shows the maximum measured imbalance for the 3 mains line-to-line measurements.</td></tr>
<tr><td>[1873]</td><td>Worst inrush</td><td>Identifies which active inrush is producing the data shown in parameters 18-70 Mains Voltage, 18-71 Mains Frequency, 18-72 Mains Imbalance, and 18-75 Rectifier DC Volt. 1 = inrush 1, 2 = inrush 2, and so on.</td></tr>
<tr><td>[1874]</td><td>Inrush mode</td><td>The reported mode of each inrush board.<br>Values: 0 = unknown, 1 = inrush, 2 = running.<br>Indexes: 0 = inrush 1, 1 = inrush 2, and so on.</td></tr>
<tr><td>[1875]</td><td>Rectifier DC volt.</td><td>Shows the DC voltage measurement from the rectifier module.</td></tr>
<tr><td>[1876]</td><td>Mains voltage2</td><td>Shows the mains voltage measurement.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, and so on.</td></tr>
<tr><td>[1877]</td><td>Mains frequency2</td><td>Shows the mains frequency measurement.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, and so on.</td></tr>
<tr><td>[1878]</td><td>Mains imbalance2</td><td>Shows the maximum measured imbalance for the 3 mains line-to-line measurements.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, and so on.</td></tr>
<tr><td>[1879]</td><td>Rectifier DC volt.2</td><td>Shows the DC voltage measurement from the rectifier module. Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, and so on.</td></tr>
<tr><td>[2117]</td><td>Ext. 1 reference [Unit]</td><td></td></tr>
<tr><td>[2118]</td><td>Ext. 1 feedback [Unit]</td><td></td></tr>
<tr><td>[2119]</td><td>Ext. 1 output [%]</td><td></td></tr>
<tr><td>[2137]</td><td>Ext. 2 reference [Unit]</td><td></td></tr>
<tr><td>[2138]</td><td>Ext. 2 feedback [Unit]</td><td></td></tr>
<tr><td>[2139]</td><td>Ext. 2 output [%]</td><td></td></tr>
<tr><td>[2157]</td><td>Ext. 3 reference [Unit]</td><td></td></tr>
<tr><td>[2158]</td><td>Ext. 3 feedback [Unit]</td><td></td></tr>
<tr><td>[2159]</td><td>Ext. 3 output [%]</td><td></td></tr>
<tr><td>[2230]</td><td>No-flow power</td><td></td></tr>
<tr><td>[2316]</td><td>Maintenance text</td><td>Shows customized messages for maintenance item and action.</td></tr>
</table>
</div>

<span id="page-59"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2580]</td><td>Cascade status</td><td></td></tr>
<tr><td>[2581]</td><td>Pump status</td><td></td></tr>
<tr><td>[2587]</td><td>Inverse interlock</td><td></td></tr>
<tr><td>[2791]</td><td>Cascade reference</td><td></td></tr>
<tr><td>[2792]</td><td>% of total capacity</td><td></td></tr>
<tr><td>[2793]</td><td>Cascade option status</td><td></td></tr>
<tr><td>[2794]</td><td>Cascade system status</td><td></td></tr>
<tr><td>[2795]</td><td>Advanced cascade relay output [bin]</td><td></td></tr>
<tr><td>[2796]</td><td>Extended cascade relay output [bin]</td><td></td></tr>
<tr><td>[2920]</td><td>Derag power [kW]</td><td></td></tr>
<tr><td>[2921]</td><td>Derag power [HP]</td><td></td></tr>
<tr><td>[2965]</td><td>Totalized volume</td><td></td></tr>
<tr><td>[2966]</td><td>Actual volume</td><td></td></tr>
<tr><td>[2969]</td><td>Flow</td><td></td></tr>
<tr><td>[3110]</td><td>Bypass status word</td><td>Shows the status of the bypass as a hexadecimal value.</td></tr>
<tr><td>[3111]</td><td>Bypass running hours</td><td>Shows the number of hours in which the motor has run in bypass mode. Reset the counter in parameter 15-07 Reset Running Hours Counter. The value is saved when the drive is turned off.</td></tr>
<tr><td>[3401]</td><td>PCD 1 write to MCO</td><td></td></tr>
<tr><td>[3402]</td><td>PCD 2 write to MCO</td><td></td></tr>
<tr><td>[3403]</td><td>PCD 3 write to MCO</td><td></td></tr>
<tr><td>[3404]</td><td>PCD 4 write to MCO</td><td></td></tr>
<tr><td>[3405]</td><td>PCD 5 write to MCO</td><td></td></tr>
<tr><td>[3406]</td><td>PCD 6 write to MCO</td><td></td></tr>
<tr><td>[3407]</td><td>PCD 7 write to MCO</td><td></td></tr>
<tr><td>[3408]</td><td>PCD 8 write to MCO</td><td></td></tr>
<tr><td>[3409]</td><td>PCD 9 write to MCO</td><td></td></tr>
<tr><td>[3410]</td><td>PCD 10 write to MCO</td><td></td></tr>
<tr><td>[3421]</td><td>PCD 1 read from MCO</td><td></td></tr>
<tr><td>[3422]</td><td>PCD 2 read from MCO</td><td></td></tr>
<tr><td>[3423]</td><td>PCD 3 read from MCO</td><td></td></tr>
<tr><td>[3424]</td><td>PCD 4 read from MCO</td><td></td></tr>
<tr><td>[3425]</td><td>PCD 5 read from MCO</td><td></td></tr>
<tr><td>[3426]</td><td>PCD 6 read from MCO</td><td></td></tr>
<tr><td>[3427]</td><td>PCD 7 read from MCO</td><td></td></tr>
<tr><td>[3428]</td><td>PCD 8 read from MCO</td><td></td></tr>
<tr><td>[3429]</td><td>PCD 9 read from MCO</td><td></td></tr>
</table>
</div>

![](../_img/p0059-02.png){width=702px}

<span id="page-60"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3430]</td><td>PCD 10 read from MCO</td><td></td></tr>
<tr><td>[4521]</td><td>Status</td><td></td></tr>
<tr><td>[4522]</td><td>Progress</td><td></td></tr>
<tr><td>[4523]</td><td>Baseline result info</td><td></td></tr>
<tr><td>[4589]</td><td>Cavitation [%]</td><td></td></tr>
<tr><td>[4590]</td><td>Stator [%]</td><td></td></tr>
<tr><td>[4591]</td><td>Load [%]</td><td></td></tr>
<tr><td>[4592]</td><td>Sensor 1 [%]</td><td></td></tr>
<tr><td>[4593]</td><td>Sensor 1 [unit]</td><td></td></tr>
<tr><td>[4594]</td><td>Sensor 2 [%]</td><td></td></tr>
<tr><td>[4595]</td><td>Sensor 2 [unit]</td><td></td></tr>
<tr><td>[4596]</td><td>Sensor 3 [%]</td><td></td></tr>
<tr><td>[4597]</td><td>Sensor 3 [unit]</td><td></td></tr>
<tr><td>[4598]</td><td>Sensor 4 [%]</td><td></td></tr>
<tr><td>[4599]</td><td>Sensor 4 [unit]</td><td></td></tr>
<tr><td>[4901]</td><td>Autonomous status</td><td></td></tr>
<tr><td>[4902]</td><td>Autonomous capacitance value</td><td></td></tr>
<tr><td>[4911]</td><td>Baseline status</td><td></td></tr>
<tr><td>[4916]</td><td>Baseline progress</td><td></td></tr>
</table>
</div>

## 0-21 Display Line 1.2 Small

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 1, center position.

## 0-22 Display Line 1.3 Small

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 1, right position.

## 0-23 Display Line 2 Large

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 2.

## 0-24 Display Line 3 Large

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 3.

## 0-25 My Personal Menu

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [50]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define up to 50 parameters to appear in the _Q1 Personal Menu_ , accessible via the [ _Quick Menu_ ] key on the LCP. The parameters are shown in the _Q1 Personal Menu_ in the order they are programmed into this array parameter. Delete parameters by setting the value to 0000. For example, this can be used to provide quick, simple access to just 1 or up to 50 parameters, which require changing on a regular basis (for example, for plant maintenance reasons) or by an OEM to enable simple commissioning of their equipment.

<span id="page-61"></span>

## 5.2.5 0-3* LCP Custom Readout

It is possible to customize the display elements for various purposes:

- Custom readout. Value proportional to speed (linear, squared, or cubed depending on the unit selected in parameter 0-30 Custom Readout Unit.

- Display text. Text string stored in a parameter.

## Custom readout

The calculated value to be shown is based on the settings in:

- Parameter 0-30 Custom Readout Unit.

- Parameter 0-31 Custom Readout Min Value (linear only).

- Parameter 0-32 Custom Readout Max Value.

- Parameter 4-13 Motor Speed High Limit [RPM].

- Parameter 4-14 Motor Speed High Limit [Hz].

- Actual speed.

![](../_img/p0061-13.png){width=682px}

**Figure 28: Custom Readout**

The relation depends on the type of unit selected in parameter 0-30 Custom Readout Unit.

**Table 13: Speed Relations for Different Unit Types**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Unit type</strong></th><th><strong>Speed relation</strong></th></tr>
<tr><td>Dimensionless</td><td rowspan="7">Linear</td></tr>
<tr><td>Speed</td></tr>
<tr><td>Flow, volume</td></tr>
<tr><td>Flow, mass</td></tr>
<tr><td>Velocity</td></tr>
<tr><td>Length</td></tr>
<tr><td>Temperature</td></tr>
<tr><td>Pressure</td><td>Quadratic</td></tr>
<tr><td>Power</td><td>Cubic</td></tr>
</table>
</div>

<span id="page-62"></span>

## 0-30 Custom Readout Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] %</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

It is possible to program a value to be shown in the display of the LCP. The value has a linear, squared, or cubed relation to speed. This relation depends on the unit selected (see _table Speed Relations for Different Unit Types_ ). The actual calculated value can be read in parameter 16-09 Custom Readout, and/or shown in the display by selecting [16-09] Custom Readout in parameter 0-20 Display Line 1.1 Small to parameter 0-24 Display Line 3 Large.

- **Option Name Description** [0] None [1]* % [5] PPM [10] 1/min [11] RPM [12] Pulse/s [20] l/s [21] l/min [22] l/h [23] m<sup>3</sup> /s [24] m<sup>3</sup> /min [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m [60] °C [70] mbar [71] bar [72] Pa [73] kPa [74] m WG [75] mm Hg [80] kW

![](../_img/p0062-05.png){width=702px}

<span id="page-63"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>ft/s</td><td></td></tr>
<tr><td>[141]</td><td>ft/min</td><td></td></tr>
<tr><td>[145]</td><td>ft</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/in<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>in WG</td><td></td></tr>
<tr><td>[173]</td><td>ft WG</td><td></td></tr>
<tr><td>[174]</td><td>in Hg</td><td></td></tr>
<tr><td>[180]</td><td>hp</td><td></td></tr>
</table>
</div>

## 0-31 Min Value of User-defined Readout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.99 CustomReadoutUnit - 100.00 CustomReadoutUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter sets the minimum value of the custom-defined readout (occurs at 0 speed). It is only possible to set different from 0 when selecting a linear unit in parameter 0-30 Unit for User-defined Readout. For quadratic and cubic units, the minimum value is 0.

## 0-32 Custom Readout Max Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 CustomReadoutUnit</td><td><strong>Parameter type:</strong></td><td>Range, par. 0-31 -999999.99 CustomReadoutUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter sets the maximum value to be shown when the speed of the motor has reached the set value for parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz] (depends on setting in parameter 0-02 Motor Speed Unit).

<span id="page-64"></span>

## 0-34 System Use Notification Text

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 250</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[240]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a text notifying users about the need for authorization to operate the device and informing about the liability of actions taken.

## Parameter 0-37 Display Text 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 25</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a text which can be viewed in the graphical display by selecting [37] Display Text 1 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

## 0-38 Display Text 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 25</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a text which can be viewed in the graphical display by selecting [38] Display Text 2 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

## 0-39 Display Text 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 25</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a text which can be viewed in the graphical display by selecting [39] Display Text 3 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

<span id="page-65"></span>

## 5.2.6 0-4* LCP Keypad

Enable, disable, and password protect individual keys on the LCP.

## 0-40 [Hand On] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No effect when [Hand On] is pressed. Select [0] Disabled to avoid accidental start of the drive in hand-on mode.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>The LCP switches to hand-on mode directly when [Hand On] is pressed.</td></tr>
<tr><td>[2]</td><td>Password</td><td>After pressing [Hand On], a password is required. If parameter 0-40 [Hand on] Key on LCP is included in My Personal Menu, define the password in parameter 0-65 Personal Menu Password. Otherwise define the password in parameter 0-60 Main Menu Password.</td></tr>
<tr><td>[3]</td><td>Enabled without OFF</td><td></td></tr>
<tr><td>[4]</td><td>Password without OFF</td><td></td></tr>
<tr><td>[5]</td><td>Enabled with OFF</td><td></td></tr>
<tr><td>[6]</td><td>Password with OFF</td><td></td></tr>
<tr><td>[9]</td><td>Enabled, ref=0</td><td>When switching to [Hand On], the reference is set to 0.</td></tr>
</table>
</div>

## 0-41 [Off] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Avoids accidental stop of the drive.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
<tr><td>[2]</td><td>Password</td><td>Avoids unauthorized stop. If parameter 0-41 [Off] Key on LCP is included in the Quick Menu, define the password in parameter 0-65 Personal Menu Password.</td></tr>
</table>
</div>

## 0-42 [Auto On] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-66"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0] Disabled</td><td>Avoids accidental stop of the drive in auto-on mode.</td></tr>
<tr><td>[1]* Enabled</td><td></td></tr>
<tr><td>[2] Password</td><td>Avoids unauthorized start in auto-on mode. If parameter 0-42 [Auto on] Key on LCP is included in the Quick Menu, define the password in 0-65 Personal Menu Password.</td></tr>
<tr><td><strong>0-43 [Reset] Key on LCP</strong></td><td></td></tr>
<tr><td><strong>Default value:</strong> [1] Enabled</td><td><strong>Parameter type:</strong> Option</td></tr>
<tr><td><strong>Setup:</strong> All setups</td><td><strong>Conversion index:</strong> –</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong> True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No effect when [Reset] is pressed. Avoids accidental alarm reset.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
<tr><td>[2]</td><td>Password</td><td>Avoids unauthorized start in auto-on mode. If parameter 0-43 [Reset] Key on LCP is included in the Quick Menu, define the password in parameter 0-65 Personal Menu Password.</td></tr>
<tr><td>[3]</td><td>Enabled without OFF</td><td>Resets the drive without setting it in Off mode.</td></tr>
<tr><td>[4]</td><td>Password without OFF</td><td>Resets the drive without setting it in Off mode. A password is required when pressing [Reset] (see option [2] Password).</td></tr>
<tr><td>[5]</td><td>Enable with OFF</td><td></td></tr>
<tr><td>[6]</td><td>Password with OFF</td><td></td></tr>
</table>
</div>

## 0-44 [Off/Reset] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter is only available when a VLT® Bypass Option MCB 104 is installed in the drive.

Enable or disable the [ _Off/Reset_ ] key.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No effect when [Reset] is pressed. Avoids accidental alarm reset.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
<tr><td>[2]</td><td>Password</td><td>Avoids unauthorized start in auto-on mode. If parameter 0-43 [Reset] Key on LCP is included in the Quick Menu, define the password in parameter 0-65 Personal Menu Password.</td></tr>
</table>
</div>

## 0-45 [Drive Bypass] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-67"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter is only available when a VLT® Bypass Option MCB 114 is installed in the drive.

Press [ _Off_ ] and select [0] Disabled to avoid unintended stop of the drive. Press [ _Off_ ] and select [2] Password to avoid unauthorized bypass of the drive. If parameter 0-45 [Drive Bypass] Key on LCP is included in the Quick Menu, define the password in parameter 0-65 Personal Menu Password.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Disables the key.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
<tr><td>[2]</td><td>Password</td><td></td></tr>
</table>
</div>

## 5.2.7 0-5* Copy/Save

Copy parameters from and to the LCP. Use these parameters for saving and copying setups from 1 drive to another.

## 0-50 LCP Copy

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No copy</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No copy</td><td></td></tr>
<tr><td>[1]</td><td>All to LCP</td><td>Copies all parameters in all setups from the drive memory to the LCP memory.</td></tr>
<tr><td>[2]</td><td>All from LCP</td><td>Copies all parameters in all setups from the LCP memory to the drive memory.</td></tr>
<tr><td>[3]</td><td>Size indep. from LCP</td><td>Copy only the parameters that are independent of the motor size. This selection can be used to program several drives with the same function without disturbing motor data.</td></tr>
<tr><td>[10]</td><td>Delete LCP copy data</td><td>Use to delete the copy after the transfer is complete.</td></tr>
<tr><td>[11]</td><td>Security to LCP</td><td>Copy only the Security Configuration File to the LCP.</td></tr>
<tr><td>[12]</td><td>Security from LCP</td><td><strong>NOTE:</strong> This option requires an authorized account with<br>permission to update.<br>Update the Security Configuration File from the LCP.</td></tr>
<tr><td>[13]</td><td>Security&amp;Params to LCP</td><td>Create a backup of the Security Configuration File and all application parameters to the LCP.</td></tr>
<tr><td>[14]</td><td>Security&amp;Params from LCP</td><td>Copy the Security Configuration File and all application parameters from the LCP.</td></tr>
</table>
</div>

![](../_img/p0067-11.png){width=702px}

<span id="page-68"></span>

## 0-51 Set-up Copy

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No copy</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No copy</td><td>No function.</td></tr>
<tr><td>[1]</td><td>Copy to set-up 1</td><td>Copies all parameters in the present programming setup (defined in parameter 0-11 Edit Set-up) to set-up 1.</td></tr>
<tr><td>[2]</td><td>Copy to set-up 2</td><td>Copies all parameters in the present programming setup (defined in parameter 0-11 Edit Set-up) to set-up 2.</td></tr>
<tr><td>[3]</td><td>Copy to set-up 3</td><td>Copies all parameters in the present programming setup (defined in parameter 0-11 Edit Set-up) to set-up 3.</td></tr>
<tr><td>[4]</td><td>Copy to set-up 4</td><td>Copies all parameters in the present programming setup (defined in parameter 0-11 Edit Set-up) to set-up 4.</td></tr>
<tr><td>[9]</td><td>Copy to all</td><td>Copies the parameters in the present setup to each of the setups 1 to 4.</td></tr>
</table>
</div>

## 5.2.8 0-6* Password

## 0-60 Main Menu Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100</td><td><strong>Parameter type:</strong></td><td>Range, -9999 - 9999</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation</strong></td><td>True</td></tr>
</table>
</div>

Define the password for access to the Main Menu via the [ _Main Menu_ ] key. If parameter 0-61 Access to Main Menu w/o Password is set to [0] Full access, this parameter is ignored.

## 0-61 Access to Main Menu w/o Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Full access</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Full access</td><td>Disables password defined in parameter 0-60 Main Menu Password.</td></tr>
<tr><td>[1]</td><td>LCP: Read only</td><td>Prevent unauthorized editing of Main Menu parameters.</td></tr>
<tr><td>[2]</td><td>LCP: No access</td><td>Prevent unauthorized viewing and editing of Main Menu parameters.</td></tr>
<tr><td>[3]</td><td>Bus: Read only</td><td>Read-only functions for parameters on fieldbus and/or FC standard bus.</td></tr>
<tr><td>[4]</td><td>Bus: No access</td><td>No access to parameters is allowed via fieldbus and/or FC standard bus.</td></tr>
</table>
</div>

<span id="page-69"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[5]</td><td>All: Read only</td><td>Read-only function for parameters on LCP, fieldbus, or FC standard bus.</td></tr>
<tr><td>[6]</td><td>All: No access</td><td>No access from LCP, fieldbus, or FC standard bus is allowed.</td></tr>
</table>
</div>

## 0-65 Personal Menu Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>200</td><td><strong>Parameter type:</strong></td><td>Range, -9999 - 9999</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define the password for access to the Quick Menu via the [ _Quick Menu_ ] key. If parameter 0-66 Access to Personal Menu w/o Password is set to [0] Full access, this parameter is ignored.

## 0-66 Access to Personal Menu w/o Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Full access</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If parameter 0-61 Access to Main Menu w/o Password is set to [0] Full access, this parameter is ignored.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Full access</td><td>Disables password defined in parameter 0-65 Personal Menu Password.</td></tr>
<tr><td>[1]</td><td>LCP: Read only</td><td>Prevent unauthorized editing of Quick Menu parameters.</td></tr>
<tr><td>[3]</td><td>Bus: Read only</td><td>Read-only functions for Quick Menu parameters on fieldbus and/or FC standard bus.</td></tr>
<tr><td>[5]</td><td>All: Read only</td><td>Read-only function for Quick Menu parameters on LCP, fieldbus, or FC standard bus.</td></tr>
</table>
</div>

## 0-67 Bus Password Access

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 9999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to unlock the drive via fieldbus or VLT® Motion Control Tool MCT 10.

When a valid password is entered, the drives is unlocked for 30 minutes.

## 5.2.9 0-7* Clock Settings

Set the time and date of the internal clock. The internal clock can be used for functions such as:

- Timed actions

- Energy log

- Trend analysis

- Date/time stamps on alarms

- Logged data

<span id="page-70"></span>

### Preventive maintenance

It is possible to program the clock for daylight saving time/summertime, weekly working days/non-working days including 20 exceptions, for example, holidays. Although the clock settings can be set via the LCP, they can also be set along with timed actions and preventive maintenance functions using the VLT Motion Control Tool MCT 10.

**NOTE:** The drive has no back-up of the clock function and the set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. If no module with back-up is installed, only use the clock function if the drive is integrated into the BMS using serial communications, with the BMS maintaining synchronization of control equipment clock times. In parameter 0-79 Clock Fault, it is possible to program the occurrence of a warning if the clock has not been set properly, for example, after a power-down.

**NOTE:** If mounting VLT® Analog I/O Option MCB 109, a battery backup of the date and time is included.

## 0-70 Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the date and time of the internal clock. The format to be used is set in parameter 0-71 Date Format and parameter 0-72 Time Format. When using the VLT® Real-time Clock MCB 117 option, the time is synchronized at 15:00 every day.

## 0-71 Date Format

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0070-10.png){width=362px}

Select the date format to be used in the LCP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>YYYY-MM-DD</td><td></td></tr>
<tr><td>[1]</td><td>DD-MM-YYYY</td><td></td></tr>
<tr><td>[2]</td><td>MM/DD/YYYY</td><td></td></tr>
</table>
</div>

![](../_img/p0070-13.png){width=362px}

## 0-72 Time Format

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>24 h</td><td></td></tr>
<tr><td>[1]</td><td>12 h</td><td></td></tr>
</table>
</div>

<span id="page-71"></span>

## 0-73 Time Zone Offset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 min</td><td><strong>Parameter type:</strong></td><td>Range, -780...780 min</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>70</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the time zone offset relative to UTC. This parameter is required for the automatic daylight saving time adjustment.

## 0-74 DST/Summertime

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select how to handle daylight saving time/summer time. For manual setting of DST/summer time, enter the start date and end date in parameter 0-76 DST/Summertime Start and parameter 0-77 DST/Summertime End.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[2]</td><td>Manual</td><td></td></tr>
</table>
</div>

![](../_img/p0071-08.png){width=362px}

## 0-75 Last Power Off Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [5]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter stores the last 5 drive power-off timestamps. Index [0] is the latest power-off time, and index [4] is the oldest.

## 0-76 DST/Summertime Start

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the date and time when DST/summer time starts. The date is programmed in the format selected in parameter 0-71 Date Format.

## 0-77 DST/Summertime End

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Data type:</strong></td><td>TimeOfDay</td></tr>
<tr><td><strong>Change during operation:</strong></td><td>True</td><td></td><td></td></tr>
</table>
</div>

Sets the date and time when DST/summer time ends. The date is programmed in the format selected in parameter 0-71 Date Format.

## 0-79 Clock Fault

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0071-20.png){width=701px}

<span id="page-72"></span>

Enables or disables the clock warning when the clock has not been set, or has been reset due to a power-down and no backup is installed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

![](../_img/p0072-03.png){width=362px}

## 0-81 Working Days

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Array with 7 elements [0]–[6] shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [▲] and [▼]. Set for each weekday if it is a working day or a non-working day. The first element of the array is Monday. The working days are used for timed actions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No</td><td></td></tr>
<tr><td>[1]</td><td>Yes</td><td></td></tr>
</table>
</div>

![](../_img/p0072-08.png){width=362px}

## 0-82 Additional Working Days

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [5]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Array with 5 elements [0]–[4] shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [▲] and [▼]. Defines dates for additional working days that would normally be non-working days according to parameter 0-81 Working Days.

## 0-83 Additional Non-working Days

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [15]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Array with 15 elements [0]–[14] shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [▲] and [▼]. Defines dates for additional working days that would normally be non-working days according to parameter 0-81 Working Days.

## 0-84 Time for Fieldbus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the time for fieldbus.

## 0-85 Summer Time Start for Fieldbus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0072-20.png){width=701px}

<span id="page-73"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the summer time start for fieldbus.

## 0-86 Summer Time End for Fieldbus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the summer time end for fieldbus.

## 0-88 Clock Restore at Powerup

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Restoring the time at power-up is disabled.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Restoring the time at power-up is enabled. Date and time will<br>be stored at power down. When the drive is powered up, the previous time is used. As the previous time is incorrect, warning 98, Clock Fault is issued and stays active until date and time are set again.</td></tr>
</table>
</div>

## 0-89 Date and Time Readout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the current date and time. The date and time is updated continuously. The clock does not begin counting until a setting different from default has been made in parameter 0-70 Date and Time.

## 5.2.10 0-9* Varia

## 0-91 Integrity Check at Power-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No check</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter controls the behavior of the boot time integrity check of installed software. The boot loader checks the integrity of the application firmware before loading and executing, both AOC and DTM. If the integrity check fails for AOC, the boot process is stopped. On the next power-up, the drive will try to execute Testmonitor instead. Testmonitor mode can be used to flash another software. However, if the integrity check also fails for Testmonitor, the control card cannot be recovered on the field and must be replaced.

The integrity of the _Security Configuration File_ (SCF) is always checked on every power-up and on every update of the file. If this parameter is set to [2] Always, the integrity of the SCF is checked before being loaded.

<span id="page-74"></span>

**NOTE:** Make sure that this parameter is set to [0] No check before flashing an older frozen software version that does not support cybersecurity.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No check</td><td>There is no boot time integrity check of the firmware. However, a check of the SCF takes place.</td></tr>
<tr><td>[1]</td><td>After firmware update</td><td>The integrity of the firmware is only checked once on the next power-up after a software update.</td></tr>
<tr><td>[2]</td><td>Always</td><td>The integrity of software and the SCF is checked at every power-up. Depending on the size of the software and SCF, the integrity check may delay the start-up time by 2–3 s.</td></tr>
</table>
</div>

## 0-92 Checksum (SHA256)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [5]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[64]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This is a readout parameter for integrity hash values (256-bit value produced by SHA-2 algorithm represented as 64 hexadecimal symbols). Each index shows a calculated hash of an installed application firmware or stored file that is a fundamental corner stone maintaining the integrity and security of the device.

Index values correspond to the following:

- [0] Checksum of the installed Application Oriented Controller (AOC) software.

- [1] Checksum of the _Security Configuration File_ , 0 if the security file is not uploaded to the drive, or it is not in use/invalid.

- [2] 0, reserved.

- [3] Checksum of the installed Testmonitor software.

- [4] Always 0, reserved.

## 0-93 Session Timeout (in Seconds)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>300 s</td><td><strong>Parameter type:</strong></td><td>Range, 30 - 3000000</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set for how many seconds a session of a logged-in user is kept active after a period of inactivity. Inactivity is measured differently for different access ports. For the LCP, a user is defined as inactive if no keys are pressed. Serial or network communication is inactive if no requests are sent to the drive.

## 0-94 Max Login Attempts

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 255</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-75"></span>

Set the number of failed login attempts that are allowed on a given interface before a rate-limited cool-down is activated on that interface. When an interface is in cool-down for the 1st time, no user sessions can be started on that access port for 30 s. Following authentication failures on the channel will increase the cool-down time geometrically until reaching a sealing limit of approximately 8 minutes. During the cool-down time, all user log-on actions will fail. This is a measure to protect the drive from brute force attacks using the hardware of the unit. To avoid a denial of service attack, a cool-down can be ended prematurely on a given interface if an authorized person logs in on another channel and changes the value of this parameter.

Changing the value of this parameter resets all the cool-down timers for all the interfaces.

The factory setting is 5 failed attempts before cool-down is activated. If the cool-down behavior is not acceptable, set the parameter to a maximum value of 255.

## 0-95 Warning LED Blinking

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Constant on</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Constant on</td><td></td></tr>
<tr><td>[1]</td><td>Blinking</td><td>Use [1] Blinking to identify a drive when many drives are mounted together.</td></tr>
</table>
</div>
