# 5 Troubleshooting

## 5.1 Configuring Port Mirroring Settings

Enable or disable the port mirroring function for network troubleshooting with a network analyzer tool.

1. In MyDrive® Insight, go to Setup and Service > Interface Configuration > Port Mirroring Settings.

**Table 30: Port Mirroring Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Selections</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Source port</td><td>• X1<br>• X2</td><td>Frames are mirrored from this port.</td></tr>
<tr><td>Destination port</td><td>• X1<br>• X2</td><td>Frames are mirrored to this port.</td></tr>
<tr><td>Block RX from destina-tion port</td><td>Enable/Disable</td><td>Device does not receive any frames from Destination Port when en-abled.</td></tr>
<tr><td>Enable port mirroring</td><td>Enable/Disable</td><td>Enables the Port Mirroring feature.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Status</strong></th><th><strong>LED pattern</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="5"><strong>ST</strong></td><td>Standby</td><td>Flashing green</td><td>Device needs commissioning.</td></tr>
<tr><td>Operational</td><td>Solid green</td><td>Device is operational.</td></tr>
<tr><td>Recoverable fault</td><td>Flashing red</td><td>Device has detected a recoverable fault (MAR).</td></tr>
<tr><td>Unrecoverable fault</td><td>Solid red</td><td>Device has detected an unrecoverable fault (MAU).</td></tr>
<tr><td>Flash LED</td><td>Flashing red/green</td><td>Flash LED service</td></tr>
<tr><td rowspan="6"><strong>X1/X2</strong></td><td>No link/no IP</td><td>LED off</td><td>Unknown status</td></tr>
<tr><td>No connections</td><td>Flashing green</td><td>No established EtherNet/IP connections</td></tr>
<tr><td>Connected</td><td>Solid green</td><td>EtherNet/IP connection</td></tr>
<tr><td>Connection timeout</td><td>Flashing red</td><td>One or more EtherNet/IP connection timeouts.</td></tr>
<tr><td>Duplicate IP</td><td>Solid red</td><td>IP address assigned to the device is already in use.</td></tr>
<tr><td>Flash LED</td><td>Flashing red/green</td><td>Flash LED service</td></tr>
</table>
</div>

<span id="page-40"></span>

## 5.4 EtherNet/IP Report

![](_img/p0040-03.jpg){width=632px}

**Figure 13: Example of an EtherNet/IP Report**

<span id="page-41"></span>
