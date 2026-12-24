# 4 Danfoss iC7 Series

## 4.1 Overview of iC7 Series

The Danfoss iC7 comprises 5 products that combine hardware and software:

- iC7-Automation

- iC7-Hybrid

- iC7-Marine

- iC7-Aqua

- iC7-HVACR

The series consists of 3 hardware variants:

- Frequency converters

- Enclosed drives

- System modules

The drives have preinstalled application software matching the needs of the intended application. Alternative application software packages can be purchased, and some application software is only available for specific hardware variants.

For detailed information about the application software, refer to the application guides.

## 4.2 Ecodesign for Power Drive Systems

### 4.2.1 Overview

Energy-efficiency of the overall system is important and covered by the international standard IEC 61800-9-2. In some locations, such as the European Economic Area, compliance with minimum efficiency standards is regulated and legally required.

Frequency converters are classified by efficiency classes IE0 to IE2 according to IEC 61800-9-2. According to the standard, power losses are measured as percentages of the rated apparent output power at 8 load points as shown in <u>Figure 1.</u>

Together with information about other elements of the system, this information can be used to calculate a system level efficiency (IES).

Elements causing losses are described in <u>4.2.2 Power Losses and Efficiency.</u>

![](_img/p0019-21.png){width=682px}

**Figure 1: Operating Point According to IEC 61800-9-2**

![](_img/p0019-23.png){width=696px}

The frequency converter is labeled with the efficiency class and the power losses at 100% rated torque-producing current and 90% rated motor stator frequency.

<u>[MyDrive® Energy can be used to:](https://energy.mydrive.danfoss.com/)</u>

- Look up part load data as defined in IEC 61800-9-2.

<span id="page-20"></span>

- Calculate the efficiency class and part-load efficiency for the frequency converter and the power drive system (systems consisting of a frequency converter, motor, and output filters).

- Create a report documenting part-load loss data and IE and IES efficiency class.

### 4.2.2 Power Losses and Efficiency

Elements causing power loss in the system are shown in Figure 2.

![](_img/p0020-06.png){width=639px}

**Figure 2: Drive System Design**

The frequency converter itself only provides a part of the total losses of the system. The following components can cause losses in the system:

- Mains supply cable

- External input filter (optional)

- Frequency converter (including built-in filters)

- External output filter (optional)

- Motor cable

- Motor

Losses in the mains supply cable are mainly caused by the ohmic resistance of the cable. To keep the losses at a minimum, the cable length should be kept short and sized properly to the rated current.

Externally added input filters add to the losses in the system. Line reactors used to balance the phase load provide load-dependent losses of up to 1–2% of full power. Dedicated harmonic filters have losses of 2–5% of maximum power. Reducing harmonic distortion reduces the losses in the external cabling and transformers, resulting in lower system loss.

The loss of the frequency converter, also known as the basic drive module (BDM), is load-dependent. Specific classifications and power [loss data are shown on the product label, and details can be seen in MyDrive® Energy.](https://energy.mydrive.danfoss.com/)

Specific information on the frequency converter can be found in <u>8.7 Energy Efficiency Data.</u>

Externally connected output filters add losses to the system:

- Sine-wave filters suppress the pulse-width modulation (PWM) pattern of the output frequency, resulting in a sine-wave output. The resulting loss is load-dependent and can be up to 1–1.5% of maximum power. Using a sine-wave filter in installations with long motor cables reduces cable loss.

- dU/dt filters increase the rise time of the PWM pattern, limiting dU/dt. As a result, the filters introduce loss in the system. The loss is load-dependent and can be up to 0.5–1% of maximum power.

- Common-mode cores mitigate high-frequency noise in the motor cable. As a result, a minor power loss is added to the system.

<span id="page-21"></span>

Losses in the motor cable are mainly caused by ohmic losses, but due to the switching frequency of the frequency converter, losses are also caused by capacitive coupling between phases and to ground. Losses due to capacitive coupling can be reduced by carefully selecting the motor cable and keeping the cable length as short as possible. If a sine-wave filter is used on the frequency converter output, the loss caused by capacitive load is reduced.

Motor losses depend on the motor type and efficiency category selected. IEC 60034-30-1 defines the different efficiency classes from IE1 to IE4.

<span id="page-22"></span>
