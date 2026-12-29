# 6 Troubleshooting

## 6.1 Diagnostics

The iC7 series supports diagnostic event messaging for control systems by using faults and warnings. The faults and warnings are enabled by default. Whenever one occurs, it is indicated on the display of a control system. If diagnosis interrupt is used by the control system, it is possible to read out the fault or warning event within the PLC program and to react accordingly.

**Table 28: Diagnostics Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Diagnostics Fault</td><td>7081</td><td>• Enabled (default)<br>• Disabled</td><td>Enables diagnostic fault.<br>When disabled, the device does not send any PROFINET diagnosis message with severity Fault when a fault is present on the device.</td></tr>
<tr><td>Diagnostics Warning</td><td>7083</td><td>• Enabled (default)<br>• Disabled</td><td>Enables diagnostic warning.<br>When disabled, the device does not send any PROFINET diagno-sis message with severity Maintenance required when a warning is present on the device.</td></tr>
</table>
</div>

## 6.2 PROFINET Report

The PROFINET report is available in MyDrive® Insight. The report shows:

- Connections

- Configuration

- Mapped signals and their values

The report is a snapshot of the values from the time the report was created. It is not possible to see live data in the report.

![](_img/p0044-13.png){width=330px}

![](_img/p0044-14.png){width=330px}

**Figure 13: Example of a PROFINET Report**

<span id="page-45"></span>

## 6.3 Configuring Port Mirroring Settings

Enable or disable the port mirroring function for network troubleshooting with a network analyzer tool.

1. In MyDrive® Insight, go to Setup and Service > Interface Configuration > Port Mirroring Settings.

**Table 29: Port Mirroring Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Selections</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Source port</td><td>• X1<br>• X2</td><td>Frames are mirrored from this port.</td></tr>
<tr><td>Destination port</td><td>• X1<br>• X2</td><td>Frames are mirrored to this port.</td></tr>
<tr><td>Block RX from destina-tion port</td><td>Enable/Disable</td><td>Device does not receive any frames from Destination Port when en-abled.</td></tr>
<tr><td>Enable port mirroring</td><td>Enable/Disable</td><td>Enables the Port Mirroring feature.</td></tr>
</table>
</div>

## 6.4 Identifying a Unit

The winking function makes the fieldbus indicator LEDs ST, X1, and X2 flash yellow to make it easy to identify a unit. The function is enabled in MyDrive® Insight.

1. In MyDrive® Insight, click the device name in live mode.

2. Select _Device Status_ .

3. To activate or deactivate the feature, click the toggle switch.

![](_img/p0045-11.png){width=638px}

See 6.5 <u>Fieldbus Indicator LEDs for more information on interpreting the LED signals and where the LEDs are located.</u>

## 6.5 Fieldbus Indicator LEDs

The fieldbus indicator LEDs are in the top right corner of the control panel and the bottom part of the front-facing side of the modular control unit.

<span id="page-46"></span>

![](_img/p0046-01.png){width=682px}

**Figure 14: Fieldbus Indicator LEDs on Control Panel**

![](_img/p0046-03.png){width=696px}

![](_img/p0046-04.png){width=682px}

**Figure 15: Fieldbus Indicator LEDs on Modular Control Board**

## 1 Fieldbus indicator LEDs (ST, X1, and X2)

- The LED labeled ST shows the module status.

- The LED labeled X1 shows the network status on Ethernet port X1.

- The LED labeled X2 shows the network status on Ethernet port X2.

<span id="page-47"></span>

**Table 30: Fieldbus Indicator LED Functions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Status</strong></th><th><strong>LED pattern</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="6">ST</td><td>DCP blink</td><td>Flashing yel-low</td><td>PROFINET discovery protocol active, 3 s flashing.</td></tr>
<tr><td>Not configured</td><td>Off</td><td>PROFINET not configured.</td></tr>
<tr><td>I/O connection faulted</td><td>Steady red</td><td>A PROFINET I/O connection has faulted.</td></tr>
<tr><td>Configuration mismatch</td><td>Flashing red</td><td>PROFINET configuration mismatch.</td></tr>
<tr><td>Configured/No I/O connection</td><td>Flashing green</td><td>Device is configured from PLC master but no I/O connection has been established.</td></tr>
<tr><td>All I/O connections OK</td><td>Solid green</td><td>PROFINET I/O connection to device established.</td></tr>
<tr><td rowspan="4">X1/X2</td><td>DCP blink</td><td>Flashing yel-low</td><td>PROFINET discovery protocol active, 3 s flashing.</td></tr>
<tr><td>Link down</td><td>Off</td><td>–</td></tr>
<tr><td>Invalid configuration/Duplicated IP address</td><td>Solid red</td><td>IP configuration error</td></tr>
<tr><td>Link up</td><td>Solid green</td><td>The Ethernet link is active.</td></tr>
</table>
</div>

<span id="page-48"></span>

<span id="page-49"></span>

<span id="page-50"></span>

![](_img/p0050-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
