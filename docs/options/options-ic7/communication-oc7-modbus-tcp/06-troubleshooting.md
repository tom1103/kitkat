# 6 Troubleshooting

## 6.1 Configuring Port Mirroring Settings

Enable or disable the port mirroring function for network troubleshooting with a network analyzer tool.

1. In MyDrive® Insight, go to Setup and Service > Interface Configuration > Port Mirroring Settings.

**Table 32: Port Mirroring Settings**

|**Function**|**Selections**|**Description**|
|---|---|---|
|Source port|l<br>X1|Frames are mirrored from this port.|
||l<br>X2||
|Destination port|l<br>X1|Frames are mirrored to this port.|
||l<br>X2||
|Block RX from destina-|Enable/Disable|Device does not receive any frames from Destination Port when en-|
|tion port||abled.|
|Enable port mirroring|Enable/Disable|Enables the Port Mirroring feature.|

## 6.2 Identifying a Unit

The winking function makes the fieldbus indicator LEDs flash yellow to make it easy to identify a unit. The function is enabled in MyDrive® Insight.

1. In MyDrive® Insight, click the device name in live mode.

2. Select _Device Status_ .

3. To activate or deactivate the feature, click the toggle switch.

![](_img/p0042-12.png){width=638px}

See 6.3 <u>Fieldbus Indicator LEDs</u> for more information on interpreting the LED signals and where the LEDs are located.

## 6.3 Fieldbus Indicator LEDs

The fieldbus indicator LEDs are in the top right corner of the control panel and the bottom part of the front-facing side of the modular control unit.

<span id="page-43"></span>

![](_img/p0043-01.png){width=682px}

**Figure 12: Fieldbus Indicator LEDs on Control Panel**

![](_img/p0043-03.png){width=696px}

![](_img/p0043-04.png){width=682px}

**Figure 13: Fieldbus Indicator LEDs on Modular Control Board**

## 1 Fieldbus indicator LEDs (ST, X1, and X2)

- The LED labeled ST shows the module status.

- The LED labeled X1 shows the network status on Ethernet port X1.

- The LED labeled X2 shows the network status on Ethernet port X2.

**Table 33: Fieldbus Indicator LED Functions**

|**LED label**|**Status**|**LED pattern**|**Description**|
|---|---|---|---|
|ST|Standby|Flashing green|No active Modbus TCP connections.|
||I/O connection ok|Solid green|Modbus TCP connection active.|
||Lost Modbus connection|Flashing red|A Modbus TCP connection has failed, but 1 is still<br>active (loss of I/O connection).|
||Lost all Modbus connections|Steady red|Modbus TCP connections have failed (no I/O con-<br>nection).|

<span id="page-44"></span>

**Table 33: Fieldbus Indicator LED Functions -** (continued)

|**LED label**|**Status**|**LED pattern**|**Description**|
|---|---|---|---|
|X1/X2|Link down|Off|–|
||Link up|Solid green|Ethernet link is active.|
||Cable fault|Solid yellow|The device has detected an Ethernet cable fault.|
||Collision|Flashing yel-<br>low|Collision detected|
||Duplicated IP address|Solid red|IP configuration error|

<span id="page-45"></span>
