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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter group name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Grid</td><td>Contains parameters for configuring and monitoring the energy source of the drive system. Typically, the energy source is the grid. The menu is also used for configuring grid protection settings and viewing the condition of the grid.</td></tr>
<tr><td>2</td><td>Power Conversion and DC Link</td><td>Contains parameters to configure, monitor, and control the power conversion of the drive. Use the menu for configuring protection settings of the power unit and settings for the rectifier, DC link, and inverter.</td></tr>
<tr><td>3</td><td>Filters</td><td>Contains parameters to configure, monitor, and control the input filters and output filters.</td></tr>
</table>
</div>

<span id="page-94"></span>

**Table 22: Parameter Groups (First 2 Levels) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter group name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>4</td><td>Motor</td><td>Contains parameters to configure motor, motor control, and mo-tor protection.</td></tr>
<tr><td>5</td><td>Application</td><td>Contains parameters for application specific features such as process control, speed control, water features, and many more.</td></tr>
<tr><td>6</td><td>Maintenance and Service</td><td>Contains parameters exclusively related to status, events, and backup and restore.</td></tr>
<tr><td>7</td><td>Functional Safety</td><td>Contains non-safety-related parameters for configuring Safe Torque Off and other safety features.</td></tr>
<tr><td>8</td><td>Customization</td><td>Contains parameters to customize and adapt the behavior of the drive and user interface design.</td></tr>
<tr><td>9</td><td>I/O</td><td>Contains hardware-related parameters to configure I/Os and their options.</td></tr>
<tr><td>10</td><td>Connectivity</td><td>Contains parameters to configure the built-in and optional com-munications of the drive system.</td></tr>
</table>
</div>

<span id="page-95"></span>

![](../_img/p0095-01.png){width=557px}

*Depending on the hardware configuration

**Figure 74: Parameter Groups**

<span id="page-96"></span>
