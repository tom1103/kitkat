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

|**Index**|**Parameter group name**|**Description**|
|---|---|---|
|1|Grid|Contains parameters for the configuring,<br>monitoring, and controlling the energy<br>source of the drive system. Typically, the<br>energy source is the grid. The menu also<br>lets the user configure grid protection set-<br>tings and view the condition of the grid.|
|2|Power Conversion & DC Link|Contains parameters to configure, monitor,<br>and control the power conversion of the<br>drive. The menu lets the user configure pro-<br>tection settings of the power unit and set-<br>tings for the rectifier, DC link, and inverter.|
|3|Filters & Brake Chopper|Contains parameters to configure, monitor,<br>and control the input filters, output filters,<br>brake chopper, and brake resistors.|
|4|Motor|Contains parameters to configure motor,<br>motor control, and motor protection.|
|5|Application|Contains parameters for application-spe-<br>cific features such as position control,<br>speed control, torque control, mechanical<br>brake control and many more.|
|6|Maintenance & Service|Contains parameters exclusively related to<br>status, events, and service features such as<br>condition-based monitoring.|
|7|Functional Safety|Contains non-safety-related parameters<br>for configuring Safe Torque Off, as well as<br>other safety features.|
|8|Customization|Contains parameters to customize and<br>adapt the behavior of the drive and user in-<br>terface design.|
|9|I/O|Contains hardware-related parameters to<br>configure digital or analog I/O's.|
|10|Connectivity|Parameters to configure the built-in and<br>optional communication of the drive sys-<br>tem.|
