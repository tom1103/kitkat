# 7.3.4 113BDigital and Analog Inputs

<span id="page-99"></span>

![](../../_img/p0099-02.png){width=92px}

Set the active current limit in positive direction in % of the grid nominal current.

## 7.3.3.2 Grid Power Limit

**P2.3.2.1 Neg. Active Power Limit No. 2862** Set the active power limit in negative direction in % of the grid nominal power.

**P2.3.2.2 Pos. Active Power Limit No. 2865**

Set the active power limit in positive direction in % of the grid nominal power.

## 7.3.4 Digital and Analog Inputs

## 7.3.4.1 Digital Inputs

This group is a collection of all the digital input sink selection parameters. All these parameters have the following options.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

**P2.4.1.1 Run Enable Input**

### No. 103

Select a digital input for enabling the converter to run. This signal must be active for the converter to be in the ready state. If the signal is deactivated while the converter is running, the converter stops modulating immediately.

**P2.4.1.2 External Event 1 Input No. 4557** Select an input for the external event. **P2.4.1.3 External Event 2 Input No. 4560** Select an input for the external event. **P2.4.1.4 Cooling Monitor Input No. 2400** Select the input for the negated cooling monitor signal.

**P2.4.1.5 Force I/O Control Input No. 4513** Select an input terminal for forcing the control place to I/O.

**P2.4.1.6 Force FB Control Input No. 4511**

Select an input terminal for forcing the control place to Fieldbus.

**P2.4.1.7 I/O Start Input No. 200**

Set the input source for starting the unit when the active control place is I/O Control.
