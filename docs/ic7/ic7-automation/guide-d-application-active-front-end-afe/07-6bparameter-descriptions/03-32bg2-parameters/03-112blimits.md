# 7.3.3 112BLimits

<span id="page-98"></span>

![](../../_img/p0098-02.png){width=92px}

Set the reactive current reference in % of grid nominal current.

## 7.3.2.2 DC-Link Voltage Reference

### P2.2.2.1 DC-link Voltage Ref. Source No. 2916

Select the source for the DC-link voltage reference. The source of the DC-link voltage reference does not follow the control place selection.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Parameter|DC-link voltage reference is taken fromparameter**No. 2910**.|
|1|Fieldbus|DC-link voltage reference is taken from fieldbus via parameter<br>**No. 6533**.|
|3|Logic Reference|The reference is obtained from the logic feature.<br>Refer to theMyDrive® Insight Logic Feature Application Guidefor<br>configuration information.|

**P2.2.2.2 DC-link Voltage Ref. No. 2910**

Set the DC-link voltage reference. Select the reference mode with parameter **No. 2888** .

### P2.2.2.3 DC-link Voltage Droop Gain No. 2912

Set the DC-link voltage drooping gain; change of DC voltage reference per (active) current change. Refer to chapter 2.1.1 General Features and the subchapter Paralleling AFEs for additional information regarding DC-link voltage drooping.

**P2.2.2.4 DC-link Voltage Ref. Filter Tc No. 2894** Set the DC-link voltage reference low pass filter time constant.

**P2.2.2.5 DC-link Voltage Ref. Float Filter Tc No. 2895** Filtering time constant of actual grid voltage when floating reference is used.

**P2.2.2.6 DC-link Voltage Ref. Mode No. 2888**

DC-link voltage reference mode selection. This parameter selects the representation of the parameter **DC-link Voltage Reference (No. 2910)** .

|**No.**|**Name**|**Description**|
|---|---|---|
|0|In % of grid nominal voltage rectified value|DC-link Voltage Reference =√2 ***Grid Nominal Voltage (No.**<br>**6537)*DC-Link Voltage Ref(No. 2910)**|
|1|In % of actual rectified grid voltage (floating)|Dc-Link Voltage Reference =√2 ***Grid Voltage (No. 9040)***<br>**DC-Link Voltage Ref(No. 2910)**|

## 7.3.3 Limits

This group contains parameters for configuring different limits for the converter.

## 7.3.3.1 Grid Current Limit

**P2.3.1.1 Neg. Active Current Limit No. 2855** Set the active current limit in negative direction in % of the grid nominal current.

**P2.3.1.2 Pos. Active Current Limit No. 2858**
