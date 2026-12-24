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

|**LED label**|**Status**|**LED pattern**|**Description**|
|---|---|---|---|
|X1|Infrequent good communication|Flashing green|No active RS-485 connections.|
||Communication is good|Solid green|RS-485 connection active.|
||No communication|Off|There is no communication, or no serial communica-<br>tion on the UART port.|
||Intermittent problems|Flashing red|Received more error bytes compared to valid bytes.|
||Wrong configuration|Steady red|Wrong serial configuration, for example, because of<br>a baud rate mismatch or parity mismatch.|
|ST|No communication|Off|There is no communication, for example, because of<br>a broken cable.|
||Infrequent valid Modbus RTU frames|Green blink|Infrequent valid Modbus RTU frames received.|
||Frequent valid Modbus RTU frames.|Green|Frequent valid Modbus RTU frames received.|
||Invalid Modbus RTU request|Flashing red|Invalid Modbus request, for example, because the<br>entity does not exist, the function code is not sup-<br>ported, or access is denied.|
||Dropped Modbus RTU frames|Steady red|Dropped Modbus frames, for example, because of a<br>CRC error, invalid length, or an RTU framing error.|

## 6.3 Diagnostic Counters

The Modbus RTU diagnostic counters are used to monitor and diagnose RTU communication. The limit of each counter is 4.294.967.295 (maximum value of data type uint32_t). If the counter exceeds the limit, it restarts from zero. No information about the counter completing a cycle is recorded and no notifications are sent. The counters are reset when the drive restarts, or a warm start or cold start is executed.

The counters monitor the status on the UART level and not in the module level.

**Table 53: UART Diagnostic Counters**

|**Counter name**|**Description**|
|---|---|
|RxByteCounter|Total count of all received bytes|
|TxByteCounter|Total count of all transmitted bytes.|
|RxDataFormatErrorCounter|Total count of all received data format error bytes.|
|RxFifoOverflowCounter|Total count of all received overflow bytes.|

<span id="page-46"></span>

![](_img/p0046-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
