# 3 Configuration

## 3.1 Configure the PROFIBUS Network

Ensure that all PROFIBUS stations connected to the same bus network have a unique station address.

Select the PROFIBUS address of the frequency converter via:

   - Hardware switches.

   - Parameter 9-18 Node Address.

   - The PROFIBUS command SSA (set station address).

- 3.1.1 Setting the PROFIBUS Address using the DIP Switches

To set the PROFIBUS address using the DIP switches:

1. Switch off the supply.

2. Select an address in the range 0–125. Factory setting is 127.

![](_img/p0010-14.png){width=308px}

![](_img/p0010-15.png){width=313px}

**Illustration 3.1 Location and Sequence of the DIP Switches**

3. For location of the DIP switches, refer to Illustration 3.1 and Illustration 3.2.

4. Set the switches according to the address, see Table 3.1.

![](_img/p0010-19.png){width=313px}

**Table 3.1 Examples: Setting the PROFIBUS Address using the DIP Switches**

**NOTICE**

The DIP switches in the FCD 302 are placed below the inverter part, see Illustration 3.2.

![](_img/p0010-23.png){width=305px}

**Illustration 3.2 FCD 302 Dip Switches**

**Switch off the supply before changing the DIP switches.**

**Setting the PROFIBUS address via parameter 9-18 Node Address**

1. Switch off the supply.

2. Set the DIP switch to 126 or 127 (factory switch setting).

3. Set the address via parameter 9-18 Node Address or the PROFIBUS SSA-command.

4. The address change comes into effect at the next power-up.

<span id="page-11"></span>

### Setting the PROFIBUS address with set station address command

1. Switch off the supply.

2. Set the DIP switch to 126 or 127 (factory switch setting).

3. Set the address via the set station address command. Use the set station address command to lock the programmed address and to change the address. To unlock the address setting, change parameter 9-18 Node Address or the address switch, followed by a power cycle. A new address is effective immediately after applying the set station address command.

![](_img/p0011-07.png){width=295px}

**Illustration 3.3 Install GSD File**

## 3.2 Configure the Master

### 3.2.1 GSD File

To configure a PROFIBUS master, the configuration tool needs a GSD file for each type of slave on the network. The GSD file is a PROFIBUS DP standard text file containing the necessary communications set-up data for a slave. Download the GSD file for the relevant frequency [converter series vlt-drives.danfoss.com/products/engineering-](http://vlt-drives.danfoss.com/products/engineering-software/software-download/fieldbus/) [software/software-download/fieldbus/.](http://vlt-drives.danfoss.com/products/engineering-software/software-download/fieldbus/)

|**PROFIBUS SW version**|**GSD file**|
|---|---|
|**(parameter 15-61 Option SW**||
|**Version)**||
|1.x|da01040A.GSD|
|2.x|da02040A.GSD|
|FCD 302|da01040B.GSD|

**Table 3.2 GSD File**

The following example shows the procedure of configuring a PROFIBUS master for FC 301/FC 302, but the procedure is also valid for other frequency converter series.

1. Import the GSD file in the configuration tool.

2. Import the GSD file to the Simatic Manager software tool. Import a GSD file once only for each frequency converter series, following the initial installation of the software tool. See Illustration 3.3.

3. Use the browser for the GSD file, install all files, and import both a GSD file and a bitmap for the device into the hardware catalog. See Illustration 3.4 and Illustration 3.5.

![](_img/p0011-19.png){width=292px}

**Illustration 3.4 Import a GSD File and a Bitmap**

![](_img/p0011-22.png){width=301px}

**Illustration 3.5 Add a GSD File**

<span id="page-12"></span>

4. Import and access the FC 301/FC 302 GSD file via the path in the hardware catalog, see Illustration 3.6.

![](_img/p0012-04.png){width=256px}

**Illustration 3.6 Import and Access the GSD File**

8. Set up the peripheral input and output data. Data set up in the peripheral area is transmitted cyclically via PPO types. Drag and drop a PPO type 6 word consistent to the first slot, see Illustration 3.8. See the PPO types in chapter 4 Control for more information.

![](_img/p0012-08.png){width=4px}

![](_img/p0012-09.png){width=289px}

**Illustration 3.8 Drag and Drop PPO Type 6 Word Consistent to the First Slot**

5. Open a project, set up the hardware, and add a PROFIBUS master system.

6. Select FC 300, then drag and drop it onto the PROFIBUS in the hardware diagram.

7. A window for the address of the FC 300 appears. Select the address from the scroll-down list. Ensure that the address setting matches the previous address setting in parameter 9-18 Node Address. See Illustration 3.7.

![](_img/p0012-14.png){width=4px}

![](_img/p0012-15.png){width=294px}

**Illustration 3.7 Select the Address**

The configuration tool automatically assigns addresses in the peripheral address area. In this example, the input and output areas have the following configurations:

### PPO type 6

|**PCD word**<br>**number**|**1**|**2**|**3**|**4**|
|---|---|---|---|---|
|Input<br>address|256–257|258–259|260–261|262–263|
|Set-up|STW|MAV|Parameter 9-<br>16 PCD Read<br>Configu-<br>ration.2|Parameter 9-<br>16 PCD<br>Read Config-<br>uration.3|

**Table 3.3 PCD Read (Frequency Converter to PLC)**

|**PCD word**<br>**number**|**1**|**2**|**3**|**4**|
|---|---|---|---|---|
|Output<br>address|256–257|258–259|260–261|262–263|
|Set-up|CTW|MRV|Parameter 9-|Parameter 9-|
||||15 PCD Write|15 PCD|
||||Configu-<br>ration.2|Write<br>Configu-<br>ration.3|

**Table 3.4 PCD Write (PLC to Frequency Converter)**

<span id="page-13"></span>

Alternative: For PROFIBUS SW version 2.x and higher, autoconfiguration of process data is supported. This feature makes it possible to configure the process data (parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration) from the PLC/ master. To use auto-configuration, make sure to enable the feature under DP slave properties. See Illustration 3.9.

![](_img/p0013-04.png){width=288px}

**Illustration 3.9 Enable Feature under DP Slave Properties**

**NOTICE**

**DP-V1 diagnosis is supported for PROFIBUS SW version 2.x and higher. The default setting of the VLT**<sup>®</sup> **PROFIBUS DP MCA 101 is DP-V1 diagnosis. If DP-V0 diagnosis is required, change the setting under DP slave properties.**

![](_img/p0013-09.png){width=307px}

## 3.3 Configure the Frequency Converter

### 3.3.1 Frequency Converter Parameters

The following parameters are important when configuring the frequency converter with a PROFIBUS interface:

- Parameter 0-40 [Hand on] Key on LCP. Pressing [Hand on] disables control of the frequency converter via PROFIBUS.

- Parameter 8-02 Control Word Source. After an initial power-up, the frequency converter automatically detects whether a fieldbus option is installed in slot A. The frequency converter then sets parameter 8-02 Control Word Source to [3] Option A. If an option is added to, changed in, or removed from an already commissioned frequency converter, it does not change parameter 8-02 Control Word Source. Instead, the frequency converter enters trip mode and shows an error.

- Parameter 8-10 Control Word Profile. Select between the Danfoss FC Profile and the PROFIdrive profile.

- Parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select. Select how to gate PROFIBUS control commands with digital input command of the control card.

- Parameter 8-03 Control Word Timeout Time to parameter 8-05 End-of-Timeout Function. Set the reaction in the event of a bus timeout via these parameters.

- Parameter 9-18 Node Address.

- Parameter 8-07 Diagnosis Trigger.

**NOTICE**

**The setting in parameter 8-01 Control Site overrides the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select, and they all act on bus control.**

**Illustration 3.10 DP-V1 Diagnosis**

Download the configuration file to the PLC. The PROFIBUS system is able to go online, and it starts to exchange data when the PLC is set to run mode.

<span id="page-14"></span>

### 3.3.2 LEDs

The 2 bicolor LEDs in the VLT<sup>®</sup> PROFIBUS DP MCA 101 indicate the status of PROFIBUS communication.

The LED marked NS (FCD 302: NS2) indicates the network status, that is, the cyclic communication to the PROFIBUS master. When this light is a constant green, data exchange between the master and the frequency converter is active.

The LED marked MS (FCD 302: BUS MS) indicates the module status, that is, acyclic DP-V1 communication from either a PROFIBUS master class 1 (PLC) or a master class 2 (MCT 10 Set-up Software, FDT tool). When this light is a constant green, DP-V1 communication from master classes 1 and 2 is active.

For details of the full range of communications status indicated by the LEDs, refer to chapter 8 Troubleshooting.

![](_img/p0014-08.png){width=301px}

**Illustration 3.11 FCD 302 LED Panel**

<span id="page-15"></span>
