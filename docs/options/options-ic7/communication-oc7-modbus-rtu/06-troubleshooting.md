# 6 Troubleshooting

## 6.1 Identifying a Unit

The winking function makes the fieldbus indicator LEDs flash yellow to make it easy to identify a unit. The function is enabled in MyDrive® Insight.

1. In MyDrive® Insight, click the device name in live mode.

2. Select _Device Status_ .

3. To activate or deactivate the feature, click the toggle switch.

![](_img/p0044-07.png){width=638px}

See 6.2 <u>Fieldbus Indicator LEDs</u> for more information on interpreting the LED signals and where the LEDs are located.

## 6.2 Fieldbus Indicator LEDs

There are 3 LEDs (X1, X2, and ST) on the top right corner of the control panel. The LED labeled X1 shows the network status on the RS-485 port X4 and the LED labeled ST shows the module status.

![](_img/p0044-11.png){width=682px}

**Figure 11: Fieldbus Indicator LEDs on Control Panel**

<span id="page-45"></span>

**Table 52: Fieldbus Indicator LED Functions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Status</strong></th><th><strong>LED pattern</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="5">X1</td><td>Infrequent good communication</td><td>Flashing green</td><td>No active RS-485 connections.</td></tr>
<tr><td>Communication is good</td><td>Solid green</td><td>RS-485 connection active.</td></tr>
<tr><td>No communication</td><td>Off</td><td>There is no communication, or no serial communica-tion on the UART port.</td></tr>
<tr><td>Intermittent problems</td><td>Flashing red</td><td>Received more error bytes compared to valid bytes.</td></tr>
<tr><td>Wrong configuration</td><td>Steady red</td><td>Wrong serial configuration, for example, because of a baud rate mismatch or parity mismatch.</td></tr>
<tr><td rowspan="5">ST</td><td>No communication</td><td>Off</td><td>There is no communication, for example, because of a broken cable.</td></tr>
<tr><td>Infrequent valid Modbus RTU frames</td><td>Green blink</td><td>Infrequent valid Modbus RTU frames received.</td></tr>
<tr><td>Frequent valid Modbus RTU frames.</td><td>Green</td><td>Frequent valid Modbus RTU frames received.</td></tr>
<tr><td>Invalid Modbus RTU request</td><td>Flashing red</td><td>Invalid Modbus request, for example, because the entity does not exist, the function code is not sup-ported, or access is denied.</td></tr>
<tr><td>Dropped Modbus RTU frames</td><td>Steady red</td><td>Dropped Modbus frames, for example, because of a CRC error, invalid length, or an RTU framing error.</td></tr>
</table>
</div>

## 6.3 Diagnostic Counters

The Modbus RTU diagnostic counters are used to monitor and diagnose RTU communication. The limit of each counter is 4.294.967.295 (maximum value of data type uint32_t). If the counter exceeds the limit, it restarts from zero. No information about the counter completing a cycle is recorded and no notifications are sent. The counters are reset when the drive restarts, or a warm start or cold start is executed.

The counters monitor the status on the UART level and not in the module level.

**Table 53: UART Diagnostic Counters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Counter name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>RxByteCounter</td><td>Total count of all received bytes</td></tr>
<tr><td>TxByteCounter</td><td>Total count of all transmitted bytes.</td></tr>
<tr><td>RxDataFormatErrorCounter</td><td>Total count of all received data format error bytes.</td></tr>
<tr><td>RxFifoOverflowCounter</td><td>Total count of all received overflow bytes.</td></tr>
</table>
</div>

<span id="page-46"></span>

![](_img/p0046-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
