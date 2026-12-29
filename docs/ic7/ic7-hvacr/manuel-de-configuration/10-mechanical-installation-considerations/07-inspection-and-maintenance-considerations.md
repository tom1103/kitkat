# 10.7 Inspection and Maintenance Considerations

## 10.7.1 Overview

Regular inspections are recommended for all technical equipment, including Danfoss variable frequency drives, to initiate preventive maintenance actions to ensure trouble-free operation and long life of the drive. It is also recommended as a good service practice to record a maintenance log with counter values, date, and time describing the maintenance and service actions.

Danfoss offers DrivePro® services which are tailored to the specific application and operating conditions. This includes the DrivePro® Preventive Maintenance Service which helps to extend the lifetime of the drive and increase the performance of the application with scheduled maintenance including customized part replacements. For more information, see <u>[DrivePro® Services](https://www.danfoss.com/en/products/dds/drivepro-services/overview/drivepro-services/)</u> [(https://](https://www.danfoss.com) <u>[www.danfoss.com) and DrivePro® Preventive Maintenance](https://www.danfoss.com)</u> [(https://www.danfoss.com).](https://www.danfoss.com)

**CAUTION**

#### HOT SURFACES

The drive contains metal components that are still hot even after the drive has been powered off. Failure to observe the high-temperature symbol (yellow triangle) on the drive can result in serious burns.

- Be aware that internal components, such as busbars, may be extremely hot even after the drive has been powered off.

- Do not touch exterior areas that are marked by the high-temperature symbol (yellow triangle). These areas are hot while the drive is in use and immediately after being powered off.

## 10.7.2 Regular Inspections

In general, Danfoss recommends the following inspections and maintenance actions for iC7 air-cooled frequency converters:

- Visual inspection, for example, for signs of overheating, aging, corrosion, dusty and damaged components, and for blockages or constrictions in the air passages of the cooling channel as well as conditions of sealings.

- Cleaning of filters and heat sink (cooling channel) if needed.

- Checking wiring conditions, including the tightness of power connections, grounding, and control cables.

- Checking actual parameter settings compared to the commissioning setup, especially if there is a risk of unauthorized access to the drive parameters, for example, if access to the control panel is not protected.

- Checking the event log since the last inspection to identify any potential issues, for examples, repeated warnings or faults.

- If applicable, checking the stocking conditions of spare parts and exchange units. Consider reforming the capacitors if exceeding the recommended maximum storage period. For details, see <u>10.4.1 Reforming the Capacitors.</u>

<span id="page-146"></span>

iC7-HVACR Frequency Converters > Design Guide > Mechanical Installation Considerations

- Checking the condition and operational status of all cooling fans. With the power off, the fan axis should feel tight, and when spinning the fan with a finger, the rotation should be almost silent and not have abnormal rotation resistance. When in RUN mode, fan vibration, excessive or strange noise is a sign of the bearings wearing, and the fan must be replaced.

Example: DrivePro® Preventive Maintenance schedule for drives >30 kW at 400 V and above in normal operating conditions

**Table 63: Example of Normal Operating Conditions for a Drive**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Operating condition</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Temperature</td><td>&lt;40 °C (104 °F)</td></tr>
<tr><td>Ambient</td><td>Standard<sup>(1)</sup></td></tr>
<tr><td>Current load profile</td><td>&lt;70%</td></tr>
<tr><td>Daily hours usage</td><td>&lt;16 h</td></tr>
<tr><td>Relative humidity</td><td>&lt;80%</td></tr>
</table>
</div>

_1) Standard ambient condition indicates that the drive and fan have no signs of dust on the drive or on surrounding equipment within the same location._

The typical activities for drives in normal operating conditions include:

- Performing an annual inspection according to Danfoss recommendations and defined DrivePro® Preventive Maintenance checklist. This also includes the identification of worn or damaged components and replacement with original DrivePro® spare parts from Danfoss.

- Based on the operating conditions in this example, replacing the cooling fans every 10 years and inspecting the DC-link capacitors after 12 years, with preventive replacement as needed, is part of the DrivePro® Preventive Maintenance program to ensure full performance and minimize the risk of downtime over the operational lifetime of the drive.

**NOTICE**

The service schedule for part replacements can vary depending on operating conditions. Under specific conditions, the combination of stressful operation and environmental conditions work together to reduce the lifetime of the components significantly. These conditions can include, for example, extreme temperature, dust, high humidity, hours of use, corrosive environment, and loading. If the drive is operated in environments near the limit or beyond design boundaries, it is highly recommended to pay special attention on regular inspections and initiate necessary maintenance actions.

l Replace worn or damaged parts with original spare parts. For service and support, contact the local supplier.

Example: DrivePro® Preventive Maintenance schedule for drives >30 kW at 400 V and above in extreme operating conditions

**Table 64: Example of Extreme Operating Conditions for a Drive**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Operating condition</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Temperature</td><td>&gt;45 °C</td></tr>
<tr><td>Ambient</td><td>Extreme<sup>(1)</sup></td></tr>
<tr><td>Current load profile</td><td>90–100%</td></tr>
<tr><td>Daily hours usage</td><td>20–24 h</td></tr>
<tr><td>Relative humidity</td><td>&gt;90%</td></tr>
</table>
</div>

_1) Extreme ambient condition is indicated by heavier dirt, particles, vapors caused by force air drafts or corrosive contaminants._

<span id="page-147"></span>

The typical activities for drives in extreme operating conditions include:

- Performing an annual inspection according to Danfoss recommendations and defined DrivePro® Preventive Maintenance checklist. This also includes the identification of worn or damaged components and replacement with original DrivePro® spare parts from Danfoss.

- Based on the operating conditions in this example, replacing the cooling fans every 5 years and inspecting the DC-link capacitors after 6 years, with preventive replacement as needed, is part of the DrivePro® Preventive Maintenance program to ensure full performance and minimize the risk of downtime over the operational lifetime of the drive.

## 10.7.3 Service Access

When planning the installation, proper access for service and maintenance needs must be considered. In general, it is recommended to ensure:

- Access to power cabling and connectors.

- Access to control wiring.

- Access to clean the cooling system (cooling channel and fan filters).

- Access to the port to connect the drive to a PC.

## 10.7.4 Heat Sink and Fan Maintenance and Service

The heat sink fins pick up dust from the cooling air. If the heat sink is not clean, the drive runs into overtemperature warnings and faults. When necessary, clean the heat sink.

The lifespan of the cooling fan of the drive depends on the running time of the fan, ambient temperature, and dust concentration. Fans can be removed from the drive for cleaning. Replacement fans are available from Danfoss.

## 10.7.5 Backup Battery Exchange

If the battery of the interface board needs to be replaced, use the type and brand of battery defined in <u>8.3.7 Real-time Clock.</u>

Using a different battery may cause a risk of fire or explosion. Only qualified personnel are allowed to exchange the battery.

**CAUTION**

RISK OF FIRE AND EXPLOSION

- Replace the battery with a Panasonic BR1632A or CR2032 coin-cell battery only, depending on the control board type. Using another battery may present a risk of fire or explosion. Only qualified personnel can exchange the battery.

- Replace the battery with either a Panasonic BR1632A (3 V, 125 °C), Jauch Quartz CR1632 (246335) (3 V, 85 °C), or Renata Batteries CR1632 (3 V, 85 °C) coin-cell battery only. Using another battery may present a risk of fire or explosion. Only qualified personnel can exchange the battery.

- For detailed safety information, refer to the documentation provided with the battery.

**CAUTION**

RISK OF FIRE OR EXPLOSION

l Do not recharge or disassemble the battery, or dispose of it in fire.
