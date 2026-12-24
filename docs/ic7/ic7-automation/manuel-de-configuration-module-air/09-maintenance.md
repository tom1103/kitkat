# 9 Maintenance

## 9.1 Preventive Maintenance Recommendations

Generally, all technical equipment, including Danfoss drives, need a minimum level of preventive maintenance. To ensure trouble-free operation and long life of the drive, regular maintenance is recommended. It is also recommended as a good service practice to record a maintenance log with counter values, date, and time describing the maintenance and service actions.

Danfoss recommends the following inspections and service intervals for air-cooled drives/systems.

IMPORTANT: The service schedule for part replacements can vary depending on operating conditions. Under specific conditions, the combination of stressful operation and environmental conditions work together to reduce the lifetime of the components significantly. These conditions can include, for example, extreme temperature, dust, high humidity, hours of use, corrosive environment, and loading.

For operation in stressful conditions, Danfoss offers the DrivePro® Preventive Maintenance service. DrivePro® services extend the lifetime and increase the performance of the product with scheduled maintenance including customized part replacements. DrivePro® services are tailored to the specific application and operating conditions.

**Table 44: Maintenance Schedule for Air-cooled Drives**

|**Component**|**Inspection**<br>**interval**<sup>(1)</sup>|**Service**<br>**schedule**<sup>(2)</sup>|**Preventive maintenance actions**|
|---|---|---|---|
|**Installation**||||
|Visual inspection|1 year|–|Check for the unusual, for example, for signs of overheating, aging, corrosion, and<br>for dusty and damaged components.|
|Auxiliary equip-<br>ment|1 year|According<br>to manu-<br>facturer rec-<br>ommenda-<br>tions|Inspect equipment, switchgear, relays, disconnects, or fuses/circuit breakers. Exam-<br>ine the operation and condition for possible causes of operational faults or defects.<br>The continuity check on fuses must be performed by trained service personnel.|
|EMC consideration|1 year|–|Inspect the wiring regarding the electromagnetic capability and the separation dis-<br>tance between control wiring and power cables.|
|Cable routing|1 year|–|Check for parallel routing of motor cables, mains wiring, and signal wiring. Avoid<br>parallel routing. Avoid routing cables through free air without support. Check for ag-<br>ing and wearing of the cable insulation.|
|Control wiring|1 year|–|Check for tightness, damaged or crimped wires, or ribbon wires. Terminate the con-<br>nections correctly with solid crimped ends. The use of shielded cables and grounded<br>EMC plate, or a twisted pair is recommended.|
|Clearances|1 year|–|Check that the external clearances for proper airflow for cooling follow the require-<br>ments for the frame and product type. For clearances, refer to the local design regu-<br>lations.|
|Sealing|1 year|–|Check that the sealing of the enclosure, the covers, and the cabinet doors are in<br>good condition.|
|Corrosive environ-<br>ments|1 year|–|Conductive dust and aggressive gases, such as sulphide, chloride, and salt mist, can<br>damage the electrical and mechanical components. Air filters do not remove air-<br>borne corrosive chemicals. Act based on the findings.|
|**Drive**||||

<span id="page-94"></span>

**Table 44: Maintenance Schedule for Air-cooled Drives -** (continued)

|**Component**|**Inspection**<br>**interval**<sup>(1)</sup>|**Service**<br>**schedule**<sup>(2)</sup>|**Preventive maintenance actions**|
|---|---|---|---|
|Programming|1 year|–|Check that the drive parameter settings are correct according to the motor, drive ap-<br>plication, and I/O configuration. Only trained service personnel are allowed to per-<br>form this action.|
|Control panel|1 year|–|Check that the display pixels are intact. Check the event log for warnings and faults.<br>Repetitive events are a sign of potential issues. If necessary, contact a local service<br>center.|
|Drive cooling ca-<br>pacity|1 year|–|Check for blockages or constrictions in the air passages of the cooling channel. The<br>heat sinks must be free of dust and condensation.|
|Capacitors, DC link|1 year|8–15+ years|The expected lifetime of the capacitors depends on the loading profile of the ap-<br>plication and the ambient temperature. For applications with heavy loads in de-<br>manding environments or high ripple currents, replace electrolytic capacitors every<br>8 years and plastic foil capacitors every 12 years. If within the specifications of the<br>drive type, replace every 10–15+ years. Only trained service personnel are allowed to<br>perform this action.|
|Cleaning and filters|1 year|–|Clean the interior of the enclosure annually, and more frequently if necessary. The<br>amount of dust in the filter or inside the enclosure is an indicator for when the next<br>cleaning or filter replacement is required.|
|Fans|1 year|3–10 years|Inspect the condition and operational status of all cooling fans. With the power off,<br>the fan axis should feel tight, and spinning the fan with a finger, the rotation should<br>be almost silent and not have abnormal rotation resistance. When in RUN mode, fan<br>vibration, excessive or strange noise is a sign of the bearings wearing, and the fan<br>must be replaced.|
|Grounding|1 year|–|The drive system requires a dedicated ground wire connecting the drive, the output<br>filter, and the motor to the building ground. Check that the ground connections are<br>tight and free of paint or oxidation. Daisy-chain connections are not allowed. If ap-<br>plicable, braided straps are recommended.|
|PCB|1 year|10–12 years|Visually inspect the printed circuit boards for signs of damage or degrading due to<br>aging, corrosive environments, dust, or environments with high temperatures. Only<br>trained service personnel are allowed to perform the inspection and service action.|
|Power cables and<br>wiring|1 year|–|Check for loose connections, aging, insulation condition, and proper torque to the<br>drive connections. Check for proper rating of fuses and continuity check. Observe if<br>there are any signs of operation in a demanding environment. For example, discol-<br>oration of the fuse housing can be a sign of condensation or high temperatures.|
|Vibration|1 year|–|Check for abnormal vibration or noise coming from the drive to ensure that the en-<br>vironment is stable for electronic components.|
|Insulator gaskets|1 year|10–15 years|Inspect the insulators for signs of degradation due to high temperature and aging.<br>Replacement is based on findings or done at the same time as DC capacitor replace-<br>ment. Only trained service personnel are allowed to perform this action.|
|Batteries<br>**Spare parts**|1 year|7–10 years|Replace the batteries according to the manufacturer recommendation. Replace the<br>real-time clock battery in the control unit every 7–10 years.|

<span id="page-95"></span>

iC7 Series Air-cooled System Modules > Design Guide > Maintenance

**Table 44: Maintenance Schedule for Air-cooled Drives -** (continued)

|**Component**|**Inspection**<br>**interval**<sup>(1)</sup>|**Service**<br>**schedule**<sup>(2)</sup>|**Preventive maintenance actions**|
|---|---|---|---|
|Spare parts|1 year|2 years|Stock spares in their original boxes in a dry and clean environment. Avoid hot stor-<br>age areas. Electrolytic capacitors require reforming as stated in the service schedule.<br>The reforming must be performed by trained service personnel.|
|Exchange units|1 year|2 years|Visually inspect for signs of damage, water, high humidity, corrosion, and dust within|
|and units stored for|||the visual field of view without disassembly. The exchange units with mounted elec-|
|long periods be-|||trolytic capacitors require reforming as stated in the service schedule. The reforming|
|fore commission-|||must be performed by trained service personnel.|
|ing||||

_1) Defined as the time after the commissioning/startup or the time from the previous inspection._

_2) Defined as the time after the commissioning/startup or the time from the previous service schedule actions._

## 9.2 Using the Product Modified Label

In the accessories bag, there is also a "product modified" label. The function of the label is to tell the service personnel about the changes that are made to the product.

|**Product modified**<br>**Date:**<br>**Date:**<br>**Date:**|e30bg773.10|
|---|---|

**Figure 81: The Product Modified Label**

1. Attach the label on the side of the product, in a place where it is easy to find.

   - a. Attach the label, for example, next to the other labels on the product.

2. If changes are made to the product, write the change and date on the label.

## 9.3 Replacing the RTC Battery

The real-time clock (RTC) battery can be used to provide a reliable power source for the RTC. If power is lost in the control unit, the RTC battery keeps the internal real time. The time is used for scheduled activities and timestamping occurrences based on application needs. The RTC battery is optional and comes preinstalled if the option is selected.

**CAUTION**

##### RISK OF FIRE AND EXPLOSION

- Replace the battery with either a Panasonic BR1632A (3 V, 125 °C), Jauch Quartz CR1632 (246335) (3 V, 85 °C), or Renata Batteries CR1632 (3 V, 85 °C) coin-cell battery only. Using another battery may present a risk of fire or explosion. Only qualified personnel can exchange the battery.

- For detailed safety information, refer to the documentation provided with the battery.

**CAUTION**

##### RISK OF FIRE OR EXPLOSION

- Do not recharge or disassemble the battery, or dispose of it in fire.

1. Locate the RTC battery holder on the control board of the control unit.

2. Pull from the handle next to the text RTC BAT.

<span id="page-96"></span>

![](_img/p0096-01.png){width=638px}

**Figure 82: Location of the RTC Battery**

   - 1 The handle

   -ÜThe battery holder slides out.

3. To remove the battery, push it on the tooth side and slide it out of the plastic holder.

   - 1

   - **Figure 83: Replacing the Battery** 1 The tooth

**Figure 83: Replacing the Battery**

4. To put a new battery in place, start from the opposite side and slide it into the slot in the holder, the plus side towards the tooth.

   - The correct battery type is a coin type lithium battery.

5. Push the holder back into the control board.

## 9.4 Removing the Fan Assembly

1. Remove the 2 size M5 screws with a TX25 bit and open the fan cover.

<span id="page-97"></span>

![](_img/p0097-01.png){width=638px}

**Figure 84: Releasing and Opening the Fan Cover**

2. Disconnect the fan supply cables from the fan power supply.

![](_img/p0097-04.png){width=600px}

![](_img/p0097-05.png){width=484px}

**Figure 85: Fan Supply Terminals**

![](_img/p0097-07.png){width=652px}

3. Release and pull out the fan assembly.

<span id="page-98"></span>

**Figure 86: Removing the Fan Assembly**

## 9.5 Installing MyDrive® Insight

1. [To install the tool, go to https://suite.mydrive.danfoss.com/content/tools.](https://suite.mydrive.danfoss.com/content/tools)

2. Install MyDrive® Insight.

For more information on how to use the tool, see the online help in MyDrive® Insight.

3. Use MyDrive® Insight to connect the drive to a PC.

## 9.6 Downloading the Software without the Mains Supply

Use these instructions to update the drive with new software without mains.

Before downloading the software, read all safety precautions in this guide and other guides available for this product.

###### IMPORTANT:

The terminals at the top of the system module have been updated. Both the versions of the terminals are shown in 9.7 <u>Recommissioning of the Drive. If downloading the software with the older terminals, connect the 24 V service voltage to</u> terminals X80 and X67.

1. Connect an external 24 V DC supply to terminals X80 at the top of the power unit.

   - a. The supply must have ±10% voltage accuracy.

   - b. The supply current must be >2.5 A per power unit, depending on the configuration.

   - c. If there is more than 1 power unit connected to the same control unit, connect an external 24 V DC supply to all the power units.

2. Commission the drive from MyDrive® Insight.

3. Disconnect the external 24 V DC supply from terminals X80 of the power unit.

## 9.7 Recommissioning of the Drive

To recommission the drive, use these instructions. There can be a need for recommissioning the drive even during the 1st startup if the hardware configuration has changed. The need is indicated on the control panel or through MyDrive® Insight. Recommissioning is needed, for example, when an option board is changed, or the LCL filter in use is not the same as in the factory commissioning.

<span id="page-99"></span>

![](_img/p0099-01.png){width=682px}

**Figure 87: Service Voltage Terminals of the LCL Filter and the System Module (NFE, AFE, INU, GC)**

![](_img/p0099-03.png){width=682px}

**Figure 88: Previous Revision of the Service Voltage Terminals**

IMPORTANT: The terminals at the top of the system module have been updated. The older versions of the terminals are shown in <u>Figure 88. If performing the recommissioning of a module with the older terminals, connect the 24 V service</u> voltage to terminals X80 and X67.

1. Power up all system modules and LCL filters.

   - a. To power up the NFE, AFE, or GC module: Connect the 24 V service voltage to terminal X80.

   - b. To power up the inverter module, use **1** of the following methods:

Connect the 24 V service voltage to terminal X80.

or

Connect the DC-link voltage to the DC-link busbars of the power units.

- c. To power up the LCL filter, use **1** of the following methods:

   - Connect the 24 V service voltage to terminal X80. or

Connect the external DC-link voltage to the LCL fan supply terminal X121.

   - ¢ The supply must have ±5% voltage accuracy.

   - ¢ The supply current must be >2.5 A per power unit, depending on the configuration. This current is also enough for the control unit.

   - ¢ If there is more than 1 power unit connected to the same control unit, connect an external 24 V DC supply to all the power units.

2. Commission the drive from MyDrive® Insight or the control panel.

3. Disconnect the external 24 V DC supply from terminal X80 of the system modules and LCL filters.

<span id="page-100"></span>
