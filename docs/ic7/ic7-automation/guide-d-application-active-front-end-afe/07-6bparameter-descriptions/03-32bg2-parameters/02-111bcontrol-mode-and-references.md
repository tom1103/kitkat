# 7.3.2 111BControl Mode and References

<span id="page-97"></span>

![](../../_img/p0097-01.png){width=92px}

#### Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|4|Wide-voltage range|Unit nominal voltage and current are set according to the<br>unit’s whole voltage range.|
|||• For example, for T5-units this range is 380–500 V AC.|
|||• For example,for T7-units this range is 525–690 V AC.|

### P2.1.7 Overload Mode No. 2833

Select the overload mode. Overloading mode selects an overtemperature protection profile for the converter, effecting current limits, and protection activation times. With a higher overloading mode, the converter operates in a greater degree of overloading before protections take effect. Specific limits and activation delays depend on the conditions.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Automatic|The converter automatically determines whether to use the<br>Low or High Overload Mode.|
|1|Low overload (LO)|The converter uses the lower overloading profile.<br>Overtemperature protection is activated with a lesser degree<br>of overload.|
|2|High overload (HO1)|The converter uses a higher overloading profile.<br>Overtemperature protection is activated with a higher degree<br>of overload.|
|3|High overload increased duty (HO2)|The converter uses the highest overloading profile.<br>Overtemperature protection is activated with the highest<br>degree of overload.|

### P2.1.8 Current/Power Positive Direction No. 2947 Select the sign convention to be used for current and power.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|From DC link to Grid|Current and power are positive when flowing from DC link side<br>togrid side.|
|1|From Grid to DC Link|Current and power are positive when flowing from grid side to<br>DC link side.|

**P2.1.9 Paralleling Sync. Mode No. 9654** Enable synchronization controller for parallel-connected converters without galvanic isolation to reduce circulating common mode current.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Disabled||
|1|Enabled||

## 7.3.2 Control Mode and References

This group contains parameters for configuring the control mode and references for the converter.

## 7.3.2.1 Grid Current Reference P2.2.1.1 Reactive Current Ref.
