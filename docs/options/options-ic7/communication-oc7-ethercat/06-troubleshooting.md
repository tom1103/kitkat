# 6 Troubleshooting

## 6.1 Fieldbus Indicator LEDs

The fieldbus indicator LEDs are in the top right corner of the control panel and the bottom part of the front-facing side of the modular control unit.

![](_img/p0040-04.png){width=682px}

**Figure 15: Fieldbus Indicator LEDs on Control Panel**

![](_img/p0040-06.png){width=696px}

![](_img/p0040-07.png){width=682px}

**Figure 16: Fieldbus Indicator LEDs on Modular Control Board**

![](_img/p0040-09.png){width=696px}

- The LED labeled ST shows the module status.

- The LED labeled X1 shows the network status on Ethernet port X1.

- The LED labeled X2 shows the network status on Ethernet port X2.

<span id="page-41"></span>

**Table 25: Fieldbus Indicator LED Functions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Color</strong></th><th><strong>Status</strong></th><th><strong>LED pattern</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="7">ST</td><td rowspan="4">Green</td><td>Initialization</td><td>Off</td><td>The device is in state INIT</td></tr>
<tr><td>Pre-operational</td><td>Blinking</td><td>The device is in state PRE-OPERATIONAL</td></tr>
<tr><td>Safe-operational</td><td>Single flash</td><td>The device is in state SAFE-OPERATIONAL</td></tr>
<tr><td>Operational</td><td>On</td><td>The device is in OPER-ATIONAL</td></tr>
<tr><td rowspan="3">Red/Green</td><td>Application watchdog time-out</td><td>Red double flash in be-tween green</td><td>Process data watchdog timeout/EtherCAT watch-dog timeout</td></tr>
<tr><td>Local error</td><td>Red single flash in between green</td><td>EtherCAT state has been changed autonomously</td></tr>
<tr><td>Invalid configuration</td><td>Blinking red/green with 50% duty cycle.</td><td>General configuration error</td></tr>
<tr><td rowspan="5">X0</td><td rowspan="3">Green</td><td rowspan="3">X0 link activity</td><td>Off</td><td>No link</td></tr>
<tr><td>On</td><td>Link OK, no data</td></tr>
<tr><td>Blinking</td><td>Link OK, data communica-tion</td></tr>
<tr><td rowspan="2">Orange</td><td rowspan="2">X0 link speed</td><td>Off</td><td>No link or 10 Mbps link</td></tr>
<tr><td>On</td><td>100 Mbps link</td></tr>
<tr><td rowspan="4">X1</td><td rowspan="4">Green</td><td>-</td><td>-</td><td>Link/activity status of the IN port (X1)</td></tr>
<tr><td>Link, but no activity</td><td>On</td><td>Ethernet link established</td></tr>
<tr><td>Link and activity</td><td>Flickering</td><td>Ethernet link established and active</td></tr>
<tr><td>-</td><td>Off</td><td>No Ethernet link</td></tr>
<tr><td rowspan="4">X2</td><td rowspan="4">Green</td><td>-</td><td>-</td><td>Link/activity status of the OUT port (X2)</td></tr>
<tr><td>Link, but no activity</td><td>On</td><td>Ethernet link established</td></tr>
<tr><td>Link and activity</td><td>Flickering</td><td>Ethernet link established and active</td></tr>
<tr><td>-</td><td>Off</td><td>No Ethernet link</td></tr>
</table>
</div>

<span id="page-42"></span>

![](_img/p0042-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
