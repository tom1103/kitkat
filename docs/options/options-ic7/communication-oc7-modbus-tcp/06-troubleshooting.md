# 6 Troubleshooting

## 6.1 Configuring Port Mirroring Settings

Enable or disable the port mirroring function for network troubleshooting with a network analyzer tool.

1. In MyDrive® Insight, go to Setup and Service > Interface Configuration > Port Mirroring Settings.

**Table 32: Port Mirroring Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Selections</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Source port</td><td>• X1<br>• X2</td><td>Frames are mirrored from this port.</td></tr>
<tr><td>Destination port</td><td>• X1<br>• X2</td><td>Frames are mirrored to this port.</td></tr>
<tr><td>Block RX from destina-tion port</td><td>Enable/Disable</td><td>Device does not receive any frames from Destination Port when en-abled.</td></tr>
<tr><td>Enable port mirroring</td><td>Enable/Disable</td><td>Enables the Port Mirroring feature.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Status</strong></th><th><strong>LED pattern</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="4">ST</td><td>Standby</td><td>Flashing green</td><td>No active Modbus TCP connections.</td></tr>
<tr><td>I/O connection ok</td><td>Solid green</td><td>Modbus TCP connection active.</td></tr>
<tr><td>Lost Modbus connection</td><td>Flashing red</td><td>A Modbus TCP connection has failed, but 1 is still active (loss of I/O connection).</td></tr>
<tr><td>Lost all Modbus connections</td><td>Steady red</td><td>Modbus TCP connections have failed (no I/O con-nection).</td></tr>
</table>
</div>

<span id="page-44"></span>

**Table 33: Fieldbus Indicator LED Functions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Status</strong></th><th><strong>LED pattern</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="5">X1/X2</td><td>Link down</td><td>Off</td><td>–</td></tr>
<tr><td>Link up</td><td>Solid green</td><td>Ethernet link is active.</td></tr>
<tr><td>Cable fault</td><td>Solid yellow</td><td>The device has detected an Ethernet cable fault.</td></tr>
<tr><td>Collision</td><td>Flashing yel-low</td><td>Collision detected</td></tr>
<tr><td>Duplicated IP address</td><td>Solid red</td><td>IP configuration error</td></tr>
</table>
</div>

<span id="page-45"></span>
