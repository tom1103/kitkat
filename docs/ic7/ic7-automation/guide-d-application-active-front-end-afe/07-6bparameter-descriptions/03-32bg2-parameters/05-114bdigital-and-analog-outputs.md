# 7.3.5 114BDigital and Analog Outputs

<span id="page-100"></span>

![](../../_img/p0100-02.png){width=92px}

* Additional option: 8201 Logic Start

**P2.4.1.8 I/O Stop Input No. 201**

Set the input source for stopping the unit when the active control place is I/O Control. It is activated when the input becomes LOW, FALSE, or 0.

* Additional option: 8202 Logic Stop

**P2.4.1.9 I/O Reset Input No. 203**

Select the input source for the reset command for when the converter operates in I/O control. * Additional option: 8205 Logic Reset

### P2.4.1.10 Switch On Enable Input No. 4728

Select a digital input to allow the converter to perform DC link pre-charging, close the main circuit breaker and to enter running state. If this signal becomes low, all previously mentioned actions are prevented or interrupted and the MCB is opened if closed.

**P2.4.1.11 Pre Charge Request Inp. No. 6567**

Set the digital input for the pre-charge request.

**P2.4.1.12 MCB Close Enable Input No. 6557** Set the digital input for main circuit breaker closing enable.

**P2.4.1.13 MCB Feedback Close Input No. 6552** Set the digital input for main circuit breaker closing feedback.

**P2.4.1.14 MCB Feedback Open Input No. 6553** Set the digital input for main circuit breaker opening feedback.

**P2.4.1.15 MCB Tripped Input No. 6554** Set the digital input for main circuit breaker tripped feedback.

**P2.4.1.16 Quick Stop Input No. 212**

Select an input terminal for the Quick Stop. It is activated when the input becomes LOW, FALSE or 0.

**P2.4.1.17 Quick Stop Input 2 No. 5104**

Select an input terminal for the Quick Stop. It is activated when the input becomes LOW, FALSE or 0.

**P2.4.1.18 Input Section Overtemp. Input No. 5310**

Select an input terminal for the mains input section overtemperature event. It is activated when the input becomes LOW, FALSE or 0.

## 7.3.5 Digital and Analog Outputs

## 7.3.5.1 Digital Outputs

This group is a collection of all the digital output sink selection parameters. All these parameters have the following options:

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None|No output is selected.|

<span id="page-101"></span>

![](../../_img/p0101-01.png){width=92px}

## Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|*|Logic Digital I/O virtual terminals|Virtual digital inputs to the Logic Feature function are<br>presented as output options.|
|*|Available digital output and relay terminals|A dynamically generated selection of available digital output<br>and relay terminals is presented as an option. The specific set<br>depends on the type and number of I/O options installed in<br>the system.|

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

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None|No output is selected for the associatedparameter.|
|*|Available analog output terminals|A dynamically generated selection of available analog output<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|
