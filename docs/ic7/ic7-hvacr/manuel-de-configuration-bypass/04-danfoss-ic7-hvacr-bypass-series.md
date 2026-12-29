# 4 Danfoss iC7-HVACR Bypass Series

## 4.1 Ecodesign for Power Drive Systems

### 4.1.1 Overview

Energy-efficiency of the overall system is important and covered by the international standard IEC 61800-9-2. In some locations, such as the European Economic Area, compliance with minimum efficiency standards is regulated and legally required.

An iC7-HVACR Bypass is classified by efficiency classes IE0 to IE2 according to IEC 61800-9-2. According to the standard, power losses are measured as percentages of the rated apparent output power at 8 load points as shown in Figure 1.

Together with information about other elements of the system, this information can be used to calculate a system level efficiency (IES).

Elements causing losses are described in <u>4.1.2 Power Losses and Efficiency.</u>

![](_img/p0015-08.png){width=682px}

**Figure 1: Operating Point According to IEC 61800-9-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Relative torque producing current</td><td>B</td><td>Relative rated motor stator frequency</td></tr>
</table>
</div>

The bypass is labeled with the efficiency class and the power losses at 100% rated torque-producing current and 90% rated motor stator frequency.

<u>[MyDrive® Energy](https://energy.mydrive.danfoss.com/)</u> can be used to:

- Look up part load data as defined in IEC 61800-9-2.

- Calculate the efficiency class and part load efficiency for the bypass and the power drive system (systems consisting of a bypass, motor, and output filters).

- Create a report documenting part load loss data and IE and IES efficiency class.

### 4.1.2 Power Losses and Efficiency

Elements causing power loss in the system are shown in Figure 2.

<span id="page-16"></span>

![](_img/p0016-02.png){width=637px}

**Figure 2: iC7-HVACR Bypass System Design**

The bypass itself only provides a part of the total losses of the system. The following components can cause losses in the system:

- Mains supply cable

- External input filter (optional)

- Bypass (including built-in filters)

- External output filter (optional)

- Motor cable

- Motor

Losses in the mains supply cable are mainly caused by the ohmic resistance of the cable. To keep the losses at a minimum, the cable length should be kept short and sized properly to the rated current.

Externally added input filters add to the losses in the system. Line reactors used to balance the phase load provide load-dependent losses of up to 1–2% of full power. Dedicated harmonic filters have losses of 2–5% of maximum power. Reducing harmonic distortion reduces the losses in the external cabling and transformers, resulting in lower system loss.

The loss of the bypass, also known as the basic drive module (BDM), is load-dependent. Specific classifications and power loss data are shown on the product label, and details can be seen in <u>[MyDrive® Energy.](https://energy.mydrive.danfoss.com/)</u>

Common-mode cores mitigate high-frequency noise in the motor cable. As a result, a minor power loss is added to the system.

Losses in the motor cable are mainly caused by ohmic losses, but due to the switching frequency of the bypass, losses are also caused by capacitive coupling between phases and to ground. Losses due to capacitive coupling can be reduced by carefully selecting the motor cable and keeping the cable length as short as possible.

Motor losses depend on the motor type and efficiency category selected. IEC 60034-30-1 defines the different efficiency classes from IE1 to IE4.

<span id="page-17"></span>
