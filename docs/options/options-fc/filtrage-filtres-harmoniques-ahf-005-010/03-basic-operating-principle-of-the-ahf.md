# 3 Basic Operating Principle of the AHF

## 3.1 Operating Principle

### 3.1.1 Overview of Operating Principle

The VLT® Advanced Harmonic Filter AHF 005/AHF 010 consists of a main inductor L0 and a 2-stage absorption circuit with the inductors L1 and L2, and the capacitors C1 and C2. The absorption circuit is specially tuned to eliminate harmonics starting with the 5th harmonic and is specific for the designed supply frequency. Therefore, the circuit for 50 Hz has different parameters than the circuit for 60 Hz.

![](_img/p0021-05.png){width=682px}

**Figure 8: Operating Principle**

AHFs are available in 2 variants for 2 performance levels:

- AHF 005 with 5% THDi.

- AHF 010 with 10% THDi.

Each of the 2 variants is available with the following voltages:

- 380–415 V, 50 Hz.

- 380–415 V, 60 Hz.

- 440–480 V, 60 Hz.

- 600 V, 60 Hz.

- 500–690 V, 50 Hz.

The AHF 010 offers a performance similar to 12-pulse rectifiers, and the AHF 005 offers a performance similar to 18-pulse rectifiers.

The filter performance in terms of THDi varies as a function of the load. At nominal load, the filter performance is better than 10% THDi for AHF 010 and 5% THDi for AHF 005.

At part load, the THDi has higher values. However, the absolute value of the harmonic current is lower at part loads, even if the THDi has a higher value. Therefore, the negative effect of the harmonics at part loads is lower than at full load.

##### Example of part load

An 18.5 kW (25 hp) drive is installed on a 400 V/50 Hz grid with a 34 A AHF 010 (type code AHFDA- 34-400-50-20-A).

The values in Table 5 are measured for different load currents, using a harmonic analyzer.

**Table 5: Example of Load Currents**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Iline RMS [A]</strong></th><th><strong>Basic current at 50 Hz I</strong><sup>(1)</sup> <strong>RMS [A]</strong></th><th><strong>THDi [%]</strong></th><th><strong>Total harmonic current Ih RMS [A]</strong></th></tr>
<tr><td>9.6</td><td>9.59</td><td>5.45</td><td>0.52</td></tr>
<tr><td>15.24</td><td>15.09</td><td>13.78</td><td>2.07</td></tr>
<tr><td>20.24</td><td>20.08</td><td>12.46</td><td>2.5</td></tr>
<tr><td>25.17</td><td>25</td><td>11.56</td><td>2.89</td></tr>
</table>
</div>

<span id="page-22"></span>

**Table 5: Example of Load Currents -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Iline RMS [A]</strong></th><th><strong>Basic current at 50 Hz I</strong><sup>(1)</sup> <strong>RMS [A]</strong></th><th><strong>THDi [%]</strong></th><th><strong>Total harmonic current Ih RMS [A]</strong></th></tr>
<tr><td>30.27</td><td>30.1</td><td>10.5</td><td>3.15</td></tr>
<tr><td>34.2</td><td>34.03</td><td>9.95</td><td>3.39</td></tr>
</table>
</div>

_1) The total harmonic current has been calculated. The THDi versus load plot is shown in Figure 9._

![](_img/p0022-04.png){width=682px}

**Figure 9: THDi Versus Load**

At part load, 15 A, the THDi is approximately 14% compared to 10% at the nominal load of 34 A. At the same time, the total harmonic current is only 2.07 A at 15 A line current against 3.39 A harmonic current at 3 A line current. Thus, THDi is only a relative indicator of the harmonic performance. The harmonic distortion of the voltage is less at part load than at nominal load.

##### Background distortion

Factors such as background distortion and grid unbalance can affect the performance of AHF filters. The specific figures are different from filter to filter, and <u>Figure 10 to Figure 13 show typical performance characteristics. For specific details, use a harmonic design tool</u> such as MCT 31 or Harmonic Calculation Software (HCS).

The design of the filters aims to achieve 10%, respectively, 5% THDi levels with a background distortion of THDv = 2%. Practical measurements on typical grid conditions in AC drive installations often show that the performance of the filter is slightly better with a 2% background distortion. However, the complexity of the grid conditions and the mix of specific harmonics does not provide a general rule about the performance on a distorted grid. <u>Figure 10 and Figure 11 show worst-case performance deterioration characteristics with</u> the background distortion.

![](_img/p0022-10.png){width=682px}

**Figure 10: AHF 005**

<span id="page-23"></span>

![](_img/p0023-01.png){width=682px}

**Figure 11: AHF 010**

Performance at 10% THDv has not been plotted. However, the filters have been tested and can operate at 10% THDv, but the filter performance can no longer be guaranteed.

The filter performance also deteriorates with the unbalance of the supply. Typical performance is shown in <u>Figure 12</u> and Figure 13.

![](_img/p0023-05.png){width=682px}

**Figure 13: AHF 010**

### 3.1.2 Power Factor

In no-load conditions (the drive is in stand-by), the drive current is negligible, and the main current drawn from the grid is the current through the capacitors in the harmonic filter. Therefore, the power factor is close 0, capacitive. The capacitive current is approximately 25% of the filter nominal current (depends on filter size, typical values of 20–25%). The power factor increases with the load. Because of the higher value of the main inductor L0 in the VLT® Advanced Harmonic Filter AHF 005, the power factor is slightly higher than in the VLT® Advanced Harmonic Filter AHF 010.

<u>Figure 14 and Figure 15 show typical values for the true power factor on AHF 010 and AHF 005.</u>

<span id="page-24"></span>

![](_img/p0024-01.png){width=682px}

**Figure 15: AHF 010**

### 3.1.3 Capacitive Currents

If the specific application requires a higher power factor at no-load and a reduction of the capacitive current in standby, use a capacitor disconnect. A contactor disconnects the capacitor at loads below 20%.

**NOTICE**

It is important to note that the capacitors must not be connected at full load or disconnected at no load.

It is important to consider the capacitive current in the design of applications where the harmonic filter is supplied by a generator. The capacitive current can cause overvoltage of the generator in no-load and low-load conditions. The overvoltage causes an increase of the voltage, which then may exceed the allowed voltage for the filter and the drive. Therefore, always use a capacitor disconnect in generator applications and consider the design carefully. For more information about capacitive currents, refer to 4.2.1.2 <u>Terminals for Capacitor Disconnect.</u>

Compared to multi-pulse rectifiers, passive harmonic filters (such as VLT® Advanced Harmonic Filter AHF 005/AHF 010) are more robust against background distortion and supply imbalance. However, the performance of passive filters is inferior to the performance of active filters in part load performance and power factor. For details about the performance positioning of the various harmonic mitigation solutions offered by Danfoss, consult the relevant harmonic mitigation manuals.

## 3.2 Energy Efficiency

For energy efficiency calculations see <u>9.1.1 Introduction to Energy Efficiency.</u>

<span id="page-25"></span>
