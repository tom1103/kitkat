# 11 Specifications

## 11.1 Functional Safety Standards and Performance

All safety functions in the iC7 system modules meet the requirements of the standards listed in this chapter.

**Table 26: Functional Safety Standards and Performance**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Directive or Standard</strong></th><th><strong>Version</strong></th></tr>
<tr><td rowspan="5"><strong>European Union directives</strong></td><td rowspan="2">Machinery Directive (2006/42/EC)</td><td>EN ISO 13849-1:2023</td></tr>
<tr><td>EN IEC 61800-5-2:2007</td></tr>
<tr><td rowspan="2">EMC Directive (2014/30/EU)</td><td>EN IEC 61800-3:2018 – second environment</td></tr>
<tr><td>EN IEC 61326-3-1:2017</td></tr>
<tr><td>Low Voltage Directive (2014/35/EU)</td><td>EN IEC 61800-5-1:2017</td></tr>
<tr><td rowspan="3"><strong>Safety standards</strong></td><td>Safety of Machinery</td><td>EN ISO 13849-1:2023, IEC 60204-1:2018</td></tr>
<tr><td rowspan="2">Functional Safety</td><td>IEC 61508-1:2010, IEC 61508-2:2010,<br>EN IEC 61800-5-2:2017</td></tr>
<tr><td>UL 61800-5-2:2022</td></tr>
<tr><td rowspan="3" colspan="2"><strong>Safety function</strong></td><td>EN IEC 61800-5-2:2017 Safe Torque<br>Off (STO)</td></tr>
<tr><td>UL 61800-5-2:2022 Safe Torque Off (STO)</td></tr>
<tr><td>IEC 60204-1:2018 Stop Category 0</td></tr>
<tr><td rowspan="11"><strong>Safety performance</strong></td><td colspan="2"><strong>IEC 61508:2010</strong></td></tr>
<tr><td>Safety Integrity Level</td><td>SIL 3</td></tr>
<tr><td>Hardware Fault Tolerance (HFT)</td><td>1</td></tr>
<tr><td>Subsystem Classification</td><td>Type B</td></tr>
<tr><td>Average probability of dangerous failures on demand (PFDavg)<sup>(1)(1)</sup></td><td>See 11.2.2 PFH and PFD Data for Air-cooled System Modules and Enclosed Drives and 11.2.3 PFH and PFD Data for Liquid-cooled System Modules.</td></tr>
<tr><td>Average frequency of dangerous failures per hour (1/h) (PFH)<sup>(1)</sup></td><td>See 11.2.2 PFH and PFD Data for Air-cooled System Modules and Enclosed Drives and 11.2.3 PFH and PFD Data for Liquid-cooled System Modules.</td></tr>
<tr><td>Proof Test Interval (T1)</td><td>20 years</td></tr>
<tr><td>Mission Time (TM)</td><td>20 years</td></tr>
<tr><td colspan="2"><strong>ISO 13849-1:2023</strong></td></tr>
<tr><td>Category</td><td>Cat 3</td></tr>
<tr><td>Performance Level (PL)</td><td>PL e</td></tr>
<tr><td><strong>Reaction time</strong></td><td>Fault Reaction Time (FRT)</td><td>&lt; 200 ms</td></tr>
<tr><td><strong>Response time</strong></td><td>Response time (from input to safe state)</td><td>&lt; 100 ms</td></tr>
<tr><td><strong>Diagnostics</strong></td><td>Diagnostic Test Interval (DTI)</td><td>60 s</td></tr>
<tr><td colspan="2"><strong>Mode of operation</strong></td><td>High demand, Low demand</td></tr>
</table>
</div>

_1) Proof tests can only be performed at Danfoss facilities when the drive is refurbished._

<span id="page-49"></span>

## 11.2 Technical Data

### 11.2.1 Digital Inputs, Outputs, and Auxiliary Voltages

**Table 27: 24 V Digital Input for Safe Input for System Modules (+BEF2)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Input type</td><td>Single-ended/floating</td></tr>
<tr><td>Logic</td><td>• <strong>Active Low</strong>: STO function is activated due to:<br>• An external request<br>• A violation of another safety function<br>• A fault detected by the internal diagnostics<br>• <strong>Active High</strong>: STO function is inactive.</td></tr>
<tr><td>Voltage level</td><td>0–24 V DC</td></tr>
<tr><td>Voltage level, logic 0 PNP</td><td>&lt;5 V</td></tr>
<tr><td>Voltage level, logic 1 PNP</td><td>&gt;11 V</td></tr>
<tr><td>Maximum voltage on input @ functional</td><td>30 V</td></tr>
<tr><td>Maximum voltage on input @ safe state</td><td>60 V</td></tr>
<tr><td>Input current</td><td>8 mA &gt; Ic &gt; 2 mA @ 24 V</td></tr>
<tr><td>Equivalent input resistance</td><td>3 kΩ &lt; Ri &lt; 12 kΩ @ 24 V</td></tr>
<tr><td>Isolation</td><td>Functional</td></tr>
<tr><td>Reverse polarity protection</td><td>Yes</td></tr>
<tr><td>Maximum input current off-state</td><td>&lt; 2 mA</td></tr>
</table>
</div>

**Table 28: 24 V Digital Outputs for STO Feedback**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Output type</td><td>Sink/source</td></tr>
<tr><td>Voltage rating</td><td>24 V DC open collector/60 V maximum</td></tr>
<tr><td>Current rating</td><td>50 mA</td></tr>
<tr><td>Isolation</td><td>Yes</td></tr>
<tr><td>Overload protection</td><td>Yes</td></tr>
<tr><td>Reverse polarity protection</td><td>Yes</td></tr>
<tr><td>ON state voltage</td><td>&gt;17.4 V</td></tr>
<tr><td>Off state leakage current</td><td>0.1 mA</td></tr>
</table>
</div>

**Table 29: Auxiliary Voltages**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td rowspan="2">24 V output, functional safety (X33)</td><td>Output voltage</td><td>24 V ±15%</td></tr>
<tr><td>Maximum load</td><td>100 mA</td></tr>
</table>
</div>

<span id="page-50"></span>

### 11.2.2 PFH and PFD Data for Air-cooled System Modules and Enclosed Drives

PFH and PFD values vary based on drive type, the number of parallel power units, installation altitude, and software update interval. The calculations assume that the drive is power-cycled at least once per year. If the provided values are not suitable for the application, contact Danfoss for support on calculations specific to the installation altitude and required software update interval.

**Table 30: PHF and PFD Values for Air-cooled System Modules and Enclosed Drives**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Data</strong></th><th rowspan="2"><strong>Altitude</strong></th><th rowspan="2"><strong>Software update inter-val/ROM reset (years)</strong></th><th rowspan="2"><strong>Drive reboot inter-val/RAM reset (months)</strong></th><th colspan="8"><strong>Power units</strong></th></tr>
<tr><td><strong>1</strong></td><td><strong>2</strong></td><td><strong>3</strong></td><td><strong>4</strong></td><td><strong>5</strong></td><td><strong>6</strong></td><td><strong>7</strong></td><td><strong>8</strong></td></tr>
<tr><td rowspan="5">PFD</td><td>Sea level</td><td>20<sup>(1)(1)</sup></td><td>12</td><td>5.52E-05</td><td>8.92E-05</td><td>1.23E-04</td><td>1.57E-04</td><td>1.91E-04</td><td>2.25E-04</td><td>2.59E-04</td><td>2.93E-04</td></tr>
<tr><td>1000 m (3280 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>6.09E-05</td><td>9.80E-05</td><td>1.35E-04</td><td>1.72E-04</td><td>2.09E-04</td><td>2.46E-04</td><td>2.83E-04</td><td>3.21E-04</td></tr>
<tr><td>2000 m (6560 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>7.51E-05</td><td>1.20E-04</td><td>1.64E-04</td><td>2.09E-04</td><td>2.53E-04</td><td>2.98E-04</td><td>3.42E-04</td><td>3.87E-04</td></tr>
<tr><td>3000 m (9840 ft)</td><td>15</td><td>12</td><td>7.91E-05</td><td>1.26E-04</td><td>1.72E-04</td><td>2.19E-04</td><td>2.66E-04</td><td>3.12E-04</td><td>3.59E-04</td><td>4.06E-04</td></tr>
<tr><td>4000 m (13120 ft)</td><td>10</td><td>12</td><td>7.41E-05</td><td>1.18E-04</td><td>1.62E-04</td><td>2.06E-04</td><td>2.50E-04</td><td>2.94E-04</td><td>3.38E-04</td><td>3.82E-04</td></tr>
<tr><td rowspan="5">PFH</td><td>Sea level</td><td>20<sup>(1)</sup></td><td>12</td><td>1.49E-09</td><td>2.16E-09</td><td>2.83E-09</td><td>3.50E-09</td><td>4.17E-09</td><td>4.84E-09</td><td>5.51E-09</td><td>6.18E-09</td></tr>
<tr><td>1000 m (3280 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>1.61E-09</td><td>2.34E-09</td><td>3.08E-09</td><td>3.81E-09</td><td>4.55E-09</td><td>5.28E-09</td><td>6.01E-09</td><td>6.75E-09</td></tr>
<tr><td>2000 m (6560 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>1.91E-09</td><td>2.80E-09</td><td>3.69E-09</td><td>4.58E-09</td><td>5.47E-09</td><td>6.36E-09</td><td>7.26E-09</td><td>8.15E-09</td></tr>
<tr><td>3000 m (9840 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>2.38E-09</td><td>3.52E-09</td><td>4.66E-09</td><td>5.79E-09</td><td>6.93E-09</td><td>8.07E-09</td><td>9.20E-09</td><td>1.03E-08</td></tr>
<tr><td>4000 m (13120 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>3.02E-09</td><td>4.49E-09</td><td>5.97E-09</td><td>7.44E-09</td><td>8.91E-09</td><td>1.04E-08</td><td>1.19E-08</td><td>1.33E-08</td></tr>
</table>
</div>

_1) No update is needed during the mission time of the drive._

### 11.2.3 PFH and PFD Data for Liquid-cooled System Modules

PFH and PFD values vary based on drive type, the number of parallel power units, installation altitude, and software update interval. The calculations assume that the drive is power-cycled at least once per year. If the provided values are not suitable for the application, contact Danfoss for support on calculations specific to the installation altitude and required software update interval.

<span id="page-51"></span>

**Table 31: PHF and PFD Values for Liquid-cooled System Modules**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Data</strong></th><th rowspan="2"><strong>Altitude</strong></th><th rowspan="2"><strong>Software update inter-val/ROM reset (years)</strong></th><th rowspan="2"><strong>Drive reboot inter-val/RAM reset (months)</strong></th><th colspan="8"><strong>Power units</strong></th></tr>
<tr><td><strong>1</strong></td><td><strong>2</strong></td><td><strong>3</strong></td><td><strong>4</strong></td><td><strong>5</strong></td><td><strong>6</strong></td><td><strong>7</strong></td><td><strong>8</strong></td></tr>
<tr><td rowspan="5">PFD</td><td>Sea level</td><td>20<sup>(1)(1)</sup></td><td>12</td><td>5.71E-05</td><td>1.00E-04</td><td>1.43E-04</td><td>1.86E-04</td><td>2.29E-04</td><td>2.72E-04</td><td>3.15E-04</td><td>3.58E-04</td></tr>
<tr><td>1000 m (3280 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>6.28E-05</td><td>1.09E-04</td><td>1.55E-04</td><td>2.01E-04</td><td>2.47E-04</td><td>2.93E-04</td><td>3.39E-04</td><td>3.85E-04</td></tr>
<tr><td>2000 m (6560 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>7.69E-05</td><td>1.30E-04</td><td>1.84E-04</td><td>2.38E-04</td><td>2.91E-04</td><td>3.45E-04</td><td>3.98E-04</td><td>4.52E-04</td></tr>
<tr><td>3000 m (9840 ft)</td><td>15</td><td>12</td><td>8.10E-05</td><td>1.37E-04</td><td>1.92E-04</td><td>2.48E-04</td><td>3.03E-04</td><td>3.59E-04</td><td>4.15E-04</td><td>4.70E-04</td></tr>
<tr><td>4000 m (13120 ft)</td><td>10</td><td>12</td><td>7.60E-05</td><td>1.29E-04</td><td>1.82E-04</td><td>2.35E-04</td><td>2.88E-04</td><td>3.41E-04</td><td>3.94E-04</td><td>4.47E-04</td></tr>
<tr><td rowspan="5">PFH</td><td>Sea level</td><td>20<sup>(1)</sup></td><td>12</td><td>1.57E-09</td><td>2.59E-09</td><td>3.61E-09</td><td>4.63E-09</td><td>5.65E-09</td><td>6.67E-09</td><td>7.69E-09</td><td>8.71E-09</td></tr>
<tr><td>1000 m (3280 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>1.69E-09</td><td>2.77E-09</td><td>3.86E-09</td><td>4.94E-09</td><td>6.03E-09</td><td>7.11E-09</td><td>8.20E-09</td><td>9.28E-09</td></tr>
<tr><td>2000 m (6560 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>1.99E-09</td><td>3.23E-09</td><td>4.47E-09</td><td>5.71E-09</td><td>6.96E-09</td><td>8.20E-09</td><td>9.44E-09</td><td>1.07E-08</td></tr>
<tr><td>3000 m (9840 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>2.46E-09</td><td>3.95E-09</td><td>5.44E-09</td><td>6.92E-09</td><td>8.41E-09</td><td>9.90E-09</td><td>1.14E-08</td><td>1.29E-08</td></tr>
<tr><td>4000 m (13120 ft)</td><td>20<sup>(1)</sup></td><td>12</td><td>3.10E-09</td><td>4.92E-09</td><td>6.75E-09</td><td>8.57E-09</td><td>1.04E-08</td><td>1.22E-08</td><td>1.40E-08</td><td>1.59E-08</td></tr>
</table>
</div>

_1) No update is needed during the mission time of the drive._

## 11.3 Operating Conditions

**Table 32: Operating Conditions for Functional Safety**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Operating temperature</td><td>According to the drive specifications.</td></tr>
<tr><td>Storage temperature</td><td>According to the drive specifications.</td></tr>
<tr><td>Air humidity</td><td>According to the drive specifications (non-condensing).</td></tr>
<tr><td>Operating altitude</td><td>According to the drive specifications.</td></tr>
<tr><td>Environmental conditions</td><td>The product must be installed in an environment corresponding to EN IEC 61800-5-1:2017, PD2 non-condensing.<br>If the installation environment may expose the product to condensation, Pollution De-gree 3, increased vibration, or other adverse environmental conditions, appropriate mit-igation measures must be applied (for example, IP54/NEMA 12 cabinet, cabinet heaters, dehumidification, vibration dampers, or mechanical isolation) to ensure that the func-tional safety circuitry always operates under PD2 non-condensing conditions and that the environmental requirements of the drive specifications are met.</td></tr>
</table>
</div>

<span id="page-52"></span>

## 11.4 Cable Specifications

**Table 33: Cable Sizing for Connectors X31, X32**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Wire type</strong></th><th><strong>Cross-section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Stripping length [mm (in)]</strong></th></tr>
<tr><td>Solid</td><td>0.5–1.5 (24–16)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible</td><td>0.5–1.5 (24–16)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible with ferrule w/o plastic sleeve</td><td>0.5–1.5 (24–16)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible with ferrule w plastic sleeve</td><td>0.5 (24)</td><td>10 (0.4)</td></tr>
</table>
</div>

<span id="page-53"></span>

<span id="page-54"></span>

![](_img/p0054-00.png){width=131px}

**Danfoss Drives Oy** Runsorintie 7 FIN-65380 Vaasa drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
