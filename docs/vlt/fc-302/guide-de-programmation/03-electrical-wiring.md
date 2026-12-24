# 3 Electrical Wiring

## 3.1 Wiring Diagram

![](_img/p0020-03.png){width=682px}

**Figure 1: Wiring Diagram**

A=Analog, D=Digital

##### 1) Do not connect cable shield.

Terminal 37 is used for Safe Torque Off (STO). For STO installation instructions, refer to the VLT® Frequency Converters - Safe Torque Off Operating Guide.

Long control cables and analog signals may in rare cases, depending on installation, result in 50/60 Hz ground loops due to noise from mains supply cables. If 50/60 Hz ground loops occur, consider breaking the shield or insert a 100 nF capacitor between shield and enclosure.

To avoid ground currents from both groups to affect other groups, connect the digital and analog inputs and outputs separately to the common inputs (terminals 20, 55, and 39) of the drive. For example, switching on the digital input may disturb the analog input signal.

<span id="page-21"></span>

## 3.2 Input Polarity of Control Terminals

![](_img/p0021-02.png){width=700px}

**Figure 2: PNP (Source)**

![](_img/p0021-04.png){width=682px}

**Figure 3: NPN (Sink)**

<span id="page-22"></span>

## 3.3 Grounding of Shielded/Armored Cables

See the section _Grounding_ in the design guide for the correct termination of control cables.

![](_img/p0022-03.png){width=682px}

**Figure 4: Grounding of Shielded/Armored Cables**

<span id="page-23"></span>
