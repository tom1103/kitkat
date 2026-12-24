# 8 Special Conditions

## 8.1 Alternative Braking Methods

### 8.1.1 DC Injection Braking

If the 3-phase winding of the stator is fed with direct current, a stationary magnetic field, Φ, is set up in the stator bore. This magnetic field causes a voltage to be induced in the bars of the cage rotor as long as the rotor is in motion. Since the electrical resistance of the rotor cage is very low, even small induced voltages can create a high rotor current. This current produces a strong braking effect on the bars and hence on the motor. As the speed decreases, the frequency of the induced voltage decreases and with it the inductive impedance. The ohmic resistance of the rotor gradually becomes dominant and increases the braking effect as the speed comes down. Since the brake power generated decreases steeply just before standstill and finally ceases when there is no further movement, direct current injection braking is not suitable for holding a load at rest.

##### iC7, FC 102, 202, 301, and 302 series

Adding an overmodulated DC current to the AC current works as an eddy current brake. For iC7 drives, use parameter group 5.7.2 DC Injection. For VLT drives, use parameter 2-02 DC Braking Time ≠ 0 s).

IMPORTANT:

**For iC7 drives:**

On synchronous reluctance motors, the DC brake works only on FVC+, not VVC+.

### 8.1.2 AC Braking

When the motor acts as a brake, the DC-link voltage increases because energy is fed back to the DC link. The principle of the AC brake is to increase the magnetizing during the braking and thereby increase the thermal losses of the motor.

##### iC7

In applications where the operation of the motor is non-cyclic, AC braking is used to shorten the braking time. Excess energy is dissipated by increasing losses in the motor during braking. Performance depends on the motor type, offering the best performance with induction motors.

##### FC 102, FC 202, FC 301, and FC 302 series

The brake energy is distributed in the motor by changing the loss conditions in the motor. The AC brake function cannot be used in applications with high-cycling frequency since this overheats the motor. By using the factory settings and while below 2/3 of rated speed, up to 50% rated brake torque is available for braking. At rated speed, up to 25% of rated torque is available for braking. The AC brake function does not work at speeds below 1/3 of nominal motor speed.

### 8.1.3 Mechanical Holding Brake

A mechanical holding brake mounted directly on the motor shaft normally performs static braking. In some applications, such as permanent magnet synchronous motors (PMSM), the static holding torque is necessary because a de-energized PMSM provides little natural resistance to rotation. The holding brake is either controlled by a PLC or directly by a digital output from the drive (relay or solid state).

###### IMPORTANT:

When the holding brake is included in a safety chain, a drive cannot provide a safe control of a mechanical brake. Include a redundant circuitry for the brake control in the total installation.

<span id="page-59"></span>

### 8.1.4 DC Braking

A resistor brake is useful from maximum speed down to a certain frequency. Below this frequency, apply DC braking as required. DC braking is most effective when combined with dynamic braking.

![](_img/p0059-03.png){width=682px}

**Figure 31: Optimum Braking**

How to calculate the optimum DC brake cut-in frequency:

![](_img/p0059-06.png){width=173px}

f = frequency supplied to the motor

p = number of pole pairs

nn = motor speed

<span id="page-60"></span>
