# 6 Troubleshooting

## 6.1 Diagnostics

The iC7 series supports diagnostic event messaging for control systems by using faults and warnings. The faults and warnings are enabled by default. Whenever one occurs, it is indicated on the display of a control system. If diagnosis interrupt is used by the control system, it is possible to read out the fault or warning event within the PLC program and to react accordingly.

**Table 27: Diagnostics Parameters**

|**Parameter name**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Diagnostics Fault|7081|l<br>Enabled|Enables diagnostic fault.|
|||(default)<br>l<br>Disabled|When disabled, the device does not send any PROFINET diagnosis<br>message with severityFaultwhen a fault is present on the device.|
|Diagnostics Warning|7083|l<br>Enabled|Enables diagnostic warning.|
|||(default)|When disabled, the device does not send any PROFINET diagno-|
|||l<br>Disabled|sis message with severityMaintenance requiredwhen a warning is<br>present on the device.|

## 6.2 PROFINET Report

The PROFINET report is available in MyDrive® Insight. The report shows:

- Connections

- Configuration

- Mapped signals and their values

The report is a snapshot of the values from the time the report was created. It is not possible to see live data in the report.

![](_img/p0042-13.png){width=330px}

![](_img/p0042-14.png){width=330px}

**Figure 13: Example of a PROFINET Report**

<span id="page-43"></span>

## 6.3 Configuring Port Mirroring Settings

Enable or disable the port mirroring function for network troubleshooting with a network analyzer tool.

1. In MyDrive® Insight, go to Setup and Service > Interface Configuration > Port Mirroring Settings.

**Table 28: Port Mirroring Settings**

|**Function**|**Selections**|**Description**|
|---|---|---|
|Source port|l<br>X1|Frames are mirrored from this port.|
||l<br>X2||
|Destination port|l<br>X1|Frames are mirrored to this port.|
||l<br>X2||
|Block RX from destina-|Enable/Disable|Device does not receive any frames from Destination Port when en-|
|tion port||abled.|
|Enable port mirroring|Enable/Disable|Enables the Port Mirroring feature.|

## 6.4 Identifying a Unit

The winking function makes the fieldbus indicator LEDs ST, X1, and X2 flash yellow to make it easy to identify a unit. The function is enabled in MyDrive® Insight.

1. In MyDrive® Insight, click the device name in live mode.

2. Select _Device Status_ .

3. To activate or deactivate the feature, click the toggle switch.

![](_img/p0043-11.png){width=638px}

See 6.5 <u>Fieldbus Indicator LEDs for more information on interpreting the LED signals and where the LEDs are located.</u>

## 6.5 Fieldbus Indicator LEDs

The fieldbus indicator LEDs are in the top right corner of the control panel and the bottom part of the front-facing side of the modular control unit.

<span id="page-44"></span>

![](_img/p0044-01.png){width=682px}

**Figure 14: Fieldbus Indicator LEDs on Control Panel**

![](_img/p0044-03.png){width=682px}

- 1 Fieldbus indicator LEDs (ST, X1, and X2)

**Figure 15: Fieldbus Indicator LEDs on Modular Control Board**

- The LED labeled ST shows the module status.

- The LED labeled X1 shows the network status on Ethernet port X1.

- The LED labeled X2 shows the network status on Ethernet port X2.

**Table 29: Fieldbus Indicator LED Functions**

|**LED label**|**Status**|**LED pattern**|**Description**|
|---|---|---|---|
|ST|DCP blink|Flashing yel-<br>low|PROFINET discovery protocol active, 3 s flashing.|
||Not configured|Off|PROFINET not configured.|
||I/O connection faulted|Steady red|A PROFINET I/O connection has faulted.|
||Configuration mismatch|Flashing red|PROFINET configuration mismatch.|
||Configured/No I/O connection|Flashing green|Device is configured from PLC master but no I/O<br>connection has been established.|
||All I/O connections OK|Solid green|PROFINET I/O connection to device established.|

<span id="page-45"></span>

iC7-Automation PROFINET > Operating Guide > Troubleshooting

**Table 29: Fieldbus Indicator LED Functions -** (continued)

|**LED label**|**Status**|**LED pattern**|**Description**|
|---|---|---|---|
|X1/X2|DCP blink|Flashing yel-|PROFINET discovery protocol active, 3 s flashing.|
|||low||
||Link down|Off|–|
||Invalid configuration/Duplicated IP address|Solid red|IP configuration error|
||Link up|Solid green|The Ethernet link is active.|

<span id="page-46"></span>

![](_img/p0046-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
