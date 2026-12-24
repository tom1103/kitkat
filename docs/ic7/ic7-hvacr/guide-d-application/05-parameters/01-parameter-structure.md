# 5 Parameters

## Parameter Structure

### Understanding Parameter Structure Principles

The basic design principle of the parameter structure and the related hierarchy in the application software refers to a typical motor drive system with an iC7 drive.

A similar parameter structure is reused across all products within the iC7 series. This means that some of the parameter groups or dedicated parameters may not be visible for all applications. Therefore, the indexes of parameters may not be sequential. This design principle is followed to maintain consistency across all the different application software in the iC7 series. The application software is designed in this manner to have the same look and feel across different iC7 series products, and to enable easier and faster troubleshooting. The presentation here is of the general principle, and does not necessarily reflect all features of the drive.

![](../_img/p0093-06.png){width=682px}

**Figure 73: Application Software Parameter Structure Overview**

### Parameter Groups and their Content

The detailed structure and hierarchy within the parameter groups can vary, depending on the purpose of the parameter group and the total number of parameters. However, the design principle of the structure is to keep the overall sequence while commissioning or setting up the drive, within a logical structure. One example is the Status parameter group which is embedded into each main group (if applicable) to provide quick and easy access to view real-time status information of relevant data of parameters within this group.

**Table 22: Parameter Groups (First 2 Levels)**

|**Index**|**Parameter group name**|**Description**|
|---|---|---|
|1|Grid|Contains parameters for configuring and monitoring the energy<br>source of the drive system. Typically, the energy source is the grid.<br>The menu is also used for configuring grid protection settings and<br>viewing the condition of the grid.|
|2|Power Conversion and DC Link|Contains parameters to configure, monitor, and control the power<br>conversion of the drive. Use the menu for configuring protection<br>settings of the power unit and settings for the rectifier, DC link,<br>and inverter.|
|3|Filters|Contains parameters to configure, monitor, and control the input<br>filters and output filters.|

<span id="page-94"></span>

**Table 22: Parameter Groups (First 2 Levels) -** (continued)

|**Index**|**Parameter group name**|**Description**|
|---|---|---|
|4|Motor|Contains parameters to configure motor, motor control, and mo-<br>tor protection.|
|5|Application|Contains parameters for application specific features such as<br>process control, speed control, water features, and many more.|
|6|Maintenance and Service|Contains parameters exclusively related to status, events, and<br>backup and restore.|
|7|Functional Safety|Contains non-safety-related parameters for configuring Safe<br>Torque Off and other safety features.|
|8|Customization|Contains parameters to customize and adapt the behavior of the<br>drive and user interface design.|
|9|I/O|Contains hardware-related parameters to configure I/Os and their<br>options.|
|10|Connectivity|Contains parameters to configure the built-in and optional com-<br>munications of the drive system.|

<span id="page-95"></span>

![](../_img/p0095-01.png){width=550px}

*Depending on the hardware configuration

**Figure 74: Parameter Groups**

<span id="page-96"></span>
