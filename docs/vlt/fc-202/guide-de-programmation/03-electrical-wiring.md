# 3 Electrical Wiring

## 3.1 Electrical Wiring - Control Cables

### 3.1.1 Wiring Diagram

![](_img/p0020-04.png){width=683px}

**Figure 1: Wiring Diagram**

A = Analog, D = Digital

Terminal 37 is used for Safe Torque Off. For Safe Torque Off installation instructions, refer to the VLT® Frequency Converters - Safe Torque Off Operating Guide.

Long control cables and analog signals may in rare cases, and depending on installation, result in 50/60 Hz ground loops due to noise from mains supply cables.

<span id="page-21"></span>

If this occurs, it may be necessary to break the shield or insert a 100 nF capacitor between shield and enclosure. Connect the digital and analog inputs and outputs separately to the common inputs (terminals 20, 55, and 39) of the drive to avoid ground currents from both groups to affect other groups. For example, switching on the digital input may disturb the analog input signal.

### 3.1.2 Input Polarity of Control Terminals

![](_img/p0021-03.png){width=704px}

*Figure 2: PNP (Source)*

**Figure 3: NPN (Sink)**

<span id="page-22"></span>

### 3.1.3 Grounding of Shielded/Armored Cables

See the section _Grounding_ in the design guide for the correct termination of control cables.

![](_img/p0022-03.png){width=683px}

**Figure 4: Grounding of Shielded/Armored Cables**

## 3.2 Other Wiring Examples

### 3.2.1 Start/Stop

Terminal 18 = Parameter 5-10 Terminal 18 Digital Input, [8] Start.

Terminal 27 = Parameter 5-12 Terminal 27 Digital Input, [0] No Operation (default [2] Coast inverse).

Terminal 37 = Safe Torque Off (where available).

<span id="page-23"></span>

![](_img/p0023-01.png){width=682px}

**Figure 5: Start/Stop**

### 3.2.2 Pulse Start/Stop

Terminal 18 = Parameter 5-10 Terminal 18 Digital Input, [9] Latched start.

Terminal 27 = Parameter 5-12 Terminal 27 Digital Input, [6] Stop inverse.

Terminal 37 = Safe Torque Off (where available).

<span id="page-24"></span>

![](_img/p0024-01.png){width=683px}

**Figure 6: Pulse Start/Stop**

### 3.2.3 Speed Up/Down

###### Terminals 29/32 = Speed up/down

Terminal 18 = Parameter 5-10 Terminal 18 Digital Input, [9] Start (default). Terminal 27 = Parameter 5-12 Terminal 27 Digital Input, [19] Freeze reference. Terminal 29 = Parameter 5-13 Terminal 29 Digital Input, [21] Speed up Terminal 32 = Parameter 5-14 Terminal 32 Digital Input, [22] Speed down

<span id="page-25"></span>

![](_img/p0025-01.png){width=682px}

**Figure 7: Speed Up/Down**

### 3.2.4 Potentiometer Reference

**Voltage reference via a potentiometer**

Reference source 1= [1] Analog input 53 (default). Terminal 53, Low Voltage = 0 V. Terminal 53, High Voltage = 10 V. Terminal 53, Low Ref./Feedback = 0 RPM. Terminal 53, High Ref./Feedback = 1500 RPM. Switch S201 = OFF (U).

<span id="page-26"></span>

![](_img/p0026-01.png){width=683px}

**Figure 8: Potentiometer Reference**

<span id="page-27"></span>
