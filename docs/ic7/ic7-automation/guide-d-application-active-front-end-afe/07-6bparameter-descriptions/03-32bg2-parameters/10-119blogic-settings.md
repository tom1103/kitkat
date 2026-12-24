# 7.3.10 119BLogic Settings

<span id="page-135"></span>

![](../../_img/p0135-02.png){width=92px}

Imbalance needed in stop state for the missing phase condition to be true.

**P2.9.12.3 Phase Fault Delay No. 265**

Time required for the missing phase condition being true before trip is generated.

## 7.3.9.13 Pre-Charge Monitoring

**P2.9.13.1 Max. Pre-Charge Time No. 6564**

Set maximum allowed pre-charge time in seconds.

**P2.9.13.2 Min. Pre-Charge Time**

**No. 6565**

Set minimum allowed pre-charge time in seconds.

## P2.9.13.3 Ext. Pre-Charge Monitor Response No. 6568

Set the response of external pre-charge monitoring exception.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## 7.3.9.14 Input Section Over Temperature

**P2.9.14.1 Input Section Overtemp. Input No. 5310**

Select an input terminal for the mains input section overtemperature event. It is activated when the input becomes LOW, FALSE or 0.

**P2.9.14.2 Input Section Overtemp. Response No. 5310** Select the response to the mains input section overtemperature event.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|

## 7.3.10 Logic Settings

This group contains logic feature related settings. For more information, please refer to the MyDrive® Insight Logic Feature Application Guide.

**P2.10.1 Logic User Parameter 1 No. 380**

User parameter providing user configurability for Logic. The value is retained across power cycles.

**P2.10.2 Logic User Parameter 2 No. 381**

User parameter providing user configurability for Logic. The value is retained across power cycles.

<span id="page-136"></span>

![](../../_img/p0136-02.png){width=92px}

## P2.10.3 Logic User Parameter 3 No. 382

User parameter providing user configurability for Logic. The value is retained across power cycles.

**P2.10.4 Logic User Parameter 4 No. 383**

User parameter providing user configurability for Logic. The value is retained across power cycles.

**P2.10.5 Logic User Parameter 5 No. 384** User parameter providing user configurability for Logic. The value is retained across power cycles. **P2.10.6 Logic User Parameter 6 No. 385**

User parameter providing user configurability for Logic. The value is retained across power cycles.

User parameter providing user configurability for Logic. The value is retained across power cycles.

**P2.10.7 Logic User Parameter 7 No. 386**

User parameter providing user configurability for Logic. The value is retained across power cycles.

**P2.10.8 Logic User Parameter 8 No. 387**

User parameter providing user configurability for Logic. The value is retained across power cycles.

## P2.10.9 Logic Process Input 1  No. 360

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

## P2.10.10 Logic Process Input 2  No. 361

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

## P2.10.11 Logic Process Input 3  No. 362

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

## P2.10.12 Logic Process Input 4  No. 363

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

**P2.10.13 Logic Process Output 1 No. 370**

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

**P2.10.14 Logic Process Output 2 No. 371**

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

**P2.10.15 Logic Process Output 3 No. 372**

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

**P2.10.16 Logic Process Output 4 No. 373**

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.
