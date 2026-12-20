# 6.2.3 0-1* Set-up Operations

Define and control the individual parameter setups. The drive has 4 parameter setups that can be programmed independently of each other. This makes the drive very flexible and able to solve advanced control functionality problems, often saving the cost of external control equipment. Parameter setups can be used to program the drive to operate according to 1 control scheme in 1 setup (for example, motor 1 for horizontal movement) and another control scheme in another setup (for example, motor 2 for vertical movement). Alternatively, parameter setups can be used in OEM machine building to identically program all factory-fitted drives for different machine types within a range to have the same parameters. During production/commissioning, simply select a specific setup depending on which machine the drive is installed on.

The active setup is the setup in which the drive is currently operating. The active setup can be selected in parameter 0-10 Active Set-up and is shown in the LCP. By using multi-setup, it is possible to switch between setups with the drive running, or the drive can be stopped via digital input or serial communication commands. If it is necessary to change setups while the drive is running, ensure that parameter 0-12 This Set-up Linked to is programmed as required. By using parameter 0-11 Edit Set-up, it is possible to edit parameters within any of the setups while continuing the operation of the drive in its active setup. If similar parameter settings are required in different setups, it is possible to copy parameter settings between the setups to enable quicker commissioning by using parameter 0-51 LCP Copy.

Use parameter 0-51 Set-up Copy to copy a setup to 1 or all other setups. Stop the drive before switching between setups where parameters marked FALSE in the _Change during operation_ field have different values. To avoid conflicting settings of the same parameter within 2 different setups, link the setups together using parameter 0-12 This Set-up Linked to. Parameters which are not changeable during operation are marked FALSE in the _Change during operation_ field.

### 0-10 Active Set-up

|**Default value:**<br>[1] Set-up 1|**Parameter type:**<br>Option|
|---|---|

<span id="page-48"></span>

|**Setup:**|1 setup|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the setup to control the drive functions.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Factory setup|Cannot be changed. It contains the data set and can be used as a<br>data source when returning the other setups to a known state.|
|[1]*|Set-up 1|[1] Set-up 1to[4] Set-up 4are the 4 separate parameter setups<br>within which all parameters can be programmed.|
|[2]|Set-up 2||
|[3]|Set-up 3||
|[4]|Set-up 4||
|[9]|Multi Set-up|Remote setup selections using digital inputs and the serial<br>communication port. This setup used the settings from parameter<br>0-12 This Set-up Linked to. Stop the drive before making changes<br>to open-loop and closed-loop functions.|

![](../../_img/p0048-04.png){width=682px}

**Figure 27: Edit Setup**

<span id="page-49"></span>

### 0-11 Edit Set-up

|**Default value:**|[1] Set-up 1|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the setup to be edited (programmed) during operation, either the active setup or 1 of the inactive setups.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Factory setup|Cannot be edited, but it is useful as a data source to return the<br>other setups to a known state.|
|[1]*|Set-up 1|[1] Set-up 1to[4] Set-up 4can be edited freely during operation,<br>independently of the active setup.|
|[2]|Set-up 2||
|[3]|Set-up 3||
|[4]|Set-up 4||
|[9]|Active Set-up|Can also be edited during operation. Edit the selected setup from<br>a range of sources: LCP, FC RS-485, FC USB, or up to 5 fieldbus sites.|

### 0-12 This Set-up Linked to

|**Default value:**|[0] Not linked|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

To enable conflict-free changes from 1 setup to another during operation, link setups containing parameters which are not changeable during operation. The link ensures synchronizing of the not changeable during operation-parameter values when moving from 1 setup to another during operation. Not changeable during operation-parameters can be identified by the label FALSE in the _Change during operation_ field. Parameter 0-12 This Set-up Linked to is used by [9] Multi set-up in parameter 0-10 Active Set-up. Multi setup is used to move from 1 setup to another during operation.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Not linked||
|[1]|Set-up 1||
|[2]|Set-up 2||
|[3]|Set-up 3||
|[4]|Set-up 4||

#### Example

Use multi set-up to shift from setup 1 to setup 2 while the motor is running. Program in setup 1 first, then ensure that setup 1 and setup 2 are synchronized (or linked). Synchronization can be performed in 2 ways:

- Select the following options:

   - ¢ [2] Set-up 2 in parameter 0-11 Edit Set-up

   - ¢ Set parameter 0-12 This Set-up Linked to to [1] Set-up 1.

<span id="page-50"></span>

![](../../_img/p0050-01.png){width=638px}

**Figure 28: Setup 1**

l While still in setup 1, copy setup 1 to setup 2. Then set parameter 0-12 This Set-up Linked to to [2] Set-up 2.

![](../../_img/p0050-04.png){width=661px}

**Figure 29: Setup 2**

### 0-13 Readout: Linked Set-ups

|**Default value:**|0|**Parameter type:**|Readout, Array [5]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View a list of all the setups linked by parameter 0-12 This Set-up Linked to. The parameter has 1 index for each parameter setup. The value for each index shows which setups are linked to that parameter setup.

**Table 9: Setup Link Example**

|**Index**|**LCP value**|
|---|---|
|0|{0}|
|1|{1,2}|
|2|{1,2}|
|3|{3}|
|4|{4}|

### 0-14 Readout: Edit Set-ups/Channel

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

<span id="page-51"></span>

View the setting of parameter 0-11 Edit Set-up for each of the 4 different communication channels. When the number is shown as a hex number, as it is in the LCP, each number represents 1 channel. Numbers 1–4 represent a setup number; F means factory setting; and A means active setup. The channels are, from right to left: LCP, FC bus, USB, HPFB1-5.

## Example

The number AAAAAA21h means the following:

- The drive received the setting of setup 2 via a fieldbus channel. The selection is reflected in parameter 0-11 Edit Set-up.

- A user selected setup 1 via the LCP.

- All other channels are using the active setup.

## 0-15 Readout: Actual Setup

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

Makes it possible to read out the active setup, also when [9] Multi Set-up is selected in parameter 0-10 Active Set-up.
