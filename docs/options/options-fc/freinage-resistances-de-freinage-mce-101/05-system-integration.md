# 5 System Integration

## 5.1 Brake Setup

The following sections use expressions and abbreviations related to the brake setup in Figure 26.

![](_img/p0029-04.png){width=682px}

**Figure 26: Brake Setup**

## 5.2 Calculation of Brake Resistor Resistance

To prevent the drive from cutting out for protection when the motor brakes, select resistor values based on the peak braking power and the DC-link voltage:

The brake resistor performance depends on the DC-link voltage (Udc). Udc is the voltage where the brake is activated. The brake function is settled depending on the mains supply.

**Table 8: DC-link Voltage, FC 102**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Size [V]</strong></th><th><strong>Brake active [V DC]</strong></th><th><strong>High-voltage warning [V DC]</strong></th><th><strong>Overvoltage alarm [V DC]</strong></th></tr>
<tr><td>3x200–240</td><td>390</td><td>405</td><td>410</td></tr>
<tr><td>3x380–480</td><td>778</td><td>810</td><td>820</td></tr>
<tr><td>3x525–600<sup>(1)(1)</sup></td><td>943</td><td>965</td><td>975</td></tr>
<tr><td>3x525–600<sup>(2)(2)</sup></td><td>1099</td><td>1109</td><td>1130</td></tr>
<tr><td>3x525–690</td><td>1099</td><td>1109</td><td>1130</td></tr>
</table>
</div>

_1) Enclosure sizes A, B, and C._

_2) Enclosure sizes D and E._

<span id="page-30"></span>

**Table 9: DC-link Voltage, FC 202**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Size [V]</strong></th><th><strong>Brake active [V DC]</strong></th><th><strong>High-voltage warning [V DC]</strong></th><th><strong>Overvoltage alarm [V DC]</strong></th></tr>
<tr><td>3x200–240</td><td>390</td><td>405</td><td>410</td></tr>
<tr><td>3x380–480</td><td>778</td><td>810</td><td>820</td></tr>
<tr><td>3x525–600<sup>(1)(1)</sup></td><td>943</td><td>965</td><td>975</td></tr>
<tr><td>3x525–600<sup>(2)(2)</sup></td><td>1099</td><td>1109</td><td>1130</td></tr>
<tr><td>3x525–690</td><td>1099</td><td>1109</td><td>1130</td></tr>
</table>
</div>

_1) Enclosure sizes A, B, and C._

_2) Enclosure sizes D and E._

**Table 10: DC-link Voltage, FC 301**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Size [V]</strong></th><th><strong>Brake active [V DC]</strong></th><th><strong>High-voltage warning [V DC]</strong></th><th><strong>Overvoltage alarm [V DC]</strong></th></tr>
<tr><td>3x200–240<sup>(1)(1)</sup></td><td>365</td><td>405</td><td>410</td></tr>
<tr><td>3x200–240<sup>(2)(2)</sup></td><td>390</td><td>405</td><td>410</td></tr>
<tr><td>3x380–480<sup>(1)</sup></td><td>728</td><td>810</td><td>820</td></tr>
<tr><td>3x380–480<sup>(2)</sup></td><td>778</td><td>810</td><td>820</td></tr>
</table>
</div>

_1) Enclosure size A._

_2) Enclosure sizes B and C._

**Table 11: DC-link Voltage, FC 302**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Size [V]</strong></th><th><strong>Brake active [V DC]</strong></th><th><strong>High-voltage warning [V DC]</strong></th><th><strong>Overvoltage alarm [V DC]</strong></th></tr>
<tr><td>3x200–240</td><td>390</td><td>405</td><td>410</td></tr>
<tr><td>3x380–500<sup>(1)(1)</sup></td><td>810</td><td>840</td><td>855</td></tr>
<tr><td>3x380–500<sup>(2)(2)</sup></td><td>810</td><td>828</td><td>855</td></tr>
<tr><td>3x525–600<sup>(1)</sup></td><td>943</td><td>965</td><td>975</td></tr>
<tr><td>3x525–600<sup>(2)</sup></td><td>1099</td><td>1109</td><td>1130</td></tr>
<tr><td>3x525–690</td><td>1099</td><td>1109</td><td>1130</td></tr>
</table>
</div>

_1) Enclosure sizes A, B, and C._

_2) Enclosure sizes D and E._

**Table 12: DC-link Voltage, FC 360**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Size [V]</strong></th><th><strong>Brake active [V DC]</strong></th><th><strong>High-voltage warning [V DC]</strong></th><th><strong>Overvoltage alarm [V DC]</strong></th></tr>
<tr><td>3x380–480, 0.37–22 kW</td><td>700–770<sup>(1)(1)</sup></td><td>800</td><td>800</td></tr>
<tr><td>3x380–480, 30–75 kW</td><td>–<sup>(2)(2)</sup></td><td>800</td><td>800</td></tr>
</table>
</div>

_1) Adjustable in parameter_ 2-14 Brake Voltage Reduce _._

_2) No built-in brake option._

**Table 13: DC-link Voltage, FCD 302**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Size [V]</strong></th><th><strong>Brake active [V DC]</strong></th><th><strong>High-voltage warning [V DC]</strong></th><th><strong>Overvoltage alarm [V DC]</strong></th></tr>
<tr><td>3x380–480</td><td>778</td><td>810</td><td>820</td></tr>
</table>
</div>

<span id="page-31"></span>

Use the brake resistance Rrec to ensure that the drive is able to brake at the highest braking torque Mbr(%), for example, 160%. The formula is written as:

ηmotor is typically at 0.90.

ηdrive is typically at 0.98.

When a higher brake resistor resistance is selected, 160%/150%/110% braking torque cannot be obtained, and there is a risk that the drive cuts out due to DC-link overvoltage for protection.

For braking at lower torque, for example, 80% torque, it is possible to install a brake resistor with lower power rating. Calculate size using the formula for calculating Rrec.

## 5.3 Calculation of Braking Power

When calculating the braking power, ensure that the brake resistor is scaled for the average power as well as the peak power.

- The average power is determined by the process period time, that is, the length of the braking time in relation to the process period time.

- The peak power is determined by the braking torque, which means that as braking progresses, the braking resistor must be able to dissipate the energy input.

<u>Figure 27 shows the relation between the average power and the peak power.</u>

![](_img/p0031-11.png){width=682px}

**Figure 27: Relation Between Average Power and Peak Power**

Tp Process period in s Tb Braking time in s

## 5.4 Calculation of the Brake Resistor Peak Power

Ppeak,mec is the peak power by which the motor brakes on the motor shaft. Calculate Ppeak,mec as follows:

Ppeak,mec = Pmotor x MBR(%) [W]

Ppeak is the braking power dissipated to the brake resistor when the motor brakes.

Ppeak is lower than Ppeak,mec since the power is reduced by the efficiencies of the motor and the drive.

Calculate Ppeak as follows:

Ppeak = Pmotor x MBR(%) x ηmotor x ηdrive[W]

When the brake resistor recommended by Danfoss is selected (Rrec) based on the tables in the chapter _Selection Guide_ , the brake resistor is certain to provide a braking torque of 160%/150%/110% on the motor shaft.

## 5.5 Calculation of the Brake Resistor Average Power

The length of the braking time in relation to the process period time determines the average power.

<span id="page-32"></span>

When the kinetic energy (Eb) transferred to the resistor in each braking sequence is known, calculate the average power of the brake resistor as follows:

TP is the process period time in s.

When the kinetic energy transferred to the resistor in each braking sequence is not known, calculate the average power based on the process period time and the braking time.

Calculate the duty cycle for the braking sequence as follows:

where

- Tp is the process period time in s

- Tb is the braking time in s

Danfoss offers brake resistors with a duty cycle of maximum 10% and 40%. If a 10% duty cycle is applied, the brake resistors are able to absorb Ppeak for 10% of the period. The remaining 90% of the period is used on dissipating excess heat.

Calculate the average power with a 10% duty cycle as follows:

Pavg = Ppeak x 10% [W]

Calculate the average power with a 40% duty cycle as follows:

Pavg = Ppeak x 40% [W]

The calculations apply to intermittent braking using a period time of 30 s.

**NOTICE**

RISK OF OVERHEATING

Exceeding the specified intermittent braking period may result in overheating of the brake resistor.

l Ensure that the intermittent braking period stays within the specified limits.

## 5.6 Braking of Inertia

When braking with high-inertia values on the motor shaft, base the brake resistor values on the inertia, Δω, Δt, see Figure 28.

![](_img/p0032-20.png){width=682px}

**Figure 28: High-inertia Braking**

The ramp-down time determines Δt.

The ramp-down time goes from the rated motor frequency to 0 Hz.

<span id="page-33"></span>

Ppeak can be calculated as:

![](_img/p0033-02.png){width=232px}

j is the motor shaft inertia.

<span id="page-34"></span>
