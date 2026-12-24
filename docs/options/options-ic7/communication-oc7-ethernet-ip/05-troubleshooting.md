# 5 Troubleshooting

## 5.1 Configuring Port Mirroring Settings

Enable or disable the port mirroring function for network troubleshooting with a network analyzer tool.

1. In MyDrive® Insight, go to Setup and Service > Interface Configuration > Port Mirroring Settings.

**Table 30: Port Mirroring Settings**

|**Function**|**Selections**|**Description**|
|---|---|---|
|Source port|l<br>X1|Frames are mirrored from this port.|
||l<br>X2||
|Destination port|l<br>X1|Frames are mirrored to this port.|
||l<br>X2||
|Block RX from destina-|Enable/Disable|Device does not receive any frames from Destination Port when en-|
|tion port||abled.|
|Enable port mirroring|Enable/Disable|Enables the Port Mirroring feature.|

## 5.2 Identifying a Unit

The winking function makes the fieldbus indicator LEDs ST, X1, and X2 flash yellow to make it easy to identify a unit. The function is enabled in MyDrive® Insight.

1. In MyDrive® Insight, click the device name in live mode.

2. Select _Device Status_ .

3. To activate or deactivate the feature, click the toggle switch.

![](_img/p0037-12.png){width=638px}

See 5.3 <u>Fieldbus Indicator LEDs for more information on interpreting the LED signals and where the LEDs are located.</u>

<span id="page-38"></span>

## 5.3 Fieldbus Indicator LEDs

The fieldbus indicator LEDs are in the top right corner of the control panel and the bottom part of the front-facing side of the modular control unit.

![](_img/p0038-03.png){width=682px}

**Figure 11: Fieldbus Indicator LEDs on Control Panel**

![](_img/p0038-05.png){width=682px}

**Figure 12: Fieldbus Indicator LEDs on Modular Control Board**

- 1 Fieldbus indicator LEDs (ST, X1, and X2)

- The LED labeled ST shows the module status.

- The LED labeled X1 shows the network status on Ethernet port X1.

- The LED labeled X2 shows the network status on Ethernet port X2.

<span id="page-39"></span>

**Table 31: Fieldbus Indicator LED Functions**

|**LED label**|**Status**|**LED pattern**|**Description**|
|---|---|---|---|
|**ST**|Standby|Flashing green|Device needs commissioning.|
||Operational|Solid green|Device is operational.|
||Recoverable fault|Flashing red|Device has detected a recoverable fault (MAR).|
||Unrecoverable fault|Solid red|Device has detected an unrecoverable fault (MAU).|
||Flash LED|Flashing red/green|Flash LED service|
|**X1/X2**|No link/no IP|LED off|Unknown status|
||No connections|Flashing green|No established EtherNet/IP connections|
||Connected|Solid green|EtherNet/IP connection|
||Connection timeout|Flashing red|One or more EtherNet/IP connection timeouts.|
||Duplicate IP|Solid red|IP address assigned to the device is already in use.|
||Flash LED|Flashing red/green|Flash LED service|

<span id="page-40"></span>

## 5.4 EtherNet/IP Report

![](_img/p0040-03.jpg){width=632px}

**Figure 13: Example of an EtherNet/IP Report**

<span id="page-41"></span>
