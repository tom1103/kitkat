# 8.1 Application Software Structure and Overview

## 8.1.1 Understanding Parameter Structure Principles

The basic design principle of the parameter structure and the related hierarchy in the application software refers to a typical motor drive system with an iC7 drive.

A similar parameter structure is reused across all products within the iC7 series. This means that some of the parameter groups or dedicated parameters may not be visible for all applications. Therefore, the indexes of parameters may not be sequential. This design principle is followed to maintain consistency across all the different application software in the iC7 series. The application software is designed in this manner to have the same look and feel across different iC7 series products, and to enable easier and faster troubleshooting. The presentation here is of the general principle, and does not necessarily reflect all features of the drive.

![](../_img/p0118-06.png){width=682px}

**Figure 109: Application Software Parameter Structure Overview**

## 8.1.2 Parameter Groups, Related Content, and Settings

The detailed structure and hierarchy within the parameter groups can vary, depending on the purpose of the parameter group and the total number of parameters. However, the design principle of the structure is to keep the overall sequence while commissioning or setting up the drive within a logical structure. One example is that the Status parameter group is embedded into each main group (if applicable) to provide quick and easy access to view real time status information of relevant data of parameters within this group.

- All generic settings such as Grid, Power Conversion and DC-link, Filters & Brake Chopper, and Motor are accessed via parameter groups 1–4.

- Most of the application-specific parameters are accessed via parameter group 5 Application.

- Features and functions such as Maintenance & Service, Functional Safety, and Customization are in parameter groups 6, 7, and 8.

- The basic setup for external control signals and communication interfaces is done in parameter groups 9 and 10.

- Features and related parameters are grouped in individual parameter groups. Each feature has a parameter group of its own.

- Status information for each parameter group is available separately for easy access.

The following table provides information about the parameter groups.

<span id="page-119"></span>

**Table 67: Parameter Group Description**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter group name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Grid</td><td>Contains parameters for the configuring, monitoring, and controlling the energy source of the drive system. Typically, the energy source is the grid. The menu also lets the user configure grid protection set-tings and view the condition of the grid.</td></tr>
<tr><td>2</td><td>Power Conversion &amp; DC Link</td><td>Contains parameters to configure, monitor, and control the power conversion of the drive. The menu lets the user configure pro-tection settings of the power unit and set-tings for the rectifier, DC link, and inverter.</td></tr>
<tr><td>3</td><td>Filters &amp; Brake Chopper</td><td>Contains parameters to configure, monitor, and control the input filters, output filters, brake chopper, and brake resistors.</td></tr>
<tr><td>4</td><td>Motor</td><td>Contains parameters to configure motor, motor control, and motor protection.</td></tr>
<tr><td>5</td><td>Application</td><td>Contains parameters for application-spe-cific features such as position control, speed control, torque control, mechanical brake control and many more.</td></tr>
<tr><td>6</td><td>Maintenance &amp; Service</td><td>Contains parameters exclusively related to status, events, and service features such as condition-based monitoring.</td></tr>
<tr><td>7</td><td>Functional Safety</td><td>Contains non-safety-related parameters<br>for configuring Safe Torque Off, as well as other safety features.</td></tr>
<tr><td>8</td><td>Customization</td><td>Contains parameters to customize and adapt the behavior of the drive and user in-terface design.</td></tr>
<tr><td>9</td><td>I/O</td><td>Contains hardware-related parameters to configure digital or analog I/O's.</td></tr>
<tr><td>10</td><td>Connectivity</td><td>Parameters to configure the built-in and optional communication of the drive sys-tem.</td></tr>
</table>
</div>
