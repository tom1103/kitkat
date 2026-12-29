# 7.3.5 Digital and Analog Outputs

## 7.3.5.1 Digital Outputs

This group is a collection of all the digital output sink selection parameters. All these parameters have the following options:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No output is selected.</td></tr>
</table>
</div>

<span id="page-101"></span>

![](../../_img/p0101-01.png){width=92px}

## Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital inputs to the Logic Feature function are presented as output options.</td></tr>
<tr><td>*</td><td>Available digital output and relay terminals</td><td>A dynamically generated selection of available digital output and relay terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.5.1.1 Ready Output No. 205** Select an output for the Ready-signal. **P2.5.1.2 Run Output No. 206** Select an output for the Run-signal.

**P2.5.1.3 Static Fault Output No. 208**

Select an output for the Static Fault Active-signal.

**P2.5.1.4 Static Warning Output No. 209** Select an output for the Static Warning Active-signal.

## P2.5.1.5 Toggling Fault Output No. 5180

Select an output for the Toggling Fault-signal. This signal goes down for 1 second whenever a new fault is registered while another fault was already active.

## P2.5.1.6 Toggling Warning Output No. 5181

Select an output for the Toggling Warning-signal. This signal goes down for 1 second whenever a new warning is registered while another warning was already active.

**P2.5.1.7 FB CTW Bit 12 Output No. 5193**

Select an output for the status of the fieldbus control word bit 12.

**P2.5.1.8 FB CTW Bit 13 Output No. 5194** Select an output for the status of the fieldbus control word bit 13.

**P2.5.1.9 FB CTW Bit 14 Output No. 5198** Select an output for the status of the fieldbus control word bit 14.

**P2.5.1.10 FB CTW Bit 15 Output No. 5191** Select an output for the status of the fieldbus control word bit 15.

**P2.5.1.11 DC-link Voltage Superv. Output No. 5157**

Select an output for the status of the DC-link Voltage Supervision. Output is activated when the DClink voltage exceeds parameter **DC-link Voltage Superv. Limit (No. 5158)** .

**P2.5.1.12 DC-link Voltage Superv. Limit No. 5158**

Set the DC-link Voltage Supervision Limit for monitoring the DC-link Voltage with a digital output **(No. 5157** ).

## P2.5.1.13 Local Control Active Output No. 5178

<span id="page-102"></span>

![](../../_img/p0102-02.png){width=92px}

Select an output terminal indicating that the converter is in local control.

**P2.5.1.14 I/O Control Active Output No. 5177** Select an output terminal indicating that the converter is in I/O control.

## P2.5.1.15 Fieldbus Control Active Output

## No. 5197

Select an output terminal indicating that the converter is in fieldbus control.

**P2.5.1.16 Active Event 1 Output No. 5189**

Select an output for monitoring the event activation status (output high = event active).

**P2.5.1.17 Event 1 Number**

## No. 5188

Set the number of the event to be assigned for Active Event 1 output.

## P2.5.1.18 Active Event 2 Output No. 5190

Select an output for monitoring the event activation status (output high = event active).

## P2.5.1.19 Event 2 Number No. 5290

Set the number of the event to be assigned for Active Event 2 output.

**P2.5.1.20 No Warning Output**

## No. 217

Select an output for the No Warning Active-signal.

**P2.5.1.21 No Fault Output**

## No. 218

Select an output for the No Fault Active-signal.

## P2.5.1.22 Local Control Forcing Requested Output No. 125

Select an output terminal for the indication that the control place forcing to Local Control has been requested with REM/LOC button of control panel (output high = requested).

## P2.5.1.23 I/O Forcing Requested Output No. 121

Select an output terminal for the indication that the control place forcing to I/O Control has been requested (output high = requested).

## P2.5.1.24 FB Forcing Requested Output No. 120

Select an output terminal for the indication that the control place forcing to Fieldbus Control has been requested (output high = requested).

## 7.3.5.2 Analog Outputs

This group is a collection of all the analog output terminal selection parameters of the converter. All these parameters have the following options:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No output is selected for the associated parameter.</td></tr>
<tr><td>*</td><td>Available analog output terminals</td><td>A dynamically generated selection of available analog output terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

<span id="page-103"></span>

![](../../_img/p0103-02.png){width=92px}

## P2.5.2.1 Output Current Output No. 2453

Select an analog output for the output current %. Scaling:

- -200% = Terminal Minimum Value

- 200% = Terminal Maximum Value

## P2.5.2.2 Absolute Active Power Output No. 2456

Select an analog output for the grid active power %. Scaling:

- 0% = Terminal Minimum Value

- 100% = Terminal Maximum Value

**P2.5.2.3 Active Power Output No. 2455**

Select an analog output for the grid active power (kW). Define the scaling with parameters **No. 2458** and **No. 2459** .

**P2.5.2.4 Active Power Output Max. No. 2458**

Set the maximum active power value for analog output scaling maximum.

**P2.5.2.5 Active Power Output Min. No. 2459**

Set the minimum active power value for analog output scaling minimum.

## P2.5.2.6 DC-link Voltage Output No. 2454

Select an analog output for the DC-link voltage %. Define the scaling with parameters **No. 2460** and **No. 2461** .

**P2.5.2.7 DC-link Voltage Output Max. No. 2460**

Set the maximum DC-link voltage value for analog output scaling maximum.

**P2.5.2.8 DC-link Voltage Output Min. No. 2461**

Set the minimum DC-link voltage value for analog output scaling minimum.

**P2.5.2.9 Main Fan Speed Output No. 2462**

Select an analog output for the main fan speed signal. Define the scaling with parameters **No. 2463** and **No. 2464** .

**P2.5.2.10 Main Fan Speed Output Max. No. 2463**

Set the maximum main fan speed value for analog output scaling maximum.

**P2.5.2.11 Main Fan Speed Output Min. No. 2464**

Set the minimum main fan speed value for analog output scaling minimum.
