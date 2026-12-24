# 7 Options and Accessories for the Air-cooled System Modules

## 7.1 dU/dt Filter

The nominal switching frequency with the dU/dt Filter:

- 500 V: 3 kHz (DPWM)

- 690 V: 2 kHz (DPWM)

The maximum switching frequency with the dU/dt Filter:

- 500 V: 10 kHz (DPWM)

- 690 V: 6 kHz (DPWM)

The dU/dt Filter can be used without derating up to 70 Hz. For output frequencies higher than 70 Hz, current must be derated according to the curve shown in <u>Figure 59. Above 120 Hz, a special high-speed filter is recommended.</u>

![](_img/p0067-10.png){width=682px}

**Figure 59: Output Frequency Derating**

###### A Allowed current B Output frequency

Maximum motor cable length depends mainly on switching frequency, DC-link voltage, and motor cable setup. In nominal conditions, the maximum motor cable length is 150 m (492 ft). The motor cable length is based on the maximum number of cables for each frame. For example, the limits for a 590 A filter are based on 3 parallel cables, and for an 880 A filter on 4 parallel cables. The default motor cable operating capacitance is 0.75 nF/m. If another cable type is used, or the number of cables connected in parallel does not match the recommendations, the maximum motor cable length must be derated so that the maximum total motor cable capacitance is not exceeded.

Losses are higher in the low output frequency range (0–5 Hz). If drives are operating in this range, the maximum motor cable length (capacitance) must be derated 10%.

<span id="page-68"></span>

![](_img/p0068-01.png){width=682px}

**Figure 60: Safe Operating Area of the dU/dt Filter OF7U1**

![](_img/p0068-03.png){width=696px}

The safe operating curves for dU/dt filters are shown in Figure 60. The motor cable length is based on the default cabling of the matching drive. If there are multiple cables, the actual cable capacitance is the sum of each cable capacitance. It is assumed that the default cable type has a capacitance of 75 nF/100 m. If other cabling arrangement is used than the default, the maximum cable length must be derated so that the given total cable capacitance of safe operating curves are not exceeded.

## 7.2 Common-mode Filter

With the Common-mode Filter, the nominal switching frequency is 3 kHz DPWM. The maximum switching frequency is 6 kHz DPWM at 690 V and 10 kHz DPWM at 500 V. The Common-mode Filter can operate in the whole output frequency range of the drive.

The maximum motor cable length depends mainly on switching frequency, DC-link voltage, and motor cable setup. In nominal conditions, the maximum motor cable length is 150 m (492 ft). The motor cable length is based on the maximum number of cables for each frame. For example, the limits for a 590 A filter are based on 3 parallel cables, and for an 880 A filter on 4 parallel cables. The default motor cable operating capacitance is 0.75 nF/m. If another cable type is used, or the number of cables connected in parallel does not match the recommendations, the maximum motor cable length must be derated so that the maximum total motor cable capacitance is not exceeded.

Losses are higher in the low output frequency range (0–5 Hz). If drives are operating in this range, the maximum motor cable length (capacitance) must be derated 20%.

In an IT system, filter losses in a single-phase ground fault depend on the setup. All capacitances to ground should be minimized to minimize the fault current. The fault current increases the losses, and continuous operation during the ground fault cannot be guaranteed, especially if the filter is already in the limits without the fault. The filter has temperature protection against too high ground fault currents.

If drives are connected in parallel, the recommended common connection point for motor cables is at the motor terminals. See <u>6.6 Recommended Installation of Motor Cables.</u>

<span id="page-69"></span>

## 7.3 LCL Filter and LC Filter

The LCL or LC Filter is used with the AFE module, and it ensures correct power quality and minimal interruption to the grid. Each AFE power unit has its own LCL or LC Filter. The LCL or LC Filter is designed for the nominal AFE switching frequency. It is safe to increase the switching frequency, but decreasing the switching frequency below the nominal value increases the risk of overheating and unwanted resonances. An increased switching frequency leads to derating of the AFE module. See 10.7.1 <u>Derating the Output Current, 380–500 V AC</u> and 10.7.2 <u>Derating the Output Current, 525–690 V AC.</u>

The available variants of the filter:

- For 380–500 V system modules: LCL10 (514 A), LCL11 (816 A), LCL11W (820 A), LC11W (820 A)

- For 525–690 V system modules: LCL10 (380 A), LCL11 (530 A)

Install the LCL Filter or LC Filter at the input of the active front-end. If the AFE has parallel power units, install a separate LCL Filter or LC Filter at the input of each power unit.

The LC Filter can be installed in a system where an input transformer is needed. The inductance of the primary windings of the transformer can be used as a grid-side inductor. The short-circuit impedance of the transformer must be >4%.

In a parallel connected system, each separate LC Filter must be connected in a dedicated transformer winding.

![](_img/p0069-09.png){width=682px}

**Figure 61: Installation of the LC Filter**

**NOTICE**

Use aR-type AC fuses with the LCL Filter. Select the fuses according to the frame and the current rating of the system module. When designing the fuse installation, refer to the wiring diagrams of the AFE modules.

## 7.4 Selection of the LCL Filter

**Table 16: Selection of the LCL Filter, Voltage Class 05**

|**AFE model code**<sup>(1)</sup>|**Power unit frame**|**LCL filter**|**LCL frame**|
|---|---|---|---|
|iC7-60SA3x05-317A|AM10/AR10|OF7Z3-M-AF-05-514A|LCL10|
|iC7-60SA3x05-400A||OF7Z3-M-AF-05-514A||
|iC7-60SA3x05-514A||OF7Z3-M-AF-05-514A||
|iC7-60SA3x05-580A|AM11/AR11|OF7Z3-M-AF-05-816A|LCL11|
|||OF7Z3-M-AF-05-820A|LCL11W|
|||OF7Z1-M-AF-05-820A|LC11W|
|iC7-60SA3x05-650A|AM11/AR11|OF7Z3-M-AF-05-816A|LCL11|
|||OF7Z3-M-AF-05-820A|LCL11W|
|||OF7Z1-M-AF-05-820A|LC11W|

<span id="page-70"></span>

**Table 16: Selection of the LCL Filter, Voltage Class 05 -** (continued)

|**AFE model code**<sup>(1)</sup>|**Power unit frame**|**LCL filter**|**LCL frame**|
|---|---|---|---|
|iC7-60SA3x05-730A|AM11/AR11|OF7Z3-M-AF-05-816A|LCL11|
|||OF7Z3-M-AF-05-820A|LCL11W|
|||OF7Z1-M-AF-05-820A|LC11W|
|iC7-60SA3x05-816A|AM11/AR11|OF7Z3-M-AF-05-816A|LCL11|
|||OF7Z3-M-AF-05-820A|LCL11W|
|||OF7Z1-M-AF-05-820A|LC11W|
|iC7-60SA3x05-920A|2 x AM10/2 x AR10|2 x OF7Z3-M-AF-05-514A|2 x LCL10|
|iC7-60SA3x05-1030||2 x OF7Z3-M-AF-05-514A||
|iC7-60SA3x05-1210|2 x AM11/2 x AR11|2 x OF7Z3-M-AF-05-816A|2 x LCL11|
|||2 x OF7Z3-M-AF-05-820A|2 x LCL11W|
|iC7-60SA3x05-1410|2 x AM11/2 x AR11|2 x OF7Z3-M-AF-05-816A|2 x LCL11|
|||2 x OF7Z3-M-AF-05-820A|2 x LCL11W|
|iC7-60SA3x05-1630|2 x AM11/2 x AR11|2 x OF7Z3-M-AF-05-816A|2 x LCL11|
|||2 x OF7Z3-M-AF-05-820A|2 x LCL11W|
|iC7-60SA3x05-1860|3 x AM11/3 x AR11|3 x OF7Z3-M-AF-05-816A|3 x LCL11|
|||3 x OF7Z3-M-AF-05-820A|3 x LCL11W|
|iC7-60SA3x05-2120|3 x AM11/3 x AR11|3 x OF7Z3-M-AF-05-816A|3 x LCL11|
|||3 x OF7Z3-M-AF-05-820A|3 x LCL11W|
|iC7-60SA3x05-2450|3 x AM11/3 x AR11|3 x OF7Z3-M-AF-05-816A|3 x LCL11|
|||3 x OF7Z3-M-AF-05-820A|3 x LCL11W|
|iC7-60SA3x05-2800|4 x AM11/4 x AR11|4 x OF7Z3-M-AF-05-816A|4 x LCL11|
|||4 x OF7Z3-M-AF-05-820A|4 x LCL11W|
|iC7-60SA3x05-3270|4 x AM11/4 x AR11|4 x OF7Z3-M-AF-05-816A|4 x LCL11|
|||4 x OF7Z3-M-AF-05-820A|4 x LCL11W|
|iC7-60SA3x05-3650|5 x AM11/5 x AR11|5 x OF7Z3-M-AF-05-816A|5 x LCL11|
|||5 x OF7Z3-M-AF-05-820A|5 x LCL11W|
|iC7-60SA3x05-4080|5 x AM11/5 x AR11|5 x OF7Z3-M-AF-05-816A|5 x LCL11|
|||5 x OF7Z3-M-AF-05-820A|5 x LCL11W|
|iC7-60SA3x05-4500|6 x AM11/6 x AR11|6 x OF7Z3-M-AF-05-816A|6 x LCL11|
|||6 x OF7Z3-M-AF-05-820A|6 x LCL11W|
|iC7-60SA3x05-4900|6 x AM11/6 x AR11|6 x OF7Z3-M-AF-05-816A|6 x LCL11|
|||6 x OF7Z3-M-AF-05-820A|6 x LCL11W|

_1) 3x = 3A or 3H_

<span id="page-71"></span>

**Table 17: Selection of the LCL Filter, Voltage Class 07**

|**AFE model code**<sup>(1)</sup>|**Power unit frame**|**LCL filter**|**LCL frame**|
|---|---|---|---|
|iC7-60SA3x07-236A|AM10/AR10|OF7Z3-M-AF-07-380A|LCL10|
|iC7-60SA3x07-300A||OF7Z3-M-AF-07-380A||
|iC7-60SA3x07-334A||OF7Z3-M-AF-07-380A||
|iC7-60SA3x07-380A||OF7Z3-M-AF-07-380A||
|iC7-60SA3x07-425A|AM11/AR11|OF7Z3-M-AF-07-530A|LCL11|
|iC7-60SA3x07-475A||OF7Z3-M-AF-07-530A||
|iC7-60SA3x07-530A||OF7Z3-M-AF-07-530A||
|iC7-60SA3x07-595A|2 x AM10/2 x AR10|2xOF7Z3-M-AF-07-380A|2 x LCL10|
|iC7-60SA3x07-670A||2xOF7Z3-M-AF-07-380A||
|iC7-60SA3x07-760A||2xOF7Z3-M-AF-07-380A||
|iC7-60SA3x07-850A|2 x AM11/2 x AR11|2xOF7Z3-M-AF-07-530A|2 x LCL11|
|iC7-60SA3x07-945A||2xOF7Z3-M-AF-07-530A||
|iC7-60SA3x07-1060||2xOF7Z3-M-AF-07-530A||
|iC7-60SA3x07-1190|3 x AM11/3 x AR11|3xOF7Z3-M-AF-07-530A|3 x LCL11|
|iC7-60SA3x07-1325||3xOF7Z3-M-AF-07-530A||
|iC7-60SA3x07-1590||3xOF7Z3-M-AF-07-530A||
|iC7-60SA3x07-1780|4 x AM11/4 x AR11|4xOF7Z3-M-AF-07-530A|4 x LCL11|
|iC7-60SA3x07-2120||4xOF7Z3-M-AF-07-530A||
|iC7-60SA3x07-2380|5 x AM11/5 x AR11|5xOF7Z3-M-AF-07-530A|5 x LCL11|
|iC7-60SA3x07-2650||5xOF7Z3-M-AF-07-530A||
|iC7-60SA3x07-2970|6 x AM11/6 x AR11|6xOF7Z3-M-AF-07-530A|6 x LCL11|
|iC7-60SA3x07-3180||6xOF7Z3-M-AF-07-530A||
|iC7-60SA3x07-3350|7 x AM11/7 x AR11|7xOF7Z3-M-AF-07-530A|7 x LCL11|
|iC7-60SA3x07-3710||7xOF7Z3-M-AF-07-530A||
|iC7-60SA3x07-4000|8 x AM11/8 x AR11|8xOF7Z3-M-AF-07-530A|8 x LCL11|
|iC7-60SA3x07-4240||8xOF7Z3-M-AF-07-530A||

_1) 3x = 3A or 3H_

## 7.5 The Pre-charging Unit

The pre-charging unit is used for the pre-charging of the system modules that are connected to the same DC bus. There are 3 electrical sizes and an IEC and a UL variant of these. The pre-charging unit is available as an accessory.

<span id="page-72"></span>

![](_img/p0072-01.png){width=682px}

**Figure 62: Pre-charging Units**

![](_img/p0072-03.png){width=696px}

**Table 18: Selection of the Correct Pre-charging Unit, Voltage Class 05**

|**System modules**|**Pre-charging unit**|
|---|---|
|AM10 + IM10/AR10 + IR10|Pre-charging unit 10 (IEC or UL)|
|AM11 + IM11/AR11 + IR11||
|2 x AM10 + 2 x IM10/2 x AR10 + 2 x IR10||
|2 x AM11 + 2 x IM11/2 x AR11 + 2 x IR11|Pre-charging unit 20 (IEC or UL)|
|3 x AM11 + 3 x IM11/3 x AR11 + 3 x IR11||
|4 x AM11 + 4 x IM11/4 x AR11 + 4 x IR11||
|5 x AM11 + 5 x IM11/5 x AR11 + 5 x IR11|Pre-charging unit 30 (IEC or UL)|
|6 x AM11 + 6 x IM11/6 x AR11 + 6 x IR11||

**Table 19: Selection of the Correct Pre-charging Unit, Voltage Class 07**

|**System modules**|**Pre-charging unit**|
|---|---|
|AM10 + IM10/AR10 + IR10|Pre-charging unit 10 (IEC or UL)|
|AM11 + IM11/AR11 + IR11||
|2 x AM10 + 2 x IM10/2 x AR10 + 2 x IR10||
|2 x AM11 + 2 x IM11/2 x AR11 + 2 x IR11|Pre-charging unit 20 (IEC or UL)|
|3 x AM11 + 3 x IM11/3 x AR11 + 3 x IR11||
|4 x AM11 + 4 x IM11/4 x AR11 + 4 x IR11||
|5 x AM11 + 5 x IM11/5 x AR11 + 5 x IR11|Pre-charging unit 30 (IEC or UL)|
|6 x AM11 + 6 x IM11/6 x AR11 + 6 x IR11||
|7 x AM11 + 7 x IM11/7 x AR11 + 7 x IR11|2x pre-charging unit 20 (IEC or UL)|
|8 x AM11 + 8 x IM11/8 x AR11 + 8 x IR11||

<span id="page-73"></span>

NOTE: Select the suitable pre-charging unit according to <u>Table 20 and the total capacitance of the drive system. If the total</u> capacitance is higher than stated in the table, contact Danfoss.

**Table 20: Maximum Capacitance of the Pre-charging Unit**

|**Pre-charging unit**|**Network [V AC]**|**Capacitance [μF]**|
|---|---|---|
|Pre-charging unit 10 (IEC or UL)|400/500|66500|
||690|29500|
|Pre-charging unit 20 (IEC or UL)|400/500|184000|
||690|76500|
|Pre-charging unit 30 (IEC or UL)|400/500|275000|
||690|114500|
|2 x pre-charging unit 20 (IEC or UL)|400/500|368000|
||690|153000|

There are thermal restrictions in a repeated use of the pre-charging unit. See the allowed pre-charging cycle in a 60 °C (140 °F) ambient temperature in <u>Table 21.</u>

**Table 21: The Thermally Allowed Pre-charging Cycle**

|**Step**|**Task**|**Duration**|
|---|---|---|
|1.|Charging|10 s|
|2.|Discharging|50 s|
|3.|Charging|10 s|
|4.|Discharging|50 s|
|5.|Wait for the pre-charging unit to cool<br>down.|10 minutes|
|6.|Repeat|–|

<span id="page-74"></span>
