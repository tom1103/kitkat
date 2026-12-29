# 6.2.3 0-1* Set-up Operations

Define and control the individual parameter setups. The drive has 4 parameter setups that can be programmed independently of each other. This makes the drive very flexible and able to solve advanced control functionality problems, often saving the cost of external control equipment. Parameter setups can be used to program the drive to operate according to 1 control scheme in 1 setup (for example, motor 1 for horizontal movement) and another control scheme in another setup (for example, motor 2 for vertical movement). Alternatively, parameter setups can be used in OEM machine building to identically program all factory-fitted drives for different machine types within a range to have the same parameters. During production/commissioning, simply select a specific setup depending on which machine the drive is installed on.

The active setup is the setup in which the drive is currently operating. The active setup can be selected in parameter 0-10 Active Set-up and is shown in the LCP. By using multi-setup, it is possible to switch between setups with the drive running, or the drive can be stopped via digital input or serial communication commands. If it is necessary to change setups while the drive is running, ensure that parameter 0-12 This Set-up Linked to is programmed as required. By using parameter 0-11 Edit Set-up, it is possible to edit parameters within any of the setups while continuing the operation of the drive in its active setup. If similar parameter settings are required in different setups, it is possible to copy parameter settings between the setups to enable quicker commissioning by using parameter 0-51 LCP Copy.

Use parameter 0-51 Set-up Copy to copy a setup to 1 or all other setups. Stop the drive before switching between setups where parameters marked FALSE in the _Change during operation_ field have different values. To avoid conflicting settings of the same parameter within 2 different setups, link the setups together using parameter 0-12 This Set-up Linked to. Parameters which are not changeable during operation are marked FALSE in the _Change during operation_ field.

### 0-10 Active Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Set-up 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-48"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the setup to control the drive functions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Factory setup</td><td>Cannot be changed. It contains the data set and can be used as a data source when returning the other setups to a known state.</td></tr>
<tr><td>[1]*</td><td>Set-up 1</td><td>[1] Set-up 1 to [4] Set-up 4 are the 4 separate parameter setups within which all parameters can be programmed.</td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td></td></tr>
<tr><td>[3]</td><td>Set-up 3</td><td></td></tr>
<tr><td>[4]</td><td>Set-up 4</td><td></td></tr>
<tr><td>[9]</td><td>Multi Set-up</td><td>Remote setup selections using digital inputs and the serial communication port. This setup used the settings from parameter 0-12 This Set-up Linked to. Stop the drive before making changes to open-loop and closed-loop functions.</td></tr>
</table>
</div>

![](../../_img/p0048-04.png){width=682px}

**Figure 27: Edit Setup**

<span id="page-49"></span>

### 0-11 Edit Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Set-up 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the setup to be edited (programmed) during operation, either the active setup or 1 of the inactive setups.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Factory setup</td><td>Cannot be edited, but it is useful as a data source to return the other setups to a known state.</td></tr>
<tr><td>[1]*</td><td>Set-up 1</td><td>[1] Set-up 1 to [4] Set-up 4 can be edited freely during operation, independently of the active setup.</td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td></td></tr>
<tr><td>[3]</td><td>Set-up 3</td><td></td></tr>
<tr><td>[4]</td><td>Set-up 4</td><td></td></tr>
<tr><td>[9]</td><td>Active Set-up</td><td>Can also be edited during operation. Edit the selected setup from a range of sources: LCP, FC RS-485, FC USB, or up to 5 fieldbus sites.</td></tr>
</table>
</div>

### 0-12 This Set-up Linked to

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Not linked</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

To enable conflict-free changes from 1 setup to another during operation, link setups containing parameters which are not changeable during operation. The link ensures synchronizing of the not changeable during operation-parameter values when moving from 1 setup to another during operation. Not changeable during operation-parameters can be identified by the label FALSE in the _Change during operation_ field. Parameter 0-12 This Set-up Linked to is used by [9] Multi set-up in parameter 0-10 Active Set-up. Multi setup is used to move from 1 setup to another during operation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Not linked</td><td></td></tr>
<tr><td>[1]</td><td>Set-up 1</td><td></td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td></td></tr>
<tr><td>[3]</td><td>Set-up 3</td><td></td></tr>
<tr><td>[4]</td><td>Set-up 4</td><td></td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [5]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View a list of all the setups linked by parameter 0-12 This Set-up Linked to. The parameter has 1 index for each parameter setup. The value for each index shows which setups are linked to that parameter setup.

**Table 9: Setup Link Example**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>LCP value</strong></th></tr>
<tr><td>0</td><td>{0}</td></tr>
<tr><td>1</td><td>{1,2}</td></tr>
<tr><td>2</td><td>{1,2}</td></tr>
<tr><td>3</td><td>{3}</td></tr>
<tr><td>4</td><td>{4}</td></tr>
</table>
</div>

### 0-14 Readout: Edit Set-ups/Channel

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-51"></span>

View the setting of parameter 0-11 Edit Set-up for each of the 4 different communication channels. When the number is shown as a hex number, as it is in the LCP, each number represents 1 channel. Numbers 1–4 represent a setup number; F means factory setting; and A means active setup. The channels are, from right to left: LCP, FC bus, USB, HPFB1-5.

## Example

The number AAAAAA21h means the following:

- The drive received the setting of setup 2 via a fieldbus channel. The selection is reflected in parameter 0-11 Edit Set-up.

- A user selected setup 1 via the LCP.

- All other channels are using the active setup.

## 0-15 Readout: Actual Setup

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Makes it possible to read out the active setup, also when [9] Multi Set-up is selected in parameter 0-10 Active Set-up.
