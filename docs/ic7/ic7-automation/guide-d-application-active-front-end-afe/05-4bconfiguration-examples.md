# 5 4BConfiguration Examples

<span id="page-51"></span>

![](_img/p0051-02.png){width=92px}

## 5 Configuration Examples

## 5.1 Introduction and Prerequisites

This section covers the basic configuration steps of an Active Front End converter. The specific application may require more steps such as protection settings. Use the following topics as reference during the converter configuration/commissioning process:

- For control panel related configurations, see 3.2.3 Control Panel Basic Configurations.

- For information on using MyDrive® Insight, see 3.3.1 Getting Started with MyDrive® Insight.

- For detailed information about the parameters, see 6 Parameter Lists and 7 Parameter Descriptions.

The following examples assume that the control unit and pre-charging circuits are powered externally, the converter is controlled through the I/O interface with an I/O and Relay Option OC7C1, in control of pre-charging, and the following wiring configuration is used.

![](_img/p0051-10.png){width=571px}

Figure 48: I/O Signal wiring diagram for the example configuration.

### Prerequisite:

**NOTICE**

Ensure that the converter is mounted safely as described in the relevant Operating Guide.

**NOTICE**

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is named Basic I/O T13 in the selection list.

## 5.2 Basic Setup of the Converter

The basic setup of the converter consists of the following configuration steps.

1. Configuring the power unit settings.

2. Configuring the grid nominal settings.

<span id="page-52"></span>

![](_img/p0052-02.png){width=92px}

3. Configuring the I/O control place and its command inputs.

4. Configuring readouts in the control panel.

### Procedure:

1. Configure the power unit settings using the following parameters.

|**Index**|**Parameter Name**|**Example Setting**|**Parameter Number**|
|---|---|---|---|
|2.1.12|Unit Voltage Class*|High Voltage Range|2832|
|2.1.13|Overload Mode|Automatic|2833|
|2.6.1.3|Switch On Enable Input|I/O and Relay T14 Digital Input|4728|

***Note:** The recommended voltage values for the selections depend on the converter type, size, and other such considerations. For example, for T7 units (525–690 V AC):

- Low Voltage Range: 525–550 V

- Medium Voltage Range: 550–600 V

- High Voltage Range: 600–690 V

- Wide Voltage Range: 525–690 V

2. Configure the grid nominal values.

|**Index**|**Parameter Name**|**Example Setting**|**Parameter Number**|
|---|---|---|---|
|2.1.1|Grid Nominal Frequency|50 Hz|6536|
|2.1.2|Grid Nominal Voltage|690 V|6537|
|2.1.3|Grid Nominal Current|416 A|6538|

3. Configure the control place and command inputs.

|**Index**|**Parameter Name**|**Example Setting**|**Parameter Number**|
|---|---|---|---|
|2.7.1.1|Control Place Selection|I/O Control|114|
|2.7.3.1|I/O Start Input|I/O and Relay T13 Digital Input|200|
|2.7.3.4|I/O Start Mode|State High Start|213|

4. Configure the readouts in the control panel. See 3.2.3.3 Changing the Content of the Readout Screens.

## 5.3 Setup of Pre-Charge and Main Circuit Breaker Control

Pre-charging of the DC-link capacitors is required before switching on main power to avoid a high inrush current. The pre-charging function of the converter requires auxiliary voltage for the control unit and the pre-charging circuit, and it must use the digital I/Os and relays of an I/O option. Once precharging is done, the converter can close the main circuit breaker and power up the power unit.

<span id="page-53"></span>

![](_img/p0053-02.png){width=92px}

The following steps must be taken to configure the control of both the pre-charging circuitry and the main circuit breaker.

1. Configure the pre-charge settings.

2. Configure the main circuit breaker settings.

### Procedure:

1. Configure the pre-charge settings. *TODO

|**Index**|**Parameter Name**|**Example Setting**|**Parameter Number**|
|---|---|---|---|
|2.6.3.1|Pre-Charge Request Output|I/O and Relay T02 Relay Output|6563|
|2.6.3.2|Pre-Charge Ready Level|80.0%|6566|
|2.6.3.3|Pre-Charge Request Inp.|I/O and Relay T15 Digital Input|6567|

2. Configure the main circuit breaker settings.

|**Index**|**Parameter Name**|**Example Setting**|**Parameter Number**|
|---|---|---|---|
|2.6.4.1|MCB Close Output|I/O and Relay T05 Relay Output|6551|
|2.6.4.2|MCB Feedback Close Input|I/O and Relay T16 Digital Input|6552|
|2.6.4.9|MCB Closing Mode|DC-link Pre-Charge Ready|6559|

## 5.4 Setup of DC-link Voltage Control

DC-link voltage control is used for bi-directional power transfer and stable DC-link voltage regulation. Control can also limit regenerative power towards the grid, for example in ship grids when required local loads are not available. The following steps can be taken to configure these functionalities.

1. Set a DC-link voltage reference.

2. Set a reactive current reference (if needed).

### Procedure:

1. Set a DC-link voltage reference

|**Index**|**Parameter Name**|**Example Setting**|**Parameter Number**|
|---|---|---|---|
|2.2.2.1|DC-link Voltage Ref. Source|Parameter|2916|
|2.2.2.2|DC-link Voltage Ref.|105.0%|2910|

2. Set a reactive current reference (if needed)

|**Index**|**Parameter Name**|**Example Setting**|**Parameter Number**|
|---|---|---|---|
|2.2.1.1|Reactive Current Ref.|0.0%|233|
