# 7.3.9 Protections and Responses

This group contains parameters for applying most the converter’s protection related configurations.

## 7.3.9.1 General Settings

**P2.9.1.1 Retry after Fault**

## No. 2927

Enables retry functionality (ride-through) functionality for the following fault type events. The number of retry attempts and the retry window depend on the event and the size and rating of the power unit.

<span id="page-121"></span>

![](../../_img/p0121-01.png){width=92px}

## Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td></td></tr>
<tr><td>1</td><td>Enabled</td><td></td></tr>
</table>
</div>

The following fault type events are retry-capable:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th></tr>
<tr><td>Ground Fault 2</td><td>4354</td><td>Output Current High 1</td><td>4369</td><td>Output Current High 2</td><td>4370</td></tr>
<tr><td>Brake Ch. Switch Shorted</td><td>4403</td><td>DC-link Voltage Low</td><td>4146</td><td>DC-link Voltage High 2</td><td>4144</td></tr>
</table>
</div>

## 7.3.9.2 Misc. Responses

## P2.9.2.1 DC-link Voltage Ripple Response

## No. 2929

Select the mode of excessive DC-link voltage ripple protection. Excessive voltage ripples are detected when the peak-to-peak amplitude of the DC voltage exceeds the converter’s internal limit for too long a time. Both the limit and time depend on the power unit type and rating.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Effectively nothing is done when excessive rippling is detected.</td></tr>
<tr><td>1</td><td>Fault</td><td>After detecting excessive ripples for too long, the converter issues a fault and stops modulation.</td></tr>
<tr><td>2</td><td>Automatically derate + Fault</td><td>After detecting excessive ripples, the converter derates the maximum allowed output frequency.<br>If the derating does not reduce the rippling soon enough, the converter issues a fault and stops modulation.<br>The derating is released if the ripple amplitude is reduced below the detection limit.</td></tr>
</table>
</div>

## P2.9.2.2 LCL Fan Fail Response No. 2941 Select the converter response to an LCL Fan Fail.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## 7.3.9.3 External Event

External events are protection functions which can be configured to trigger converter events (warnings, faults, and so on) through inputs. Two separate events are available, both can be triggered with an active-high or active-low signals.

**P2.9.3.1 External Event 1 Input No. 4557** Select an input for the external event.

<span id="page-122"></span>

![](../../_img/p0122-01.png){width=92px}

## Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None (False)</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>None (True)</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word 1 digital input bits</td><td>Fieldbus CTW1 digital input bits 12–15 are presented as options.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.9.3.2 Ext. Event 1 Inverse Input No. 4558** Select an inverted input for the external event 1 function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None (False)</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>None (True)</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word 1 digital input bits</td><td>Fieldbus CTW1 digital input bits 12–15 are presented as options.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.9.3.3 External Event 1 Response** Select the response to an external event.

**No. 4559**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## P2.9.3.4 External Event 2 Input

## No. 4560

Select an input for the external event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None (False)</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>None (True)</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word 1 digital input bits</td><td>Fieldbus CTW1 digital input bits 12–15 are presented as options.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input</td></tr>
</table>
</div>

<span id="page-123"></span>

![](../../_img/p0123-01.png){width=92px}

## Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td>terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.9.3.5 Ext. Event 2 Inverse Input No. 4561** Select an inverted input for the external event 2 function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None (False)</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>None (True)</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word 1 digital input bits</td><td>Fieldbus CTW1 digital input bits 12–15 are presented as options.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

## P2.9.3.6 External Event 2 Response Select the response to an external event.

## No. 4562

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## 7.3.9.4 Cooling Monitor

The cooling monitor feature is relative for liquid-cooled converters. It is designed to allow the converter to receive a single digital signal from the cooling unit when it experiences errors. The converter then acts as configured.

## P2.9.4.1 Cooling Monitor Input No. 2400 Select the input for the negated cooling monitor signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None (False)</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>None (True)</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word 1 digital input bits</td><td>Fieldbus CTW1 digital input bits 12–15 are presented as options.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

<span id="page-124"></span>

![](../../_img/p0124-02.png){width=92px}

## P2.9.4.2 Cooling Monitor Fault Delay No. 2401

Set a delay before the cooling monitor issues a fault. Only valid if fault is selected.

**P2.9.4.3 Cooling Monitor Response No. 2402** Select the response to a missing cooling monitor signal. The response is selected for both stopped and running states.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Warning while running</td><td>The converter issues a warning if the cooling signal is lost, and the converter is running.</td></tr>
<tr><td>1</td><td>Warning</td><td>The converter issues a warning if the cooling signal is lost.</td></tr>
<tr><td>2</td><td>Warning, Fault after Timeout while running</td><td>The converter issues a warning if the cooling signal is lost.<br>If the converter is running, the event is escalated into a fault after the fault delay (<strong>No. 2401</strong>).</td></tr>
<tr><td>3</td><td>Warning and Fault after Timeout while running</td><td>The converter issues a warning if the cooling signal is lost, and the converter is running.<br>After the fault delay (<strong>No. 2401</strong>), the event is escalated into a fault.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
</table>
</div>

<span id="page-126"></span>

![](../../_img/p0126-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

### 7.3.9.5.3 Temp. 3 Protection

**P2.9.5.3.1 Temp. 3 Input No. 5214** Select the temperature sensor input for the temperature protection.

## P2.9.5.3.2 Temp. 3 Limit 1 No. 5215

Set the temperature level for issuing a warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

**P2.9.5.3.3 Temp. 3 Limit 2 No. 5216** Set the temperature level for issuing a protection response.

**P2.9.5.3.4 Temp. 3 Limit 2 Response** Select the response for exceeding the limit.

<span id="page-127"></span>

![](../../_img/p0127-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

### 7.3.9.5.4 Temp. 4 Protection P2.9.5.4.1 Temp. 4 Input No. 5218

Select the temperature sensor input for the temperature protection.

**P2.9.5.4.2 Temp. 4 Limit 1 No. 5219** Set the temperature level for issuing a warning.

## P2.9.5.4.3 Temp. 4 Limit 2 No. 5220

Set the temperature level for issuing a protection response.

## P2.9.5.4.4 Temp. 4 Limit 2 Response Select the response for exceeding the limit.

## No. 5221

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
</table>
</div>

<span id="page-128"></span>

![](../../_img/p0128-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

### 7.3.9.5.6 Temp. 6 Protection

## P2.9.5.6.1 Temp. 6 Input No. 5226

Select the temperature sensor input for the temperature protection.

**P2.9.5.6.2 Temp. 6 Limit 1 No. 5227**

Set the temperature level for issuing a warning.

## P2.9.5.6.3 Temp. 6 Limit 2 No. 5228

Set the temperature level for issuing a protection response.

**P2.9.5.6.4 Temp. 6 Limit 2 Response** Select the response for exceeding the limit.

## No. 5229

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

### 7.3.9.5.7 Temp. 7 Protection P2.9.5.7.1 Temp. 7 Input No. 5239

Select the temperature sensor input for the temperature protection.

**P2.9.5.7.2 Temp. 7 Limit 1 No. 5243** Set the temperature level for issuing a warning.

**P2.9.5.7.3 Temp. 7 Limit 2 No. 5269** Set the temperature level for issuing a protection response.

**P2.9.5.7.4 Temp. 7 Limit 2 Response** Select the response for exceeding the limit.

## No. 5235

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

### 7.3.9.5.9 Temp. 9 Protection

**P2.9.5.9.1 Temp. 9 Input No. 5241** Select the temperature sensor input for the temperature protection.

**P2.9.5.9.2 Temp. 9 Limit 1 No. 5249**

Set the temperature level for issuing a warning.

**P2.9.5.9.3 Temp. 9 Limit 2 No. 5271** Set the temperature level for issuing a protection response.

**P2.9.5.9.4 Temp. 9 Limit 2 Response** Select the response for exceeding the limit.

**No. 5237**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

### 7.3.9.5.11 Common

**P2.9.5.11.1 Meas. Valid Range**

## No. 5230

Set a valid reading range for the temperature probe measurements. The first element of the array is the higher and the second element the lower limit. An event is triggered if 1 of the readings goes above the higher, or below the lower limit.

**P2.9.5.11.2 Meas. Out of Range Response No. 5231** Select the converter response when 1 or more of the probes exceed the valid range.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## 7.3.9.6 Thermistor Monitoring

The thermistor monitoring function provides three input channels that can be connected to a Positive Temperature Coefficient (PTC) type sensor. After a threshold of 4 kilo-ohms is exceeded in the input, an event is triggered. The event response is configurable.

**P2.9.6.1 Thermistor Monitoring Response** Select the response to all thermistor monitoring events.

## No. 5232

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
</table>
</div>

<span id="page-131"></span>

![](../../_img/p0131-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

**P2.9.6.2 Thermistor Monitor 1 Input** Select a thermistor input for the thermistor monitor 1.

**No. 1520**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None (False)</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>None (True)</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Available thermistor input terminals</td><td>A dynamically generated selection of available thermistor input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.9.6.3 Thermistor Monitor 2 Input No. 1522** Select a thermistor input for the thermistor monitor 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None (False)</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>None (True)</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Available thermistor input terminals</td><td>A dynamically generated selection of available thermistor input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.9.6.4 Thermistor Monitor 3 Input No. 1524** Select a thermistor input for the thermistor monitor 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None (False)</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>None (True)</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Available thermistor input terminals</td><td>A dynamically generated selection of available thermistor input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

## 7.3.9.7 Fieldbus Protections

This group contains parameters for setting responses, delays, and other settings for fieldbus related protections.

<span id="page-132"></span>

![](../../_img/p0132-02.png){width=92px}

## P2.9.7.1 Fieldbus Fault Response Select the behavior when a fieldbus fault occurs.

## No. 1304

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## P2.9.7.2 No Fieldbus Connection Response Select the response in case there is no fieldbus connection.

## No. 1305

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## P2.9.7.3 Process Data Timeout Response Select the response to a process data timeout.

## No. 1306

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## P2.9.7.4 Process Data Timeout Delay No. 1340

Set a delay for the triggering of the Process Data Timeout event. If process data has not been updated within this delay time, the event is triggered.

<span id="page-133"></span>

![](../../_img/p0133-02.png){width=92px}

## P2.9.7.5 Fieldbus Watchdog Response No. 5244 Select the converter response for the fieldbus watchdog event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## P2.9.7.6 Fieldbus Watchdog Delay Set a delay for activating the fieldbus watchdog event.

## No. 5245

## P2.9.7.7 Fieldbus Watchdog Start Delay No. 5246

Set a startup delay time for activating the fieldbus watchdog event. Counter begins when the converter wakes up.

## 7.3.9.8 HMI Connection Loss

Selects the converter response for losing connection to MyDrive® Insight or the control panel while they are in control of the converter. Regardless of the response, the control is released to the control place with the next highest control priority.

## P2.9.8.1 HMI Connection Loss No. 5420

Select the response after lost connection to the control panel or PC tool while they are in control. The timeout occurs after 5 s.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>2</td><td>Info – persistent</td><td>The converter issues an info event that requires acknowledgment to reset.</td></tr>
<tr><td>4</td><td>Warning – persistent</td><td>The converter issues a warning event that requires acknowledgment to reset.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

<span id="page-134"></span>

![](../../_img/p0134-02.png){width=92px}

## 7.3.9.9 Cooling Fan Supervision

## P2.9.9.1 Main Fan Fail Response

## No. 2939

Select the converter response to a main fan fail.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## P2.9.9.2 Internal Fan Fail Response Select the converter response to an internal fan fail.

## No. 2940

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## 7.3.9.14 Input Section Over Temperature

**P2.9.14.1 Input Section Overtemp. Input No. 5310**

Select an input terminal for the mains input section overtemperature event. It is activated when the input becomes LOW, FALSE or 0.

**P2.9.14.2 Input Section Overtemp. Response No. 5310** Select the response to the mains input section overtemperature event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>-</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
</table>
</div>
