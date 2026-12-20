# 8.8.7 Group 6.8 Preventive Maintenance

## 8.8.7.1 Setting Up Preventive Maintenance

When setting up the parameters with the control panel or MyDrive Insight, the parameters are grouped in screens as shown in the following picture.

![](../../_img/p0354-04.png){width=682px}

**Figure 134: Preventive Maintenance Parameters in MyDrive Insight**

1. Define the maintenance _Trigger Type_ .

Select how the need for maintenance is determined. There are 4 trigger types:

   - ¢ Disabled (default)

   - ¢ Running Hours (the running hours of the motor)

   - ¢ Operation Hours (the running hours of the drive)

   - ¢ Number of Starts

2. Define the maintenance _Interval_ . The interval is the number of hours or number of motor starts after which maintenance is called for.

3. Press _Apply_ to finish setting the parameters.

When a need for maintenance is triggered, the drive issues a warning and shows the maintenance request in MyDrive Insight and on the control panel.

To remove the maintenance request, the notification must be acknowledged by clicking _OK_ in MyDrive Insight or pressing the [ _OK_ ] button on the control panel. Acknowledging removes the warning and schedules a new service trigger with the same values (for example, 1000 running hours).

<span id="page-355"></span>

![](../../_img/p0355-01.png){width=682px}

**Figure 135: Maintenance Warning in MyDrive Insight**

![](../../_img/p0355-03.png){width=682px}

*Figure 136: Maintenance Warning on the Control Panel*

## 8.8.7.2 Group 6.8.1 Preventive Maintenance Status

### P 6.8.1.1 Preventive Maintenance status word

Shows the current status of the preventive maintenance services. Bit 0 represents item 1, bit 1 represents item 2, and so on.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|7042|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 6.8.1.2 Preventive Maintenance acknowledge word

Acknowledge a preventive maintenance service request. To acknowledge request 1, set bit 0, for request 2, set bit 1, and so on. The bits are automatically reset.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|7043|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## 8.8.7.3 Maintenance Request Notification and Acknowledging by Fieldbus

Preventive maintenance triggers and maintenance interval parameters can be set via the fieldbus with these parameters:

**Table 106: Fieldbus Trigger Parameters**

|**Parameter name**|**Parameter number**|
|---|---|
|Preventive Maintenance Trigger 1|7002|
|Preventive Maintenance Trigger 2|7026|

<span id="page-356"></span>

**Table 106: Fieldbus Trigger Parameters -** (continued)

|**Parameter name**|**Parameter number**|
|---|---|
|Preventive Maintenance Trigger 3|7013|
|Preventive Maintenance Trigger 4|7014|
|Preventive Maintenance Trigger 5|7029|
|Preventive Maintenance Trigger 6|7031|
|Preventive Maintenance Trigger 7|7032|
|Preventive Maintenance Trigger 8|7033|
|Preventive Maintenance Trigger 9|7034|
|Preventive Maintenance Trigger 10|7035|

**Table 107: Fieldbus Maintenance Interval Parameters**

|**Parameter name**|**Parameter number**|
|---|---|
|Preventive Maintenance Interval 1|7003|
|Preventive Maintenance Interval 2|7025|
|Preventive Maintenance Interval 3|7017|
|Preventive Maintenance Interval 4|7018|
|Preventive Maintenance Interval 5|7019|
|Preventive Maintenance Interval 6|7037|
|Preventive Maintenance Interval 7|7038|
|Preventive Maintenance Interval 8|7039|
|Preventive Maintenance Interval 9|7040|
|Preventive Maintenance Interval 10|7041|

The maintenance request can also be read via the fieldbus with the Preventive Maintenance Status Word (No. 7042) parameter. The bits of the word represent each of the 10 maintenance items.

**Table 108: Preventive Maintenance Status Word Parameter**

|**Bit**|**Description**|
|---|---|
|0|Service request item 1|
|1|Service request item 2|
|2|Service request item 3|
|3|Service request item 4|
|4|Service request item 5|
|5|Service request item 6|
|6|Service request item 7|
|7|Service request item 8|
|8|Service request item 9|
|9|Service request item 10|

<span id="page-357"></span>

The requests can be acknowledged via the fieldbus with the Preventive Maintenance Acknowledge Word (No. 7043) parameter. The bits of the word in the parameter represent each of the 10 maintenance items in the same way.
