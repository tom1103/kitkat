# 4 Application Software Structure and Overview

## 4.1 Parameter Groups, Related Content, and Settings

The detailed structure and hierarchy within the parameter groups can vary, depending on the purpose of the parameter group and the total number of parameters. However, the design principle of the structure is to keep the overall sequence while commissioning or setting up the converter, within a logical structure.

- All readouts for monitoring the converter and the application behavior are in group 1 Monitoring.

- Most of the converter configuration, application-specific parameters, and the configuration of external control signals are accessed via parameter group 2 Parameters.

- Features and functions such as Maintenance & Service, Functional Safety, and Device Settings are in parameter groups 3, 4, and 5.

- The hardware setup for I/O interface, Options, and communication interfaces is done in parameter groups 9 and 10.

- The features and related parameters are grouped in individual parameter groups. Each feature has a parameter group of its own.

- The visibility of some parameters and parameter groups depend on the converter hardware used.

The following table provides information about the parameter groups.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter group name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Monitoring</td><td>Contains readout values for monitoring converter and application functions.</td></tr>
<tr><td>2</td><td>Parameters</td><td>Contains parameters for configuring most of the functions of the converter.</td></tr>
<tr><td>3</td><td>Maintenance &amp; Service</td><td>Contains parameters exclusively related to software information, events, counters, backup &amp; restore, and expert tools.</td></tr>
<tr><td>4</td><td>Functional Safety</td><td>Contains parameters for configuring Safe Torque Off, as well as other safety features. This menu appears only if applicable to the system.</td></tr>
<tr><td>5</td><td>Device Settings</td><td>Contains parameters to customize and adapt the behavior of the converter and user interface design.</td></tr>
<tr><td>9</td><td>Option Board Settings</td><td>Contains hardware-related parameters to configure option board related settings.</td></tr>
<tr><td>10</td><td>Connectivity</td><td>Parameters to configure the built-in and optional communication of the converter system.</td></tr>
</table>
</div>

<span id="page-50"></span>

![](_img/p0050-01.png){width=92px}

#### Application Guide

|Parameter Group<br>1<sup>st</sup>level|Parameter Group<br>2<sup>nd</sup>level|Parameter Group<br>1<sup>st</sup>level|Parameter Group<br>2<sup>nd</sup>level|Parameter Group<br>1<sup>st</sup>level|Parameter Group<br>2<sup>nd</sup>level|
|---|---|---|---|---|---|
|1. Monitoring|1.1 Basic<br>Monitoring|2. Parameters|2.1 Basic<br>Parameters|3. Maintenance &<br>Service|3.1 Software<br>Information|
||1.2 Control Mode<br>and Reference<br>Monitoring||2.2 Control Mode<br>and References||3.2 Events|
||1.3 Limit<br>Monitoring||2.3 Limits||3.3 Operational<br>Counters|
||1.4 Start and Stop<br>Monitoring||2.4 Digital and<br>Analog Inputs||3.4 Backup and<br>Restore|
||1.5 Control Place<br>Monitoring||2.5 Digital and<br>Analog Outputs||3.5 Expert Tools|
||1.6 Converter<br>Output Monitoring||2.6 Start and Stop<br>Settings|4 Functional Safety<br>(not applicable to<br>AFE)||
||1.7 Grid Monitoring||2.7 Control Places|<br>5 Device Settings|5.1 Control Panel|
||1.8 DC-Link<br>Monitoring||2.8 Converter<br>Control|9. Option Board<br>Settings|*System Specific<br>Menu Content|
||1.9 Converter<br>Control Monitoring||2.9 Protections and<br>Responses|10. Connectivity|Integrated<br>Communication|
||1.10 Protection<br>Monitoring|||||
||1.11 Power Unit<br>Monitoring|||||
||1.12 Cooling Fan<br>Monitoring|||||
||1.13 Fieldbus<br>Process Data<br>Monitoring|||||
||* System specific<br>option board<br>monitoring|||||

<span id="page-51"></span>

![](_img/p0051-02.png){width=92px}
