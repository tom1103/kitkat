# 7.11 Extreme Running Conditions

## 7.11.1 Introduction

##### Short circuit (motor phase-phase)

Current measurement in each of the 3 motor phases or in the DC link protects the drive against short circuits. A short circuit between 2 output phases causes an overcurrent in the inverter. The inverter is turned off individually when the short-circuit current exceeds the allowed value (alarm 16, Trip Lock).

<span id="page-83"></span>

For information about protecting the drive against a short circuit at the load sharing and brake outputs, see _chapter Fuses and Circuit Breakers_ .

##### Switching on the output

Switching on the output between the motor and the drive is allowed. The drive is not damaged in any way by switching on the output. However, fault messages may appear.

##### Motor-generated overvoltage

The voltage in the DC link is increased when the motor acts as a generator. This occurs in following cases:

- The load drives the motor (at constant output frequency from the drive), that is the load generates energy.

- During deceleration (ramp-down), if the inertia moment is high, the friction is low, and the ramp-down time is too short for the energy to be dissipated as a loss in the drive, the motor, and the installation.

- Incorrect slip compensation setting (parameter 1-62 Slip Compensation) may cause higher DC-link voltage.

The control unit may attempt to correct the ramp if parameter 2-17 Over-voltage Control is enabled. The drive turns off to protect the transistors and the DC-link capacitors when a certain voltage level is reached.

##### Mains dropout

During a mains dropout, the drive keeps running until the DC-link voltage drops below the minimum stop level, which is typically 15% below the drive's lowest rated supply voltage. The mains voltage before the dropout and the motor load determines how long it takes for the drive to coast.

## 7.11.2 Motor Thermal Protection (ETR)

Danfoss uses ETR to protect the motor from being overheated. It is an electronic feature that simulates a bimetal relay based on internal measurements. The characteristic is shown in the Figure 84.

![](../_img/p0083-14.png){width=508px}

**Figure 84: Motor Thermal Protection Characteristic**

The X-axis shows the ratio between Imotor and Imotor nominal. The Y-axis shows the time in seconds before the ETR cuts off and trips the drive. The curves show the characteristic nominal speed at twice the nominal speed and at 0.2x the nominal speed.

<span id="page-84"></span>

It is clear that at lower speed, the ETR cuts off at lower heat due to less cooling of the motor. In that way, the motor is protected from being overheated even at low speed. The ETR feature calculates the motor temperature based on actual current and speed.

## 7.11.3 Thermistor Inputs

### 7.11.3.1 Overview of Thermistor Inputs

The thermistor cutout value is >3 kΩ.

Integrate a thermistor (PTC sensor) in the motor for winding protection.

Motor protection can be implemented using a range of techniques:

- PTC sensor in motor windings.

- Mechanical thermal switch (Klixon type).

- Electronic thermal relay (ETR).

![](../_img/p0084-10.png){width=684px}

**Figure 85: Trip due to High Motor Temperature**

### 7.11.3.2 Example with Digital Input and 10 V Power Supply

The drive trips when the motor temperature is too high.

Parameter setup:

- Set parameter 1-90 Motor Thermal Protection to [2] Thermistor Trip.

- Set parameter 1-93 Thermistor Source to [6] Digital Input 29.

<span id="page-85"></span>

![](../_img/p0085-01.png){width=684px}

**Figure 86: Digital Input/10 V Power Supply**

### 7.11.3.3 Example with Analog Input and 10 V Power Supply

The drive trips when the motor temperature is too high.

Parameter setup:

- Set parameter 1-90 Motor Thermal Protection to [2] Thermistor Trip.

- Set parameter 1-93 Thermistor Source to [1] Analog Input 53.

![](../_img/p0085-08.png){width=706px}

<span id="page-86"></span>

![](../_img/p0086-01.png){width=684px}

**Figure 87: Analog Input/10 V Power Supply**

**Table 38: Supply Voltage**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Input</strong></th><th><strong>Supply voltage [V]</strong></th><th><strong>Threshold cutout values [Ω]</strong></th></tr>
<tr><td>Digital</td><td>10</td><td>&lt;800⇒2.9 k</td></tr>
<tr><td>Analog</td><td>10</td><td>&lt;800⇒2.9 k</td></tr>
</table>
</div>

**NOTICE**

|Make sure that the selected supply voltage follows the specification of the used thermistor element.|
|---|

ETR is activated in parameter 1-90 Motor Thermal Protection.
