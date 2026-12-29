# 3 Configuration

## 3.1 Configure the DeviceNet Network

All DeviceNet stations that are connected to the same bus network must have a unique station address. Select the DeviceNet address of the frequency converter via:

- Address switches (default 63).

### 3.1.2 Setting the DeviceNet Address via Parameter 10-02 MAC ID

Set the address via parameter 10-02 MAC ID if the hardware switches are set to 63 (factory setting). The address change comes into effect at the next power-up.

- Parameter 10-02 MAC ID (default 63).

- Class code 0X03, instance 1, attribute 1.

![](_img/p0009-11.png){width=307px}

- 3.1.3 Setting the DeviceNet Address with the Object Class Code 0x03, Instance 1, Attribute 1

Set the address via the DeviceNet object class code 0x03 attribute 1 command when the address switch is set to 63 (factory setting). A new address becomes effective immediately after the class code 0x03, instance 1, attribute 1 command.

### 3.1.4 Setting the Baud Rate

All DeviceNet stations connected to the same bus network must have the same baud rate. Select the baud rate of the frequency converter via:

- Address switches.

- Parameter 10-01 Baud Rate Select (default 125 kBd).

- Object class code 0x03, instance 1, attribute 2.

**Illustration 3.1 VLT**<sup>®</sup> **DeviceNet MCA 104 Interface**

   - 3.1.5 Setting the DeviceNet Baud Rate using the Address Switches

- 3.1.1 Setting the DeviceNet Address using the Address Switches

**NOTICE**

**Switch off the power supply before changing the address switches. The address change comes into effect at the next power-up, and can be read in parameter 10-02 MAC ID.**

Set the address switches to give the option a unique ID. Select an address range from 0–63 (factory setting 63) according to Table 3.1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Switch</strong></th><th><strong>8</strong></th><th><strong>7</strong></th><th><strong>6</strong></th><th><strong>5</strong></th><th><strong>4</strong></th><th><strong>3</strong></th><th><strong>2</strong></th><th><strong>1</strong></th></tr>
<tr><td>Address value</td><td>–</td><td>–</td><td>+32</td><td>+16</td><td>+8</td><td>+4</td><td>+2</td><td>+1</td></tr>
<tr><td>5</td><td>–</td><td>–</td><td>OFF</td><td>OFF</td><td>OFF</td><td>ON</td><td>OFF</td><td>ON</td></tr>
<tr><td>20</td><td>–</td><td>–</td><td>OFF</td><td>ON</td><td>OFF</td><td>ON</td><td>OFF</td><td>OFF</td></tr>
<tr><td>35</td><td>–</td><td>–</td><td>ON</td><td>OFF</td><td>OFF</td><td>OFF</td><td>ON</td><td>ON</td></tr>
</table>
</div>

**NOTICE**

**Switch off the power supply before changing the address switches. The baud rate change comes into effect at the next power-up, and can be read in parameter 10-01 Baud Rate Select.**

Use the address switches to select a baud rate of 125 k baud (factory setting), 250 k baud, or 500 k baud, see Table 3.2:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Baud rate switch</td><td>8</td><td>7</td></tr>
<tr><td>Parameter 10-01 Baud Rate Select</td><td>1</td><td>1</td></tr>
<tr><td>125 kBd</td><td>0</td><td>0</td></tr>
<tr><td>250 kBd</td><td>0</td><td>1</td></tr>
<tr><td>500 kBd</td><td>1</td><td>0</td></tr>
</table>
</div>

**Table 3.2 Address Switches**

**Table 3.1 Settings for the Address Switches**

<span id="page-10"></span>

### 3.1.6 Setting the DeviceNet Baud Rate via Parameter 10-01 Baud Rate Select

## 3.3 Configure the Frequency Converter

### 3.3.1 Frequency Converter Parameters

Set the baud rate via parameter 10-01 Baud Rate Select if the address switches 1 and 2 are set to ON (factory setting). The baud rate change comes into effect at the next power-up.

- 3.1.7 Setting the DeviceNet Baud Rate with the Object Class Code 0x03, Attribute 2

Set the baud rate via the DeviceNet object class code 0x03 attribute 2 command, when the address switches 1 and 2 are set to ON (factory setting). A new baud rate becomes effective immediately after the class code 0x03 attribute 2 command.

## 3.2 Configure the Master

### 3.2.1 EDS File

A large part area of the system configuration is the setting of application-related parameters. EDS (Electronic Data Sheet) files simplify the setting up of most of the DeviceNet configurable parameters. For off-line configuration, Danfoss provides a generic English EDS file covering all voltage and power sizes. Download the EDS file from [www.danfoss.com/drives.](http://www.danfoss.com/drives)

**NOTICE**

**The EDS file does not contain all parameters. It contains only a selected, limited number of parameters with generic minimum, maximum, and default values.**

Note the following parameters when configuring the frequency converter with a DeviceNet interface. Refer to chapter 6 Parameters for more details of each parameter.

- Parameter 0-40 [Hand on] Key on LCP. If the Hand key on the frequency converter is activated, control of the frequency converter via the DeviceNet interface is disabled. After initial power-up the frequency converter automatically detects whether a fieldbus option is installed in slot A, and sets parameter 8-02 Control Word Source to [3] Option A. If an option is added to, changed in, or removed from an already commissioned frequency converter, it does not change parameter 8-02 Control Word Source but enters trip mode, and the frequency converter shows an error.

- Parameter 8-10 Control Word Profile (see chapter 4 Control). Select between the Danfoss FC Profile and the ODVA profile. Select the desired DeviceNet instance in parameter 10-10 Process Data Type Selection.

- Parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select (see chapter 6 Parameters). Selection of how to gate the DeviceNet control commands with digital input command of the control card.

**NOTICE**

**When parameter 8-01 Control Site is set to [2] Control word only, the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select is overruled, and all act on bus control.**

- Parameter 8-03 Control Word Timeout Time to parameter 8-05 End-of-Timeout Function. The reaction in the event of a bus timeout is set via these parameters.

- Parameter 10-10 Process Data Type Selection. Default is 125 kbps.

- Parameter 10-02 MAC ID. Default is 63.

<span id="page-11"></span>
