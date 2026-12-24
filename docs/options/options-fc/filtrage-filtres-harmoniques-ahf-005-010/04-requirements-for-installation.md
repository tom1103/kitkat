# 4 Requirements for Installation

- 4.1 Mechanical Mounting

- 4.1.1 Safety Requirements of Mechanical Installation

**WARNING**

##### HEAVY LOAD

Unbalanced loads can fall and loads can tip over. Failure to take proper lifting precautions increases risk of death, serious injury, or equipment damage.

- Never walk under suspended loads.

- Wear personal protective equipment.

- Observe the weight of the unit and ensure that proper lifting equipment is used.

- The center of gravity can be in an unexpected area. If that is not observed, the unit can fall over or tilt unexpectedly during lifting and transport. Check the center of gravity, before lifting the load.

- When installing the filter, use the lifting eyes on both sides to lift the filter.

Lift the filters using the dedicated lifting eyes. For enclosure X3-V3 to X8-V3 extra lifting eyes are placed in the centerline.

**CAUTION**

For filters with external fan, place hooks in the lifting eyes to lift the unit. Do not attempt to use lifting bars or other methods with equipment going through the lifting eyes, since this could harm the fan.

**CAUTION**

Do not lift the unit with the IP 21/NEMA 1 kit top cover mounted. This could damage the top cover or compromise the safety during lifting.

<u>Figure 16 and Figure 17 show the recommended lifting methods for the different AHF types.</u>

<span id="page-26"></span>

![](_img/p0026-01.png){width=682px}

**Figure 16: Lifting Method, Internal Fan Filters**

<span id="page-27"></span>

**Figure 17: Recommended Lifting Method, External Fan Filters**

### 4.1.2 Mounting Requirements

The filters are available as IP20 with optional IP21/NEMA 1 upgrade kit. During installation, follow the described recommended procedures for the protection rating.

1. Mount all filters vertically with the terminals at the bottom.

2. Pay attention to the specified mounting holes and other relevant information on the mechanical drawings in 7.4.3 <u>IP20 Enclosures.</u>

3. Do not mount the filter close to other heating elements or heat-sensitive material (such as wood).

4. Top and bottom clearances are minimum 150 mm (5.91 in).

5. The surface temperature of the IP20 filters does not exceed 70 °C (158 °F).

6. The filter can be mounted side by side with the frequency converter, and there is no spacing requirement between them.

7. These requirements also apply for the IP20 units when upgraded with the optional IP21/NEMA 1 upgrade kit.

<span id="page-28"></span>

### 4.1.3 Recommendations for Installation in Industrial Enclosures

To avoid high frequency noise coupling, keep a minimum distance of 150 mm (5.91 in) to:

- Motor supply wires.

- Motor wires of the drive.

- Control wires and signal wires (voltage range <48 V).

To obtain low impedance, HF connections, grounding, shielding, and other metallic connections (for example mounting plates and mounted units) should have a surface as large as possible to metallic ground. Use grounding and potential equalization wires with a cross-section as wide as possible (minimum 10 mm<sup>2</sup> (8 AWG)) or thick grounding tapes. Use copper or tinned copper shielded wires only, as steel-shielded wires are not suitable for high-frequency applications. Connect the shield with metal clamps or metal glands to the equalization bars or PE connections.

Always equip inductive switching units such as relay and magnetic contactor with varistors, RC circuits, or suppressor diodes.

### 4.1.4 Ventilation and Cooling Requirements

#### 4.1.4.1 Overview of Ventilation and Cooling Requirements

The compact design of the filters is based on forced cooling, and the filters are cooled by circulating air.

Therefore, ensure that air can circulate freely above and below the filter, by observing the minimum clearance requirements. The filters are cooled via built-in variable speed fans, and they have ventilation channels in the enclosure. The fans and ventilation channels provide the required airflow to prevent the filters from overheating.

When mounting the filters in panels or other industrial enclosures, ensure that there is a sufficient airflow through the panel to reduce the risk of overheating the filter and the surrounding components.

If other heat sources (such as frequency converters) are installed in the same enclosure, also consider the heat they generate when dimensioning the cooling of the enclosure.

#### 4.1.4.2 Requirements for IP20 and IP21/NEMA 1

To guide air through the gap between the wall and the filter, mount the filters on a wall. In installations, for example panels, where the filter is mounted on rails, the filter is not sufficiently cooled because of false airflow. To overcome the false airflow, order a backplate (thickness: 2 mm (0.08 in), shown in <u>Figure 19. See Table 16 for order number.</u>

For information about the backplate dimensions, see 7.4.5 <u>Backplate Dimensions.</u>

![](_img/p0028-17.png){width=136px}

**Figure 18: Correct Airflow without Backplate**

<span id="page-29"></span>

![](_img/p0029-01.png){width=682px}

**Figure 19: Correct Airflow with Backplate**

![](_img/p0029-03.png){width=696px}

![](_img/p0029-04.png){width=682px}

**Figure 20: False Airflow**

## 1 False airflow

##### Fan concept

The AHF 005/AHF 010 use variable speed fans for cooling. The fans are supplied from mains supply and are mounted as either internal or external built-in fans. The external fans have larger dimensions. See 7.4.1 <u>Overview of Mechanical Dimensions.</u>

There are 2 different fan types, see <u>Figure 21 and Figure 22:</u>

- Internal fan: standard fan mounted inside the filter enclosure.

- External fan: standard fan mounted outside the filter enclosure.

<span id="page-30"></span>

![](_img/p0030-01.png){width=682px}

**Figure 21: Fan Concept, Internal Fan**

![](_img/p0030-03.png){width=682px}

**Figure 22: Fan Concept, External Fan**

<span id="page-31"></span>

**NOTICE**

##### IP21/NEMA 1 UPGRADE KIT

An IP21/NEMA 1 upgrade kit is available for the VLT® Advanced Harmonic Filter AHF 005/AHF010.

l See 5.4.1.1 <u>Overview of IP21/NEMA 1 Upgrade Kit</u> for further details.

## 4.2 Electrical Installation

### 4.2.1 Terminals

#### 4.2.1.1 Overview of Terminals

The VLT® Advanced Harmonic Filter AHF 005/AHF 010 contains the following terminals:

- X1.1–X1.3 are the mains terminals.

- X2.1–X2.3 are the output terminals to the drive.

- X3.1–X3.3 are optional connection terminals for capacitor disconnect.

- A and B are the temperature switch connected to the drive.

- PE is for protective earth.

![](_img/p0031-14.png){width=682px}

**Figure 23: Connection Diagram**

#### 4.2.1.2 Terminals for Capacitor Disconnect

From the factory, the terminals for the capacitor disconnect are bypassed or looped with jumpers. When using an external contactor, remove the jumper and use a relay. Refer to the code numbers for <u>5.4.1.3 IP21/NEMA 1 Upgrade Kit with Built-in Capacitor Disconnect Circuitry, and Figure 27 for more details.</u>

**NOTICE**

A Danfoss frequency converter can be used for controlling the relay of an external contactor. See _chapter 6 Programming_ for more information.

<span id="page-32"></span>

**NOTICE**

The capacitor disconnect feature does not apply to VLT® AutomationDrive FC 301.

The power factor of the VLT® Advanced Harmonic Filter AHF 005/AHF 010 decreases with decreasing load. At no load, the power factor is 0 and the capacitors produce leading current of approximately 25% of the rated filter current. In applications where reactive current is not acceptable, disconnect the capacitor bank via terminals X3.1, X3.2, X3.3 and X4.1, X4.2, and X4.3.

Per default (on delivery) the wiring shortens terminal X3.1 with X4.1, X3.2 with X4.2, and X3.3 with X.4.3. If no capacitor disconnect is required, do not change these shortened terminals.

If a disconnection of the capacitors is required, place a 3-phase contactor between terminals X3 and X4. An IP21/NEMA 1 upgrade kit with built-in capacitor disconnect circuitry is available as an option, see <u>5.4.1.1 Overview of IP21/NEMA 1 Upgrade Kit.</u>

##### Paralleling AHF

It is possible to run 2 filters in parallel and still use both the capacitor disconnect and the temperature switch. Wire according to <u>Figure 24.</u>

![](_img/p0032-08.png){width=682px}

**Figure 24: Parallel Use of AHF Combined with Capacitor Disconnect**

**NOTICE**

It is not allowed to use 1 common 3-poled contactor with paralleled filters.

**NOTICE**

Keep the cable length between the filter and the capacitor disconnect contactor as short as possible to reduce the impedance influence on the cable. A maximum cable length of 2 m (6.6 ft) is allowed between filter and contactor.

##### Voltage boost

The AHF is designed to ensure the lowest possible insertion loss to provide full DC-link voltage in the drive. The target of this design is to ensure full DC-link voltage at nominal load, see B in <u>Figure 25. Providing the full DC-link voltage at nominal load results in a minor</u> voltage boost at low-load conditions and a minor voltage drop at overload conditions. The voltage boost at low load (A in Figure 25) is approximately 5%, while the voltage drop at overload (C in Figure 25) is a few percentages. Refer to Figure 25 to see the insertion loss in the drive as a function of load.

<span id="page-33"></span>

**NOTICE**

The voltage boost causes the voltage at the drive terminals to be up to 5% higher than the voltage at the input of the filter when the capacitors are not disconnected. Consider this situation when designing the installation. Take special care in 690 V applications where the voltage tolerance of the drive is reduced to +5%, unless a capacitor disconnect is used.

![](_img/p0033-03.png){width=682px}

**Figure 25: Insertion Loss in the Frequency Converter as a Function of Load**

- A Low-load condition or standby. Approximately 5% voltage B Nominal load condition. The AHF is optimized for full DCboost occurs without the capacitors being disconnected. If link voltage in the drive at nominal load conditions. the capacitors are disconnected, the voltage boost can be reduced.

- C Overload condition. A voltage drop of a few percentages occurs at high-overload conditions.

**NOTICE**

Only switch the contactor at less than 20% output power. Allow minimum 25 s for the capacitors to discharge before reconnecting. See more details in _Chapter 6 Programming_ .

**NOTICE**

Do not use the capacitor disconnect feature if several drives are connected to the same filter.

### 4.2.2 Wiring

#### 4.2.2.1 Wiring Recommendations for Paralleling of Frequency Converters

When wiring, also refer to Figure 23.

1. Connect supply voltage to terminals X1.1, X1.2, and X1.3.

2. Connect the drive supply terminals L1, L2, and L3 to the filter terminals X2.1, X2.2, and X2.3.

**What to do next:** If connecting several frequency converters to 1 harmonic filter, the connection method is similar to the connection described above. Connect the supply terminals L1, L2, and L3 of the frequency converters to the filter terminals X2.1, X2.2, and X2.3.

**NOTICE**

Use cables complying with local regulations.

#### 4.2.2.2 Wiring Recommendations for Paralleling of Filters

If the mains input current of the frequency converter exceeds the nominal current of the largest harmonic filter, several harmonic filters can be paralleled to achieve the necessary current rating, see <u>7.1 General Specifications.</u>

1. Connect supply voltage to terminals X1.1, X1.2, and X1.3 of the filters.

<span id="page-34"></span>

2. Connect the frequency converter supply terminals L1, L2, and L3 to the filters terminals X2.1, X2.2, and X2.3.

### 4.2.3 Overtemperature Protection

#### 4.2.3.1 Overview of Overtemperature Protection

The VLT® Advanced Harmonic Filter AHF 005/AHF 010 are all equipped with a galvanically isolated switch (PELV). The switch is closed under normal operating conditions. If the filter is overheated, the switch opens.

Each filter contains 3 thermal switches mounted in series in each inductor group. At temperatures above 140 °C (284 °F), the switches open.

**NOTICE**

It is mandatory to use the integrated temperature switch to prevent damage of the filter caused by overtemperature. To prevent filter damage, perform an immediate stop or a controlled ramp down within maximum 30 s.

**NOTICE**

##### POSSIBLE INSUFFICIENT AIRFLOW

If the switch activates repeatedly, it is probably caused by insufficient airflow through the filter.

- Evaluate the airflow and the installation conditions.

- Check if the fan inlet or outlet is blocked.

- Check for defective fan.

- Check for defective fan control.

#### 4.2.3.2 Programming of Digital Inputs for Overtemperature Protection

##### 4.2.3.2.1 Example 1

The following describes the most commonly used programming examples. For more details, refer to _chapter 6 Programming_ .

1. Connect terminal A of the harmonic filter to terminal 12 or 13 (voltage supply digital input, 24 V) of the frequency converter.

2. Connect terminal B to terminal 27.

3. Program the digital input terminal 27 to Coast Inverse.

##### 4.2.3.2.2 Example 2

If an overtemperature is detected, the frequency converter coasts the motor and thus unloads the filter.

1. Connect terminal A of the harmonic filter to terminal 12 or 13 (voltage supply digital input, 24 V DC) of the frequency converter.

2. Connect terminal B to terminal 33.

3. Set parameter 1-90 Motor Thermal Protection.

4. Set parameter 1-93 Thermistor Resource.

**NOTICE**

The maximum rating of the temperature switch is 250 V AC and 2 A.

<span id="page-35"></span>
