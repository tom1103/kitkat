# 5 Selection of Advanced Harmonic Filter

## 5.1 Overview of Selection of Advanced Harmonic Filter

This chapter helps to select the right filter size and contains calculation examples, electrical data, and order number for the filters.

## 5.2 Selecting the Correct AHF

### 5.2.1 Overview of Selecting the Correct AHF

For optimal performance, size the VLT® Advanced Harmonic Filter AHF 005/AHF 010 for the mains input current to the frequency converter. This current is the input current drawn based on the expected load of the frequency converter and not on the size of the frequency converter itself.

### 5.2.2 Calculation of Correct Filter Size

Calculate the mains input current of the drive (IFC, L). Use the nominal motor current (IM, N) and the displacement factor (Cos φ) of the motor for the calculation. Both values are normally printed on the nameplate of the motor. If the nominal motor voltage (UM, N) is unequal to the actual mains voltage (UL), correct the calculated current with the ratio between these voltages, see the following formula:

The selected VLT® Advanced Harmonic Filter AHF 005/AHF 010 must have a nominal current (IAHF, N) ≥ the calculated drive mains input current (IFC, L).

**NOTICE**

Do not oversize the AHF. The best harmonic performance is obtained at nominal filter load. Using an oversized filter most likely results in reduced THDi performance.

If connecting several drives to the same filter, size the AHF according to the sum of the calculated mains input currents.

**NOTICE**

If the AHF is sized for a specific load, and the motor is changed, recalculate the current to avoid overloading the AHF.

### 5.2.3 Calculation Example

**Table 6: Data for Calculation of Filter Size**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data</strong></th><th><strong>Value</strong></th></tr>
<tr><td>System mains voltage (UL)</td><td>380 V</td></tr>
<tr><td>Motor nameplate power (PM)</td><td>55 kW (75 hp)</td></tr>
<tr><td>Motor efficiency (ηM)</td><td>0.96</td></tr>
<tr><td>Drive efficiency (ηFC)</td><td>0.97</td></tr>
<tr><td>AHF efficiency (ηAHF) (worst-case estimate)</td><td>0.98</td></tr>
</table>
</div>

Maximum line current (RMS):

<span id="page-36"></span>

### 5.2.4 Voltage Boost

**NOTICE**

##### VOLTAGE BOOST

The voltage boost causes the voltage at the frequency converter terminals to be up to 5% higher than the voltage at the input of the filter when the capacitors are not disconnected. Consider this situation when designing the installation. Take special care in 690 V applications where the voltage tolerance of the frequency converter is reduced to +5%, unless a capacitor disconnect is used.

l For more information, see <u>4.2.1.2 Terminals for Capacitor Disconnect and Figure 25.</u>

## 5.3 Selection Tables

### 5.3.1 Selection Tables terminology

<u>Table 7</u> explains in detail the terminology used in <u>Table 8 to Table 12.</u>

**Table 7: Terminology Used in the Selection Tables**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terms</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Power rating</td><td>The power rating of the drive.<br>The power rating is not necessarily the type code power rating, but the actual operating power rating. Changing operation conditions between HO and NO, changes the drive operating conditions.<br>The selection of the VLT® Advanced Harmonic Filter AHF 005/AHF 010 must re-flect the actual operating conditions of the drive.</td></tr>
<tr><td>Input current</td><td>The maximum input current ratings of the drive in the specific mains supply voltage range.</td></tr>
<tr><td>Current rating</td><td>Filter current rating at nominal load. Current ratings are combined values when paralleling filters.</td></tr>
<tr><td>AHF 005</td><td>AHF version with a performance of 5% THDi or better at a system level with nominal load.</td></tr>
<tr><td>AHF 010</td><td>AHF version with a performance level of 10% THDi or better at a system level with nominal load.</td></tr>
<tr><td>Code number</td><td>AHF code number. The selected AHF must match the actual mains type.</td></tr>
<tr><td>Enclosure size, enclosure protection ratings, and fan concept:<br>• [Enclosure size] IP20-V3 if.<br>• [Enclosure size] IP20-V3 ef.</td><td>Confirming the fan concepts and reference to mechanical drawings as:<br>• [Enclosure size] IP20 AHF version 3 with internal fan with variable speed.<br>• [Enclosure size] IP20 AHF version 3 with external fan with variable speed.</td></tr>
<tr><td>IP20</td><td>Enclosure protection degree IP20. IP21/NEMA 1 upgrade kits are available for all IP20 filters as separate options.</td></tr>
</table>
</div>

<span id="page-37"></span>

**Table 8: Frequency Converters with Voltage Classes T4 and T5, Operating at 380–415 V, 50 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Drive values</strong></th><th colspan="5"><strong>AHF values</strong></th></tr>
<tr><td rowspan="2"><strong>Power rating [kW]</strong><sup>(1)(1)</sup></td><td rowspan="2"><strong>Input current 380–440 V [A]</strong></td><td rowspan="2"><strong>Current rating [A]</strong></td><td colspan="2"><strong>Code numbers</strong><sup>(2)(2)</sup></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>0.37</td><td>1.2</td><td rowspan="8">10</td><td rowspan="2">130B1229</td><td rowspan="2">130B1027</td><td rowspan="2">X1-V3 IP20 if</td><td rowspan="2">X1-V3 IP20 if</td></tr>
<tr><td>0.55</td><td>1.6</td></tr>
<tr><td>0.75</td><td>2.2</td><td rowspan="2">130B1229</td><td rowspan="2">130B1027</td><td rowspan="2">X1-V3 IP20 if</td><td rowspan="2">X1-V3 IP20 if</td></tr>
<tr><td>1.1</td><td>2.7</td></tr>
<tr><td>1.5</td><td>3.7</td><td rowspan="4">130B1229</td><td rowspan="4">130B1027</td><td rowspan="4">X1-V3 IP20 if</td><td rowspan="4">X1-V3 IP20 if</td></tr>
<tr><td>2.2</td><td>5.0</td></tr>
<tr><td>3.0</td><td>6.5</td></tr>
<tr><td>4.0</td><td>9.0</td></tr>
<tr><td>5.5</td><td>11.7</td><td rowspan="2">14</td><td rowspan="2">130B1231</td><td rowspan="2">130B1058</td><td rowspan="2">X1-V3 IP20 ef</td><td rowspan="2">X1-V3 IP20 ef</td></tr>
<tr><td>7.5</td><td>14.4</td></tr>
<tr><td>11</td><td>22</td><td>22</td><td>130B1232</td><td>130B1059</td><td>X2-V3 IP20 ef</td><td>X2-V3 IP20 if</td></tr>
<tr><td>15</td><td>29</td><td>29</td><td>130B1233</td><td>130B1089</td><td>X2-V3 IP20 ef</td><td>X2-V3 IP20 if</td></tr>
<tr><td>18.5</td><td>34</td><td>34</td><td>130B1238</td><td>130B1094</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>22</td><td>40</td><td>40</td><td>130B1239</td><td>130B1111</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>30</td><td>55</td><td>55</td><td>130B1240</td><td>130B1176</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>37</td><td>66</td><td>66</td><td>130B1241</td><td>130B1180</td><td>X4-V3 IP20 if</td><td>X4-V3 IP20 if</td></tr>
<tr><td>45</td><td>82</td><td>82</td><td>130B1247</td><td>130B1201</td><td>X4-V3 IP20 ef</td><td>X4-V3 IP20 ef</td></tr>
<tr><td>55</td><td>96</td><td>96</td><td>130B1248</td><td>130B1204</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
<tr><td>75</td><td>133</td><td>133</td><td>130B1249</td><td>130B1207</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
<tr><td>90</td><td>171</td><td>171</td><td>130B1250</td><td>130B1213</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 if</td></tr>
<tr><td>110</td><td>204</td><td>204</td><td>130B1251</td><td>130B1214</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 if</td></tr>
<tr><td>132</td><td>251</td><td>251</td><td>130B1258</td><td>130B1215</td><td>X7-V3 IP20 if</td><td>X7-V3 IP20 if</td></tr>
<tr><td>160</td><td>304</td><td>304</td><td>130B1259</td><td>130B1216</td><td>X7-V3 IP20 if</td><td>X7-V3 IP20 if</td></tr>
<tr><td>–</td><td>–</td><td>325</td><td>130B3152<sup>(3)(3)</sup></td><td>130B3136<sup>(3)</sup></td><td>X8-V3 IP20 if</td><td>X7-V3 IP20 if</td></tr>
<tr><td>200</td><td>381</td><td>381</td><td>130B1260</td><td>130B1217</td><td>X8-V3 IP20 ef</td><td>X7-V3 IP20 if</td></tr>
<tr><td>250</td><td>463</td><td>480</td><td>130B1261</td><td>130B1228</td><td>X8-V3 IP20 ef</td><td>X8-V3 IP20 ef</td></tr>
<tr><td>315</td><td>590</td><td>608</td><td>2 x 130B1259</td><td>2 x 130B1216</td><td rowspan="7" colspan="2">See individual filters</td></tr>
<tr><td>355</td><td>647</td><td>650</td><td>2 x 130B3152</td><td>2 x 130B3136</td></tr>
<tr><td>400</td><td>684</td><td>685</td><td>130B1259 + 130B1260</td><td>130B1216 + 130B1217</td></tr>
<tr><td>450</td><td>779</td><td>762</td><td>2 x 130B1260</td><td>2 x 130B1217</td></tr>
<tr><td>500</td><td>857</td><td>861</td><td>130B1260 + 130B1261</td><td>130B1217 + 130B1228</td></tr>
<tr><td>560</td><td>964</td><td>960</td><td>2 x 130B1261</td><td>2 x 130B1228</td></tr>
<tr><td>630</td><td>1090</td><td>1140</td><td>3 x 130B1260</td><td>3 x 130B1217</td></tr>
</table>
</div>

<span id="page-38"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Drive values</strong></th><th colspan="5"><strong>AHF values</strong></th></tr>
<tr><td rowspan="2"><strong>Power rating [kW]</strong><sup>(1)(1)</sup></td><td rowspan="2"><strong>Input current 380–440 V [A]</strong></td><td rowspan="2"><strong>Current rating [A]</strong></td><td colspan="2"><strong>Code numbers</strong><sup>(2)(2)</sup></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>710</td><td>1227</td><td>1240</td><td>2 x 130B1260 + 130B1261</td><td>2 x 130B1217 + 130B1228</td><td rowspan="3" colspan="2"></td></tr>
<tr><td>800</td><td>1422</td><td>1440</td><td>3 x 130B1261</td><td>3 x 130B1228</td></tr>
<tr><td>1000</td><td>1675</td><td>1720</td><td>2 x 130B1260 + 2 x 130B1261</td><td>2 x 130B1217 + 2 x 130B1228</td></tr>
</table>
</div>

_1) The power rating in the selection table is the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

_2) The fan control system allows extended input voltage range as 200–415 V. The AHFs for 380–415 V/50 Hz mains operation can be operated with 200–240 V mains supply._

_3) Filters are used as paralleling for 355 kW drive._

**Table 9: Frequency Converters with Voltage Classes T4 and T5, Operating at 380–415 V, 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Drive values</strong></th><th colspan="5"><strong>AHF values</strong></th></tr>
<tr><td rowspan="2"><strong>Power rating [kW]</strong><sup>(1)(1)</sup></td><td rowspan="2"><strong>Input current 380-440V [A]</strong></td><td rowspan="2"><strong>Current rating [A]</strong></td><td colspan="2"><strong>Code numbers</strong><sup>(2)(2)</sup></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>0.37</td><td>1.2</td><td rowspan="8">10</td><td rowspan="8">130B2857</td><td rowspan="8">130B2262</td><td rowspan="8">X1-V3 IP20 if</td><td rowspan="8">X1-V3 IP20 if</td></tr>
<tr><td>0.55</td><td>1.6</td></tr>
<tr><td>0.75</td><td>2.2</td></tr>
<tr><td>1.1</td><td>2.7</td></tr>
<tr><td>1.5</td><td>3.7</td></tr>
<tr><td>2.2</td><td>5.0</td></tr>
<tr><td>3.0</td><td>6.5</td></tr>
<tr><td>4.0</td><td>9.0</td></tr>
<tr><td>5.5</td><td>11.7</td><td rowspan="2">14</td><td rowspan="2">130B2858</td><td rowspan="2">130B2265</td><td rowspan="2">X1-V3 IP20 ef</td><td rowspan="2">X1-V3 IP20 ef</td></tr>
<tr><td>7.5</td><td>14.4</td></tr>
<tr><td>11</td><td>22</td><td>22</td><td>130B2859</td><td>130B2268</td><td>X2-V3 IP20 ef</td><td>X2-V3 IP20 if</td></tr>
<tr><td>15</td><td>29</td><td>29</td><td>130B2860</td><td>130B2294</td><td>X2-V3 IP20 ef</td><td>X2-V3 IP20 if</td></tr>
<tr><td>18.5</td><td>34</td><td>34</td><td>130B2861</td><td>130B2297</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>22</td><td>40</td><td>40</td><td>130B2862</td><td>130B2303</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>30</td><td>55</td><td>55</td><td>130B2863</td><td>130B2445</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>37</td><td>66</td><td>66</td><td>130B2864</td><td>130B2459</td><td>X4-V3 IP20 if</td><td>X4-V3 IP20 if</td></tr>
<tr><td>45</td><td>82</td><td>82</td><td>130B2865</td><td>130B2488</td><td>X4-V3 IP20 ef</td><td>X4-V3 IP20 ef</td></tr>
<tr><td>55</td><td>96</td><td>96</td><td>130B2866</td><td>130B2489</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
<tr><td>75</td><td>133</td><td>133</td><td>130B2867</td><td>130B2498</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
<tr><td>90</td><td>171</td><td>171</td><td>130B2868</td><td>130B2499</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 if</td></tr>
<tr><td>110</td><td>204</td><td>204</td><td>130B2869</td><td>130B2500</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 if</td></tr>
<tr><td>132</td><td>251</td><td>251</td><td>130B2870</td><td>130B2700</td><td>X7-V3 IP20 if</td><td>X7-V3 IP20 if</td></tr>
</table>
</div>

![](_img/p0038-08.png){width=701px}

<span id="page-39"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Drive values</strong></th><th colspan="5"><strong>AHF values</strong></th></tr>
<tr><td rowspan="2"><strong>Power rating [kW]</strong><sup>(1)(1)</sup></td><td rowspan="2"><strong>Input current 380-440V [A]</strong></td><td rowspan="2"><strong>Current rating [A]</strong></td><td colspan="2"><strong>Code numbers</strong><sup>(2)(2)</sup></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>160</td><td>304</td><td>304</td><td>130B2871</td><td>130B2819</td><td>X8-V3 IP20 if</td><td>X7-V3 IP20 if</td></tr>
<tr><td>–</td><td>–</td><td>325</td><td>130B3156<sup>(3)(3)</sup></td><td>130B3154<sup>(3)</sup></td><td>X8-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>200</td><td>381</td><td>381</td><td>130B2872</td><td>130B2855</td><td>X8-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>250</td><td>463</td><td>480</td><td>130B2873</td><td>130B2856</td><td>X8-V3 IP20 ef</td><td>X8-V3 IP20 ef</td></tr>
<tr><td>315</td><td>590</td><td>608</td><td>2 x 130B2871</td><td>2 x 130B2819</td><td rowspan="10" colspan="2">See individual filters</td></tr>
<tr><td>355</td><td>647</td><td>650</td><td>2 x 130B3156</td><td>2 x 130B3154</td></tr>
<tr><td>400</td><td>684</td><td>685</td><td>130B2871 + 130B2872</td><td>130B2819 + 130B2855</td></tr>
<tr><td>450</td><td>779</td><td>762</td><td>2 x 130B2872</td><td>2 x 130B2855</td></tr>
<tr><td>500</td><td>857</td><td>861</td><td>130B2872 + 130B2873</td><td>130B2855 + 130B2856</td></tr>
<tr><td>560</td><td>964</td><td>960</td><td>2 x 130B2873</td><td>2 x 130B2856</td></tr>
<tr><td>630</td><td>1090</td><td>1140</td><td>3 x 130B2872</td><td>3 x 130B2855</td></tr>
<tr><td>710</td><td>1227</td><td>1240</td><td>2 x 130B2872 + 130B2873</td><td>2 x 130B2855 + 130B2856</td></tr>
<tr><td>800</td><td>1422</td><td>1440</td><td>3 x 130B2873</td><td>3 x 130B2856</td></tr>
<tr><td>1000</td><td>1675</td><td>1720</td><td>2 x 130B2872 + 2 x 130B2873</td><td>2 x 130B2855 + 2 x 130B2856</td></tr>
</table>
</div>

_1) The power ratings in selection table are the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

_2) The fan control system allows extended input voltage range as 200–415 V. The AHFs for 380–415 V/60 Hz mains operation can be operated with 200–240 V mains supply._

_3) Filters are used as paralleling for 355 kW drive._

**Table 10: Frequency Converters with Voltage Classes T4 and T5, Operating at 440–480 V, 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Drive values</strong></th><th colspan="6"><strong>AHF values</strong></th></tr>
<tr><td colspan="2"><strong>Power rating</strong></td><td><strong>Input current 441-500V</strong></td><td colspan="2"><strong>Current rating [A]</strong></td><td colspan="2"><strong>Code numbers</strong></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>[kW]</strong><sup>(1)(1)</sup></td><td><strong>[HP]</strong> <sup>(2)(2)</sup></td><td><strong>[A]</strong></td><td><strong>AHF 005</strong></td><td><strong>AHF 010</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>0.37</td><td>0.50</td><td>1.0</td><td rowspan="8">10</td><td rowspan="8">10</td><td rowspan="8">130B1752</td><td rowspan="8">130B1482</td><td rowspan="8">X1-V3 IP20 if</td><td rowspan="8">X1-V3 IP20 if</td></tr>
<tr><td>0.55</td><td>0.75</td><td>1.4</td></tr>
<tr><td>0.75</td><td>1.0</td><td>1.9</td></tr>
<tr><td>1.1</td><td>1.5</td><td>2.7</td></tr>
<tr><td>1.5</td><td>2.0</td><td>3.1</td></tr>
<tr><td>2.2</td><td>3.0</td><td>4.3</td></tr>
<tr><td>3.0</td><td>4.0</td><td>5.7</td></tr>
<tr><td>4.0</td><td>5.5</td><td>7.4</td></tr>
</table>
</div>

<span id="page-40"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Drive values</strong></th><th colspan="6"><strong>AHF values</strong></th></tr>
<tr><td colspan="2"><strong>Power rating</strong></td><td><strong>Input current 441-500V</strong></td><td colspan="2"><strong>Current rating [A]</strong></td><td colspan="2"><strong>Code numbers</strong></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>[kW]</strong><sup>(1)(1)</sup></td><td><strong>[HP]</strong> <sup>(2)(2)</sup></td><td><strong>[A]</strong></td><td><strong>AHF 005</strong></td><td><strong>AHF 010</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>5.5</td><td>7.5</td><td>9.9</td><td rowspan="2">14</td><td rowspan="2">14</td><td rowspan="2">130B1753</td><td rowspan="2">130B1483</td><td rowspan="2">X1-V3 IP20 ef</td><td rowspan="2">X1-V3 IP20 ef</td></tr>
<tr><td>7.5</td><td>10</td><td>13</td></tr>
<tr><td>11</td><td>15</td><td>19</td><td>19</td><td>19</td><td>130B1754</td><td>130B1484</td><td>X2-V3 IP20 ef</td><td>X2-V3 IP20 if</td></tr>
<tr><td>15</td><td>20</td><td>25</td><td>25</td><td>25</td><td>130B1755</td><td>130B1485</td><td>X2-V3 IP20 ef</td><td>X2-V3 IP20 if</td></tr>
<tr><td>18.5</td><td>25</td><td>31</td><td>31</td><td>31</td><td>130B1756</td><td>130B1486</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>22</td><td>30</td><td>36</td><td>36</td><td>36</td><td>130B1757</td><td>130B1487</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>30</td><td>40</td><td>47</td><td>48</td><td>48</td><td>130B1758</td><td>130B1488</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>37</td><td>50</td><td>59</td><td>60</td><td>60</td><td>130B1759</td><td>130B1491</td><td>X4-V3 IP20 if</td><td>X4-V3 IP20 if</td></tr>
<tr><td>45</td><td>60</td><td>73</td><td>73</td><td>73</td><td>130B1760</td><td>130B1492</td><td>X4-V3 IP20 ef</td><td>X4-V3 IP20 ef</td></tr>
<tr><td>55</td><td>75</td><td>95</td><td>95</td><td>95</td><td>130B1761</td><td>130B1493</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
<tr><td>75</td><td>100</td><td>118</td><td>118</td><td>118</td><td>130B1762</td><td>130B1494</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
<tr><td>90</td><td>125</td><td>154</td><td>154</td><td>154</td><td>130B1763</td><td>130B1495</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 if</td></tr>
<tr><td>110</td><td>150</td><td>183</td><td>183</td><td>183</td><td>130B1764</td><td>130B1496</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 if</td></tr>
<tr><td>132</td><td>200</td><td>231</td><td>231</td><td>231</td><td>130B1765</td><td>130B1497</td><td>X7-V3 IP20 if</td><td>X7-V3 IP20 if</td></tr>
<tr><td>160</td><td>250</td><td>291</td><td>291</td><td>291</td><td>130B1766</td><td>130B1498</td><td>X8-V3 IP20 if</td><td>X7-V3 IP20 if</td></tr>
<tr><td>200</td><td>300</td><td>348</td><td>355</td><td>355</td><td>130B1768</td><td>130B1499</td><td>X8-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>–</td><td>–</td><td>–</td><td>380</td><td>380</td><td>130B3167<sup>(3)(3)</sup></td><td>130B3165<sup>(3)</sup></td><td>X8-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>250</td><td>350</td><td>427</td><td>436</td><td>436</td><td>130B1769</td><td>130B1751</td><td>X8-V3 IP20 ef</td><td>X8-V3 IP20 ef</td></tr>
</table>
</div>

<span id="page-41"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Drive values</strong></th><th colspan="6"><strong>AHF values</strong></th></tr>
<tr><td colspan="2"><strong>Power rating</strong></td><td><strong>Input current 441-500V</strong></td><td colspan="2"><strong>Current rating [A]</strong></td><td colspan="2"><strong>Code numbers</strong></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>[kW]</strong><sup>(1)(1)</sup></td><td><strong>[HP]</strong> <sup>(2)(2)</sup></td><td><strong>[A]</strong></td><td><strong>AHF 005</strong></td><td><strong>AHF 010</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>315</td><td>450</td><td>531</td><td>522</td><td>522</td><td>130B1765 + 130B1766</td><td>130B1497 + 130B1498</td><td rowspan="10" colspan="2">See individual filters</td></tr>
<tr><td>355</td><td>500</td><td>580</td><td>582</td><td>582</td><td>2 x 130B1766</td><td>2 x 130B1498</td></tr>
<tr><td>400</td><td>550</td><td>667</td><td>671</td><td>671</td><td>130B1766 + 130B3167</td><td>130B1498 + 130B3165</td></tr>
<tr><td>450</td><td>600</td><td>771</td><td>710</td><td>710</td><td>2 x 130B1768</td><td>2 x 130B1499</td></tr>
<tr><td>500</td><td>650</td><td>759</td><td>760</td><td>760</td><td>2 x 130B3167</td><td>2 x 130B3165</td></tr>
<tr><td>560</td><td>750</td><td>867</td><td>872</td><td>872</td><td>2 x 130B1769</td><td>2 x 130B1751</td></tr>
<tr><td>630</td><td>900</td><td>1022</td><td>1065</td><td>1065</td><td>3 x 130B1768</td><td>3 x 130B1499</td></tr>
<tr><td>710</td><td>1000</td><td>1129</td><td>1140</td><td>1140</td><td>3 x 130B3167</td><td>3 x 130B3165</td></tr>
<tr><td>800</td><td>1200</td><td>1344</td><td>1308</td><td>1308</td><td>3 x 130B1769</td><td>3 x 130B1751</td></tr>
<tr><td>1000</td><td>1350</td><td>1490</td><td>1582</td><td>1582</td><td>2 x 130B1768<br>+ 2 x 130B1769</td><td>2 x 130B1499<br>+ 2 x 130B1751</td></tr>
</table>
</div>

_1) The power ratings in selection table are the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

_2) Typical HP shaft output at 460 V._

_3) Filters are used as paralleling for 500 kW and 710 kW._

**Table 11: Frequency Converters with Voltage Classes T6 and T7, Operating at 600 V, 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Drive values</strong></th><th colspan="6"><strong>AHF values</strong></th></tr>
<tr><td colspan="3"><strong>Power rating</strong></td><td colspan="2"><strong>Input current [A]</strong></td><td colspan="2"><strong>Current rating at</strong><br><strong>600 V</strong></td><td colspan="2"><strong>Code numbers</strong></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>[kW]</strong> <sup>(1)(1)</sup></td><td><strong>T6 [HP]</strong><sup>(2)(2)</sup></td><td><strong>T7 [HP]</strong> <sup>(2)</sup></td><td><strong>T6 551– 600 V</strong></td><td><strong>T7 551– 600 V</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>11</td><td>15</td><td>10</td><td>16</td><td>15</td><td>15</td><td>15</td><td>130B5246</td><td>130B5212</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>15</td><td>20</td><td>15</td><td>20</td><td>19,5</td><td>20</td><td>20</td><td>130B5247</td><td>130B5213</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
</table>
</div>

<span id="page-42"></span>

**Table 11: Frequency Converters with Voltage Classes T6 and T7, Operating at 600 V, 60 Hz -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Drive values</strong></th><th colspan="6"><strong>AHF values</strong></th></tr>
<tr><td colspan="3"><strong>Power rating</strong></td><td colspan="2"><strong>Input current [A]</strong></td><td colspan="2"><strong>Current rating at</strong><br><strong>600 V</strong></td><td colspan="2"><strong>Code numbers</strong></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>[kW]</strong> <sup>(1)(1)</sup></td><td><strong>T6 [HP]</strong><sup>(2)(2)</sup></td><td><strong>T7 [HP]</strong> <sup>(2)</sup></td><td><strong>T6 551– 600 V</strong></td><td><strong>T7 551– 600 V</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>18,5</td><td>25</td><td>20</td><td>24</td><td>24</td><td>24</td><td>24</td><td>130B5248</td><td>130B5214</td><td>X3-V3 IP20 ef</td><td>X3-V3 IP20 ef</td></tr>
<tr><td>22</td><td>30</td><td>25</td><td>31</td><td>29</td><td>29</td><td>29</td><td>130B5249</td><td>130B5215</td><td>X4-V3 IP20 ef</td><td>X4-V3 IP20 ef</td></tr>
<tr><td>30</td><td>40</td><td>30</td><td>37</td><td>36</td><td>36</td><td>36</td><td>130B5250</td><td>130B5216</td><td>X4-V3 IP20 ef</td><td>X4-V3 IP20 ef</td></tr>
<tr><td>37</td><td>50</td><td>40</td><td>47</td><td>49</td><td>50</td><td>50</td><td>130B5251</td><td>130B5217</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
<tr><td>45</td><td>60</td><td>50</td><td>56</td><td>59</td><td>58</td><td>58</td><td>130B5252</td><td>130B5218</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
<tr><td>55</td><td>75</td><td>60</td><td>75</td><td>74</td><td>77</td><td>77</td><td>130B5253</td><td>130B5219</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 ef</td></tr>
<tr><td>75</td><td>100</td><td>75</td><td>91</td><td>85</td><td>87</td><td>87</td><td>130B5254</td><td>130B5220</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 ef</td></tr>
<tr><td>90</td><td>125</td><td>100</td><td>119</td><td>106</td><td>109</td><td>109</td><td>130B5255</td><td>130B5221</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 ef</td></tr>
<tr><td>110</td><td>–</td><td>125</td><td>–</td><td>124</td><td>128</td><td>128</td><td>130B5256</td><td>130B5222</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 ef</td></tr>
<tr><td>132</td><td>–</td><td>150</td><td>–</td><td>151</td><td>155</td><td>155</td><td>130B5257</td><td>130B5223</td><td>X7-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>160</td><td>–</td><td>200</td><td>–</td><td>189</td><td>197</td><td>197</td><td>130B5258</td><td>130B5224</td><td>X7-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>200</td><td>–</td><td>250</td><td>–</td><td>234</td><td>240</td><td>240</td><td>130B5259</td><td>130B5225</td><td>X8-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>250</td><td>–</td><td>300</td><td>–</td><td>286</td><td>296</td><td>296</td><td>130B5260</td><td>130B5226</td><td>X8-V3 IP20 ef</td><td>X8-V3 IP20 ef</td></tr>
<tr><td>315</td><td>–</td><td>350</td><td>–</td><td>339</td><td>394</td><td>366</td><td>2 x 130B5258</td><td>130B5227</td><td rowspan="3"></td><td>X8-V3 IP20 ef</td></tr>
<tr><td>355</td><td>–</td><td>400</td><td>–</td><td>366</td><td>394</td><td>366</td><td>2 x 130B5258</td><td>130B5227</td><td>X8-V3 IP20 ef</td></tr>
<tr><td>400</td><td>–</td><td>400</td><td>–</td><td>395</td><td>394</td><td>395</td><td>2 x 130B5258</td><td>130B5228</td><td>X8-V3 IP20 ef</td></tr>
</table>
</div>

<span id="page-43"></span>

**Table 11: Frequency Converters with Voltage Classes T6 and T7, Operating at 600 V, 60 Hz -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Drive values</strong></th><th colspan="6"><strong>AHF values</strong></th></tr>
<tr><td colspan="3"><strong>Power rating</strong></td><td colspan="2"><strong>Input current [A]</strong></td><td colspan="2"><strong>Current rating at</strong><br><strong>600 V</strong></td><td colspan="2"><strong>Code numbers</strong></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>[kW]</strong> <sup>(1)(1)</sup></td><td><strong>T6 [HP]</strong><sup>(2)(2)</sup></td><td><strong>T7 [HP]</strong> <sup>(2)</sup></td><td><strong>T6 551– 600 V</strong></td><td><strong>T7 551– 600 V</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>500</td><td>–</td><td>500</td><td>–</td><td>482</td><td>480</td><td>480</td><td>2 x 130B5259</td><td>2 x 130B5225</td><td rowspan="7" colspan="2">See individual filters</td></tr>
<tr><td>560</td><td>–</td><td>550</td><td>–</td><td>549</td><td>592</td><td>592</td><td>2 x 130B5260</td><td>2 x 130B5226</td></tr>
<tr><td>630</td><td>–</td><td>650</td><td>–</td><td>613</td><td>720</td><td>732</td><td>3 x 130B5259</td><td>2 x 130B5227</td></tr>
<tr><td>710</td><td>–</td><td>750</td><td>–</td><td>711</td><td>720</td><td>732</td><td>3 x 130B5259</td><td>2 x 130B5227</td></tr>
<tr><td>800</td><td>–</td><td>950</td><td>–</td><td>828</td><td>888</td><td>888</td><td>3 x 130B5260</td><td>3 x 139B5226</td></tr>
<tr><td>900</td><td>–</td><td>1050</td><td>–</td><td>920</td><td>960</td><td>960</td><td>4 x 130B5259</td><td>3 x 130B5227</td></tr>
<tr><td>1000</td><td>–</td><td>1150</td><td>–</td><td>1032</td><td>1184</td><td>1098</td><td>4 x 130B5260</td><td>3 x 130B5227</td></tr>
</table>
</div>

_1) The power ratings in selection table are the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

_2) Typical HP shaft output at 575 V._

NOTE: In 690 V applications, only filters of identical size shall be configured in parallel.

**Table 12: Frequency Converters with Voltage Classes T6 and T7, Operating at 500–690 V, 50 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Drive values</strong></th><th colspan="6"><strong>AHF values</strong></th></tr>
<tr><td><strong>Power rating</strong></td><td colspan="3"><strong>Input current [A]</strong></td><td colspan="2"><strong>Current rating at 690 V</strong></td><td colspan="2"><strong>Code numbers</strong></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>[kW]</strong><sup>(1)(1)</sup></td><td><strong>T6 525– 550 V</strong></td><td><strong>T7 525– 550 V</strong></td><td><strong>T7 690 V</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>11</td><td>17.2</td><td>15.0</td><td>14.5</td><td>15</td><td>15</td><td>130B5088</td><td>130B5280</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>15</td><td>20.9</td><td>19.5</td><td>19.5</td><td>20</td><td>20</td><td>130B5089</td><td>130B5281</td><td>X3-V3 IP20 if</td><td>X3-V3 IP20 if</td></tr>
<tr><td>18.5</td><td>25.4</td><td>24</td><td>24</td><td>24</td><td>24</td><td>130B5090</td><td>130B5282</td><td>X3-V3 IP20 ef</td><td>X3-V3 IP20 ef</td></tr>
<tr><td>22</td><td>32.7</td><td>29</td><td>29</td><td>29</td><td>29</td><td>130B5092</td><td>130B5283</td><td>X4-V3 IP20 ef</td><td>X4-V3 IP20 ef</td></tr>
<tr><td>30</td><td>39</td><td>36</td><td>36</td><td>36</td><td>36</td><td>130B5125</td><td>130B5284</td><td>X4-V3 IP20 ef</td><td>X4-V3 IP20 ef</td></tr>
<tr><td>37</td><td>49</td><td>49</td><td>48</td><td>50</td><td>50</td><td>130B5144</td><td>130B5285</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
</table>
</div>

![](_img/p0043-08.png){width=720px}

<span id="page-44"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Drive values</strong></th><th colspan="6"><strong>AHF values</strong></th></tr>
<tr><td><strong>Power rating</strong></td><td colspan="3"><strong>Input current [A]</strong></td><td colspan="2"><strong>Current rating at 690 V</strong></td><td colspan="2"><strong>Code numbers</strong></td><td colspan="2"><strong>Enclosure type</strong></td></tr>
<tr><td><strong>[kW]</strong><sup>(1)(1)</sup></td><td><strong>T6 525– 550 V</strong></td><td><strong>T7 525– 550 V</strong></td><td><strong>T7 690 V</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td><td><strong>AHF 005 IP20</strong></td><td><strong>AHF 010 IP20</strong></td></tr>
<tr><td>45</td><td>59</td><td>59</td><td>58</td><td>58</td><td>58</td><td>130B5168</td><td>130B5286</td><td>X5-V3 IP20 ef</td><td>X5-V3 IP20 ef</td></tr>
<tr><td>55</td><td>78.9</td><td>77</td><td>77</td><td>77</td><td>77</td><td>130B5169</td><td>130B5287</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 ef</td></tr>
<tr><td>75</td><td>95.3</td><td>89</td><td>87</td><td>87</td><td>87</td><td>130B5170</td><td>130B5288</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 ef</td></tr>
<tr><td>90</td><td>124.3</td><td>110</td><td>109</td><td>109</td><td>109</td><td>130B5172</td><td>130B5289</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 ef</td></tr>
<tr><td>110</td><td>–</td><td>130</td><td>128</td><td>128</td><td>128</td><td>130B5195</td><td>130B5290</td><td>X6-V3 IP20 ef</td><td>X6-V3 IP20 ef</td></tr>
<tr><td>132</td><td>–</td><td>158</td><td>155</td><td>155</td><td>155</td><td>130B5196</td><td>130B5291</td><td>X7-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>160</td><td>–</td><td>198</td><td>197</td><td>197</td><td>197</td><td>130B5197</td><td>130B5292</td><td>X7-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>200</td><td>–</td><td>245</td><td>240</td><td>240</td><td>240</td><td>130B5198</td><td>130B5293</td><td>X8-V3 IP20 ef</td><td>X7-V3 IP20 ef</td></tr>
<tr><td>250</td><td>–</td><td>299</td><td>296</td><td>296</td><td>296</td><td>130B5199</td><td>130B5294</td><td>X8-V3 IP20 ef</td><td>X8-V3 IP20 ef</td></tr>
<tr><td>315</td><td>–</td><td>355</td><td>352</td><td>394</td><td>366</td><td>2 x 130B5197</td><td>130B5295</td><td rowspan="2"></td><td>X8-V3 IP20 ef</td></tr>
<tr><td>355</td><td>–</td><td>381</td><td>366</td><td>394</td><td>395</td><td>2 x 130B5197</td><td>130B5296</td><td>X8-V3 IP20 ef</td></tr>
<tr><td>400</td><td>–</td><td>413</td><td>400</td><td>480</td><td>480</td><td>2 x 130B5098</td><td>2x 130B5293</td><td rowspan="7" colspan="2">See individual filters</td></tr>
<tr><td>500</td><td>–</td><td>504</td><td>482</td><td>592</td><td>592</td><td>2 x 130B5199</td><td>2 x 130B5294</td></tr>
<tr><td>560</td><td>–</td><td>574</td><td>549</td><td>592</td><td>592</td><td>2 x 130B5199</td><td>2 x 130B5294</td></tr>
<tr><td>630</td><td>–</td><td>642</td><td>613</td><td>720</td><td>732</td><td>3 x 130B5198</td><td>2 x 130B5295</td></tr>
<tr><td>710</td><td>–</td><td>743</td><td>711</td><td>788</td><td>732</td><td>4 x 130B5197</td><td>2 x 130B5295</td></tr>
<tr><td>800</td><td>–</td><td>866</td><td>828</td><td>888</td><td>888</td><td>3 x 130B5199</td><td>3 x 130B5294</td></tr>
<tr><td>900</td><td>–</td><td>962</td><td>920</td><td>960</td><td>1098</td><td>4 x 130B5198</td><td>3 x 130B5295</td></tr>
</table>
</div>

_1) The power ratings in selection table are the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

<span id="page-45"></span>

### 5.3.2 Non-Danfoss Contactors

Non-Danfoss contactors are compatible with the VLT® Advanced Harmonic Filter AHF 005/AHF 010. If using non-Danfoss contactors for capacitor disconnect, always select AC3-types. The current rating of the contactor must be equal to or higher than 50% of the nominal current rating of the AHF.

If the contactor is controlled by external equipment and not by a specific parameter in a Danfoss frequency converter, use contactors for capacitive switching soft-charging capacitors.

Soft charge contactors must also be used in 690V applications to ensure protection of the Drive.

## 5.4 Accessories

### 5.4.1 IP21/NEMA 1 Upgrade Kit

#### 5.4.1.1 Overview of IP21/NEMA 1 Upgrade Kit

An upgrade kit is available for upgrading the VLT® Advanced Harmonic Filter AHF 005/AHF 010 from IP21 to IP21/NEMA 1.

The kit consists of 2 parts:

- A top plate that prevents dirt and vertically falling drops of water from entering the filter.

- A terminal box enclosing the terminals and connections, thus ensuring touch-safe terminals.

<u>Figure 26 shows the upgrade kit mounted on a filter with external fan. However, the kit is used for filters with both internal and external</u> fan, and does not vary according to fan type.

![](_img/p0045-13.png){width=296px}

**Figure 26: IP21/NEMA 1 Kit, Internal Fan and External Fan**

Furthermore, the kit is available in 2 versions:

- Without built-in capacitor disconnect circuitry.

- With built-in capacitor disconnect circuitry.

For further information on capacitor disconnect circuitry, refer to <u>4.2.1.2 Terminals for Capacitor Disconnect.</u>

<span id="page-46"></span>

#### 5.4.1.2 IP21/NEMA 1 Upgrade Kit without Built-in Capacitor Disconnect Circuitry

The upgrade kits are supporting the VLT® Advanced Harmonic Filters family types AHF 005/AHF 010, IP20 revision 03.

**NOTICE**

The IP21/NEMA 1 upgrade kits can only be used in combination with AHF revision 3. Contact Danfoss for IP21/NEMA 1 upgrade kits for AHF revision 1 or 2. Refer to _chapter 8 Spare Parts_ for more information on identification of revision number.

**Table 13: Selection Table, Upgrade Kit without Built-in Capacitor Disconnect Circuitry**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="13"><strong>Valid only for AHF revision 03</strong></th></tr>
<tr><td colspan="10"><strong>AHF type</strong></td><td rowspan="4"><strong>AHF enclosure type</strong></td><td rowspan="3" colspan="2"><strong>IP21/NEMA 1 Kit without capacitor disconnect circuitry</strong></td></tr>
<tr><td colspan="2"><strong>380–415 V</strong></td><td colspan="2"><strong>380–415 V</strong></td><td colspan="2"><strong>440–480 V</strong></td><td colspan="2"><strong>600 V 60 Hz</strong></td><td colspan="2"><strong>500–</strong></td></tr>
<tr><td colspan="2"><strong>50 Hz</strong></td><td colspan="2"><strong>60 Hz</strong></td><td colspan="2"><strong>60 Hz</strong></td><td colspan="2"></td><td colspan="2"><strong>690 V 50 Hz</strong></td></tr>
<tr><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>Description</strong></td><td><strong>Code number</strong></td></tr>
<tr><td>10 14</td><td>10 14</td><td>10 14</td><td>10 14</td><td>10 14</td><td>10 14</td><td>–</td><td>–</td><td>–</td><td>–</td><td>X1-V3 IP20 if<br>X1-V3 IP20 ef</td><td>IP21/NEMA 1 Kit for AHF3 X1</td><td>175U3274</td></tr>
<tr><td>22 29</td><td>22 29</td><td>22 29</td><td>22 29</td><td>19 25</td><td>19 25</td><td>–</td><td>–</td><td>–</td><td>–</td><td>X2-V3 IP20 if<br>X2-V3 IP20 ef</td><td>IP21/NEMA1 Kit for AHF3 X2</td><td>175U3275</td></tr>
<tr><td>34</td><td>34</td><td>34</td><td>34</td><td>31</td><td>31</td><td>15</td><td>15</td><td>15</td><td>15</td><td>X3-V3 IP20 if</td><td>IP21/NEMA1 Kit for</td><td>175U3276</td></tr>
<tr><td>40</td><td>40</td><td>40</td><td>40</td><td>36</td><td>36</td><td>20</td><td>20</td><td>20</td><td>20</td><td>X3-V3 IP20 ef</td><td>AHF3 X3</td><td></td></tr>
<tr><td>55</td><td>55</td><td>55</td><td>55</td><td>48</td><td>48</td><td>24</td><td>24</td><td>24</td><td>24</td><td></td><td></td><td></td></tr>
<tr><td>66</td><td>66</td><td>66</td><td>66</td><td>60</td><td>60</td><td>29</td><td>29</td><td>29</td><td>29</td><td>X4-V3 IP20 if</td><td>IP21/NEMA1 Kit for</td><td>175U3277</td></tr>
<tr><td>82</td><td>82</td><td>82</td><td>82</td><td>73</td><td>73</td><td>36</td><td>36</td><td>36</td><td>36</td><td>X4-V3 IP20 ef</td><td>AHF3 X4</td><td></td></tr>
<tr><td>96</td><td>96</td><td>96</td><td>96</td><td>95</td><td>95</td><td>50</td><td>50</td><td>50</td><td>50</td><td>X5-V3 IP20 if</td><td>IP 21/NEMA1 Kit for</td><td>175U3278</td></tr>
<tr><td>133</td><td>133</td><td>133</td><td>133</td><td>118</td><td>118</td><td>58</td><td>58</td><td>58</td><td>58</td><td>X5-V3 IP20 ef</td><td>AHF3 X5</td><td></td></tr>
<tr><td>171 204</td><td>171 204</td><td>171 204</td><td>171 204</td><td>154 183</td><td>154 183</td><td>77 87 109 128</td><td>77 87 109 128</td><td>77 87 109 128</td><td>77 87 109 128</td><td>X6-V3 IP20 if<br>X6-V3 IP20 ef</td><td>IP21/NEMA1 Kit for AHF3 X6</td><td>175U3279</td></tr>
<tr><td>251 304</td><td>251 304 325 381</td><td>251</td><td>251 304 325 381</td><td>231</td><td>231 291 355 380</td><td>155 197</td><td>155 197 240</td><td>155 197</td><td>155 197 240</td><td>X7-V3 IP20 if<br>X7-V3 IP20 ef</td><td>IP21/NEMA1 Kit for AHF3 X7</td><td>175U3281</td></tr>
<tr><td>325 381 480</td><td>480</td><td>304 325 381 480</td><td>480</td><td>291 355 380 436</td><td>436</td><td>240 296</td><td>296 366 395</td><td>240 296</td><td>296 366 395</td><td>X8-V3 IP20 if<br>X8-V3 IP20 ef</td><td>IP21/NEMA1 Kit for AHF3 X8</td><td>175U3282</td></tr>
</table>
</div>

#### 5.4.1.3 IP21/NEMA 1 Upgrade Kit with Built-in Capacitor Disconnect Circuitry

**NOTICE**

The IP21/NEMA 1 upgrade kits can only be used in combination with AHF revision 3. Contact Danfoss for IP21/NEMA 1 upgrade kits for AHF revision 1 or 2. Refer to _chapter 8 Spare Parts_ for more information on identification of revision number.

<span id="page-47"></span>

**Table 14: Selection Table, Upgrade Kit with Built-in Capacitor Disconnect Circuitry**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="13"><strong>Valid only for AHF revision 03</strong></th></tr>
<tr><td colspan="10"><strong>AHF type</strong></td><td rowspan="4"><strong>AHF enclosure type</strong></td><td rowspan="3" colspan="2"><strong>IP21/NEMA 1 Kit with capacitor dis-connect circuitry</strong></td></tr>
<tr><td colspan="2"><strong>380–415 V</strong></td><td colspan="2"><strong>380–415 V</strong></td><td colspan="2"><strong>440–480 V</strong></td><td colspan="2"><strong>600 V 60 Hz</strong></td><td colspan="2"><strong>500–</strong></td></tr>
<tr><td colspan="2"><strong>50 Hz</strong></td><td colspan="2"><strong>60 Hz</strong></td><td colspan="2"><strong>60 Hz</strong></td><td colspan="2"></td><td colspan="2"><strong>690 V 50 Hz</strong></td></tr>
<tr><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>AHF 005 [A]</strong></td><td><strong>AHF 010 [A]</strong></td><td><strong>Description</strong></td><td><strong>Code number</strong></td></tr>
<tr><td>10 14</td><td>10 14</td><td>10 14</td><td>10 14</td><td>10 14</td><td>10 14</td><td>–</td><td>–</td><td>–</td><td>–</td><td>X1-V3 IP20 if<br>X1-V3 IP20 ef</td><td>IP21/NEMA 1 Kit for AHF3 X1 and con-tactor</td><td>175U5903</td></tr>
<tr><td>22 29</td><td>22 29</td><td>22 29</td><td>22 29</td><td>19 25</td><td>19 25</td><td>–</td><td>–</td><td>–</td><td>–</td><td>X2-V3 IP20 if<br>X2-V3 IP20 ef</td><td>IP21/NEMA1 Kit for AHF3 X2 and con-tactor</td><td>175U5904</td></tr>
<tr><td>34</td><td>34</td><td>34</td><td>34</td><td>31</td><td>31</td><td>15</td><td>15</td><td>15</td><td>15</td><td>X3-V3 IP20 if</td><td>IP21/NEMA1 Kit for</td><td>175U5905</td></tr>
<tr><td>40</td><td>40</td><td>40</td><td>40</td><td>36</td><td>36</td><td>20</td><td>20</td><td>20</td><td>20</td><td>X3-V3 IP20 ef</td><td>AHF3 X3 and con-</td><td></td></tr>
<tr><td>55</td><td>55</td><td>55</td><td>55</td><td>48</td><td>48</td><td>24</td><td>24</td><td>24</td><td>24</td><td></td><td>tactor</td><td></td></tr>
<tr><td>66</td><td>66</td><td>66</td><td>66</td><td>60</td><td>60</td><td>29</td><td>29</td><td>29</td><td>29</td><td>X4-V3 IP20 if</td><td>IP21/NEMA1 Kit for</td><td>175U5906</td></tr>
<tr><td>82</td><td>82</td><td>82</td><td>82</td><td>73</td><td>73</td><td>36</td><td>36</td><td>36</td><td>36</td><td>X4-V3 IP20 ef</td><td>AHF3 X4 and con-tactor</td><td></td></tr>
<tr><td>96</td><td>96</td><td>96</td><td>96</td><td>95</td><td>95</td><td>50</td><td>50</td><td>50</td><td>50</td><td>X5-V3 IP20 if</td><td>IP 21/NEMA1 Kit for</td><td>175U5907</td></tr>
<tr><td>133</td><td>133</td><td>133</td><td>133</td><td>118</td><td>118</td><td>58</td><td>58</td><td>58</td><td>58</td><td>X5-V3 IP20 ef</td><td>AHF3 X5 and con-tactor</td><td></td></tr>
<tr><td>171 204</td><td>171 204</td><td>171 204</td><td>171 204</td><td>154 183</td><td>154 183</td><td>77 87 109 128</td><td>77 87 109 128</td><td>77 87 109 128</td><td>77 87 109 128</td><td>X6-V3 IP20 if<br>X6-V3 IP20 ef</td><td>IP21/NEMA1 Kit for AHF3 X6 and con-tactor</td><td>175U5908</td></tr>
<tr><td>251 304</td><td>251 304 325 381</td><td>251</td><td>251 304 325 381</td><td>231</td><td>231 291 355 380</td><td>155 197</td><td>155 197 240</td><td>155 197</td><td>155 197 240</td><td>X7-V3 IP20 if<br>X7-V3 IP20 ef</td><td>IP21/NEMA1 Kit for AHF3 X7 and con-tactor</td><td>175U5909</td></tr>
<tr><td>325 381</td><td>–</td><td>304 325 381</td><td>–</td><td>291 355 380</td><td>–</td><td>240 296</td><td>296 366</td><td>240 296</td><td>240 296</td><td>X8-V3 IP20 if<br>X8-V3 IP20 ef</td><td>IP21/NEMA1 Kit for AHF3 X8 and con-tactor</td><td>175U6100</td></tr>
<tr><td>480</td><td>480</td><td>480</td><td>480</td><td>436</td><td>436</td><td>–</td><td>395</td><td>–</td><td>395</td><td>X8-V3 IP20 if<br>X8-V3 IP20 ef</td><td>IP21/NEMA1 Kit for AHF3 X8 and con-tactor</td><td>175U6100</td></tr>
</table>
</div>

<span id="page-48"></span>

![](_img/p0048-01.png){width=682px}

**Figure 27: Control Voltage Setting**

![](_img/p0048-03.png){width=696px}

For more details on wiring of capacitor disconnect, refer to 4.2.1.2 <u>Terminals for Capacitor Disconnect.</u>

**Table 15: Control Voltage Setting, IP21/NEMA1 Kit with Contactor**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>AHF filter type</strong></th><th><strong>Terminals</strong></th></tr>
<tr><td><strong>Mains voltage AHF [V]</strong></td><td><strong>Wire connections to transformer</strong></td></tr>
<tr><td>230</td><td>X6–X12</td></tr>
<tr><td>380–415</td><td>X6–X13</td></tr>
<tr><td>440–480</td><td>X6–X14</td></tr>
<tr><td>500</td><td>X6–X14</td></tr>
</table>
</div>

<span id="page-49"></span>

VLT® Advanced Harmonic Filter AHF 005/AHF 010 > Design Guide > Selection of Advanced Harmonic Filter

**Table 15: Control Voltage Setting, IP21/NEMA1 Kit with Contactor -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>AHF filter type</strong></th><th><strong>Terminals</strong></th></tr>
<tr><td><strong>Mains voltage AHF [V]</strong></td><td><strong>Wire connections to transformer</strong></td></tr>
<tr><td>525–575</td><td>X6–X15</td></tr>
<tr><td>600</td><td>X6–X16</td></tr>
<tr><td>690</td><td>X6–X17</td></tr>
</table>
</div>

### 5.4.2 Backplate for IP20 and IP21

To avoid false airflow when mounting the filter on rails, order a backplate. For more information, see 7.4.5 <u>Backplate Dimensions.</u> The backplates are valid for filters revisions 1, 2, and 3.

**Table 16: Selection Table, Backplate**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Order number</strong></th><th><strong>Backplate</strong></th></tr>
<tr><td>130B3283</td><td>X1</td></tr>
<tr><td>130B3284</td><td>X2</td></tr>
<tr><td>130B3285</td><td>X3</td></tr>
<tr><td>130B3286</td><td>X4</td></tr>
<tr><td>130B3287</td><td>X5 and X6</td></tr>
<tr><td>130B3288</td><td>X7 and X8</td></tr>
</table>
</div>

<span id="page-50"></span>
