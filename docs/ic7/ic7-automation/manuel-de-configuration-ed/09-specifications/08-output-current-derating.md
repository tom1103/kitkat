# 9.8 Output Current Derating

## 9.8.1 Derating the Output Current, 380–500 V AC

The output current must be derated in the following cases.

- When the ambient temperature is above 40 °C (104 °F).

- When the installation altitude is higher than 1000 m (3300 ft).

- For inverter modules, derating is required when the switching frequency is higher than 3 kHz.

NOTE: The default switching frequency for AFE modules is 4 kHz and it should not be changed.

NOTE: For the FE9 and FE10, the maximum switching frequency is 8 kHz.

![](../_img/p0175-11.png){width=682px}

*Figure 139: Output Current Derating vs. Ambient Temperature*

![](../_img/p0175-12.png){width=348px}

![](../_img/p0175-13.png){width=356px}

<span id="page-176"></span>

![](../_img/p0176-01.png){width=682px}

**Figure 140: Output Current Derating vs. Installation Altitude**

![](../_img/p0176-03.png){width=696px}

**Figure 141: Output Current Derating vs. Switching Frequency (INU)**

![](../_img/p0176-05.png){width=348px}

B Switching frequency

## 9.8.2 Derating the Output Current, 525–690 V AC

The output current must be derated in the following cases.

- When the ambient temperature is above 40 °C (104 °F).

- When the installation altitude is higher than 1000 m (3300 ft).

- For inverter modules, derating is required when the switching frequency is higher than 2 kHz.

NOTE:  The default switching frequency for AFE/GC modules is 3 kHz.

![](../_img/p0176-13.png){width=682px}

**Figure 142: Output Current Derating vs. Ambient Temperature, 525–690 V AC**

![](../_img/p0176-15.png){width=348px}

![](../_img/p0176-16.png){width=356px}

<span id="page-177"></span>

![](../_img/p0177-01.png){width=682px}

**Figure 143: Output Current Derating vs. Installation Altitude, 525–690 V AC**

A Allowed output current B Installation altitude, above sea level

![](../_img/p0177-04.png){width=682px}

**Figure 144: Output Current Derating vs. Switching Frequency (Inverter), 525–690 V AC**

A Allowed output current

B Switching frequency

## 9.8.3 Output dU/dt Filter Derating

With the enclosed drives AE10 and AE11, it is possible to use a dU/dt filter.

The nominal switching frequency with the dU/dt Filter:

- 500 V: 3 kHz (DPWM)

- 690 V: 2 kHz (DPWM)

The maximum switching frequency with the dU/dt Filter:

- 500 V: 10 kHz (DPWM)

- 690 V: 6 kHz (DPWM)

The dU/dt Filter can be used without derating up to 70 Hz. For output frequencies higher than 70 Hz, current must be derated according to the curve shown in <u>Figure 145. Above 120 Hz, a special high-speed filter is recommended.</u>

![](../_img/p0177-17.png){width=682px}

**Figure 145: Output Frequency Derating**

<span id="page-178"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Allowed current</td><td>B</td><td>Output frequency</td></tr>
</table>
</div>

Maximum motor cable length depends mainly on switching frequency, DC-link voltage, and motor cable setup. In nominal conditions, the maximum motor cable length is 150 m (492 ft). The motor cable length is based on the maximum number of cables for each frame. For example, the limits for a 590 A filter are based on 3 parallel cables, and for an 880 A filter on 4 parallel cables. The default motor cable operating capacitance is 0.75 nF/m. If another cable type is used, or the number of cables connected in parallel does not match the recommendations, the maximum motor cable length must be derated so that the maximum total motor cable capacitance is not exceeded.

Losses are higher in the low output frequency range (0–5 Hz). If drives are operating in this range, the maximum motor cable length (capacitance) must be derated 10%.

![](../_img/p0178-04.png){width=682px}

**Figure 146: Safe Operating Area of the dU/dt Filter OF7U1**

![](../_img/p0178-06.png){width=696px}

The safe operating curves for dU/dt filters are shown in Figure 146. The motor cable length is based on the default cabling of the matching drive. If there are multiple cables, the actual cable capacitance is the sum of each cable capacitance. It is assumed that the default cable type has a capacitance of 75 nF/100 m. If other cabling arrangement is used than the default, the maximum cable length must be derated so that the given total cable capacitance of safe operating curves are not exceeded.

## 9.8.4 Output Common-mode Filter Derating

With the enclosed drives AE10 and AE11, it is possible to use a common-mode filter. With the common-mode filter, the nominal switching frequency is 3 kHz DPWM. The maximum switching frequency is 6 kHz DPWM at 690 V and 10 kHz DPWM at 500 V. The common-mode filter can operate in the whole output frequency range of the drive.

The maximum motor cable length depends mainly on switching frequency, DC-link voltage, and motor cable setup. In nominal conditions, the maximum motor cable length is 150 m (492 ft). The motor cable length is based on the maximum number of cables for each frame. For example, the limits for a 590 A filter are based on 3 parallel cables, and for an 880 A filter on 4 parallel cables. The default motor cable operating capacitance is 0.75 nF/m. If another cable type is used, or the number of cables connected in parallel does not match the recommendations, the maximum motor cable length must be derated so that the maximum total motor cable capacitance is not exceeded.

Losses are higher in the low output frequency range (0–5 Hz). If drives are operating in this range, the maximum motor cable length (capacitance) must be derated 20%.

<span id="page-179"></span>

In an IT system, filter losses in a single-phase ground fault depend on the setup. All capacitances to ground should be minimized to minimize the fault current. The fault current increases the losses, and continuous operation during the ground fault cannot be guaranteed, especially if the filter is already in the limits without the fault. The filter has temperature protection against too high ground fault currents.
