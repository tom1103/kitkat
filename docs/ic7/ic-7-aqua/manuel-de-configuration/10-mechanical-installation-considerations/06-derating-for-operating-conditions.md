# 10.6 Derating for Operating Conditions

## 10.6.1 Overview

If the drive is used outside the nominal specifications, consider derating.

Apply derating when:

- Operating at temperatures above the nominal operating temperature ranges, which are:

   - ¢ 6-pulse (3N) drives: up to 40 °C (104 °F) in low overload and 50 °C (122 °F) in high overload. For frames Fx09–Fx12, the maximum temperature is up to 45 °C (113 °F).

   - ¢ Ultra low-harmonic (3H) drives: up to 40 °C (104 °F) in low overload and 45 °C (113 °F) in high overload.

- Operating at altitudes above 1000 m (3300 ft).

- Operating at a low output frequency (< 5 Hz).

- Operating with increased switching frequency.

Derating typically means operation at a reduced output current and limited maximum temperature.

<u>[MyDrive® Select supports making a more precise selection when selecting a frequency converter for operating conditions other than the](https://select.mydrive.danfoss.com/)</u> nominal specifications. MyDrive® Select includes detailed data on the iC7 drives.

## 10.6.2 Derating for Ambient Temperature

If the frequency converter is operated above the maximum nominal temperature, derating is required.

The maximum nominal temperature depends on the drive and is:

- Up to 40 °C (104 °F) in the low-overload mode and 50 °C (122 °F) in the high-overload mode for 6-pulse (3N) drives. For frames Fx09– Fx12, the maximum temperature is up to 45 °C (113 °F) in the high-overload mode.

- Up to 40 °C (104 °F) in the low-overload mode and 45 °C (113 °F) in the high-overload mode for ultra low-harmonic (3H) drives.

<span id="page-140"></span>

For more information on derating for higher temperatures and altitude, including the derating curves, see 10.6.3 <u>Derating for Altitude.</u> The maximum allowed temperature is 60 °C (140 °F).

In emergency situations, it is possible to override protections, and operate the drive at temperatures up to 70 °C (158 °F). Operation at this temperature is controlled with a dedicated setting in the software, and affects warranty.

## 10.6.3 Derating for Altitude

Cooling efficiency is reduced at higher altitudes. As a result, derating is required above 1000 m (3300 ft).

The maximum allowed altitude is 4400 m (14400 ft) at a system voltage (phase-ground voltage of grid) up to 300 V according to IEC 61800-5-1 on electrical safety. At system voltages above 300 V, the altitude is restricted to 2000 m (6500 ft). All 200–240 V grid types and 3-phase star-connected grids (TN, TT, IT) up to 500 V exhibit a system voltage of less than 300 V. All 3-phase delta grids above 380 V exhibit a system voltage above 300 V.

When selecting a frequency converter, follow the guidelines for derating based on ambient temperature and altitude. If needed, select an oversized drive.

#### Derating at low overload

![](../_img/p0140-08.png){width=682px}

**Figure 67: Derating of Output Current Versus Altitude and Ambient Temperature for 6-pulse (3N) Drives, Frames Fx02-Fx05 with Low Overload (LO)**

![](../_img/p0140-10.png){width=682px}

**Figure 68: Derating of Output Current Versus Altitude and Ambient Temperature for 6-pulse (3N) Drives, Frames Fx06-Fx08 with Low Overload (LO)**

<span id="page-141"></span>

![](../_img/p0141-01.png){width=682px}

**Figure 69: Derating of Output Current Versus Altitude and Ambient Temperature for 6-pulse (3N) Drives, Frames Fx09–Fx12 with Low Overload (LO)**

![](../_img/p0141-03.png){width=682px}

**Figure 70: Derating of Output Current Versus Altitude and Ambient Temperature for Ultra Low-harmonic (3H) Drives, Frames Fx07 and Fx10b with Low Overload (LO)**

#### Derating at high overload

![](../_img/p0141-06.png){width=682px}

**Figure 71: Derating of Output Current Versus Altitude and Ambient Temperature for 6-pulse (3N) Drives, Frames Fx02–Fx05 with High Overload (HO)**

<span id="page-142"></span>

![](../_img/p0142-01.png){width=682px}

**Figure 72: Derating of Output Current Versus Altitude and Ambient Temperature for 6-pulse (3N) Drives, Frames Fx06–Fx08 with High Overload (HO)**

![](../_img/p0142-03.png){width=682px}

**Figure 73: Derating of Output Current Versus Altitude and Ambient Temperature for 6-pulse (3N) Drives, Frames Fx09–Fx12 with High Overload (HO)**

![](../_img/p0142-05.png){width=682px}

**Figure 74: Derating of Output Current Versus Altitude and Ambient Temperature for Ultra Low-harmonic (3H) Drives, Frames Fx07 and Fx10b with High Overload (HO)**

<span id="page-143"></span>

## 10.6.4 Derating for Output Frequency

At low-speed operation (output frequencies below 5 Hz) and high output current, the frequency converter is thermally loaded in an unusual way. To avoid limiting the lifetime of the frequency converter, derating of the output current is required.

Depending on duration and the temperature of the heat sink, the drive may automatically derate the transient current capacity when ramping up or down the motor (below 5 Hz).

For more specific guidance, use MyDrive® Select.

## 10.6.5 Derating for Switching Frequency

Derating of the output current is required when the drive is operated above the nominal switching frequency.

See the following graphs for recommended derating for each frame designation.

#### Derating at low overload

![](../_img/p0143-09.png){width=682px}

*Figure 75: Derating of Output Current Versus Switching Frequency for 6-pulse (3N) Drives FA02–FA04 with Low Overload (LO)*

*Figure 76: Derating of Output Current Versus Switching Frequency for 6-pulse (3N) Drives FA05 with Low Overload (LO)*

**Figure 77: Derating of Output Current Versus Switching Frequency for 6-pulse (3N) Drives Fx06-Fx08 with Low Overload (LO)**

<span id="page-144"></span>

![](../_img/p0144-01.png){width=682px}

*Figure 78: Derating of Output Current Versus Switching Frequency for 6-pulse (3N) Drives, Frames Fx09–Fx10 with Low Overload (LO)*

*Figure 79: Derating of Output Current Versus Switching Frequency for 6-pulse (3N) Drives, Frames Fx11–Fx12 with Low Overload (LO)*

**Figure 80: Derating of Output Current Versus Switching Frequency for Ultra Low-Harmonic (3H) Drives Frame Fx07 and Fx10b with Low Overload (LO)**

#### Derating at high overload

![](../_img/p0144-04.png){width=682px}

**Figure 81: Derating of Output Current Versus Switching Frequency for 6-pulse (3N) Drives, Frames FA02–FA04 with High Overload (HO1)**

<span id="page-145"></span>

![](../_img/p0145-01.png){width=682px}

*Figure 82: Derating of Output Current Versus Switching Frequency for 6-pulse (3N) Drives, Frames FA05 with High Overload (HO1)*

**Figure 83: Derating of Output Current Versus Switching Frequency for 6-pulse (3N) Drives, Frames Fx06–Fx08 with High Overload (HO1)**

![](../_img/p0145-03.png){width=682px}

**Figure 85: Derating of Output Current Versus Switching Frequency for 6-pulse (3N) Drives, Frames Fx11–Fx12 with High Overload (HO1)**

<span id="page-146"></span>

![](../_img/p0146-01.png){width=682px}

**Figure 86: Derating of Output Current Versus Switching Frequency for Ultra Low-Harmonic (3H) Drives, Frames Fx07 and Fx10b with High Overload (HO1)**
