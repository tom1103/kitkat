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

|**LED label**|**Color**|**Status**|**LED pattern**|**Description**|
|---|---|---|---|---|
|ST|Green|Initialization|Off|The device is in state INIT|
|||Pre-operational|Blinking|The device is in state PRE-<br>OPERATIONAL|
|||Safe-operational|Single flash|The device is in state SAFE-<br>OPERATIONAL|
|||Operational|On|The device is in OPER-<br>ATIONAL|
||Red/Green|Application watchdog time-<br>out|Red double flash in be-<br>tween green|Process data watchdog<br>timeout/EtherCAT watch-<br>dog timeout|
|||Local error|Red single flash in between<br>green|EtherCAT state has been<br>changed autonomously|
|||Invalid configuration|Blinking red/green with<br>50% duty cycle.|General configuration error|
|X0|Green|X0 link activity|Off|No link|
||||On|Link OK, no data|
||||Blinking|Link OK, data communica-<br>tion|
||Orange|X0 link speed|Off|No link or 10 Mbps link|
||||On|100 Mbps link|
|X1|Green|-|-|Link/activity status of the IN<br>port (X1)|
|||Link, but no activity|On|Ethernet link established|
|||Link and activity|Flickering|Ethernet link established<br>and active|
|||-|Off|No Ethernet link|
|X2|Green|-|-|Link/activity status of the<br>OUT port (X2)|
|||Link, but no activity|On|Ethernet link established|
|||Link and activity|Flickering|Ethernet link established<br>and active|
|||-|Off|No Ethernet link|

<span id="page-42"></span>

![](_img/p0042-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
