# 7.3.4 Digital and Analog Inputs

## 7.3.4.1 Digital Inputs

This group is a collection of all the digital input sink selection parameters. All these parameters have the following options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.4.1.1 Run Enable Input**

## No. 103

Select a digital input for enabling the converter to run. This signal must be active for the converter to be in the ready state. If the signal is deactivated while the converter is running, the converter stops modulating immediately.

**P2.4.1.2 External Event 1 Input No. 4557** Select an input for the external event. **P2.4.1.3 External Event 2 Input No. 4560** Select an input for the external event. **P2.4.1.4 Cooling Monitor Input No. 2400** Select the input for the negated cooling monitor signal.

**P2.4.1.5 Force I/O Control Input No. 4513** Select an input terminal for forcing the control place to I/O.

**P2.4.1.6 Force FB Control Input No. 4511**

Select an input terminal for forcing the control place to Fieldbus.

**P2.4.1.7 I/O Start Input No. 200**

Set the input source for starting the unit when the active control place is I/O Control.

<span id="page-100"></span>

![](../../_img/p0100-02.png){width=92px}

* Additional option: 8201 Logic Start

**P2.4.1.8 I/O Stop Input No. 201**

Set the input source for stopping the unit when the active control place is I/O Control. It is activated when the input becomes LOW, FALSE, or 0.

* Additional option: 8202 Logic Stop

**P2.4.1.9 I/O Reset Input No. 203**

Select the input source for the reset command for when the converter operates in I/O control. * Additional option: 8205 Logic Reset

## P2.4.1.10 Switch On Enable Input No. 4728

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
