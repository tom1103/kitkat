# 7.3.9 118BProtections and Responses

<span id="page-120"></span>

![](../../_img/p0120-01.png){width=92px}

## Application Guide

|**Bit. No.**|**Name**|**Description**|
|---|---|---|
|0|Filter inactive||
|1|Filter active||

## 7.3.8.5 Cooling Fan Control

This group contains parameters for setting up the control of the cooling fans of the converter. These parameters are relevant only for air-cooled units.

## P2.8.5.1 Main Fan Minimum Speed No. 2932

Set the minimum speed of the main cooling fan. The main cooling fans handle the cooling demand for the power modules and passive components placed in the cooling channel. The actual speed of a fan depends on the operating conditions of the drive.

## P2.8.5.2 Internal Fan Minimum Speed No. 2928

Set the minimum speed of the internal cooling fan. The internal fan handles the cooling demand for electronic equipment in the power module. The actual speed of a fan depends on the operating conditions of the drive.

## P2.8.5.3 Main Fan Operating Mode Select the main cooling fan operating mode.

## No. 2949

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Standard operation|Default mode.|
|1|Reduced acoustics|Fan speed is reduced to achievequieter operation.|
|2|Cooler operation|Fan speed is increased to boost the coolingeffect.|

## 7.3.8.6 LCL-Filter

This group contains parameters for the LCL-Filter inductors and capacitors.

**P2.8.6.1 LCL Filter L1 No. 2904**

Set the converter side filter inductance.

**P2.8.6.2 LCL Filter Cf No. 2905** Set the filter capacitance.

**P2.8.6.3 LCL Filter L2 No. 2906** Set the input filter inductance.

## 7.3.9 Protections and Responses

This group contains parameters for applying most the converter’s protection related configurations.

## 7.3.9.1 General Settings

**P2.9.1.1 Retry after Fault**

## No. 2927

Enables retry functionality (ride-through) functionality for the following fault type events. The number of retry attempts and the retry window depend on the event and the size and rating of the power unit.

<span id="page-121"></span>

![](../../_img/p0121-01.png){width=92px}

## Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Disabled||
|1|Enabled||

The following fault type events are retry-capable:

|**Name**|**Number**|**Name**|**Number**|**Name**|**Number**|
|---|---|---|---|---|---|
|Ground Fault 2|4354|Output Current High 1|4369|Output Current High 2|4370|
|Brake Ch. Switch Shorted|4403|DC-link Voltage Low|4146|DC-link Voltage High 2|4144|

## 7.3.9.2 Misc. Responses

## P2.9.2.1 DC-link Voltage Ripple Response

## No. 2929

Select the mode of excessive DC-link voltage ripple protection. Excessive voltage ripples are detected when the peak-to-peak amplitude of the DC voltage exceeds the converter’s internal limit for too long a time. Both the limit and time depend on the power unit type and rating.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Disabled|Effectively nothing is done when excessive rippling is<br>detected.|
|1|Fault|After detecting excessive ripples for too long, the converter<br>issues a fault and stops modulation.|
|2|Automatically derate + Fault|After detecting excessive ripples, the converter derates the<br>maximum allowed output frequency.<br>If the derating does not reduce the rippling soon enough, the<br>converter issues a fault and stops modulation.<br>The derating is released if the ripple amplitude is reduced<br>below the detection limit.|

## P2.9.2.2 LCL Fan Fail Response No. 2941 Select the converter response to an LCL Fan Fail.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## 7.3.9.3 External Event

External events are protection functions which can be configured to trigger converter events (warnings, faults, and so on) through inputs. Two separate events are available, both can be triggered with an active-high or active-low signals.

**P2.9.3.1 External Event 1 Input No. 4557** Select an input for the external event.

<span id="page-122"></span>

![](../../_img/p0122-01.png){width=92px}

## Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None(False)|No input is selected. A virtual value of FALSE is applied.|
|1|None(True)|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word 1 digital input bits|Fieldbus CTW1 digital input bits 12–15 are presented as<br>options.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

**P2.9.3.2 Ext. Event 1 Inverse Input No. 4558** Select an inverted input for the external event 1 function.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None(False)|No input is selected. A virtual value of FALSE is applied.|
|1|None(True)|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word 1 digital input bits|Fieldbus CTW1 digital input bits 12–15 are presented as<br>options.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

**P2.9.3.3 External Event 1 Response** Select the response to an external event.

**No. 4559**

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## P2.9.3.4 External Event 2 Input

## No. 4560

Select an input for the external event.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None(False)|No input is selected. A virtual value of FALSE is applied.|
|1|None(True)|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word 1 digital input bits|Fieldbus CTW1 digital input bits 12–15 are presented as<br>options.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input|

<span id="page-123"></span>

![](../../_img/p0123-01.png){width=92px}

## Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|||terminals is presented as an option. The specific set depends|
|||on the type and number of I/O options installed in the system.|

**P2.9.3.5 Ext. Event 2 Inverse Input No. 4561** Select an inverted input for the external event 2 function.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None(False)|No input is selected. A virtual value of FALSE is applied.|
|1|None(True)|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word 1 digital input bits|Fieldbus CTW1 digital input bits 12–15 are presented as<br>options.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

## P2.9.3.6 External Event 2 Response Select the response to an external event.

## No. 4562

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## 7.3.9.4 Cooling Monitor

The cooling monitor feature is relative for liquid-cooled converters. It is designed to allow the converter to receive a single digital signal from the cooling unit when it experiences errors. The converter then acts as configured.

## P2.9.4.1 Cooling Monitor Input No. 2400 Select the input for the negated cooling monitor signal.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None(False)|No input is selected. A virtual value of FALSE is applied.|
|1|None(True)|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word 1 digital input bits|Fieldbus CTW1 digital input bits 12–15 are presented as<br>options.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

<span id="page-124"></span>

![](../../_img/p0124-02.png){width=92px}

## P2.9.4.2 Cooling Monitor Fault Delay No. 2401

Set a delay before the cooling monitor issues a fault. Only valid if fault is selected.

**P2.9.4.3 Cooling Monitor Response No. 2402** Select the response to a missing cooling monitor signal. The response is selected for both stopped and running states.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Warning while running|The converter issues a warning if the cooling signal is lost, and<br>the converter is running.|
|1|Warning|The converter issues a warningif the coolingsignal is lost.|
|2|Warning, Fault after Timeout while running|The converter issues a warning if the cooling signal is lost.<br>If the converter is running, the event is escalated into a fault<br>after the fault delay (**No. 2401**).|
|3|Warning and Fault after Timeout while running|The converter issues a warning if the cooling signal is lost, and<br>the converter is running.<br>After the fault delay (**No. 2401**), the event is escalated into a<br>fault.|

## 7.3.9.5 Measured Temp. Protection

The measured temperature protection offers 10 individual protection channels for monitoring temperatures of external devices like filters or motor windings through temperature probes. Each protection can be configured to trigger an individual event, which can be used to identify the source of the high temperature measurement.

Each protection has two configurable stages, as illustrated in the following figure. Stage 1 is used to trigger a warning, while stage 2 can be used to trigger a more severe event, which may possibly stop the converter (fault). The activation levels of both stages and the event response of stage 2 can be configured. The levels of both stages can be configured to be the same, if two stages are unnecessary.

![](../../_img/p0124-10.png){width=291px}

Figure 51: Operation principle of temperature measurement protection function.

Additionally, a temperature measurement range check feature is also available, as presented in the following figure. A range can be defined for checking the validity of each measured temperature protection. If the absolute measurement value of any protection exceeds this range, a separate event can be triggered.

<span id="page-125"></span>

![](../../_img/p0125-01.png){width=92px}

## Application Guide

![](../../_img/p0125-03.png){width=314px}

Figure 52: Operation principle of temperature measurement range check.

**NOTICE**

The range check is also sensor‑specific, even though its limits and response are common for all sensors. If the range‑check exception is triggered for a particular sensor, Stage 2 protection is deactivated for that sensor. This prevents, for example, a wire break (which would cause a rapid temperature rise above the Stage 2 limit in the faulty sensor) from generating a Stage 2 event. Instead, the drive executes the common measurement range check response and generate a sensor‑specific Stage 1 warning.

If the common range check is disabled (the response is set to No Response), Stage 2 protection is activated according to the response defined by the sensor-specific Temp. Limit 2 Response parameters.

**7.3.9.5.1 Temp. 1 Protection P2.9.5.1.1 Temp. 1 Input No. 5206**

Select the temperature sensor input for the temperature protection.

**P2.9.5.1.2 Temp. 1 Limit 1 No. 5207**

Set the temperature level for issuing a warning.

**P2.9.5.1.3 Temp. 1 Limit 2**

**No. 5208**

Set the temperature level for issuing a protection response.

**P2.9.5.1.4 Temp. 1 Limit 2 Response** Select the response for exceeding the limit.

## No. 5209

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|

<span id="page-126"></span>

![](../../_img/p0126-01.png){width=92px}

### Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

### 7.3.9.5.2 Temp. 2 Protection

## P2.9.5.2.1 Temp. 2 Input No. 5210

Select the temperature sensor input for the temperature protection.

**P2.9.5.2.2 Temp. 2 Limit 1**

## No. 5211

Set the temperature level for issuing a warning.

**P2.9.5.2.3 Temp. 2 Limit 2 No. 5212**

Set the temperature level for issuing a protection response.

**P2.9.5.2.4 Temp. 2 Limit 2 Response** Select the response for exceeding the limit.

## No. 5213

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

### 7.3.9.5.3 Temp. 3 Protection

**P2.9.5.3.1 Temp. 3 Input No. 5214** Select the temperature sensor input for the temperature protection.

## P2.9.5.3.2 Temp. 3 Limit 1 No. 5215

Set the temperature level for issuing a warning.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

**P2.9.5.3.3 Temp. 3 Limit 2 No. 5216** Set the temperature level for issuing a protection response.

**P2.9.5.3.4 Temp. 3 Limit 2 Response** Select the response for exceeding the limit.

<span id="page-127"></span>

![](../../_img/p0127-01.png){width=92px}

### Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

### 7.3.9.5.4 Temp. 4 Protection P2.9.5.4.1 Temp. 4 Input No. 5218

Select the temperature sensor input for the temperature protection.

**P2.9.5.4.2 Temp. 4 Limit 1 No. 5219** Set the temperature level for issuing a warning.

## P2.9.5.4.3 Temp. 4 Limit 2 No. 5220

Set the temperature level for issuing a protection response.

## P2.9.5.4.4 Temp. 4 Limit 2 Response Select the response for exceeding the limit.

## No. 5221

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

### 7.3.9.5.5 Temp. 5 Protection P2.9.5.5.1 Temp. 5 Input No. 5222

Select the temperature sensor input for the temperature protection.

**P2.9.5.5.2 Temp. 5 Limit 1**

## No. 5223

Set the temperature level for issuing a warning.

**P2.9.5.5.3 Temp. 5 Limit 2**

## No. 5224

Set the temperature level for issuing a protection response.

## P2.9.5.5.4 Temp. 5 Limit 2 Response Select the response for exceeding the limit.

## No. 5225

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|

<span id="page-128"></span>

![](../../_img/p0128-01.png){width=92px}

### Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

### 7.3.9.5.6 Temp. 6 Protection

## P2.9.5.6.1 Temp. 6 Input No. 5226

Select the temperature sensor input for the temperature protection.

**P2.9.5.6.2 Temp. 6 Limit 1 No. 5227**

Set the temperature level for issuing a warning.

## P2.9.5.6.3 Temp. 6 Limit 2 No. 5228

Set the temperature level for issuing a protection response.

**P2.9.5.6.4 Temp. 6 Limit 2 Response** Select the response for exceeding the limit.

## No. 5229

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

### 7.3.9.5.7 Temp. 7 Protection P2.9.5.7.1 Temp. 7 Input No. 5239

Select the temperature sensor input for the temperature protection.

**P2.9.5.7.2 Temp. 7 Limit 1 No. 5243** Set the temperature level for issuing a warning.

**P2.9.5.7.3 Temp. 7 Limit 2 No. 5269** Set the temperature level for issuing a protection response.

**P2.9.5.7.4 Temp. 7 Limit 2 Response** Select the response for exceeding the limit.

## No. 5235

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

<span id="page-129"></span>

![](../../_img/p0129-02.png){width=92px}

### 7.3.9.5.8 Temp. 8 Protection P2.9.5.8.1 Temp. 8 Input No. 5240

Select the temperature sensor input for the temperature protection.

**P2.9.5.8.2 Temp. 8 Limit 1 No. 5247**

Set the temperature level for issuing a warning.

**P2.9.5.8.3 Temp. 8 Limit 2**

## No. 5270

Set the temperature level for issuing a protection response.

**P2.9.5.8.4 Temp. 8 Limit 2 Response**

## No. 5236

Select the response for exceeding the limit.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

### 7.3.9.5.9 Temp. 9 Protection

**P2.9.5.9.1 Temp. 9 Input No. 5241** Select the temperature sensor input for the temperature protection.

**P2.9.5.9.2 Temp. 9 Limit 1 No. 5249**

Set the temperature level for issuing a warning.

**P2.9.5.9.3 Temp. 9 Limit 2 No. 5271** Set the temperature level for issuing a protection response.

**P2.9.5.9.4 Temp. 9 Limit 2 Response** Select the response for exceeding the limit.

**No. 5237**

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

### 7.3.9.5.10 Temp. 10 Protection P2.9.5.10.1 Temp. 10 Input

<span id="page-130"></span>

![](../../_img/p0130-02.png){width=92px}

Select the temperature sensor input for the temperature protection.

**P2.9.5.10.2 Temp. 10 Limit 1 No. 5268**

Set the temperature level for issuing a warning.

## P2.9.5.10.3 Temp. 10 Limit 2 No. 5272

Set the temperature level for issuing a protection response.

## P2.9.5.10.4 Temp. 10 Limit 2 Response Select the response for exceeding the limit.

## No. 5238

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

### 7.3.9.5.11 Common

**P2.9.5.11.1 Meas. Valid Range**

## No. 5230

Set a valid reading range for the temperature probe measurements. The first element of the array is the higher and the second element the lower limit. An event is triggered if 1 of the readings goes above the higher, or below the lower limit.

**P2.9.5.11.2 Meas. Out of Range Response No. 5231** Select the converter response when 1 or more of the probes exceed the valid range.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## 7.3.9.6 Thermistor Monitoring

The thermistor monitoring function provides three input channels that can be connected to a Positive Temperature Coefficient (PTC) type sensor. After a threshold of 4 kilo-ohms is exceeded in the input, an event is triggered. The event response is configurable.

**P2.9.6.1 Thermistor Monitoring Response** Select the response to all thermistor monitoring events.

## No. 5232

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|

<span id="page-131"></span>

![](../../_img/p0131-01.png){width=92px}

### Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

**P2.9.6.2 Thermistor Monitor 1 Input** Select a thermistor input for the thermistor monitor 1.

**No. 1520**

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None(False)|No input is selected. A virtual value of FALSE is applied.|
|1|None(True)|No input is selected. A virtual value of TRUE is applied.|
|*|Available thermistor input terminals|A dynamically generated selection of available thermistor<br>input terminals is presented as an option. The specific set<br>depends on the type and number of I/O options installed in<br>the system.|

**P2.9.6.3 Thermistor Monitor 2 Input No. 1522** Select a thermistor input for the thermistor monitor 2.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None(False)|No input is selected. A virtual value of FALSE is applied.|
|1|None(True)|No input is selected. A virtual value of TRUE is applied.|
|*|Available thermistor input terminals|A dynamically generated selection of available thermistor<br>input terminals is presented as an option. The specific set<br>depends on the type and number of I/O options installed in<br>the system.|

**P2.9.6.4 Thermistor Monitor 3 Input No. 1524** Select a thermistor input for the thermistor monitor 3.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None(False)|No input is selected. A virtual value of FALSE is applied.|
|1|None(True)|No input is selected. A virtual value of TRUE is applied.|
|*|Available thermistor input terminals|A dynamically generated selection of available thermistor<br>input terminals is presented as an option. The specific set<br>depends on the type and number of I/O options installed in<br>the system.|

## 7.3.9.7 Fieldbus Protections

This group contains parameters for setting responses, delays, and other settings for fieldbus related protections.

<span id="page-132"></span>

![](../../_img/p0132-02.png){width=92px}

## P2.9.7.1 Fieldbus Fault Response Select the behavior when a fieldbus fault occurs.

## No. 1304

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## P2.9.7.2 No Fieldbus Connection Response Select the response in case there is no fieldbus connection.

## No. 1305

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## P2.9.7.3 Process Data Timeout Response Select the response to a process data timeout.

## No. 1306

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## P2.9.7.4 Process Data Timeout Delay No. 1340

Set a delay for the triggering of the Process Data Timeout event. If process data has not been updated within this delay time, the event is triggered.

<span id="page-133"></span>

![](../../_img/p0133-02.png){width=92px}

## P2.9.7.5 Fieldbus Watchdog Response No. 5244 Select the converter response for the fieldbus watchdog event.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## P2.9.7.6 Fieldbus Watchdog Delay Set a delay for activating the fieldbus watchdog event.

## No. 5245

## P2.9.7.7 Fieldbus Watchdog Start Delay No. 5246

Set a startup delay time for activating the fieldbus watchdog event. Counter begins when the converter wakes up.

## 7.3.9.8 HMI Connection Loss

Selects the converter response for losing connection to MyDrive® Insight or the control panel while they are in control of the converter. Regardless of the response, the control is released to the control place with the next highest control priority.

## P2.9.8.1 HMI Connection Loss No. 5420

Select the response after lost connection to the control panel or PC tool while they are in control. The timeout occurs after 5 s.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|2|Info – persistent|The converter issues an info event that requires<br>acknowledgment to reset.|
|4|Warning – persistent|The converter issues a warning event that requires<br>acknowledgment to reset.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

<span id="page-134"></span>

![](../../_img/p0134-02.png){width=92px}

## 7.3.9.9 Cooling Fan Supervision

## P2.9.9.1 Main Fan Fail Response

## No. 2939

Select the converter response to a main fan fail.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## P2.9.9.2 Internal Fan Fail Response Select the converter response to an internal fan fail.

## No. 2940

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|-|
|1|Info|The converter issues an info event.|
|3|Warning|The converter issues a warningevent.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## 7.3.9.10 Grid Frequency Supervision

## P2.9.10.1 High Freq. Instant Fault Limit No. 2840

Set high limit for grid frequency. The converter trips when the actual grid frequency exceeds the limit; active only in run state.

**P2.9.10.2 Low Freq. Instant Fault Limit**

## No. 2841

Low limit for grid frequency. Trips instantly if actual grid frequency is below this level. Active only in run state.

## 7.3.9.11 Grid Voltage Supervision

## P2.9.11.1 Grid Overvoltage Instant Fault Limit No. 2842

Overvoltage limit for grid voltage in % of nominal grid voltage. Trips instantly if actual grid voltage exceeds this level. Active only in run state.

## P2.9.11.2 Grid Undervoltage Instant Fault Limit No. 2843

Undervoltage limit for grid voltage in % of nominal grid voltage. Trips instantly if actual grid voltage is below this level. Active only in run state.

## 7.3.9.12 Missing Grid Phase

## P2.9.12.1 Phase Fault Limit Run No. 266

Imbalance needed in run state for missing phase condition to be true.

**P2.9.12.2 Phase Fault Limit Stop No. 264**
