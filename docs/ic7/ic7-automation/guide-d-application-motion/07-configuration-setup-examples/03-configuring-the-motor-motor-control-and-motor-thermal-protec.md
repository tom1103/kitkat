# 7.3 Configuring the Motor, Motor Control, and Motor Thermal Protection

The required configuration steps depend on the motor type selected in parameter 4.2.1.1 Motor Type.

**NOTICE**

The parameters specified in motor configuration cannot be adjusted when the motor is running.

1. Configure basic motor data. Go to Parameter group 4 and specify the following:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.1.1</td><td>Motor Type</td><td>Induction motor, Permanent magnet motor, or Synchronous reluctance motor</td><td>407</td></tr>
<tr><td>4.2.2.1</td><td>Nominal Power</td><td>As on motor product label.</td><td>405</td></tr>
<tr><td>4.2.2.2</td><td>Nominal Current</td><td>As on motor product label.</td><td>400</td></tr>
</table>
</div>

<span id="page-85"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.2.3</td><td>Nominal Speed</td><td>As on motor product label.</td><td>402</td></tr>
<tr><td>4.2.2.4</td><td>Nominal Frequency</td><td>As on motor product label.</td><td>403</td></tr>
<tr><td>4.2.2.5</td><td>Nominal Voltage</td><td>As on motor product label.</td><td>401</td></tr>
</table>
</div>

   - NOTE: Changing the product label data causes a reset of the advanced motor data to default values, and the loss of AMA results.

2. Perform Automatic Motor Adaptation (AMA).

The advanced motor data, which are needed for optimal motor control performance and which are described in step 3, can be entered manually or measured and calculated based on AMA. The data measurement must be conducted in standstill with the following parameter:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.1.3</td><td>AMA Mode</td><td>Motor data</td><td>420</td></tr>
</table>
</div>

NOTE: AMA requires an active start signal for execution. After AMA is performed, the setting of AMA Mode automatically switches to Off, and a notification must be confirmed. A new start signal is required for starting the motor. This is to avoid an unintended start caused by the active start signal. Consult the iC7 Series Frequency Converters Installation Safety Guide for safety information on unintended start.

NOTE: Running AMA for most motors takes a few seconds, but for synchronous reluctance motors of 11 kW or larger, it takes approximately 23 minutes.

3. Configure the advanced motor data if AMA is not performed. Setting these parameters is recommended for optimal motor control performance.

**Table 19: Asynchronous Induction Motors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.3.1</td><td>Stator Resistance Rs</td><td>Result of AMA or as on motor data sheet.</td><td>408</td></tr>
<tr><td>4.2.3.2</td><td>Rotor Resistance Rr</td><td>Result of AMA or as on motor data sheet.</td><td>409</td></tr>
<tr><td>4.2.3.3</td><td>Iron Loss Resistance Rfe</td><td>Result of AMA or as on motor data sheet.</td><td>413</td></tr>
<tr><td>4.2.3.4</td><td>Stator Leakage Reactance Xls</td><td>Result of AMA or as on motor data sheet.</td><td>440</td></tr>
<tr><td>4.2.3.5</td><td>Rotor Leakage Resistance Xlr</td><td>Result of AMA or as on motor data sheet.</td><td>441</td></tr>
<tr><td>4.2.3.6</td><td>Magnetizing Reactance Xm</td><td>Result of AMA or as on motor data sheet.</td><td>442</td></tr>
</table>
</div>

<span id="page-86"></span>

**Table 20: Permanent Magnet Motors and Synchronous Reluctance Motors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.4.2</td><td>Stator Resistance Rs</td><td>Result of AMA or as on motor product label.</td><td>408</td></tr>
<tr><td>4.2.4.3</td><td>d-axis Inductance Ld</td><td>Result of AMA or as on motor product label.</td><td>417</td></tr>
<tr><td>4.2.4.4</td><td>d-axis Inductance LdSat</td><td>Result of AMA or as on motor product label.</td><td>418</td></tr>
<tr><td>4.2.4.5</td><td>Ld Saturation Point</td><td>Result of AMA or as on motor product label.</td><td>426</td></tr>
<tr><td>4.2.4.6</td><td>q-axis Inductance Lq</td><td>Result of AMA or as on motor product label.</td><td>427</td></tr>
<tr><td>4.2.4.7</td><td>q-axis Inductance LqSat</td><td>Result of AMA or as on motor product label.</td><td>422</td></tr>
<tr><td>4.2.4.8</td><td>Lq Saturation Point</td><td>Result of AMA or as on motor product label.</td><td>424</td></tr>
<tr><td>4.2.4.1</td><td>Back EMF</td><td>Only for Permanent Magnet Motors. As stated on motor data sheet, as specified at 1000 RPM.</td><td>415</td></tr>
</table>
</div>

NOTE:

For PM motors, once an AMA has been executed, the drive tries to calculate the back EMF constant for the motor. To improve motor control, it is advisable to replace the calculated value from the AMA with the value from the motor name plate or data sheet.

The back EMF constant must be typed in as line-line RMS voltage at 1000 RPM.

If the value is not available for the motor speed of 1000 RPM, calculate the correct value. For example, if the back EMF is 320 V at 1800 RPM, it can be calculated at 1000 RPM:

Back EMF = (Voltage/RPM)x1000 = (320/1800)x1000 = 178

It is also possible to measure the back EMF constant with the drive by operating the motor faster than 15% of the nominal speed and then applying a coast signal. The value can then be read out in parameter 4.1.29 Back EMF Measured Coast. The measured value can then be manually transferred to parameter 4.2.4.1 Back EMF.

4. Configure motor control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.3.1.1</td><td>Motor Control Principle</td><td>FVC+ Control</td><td>2503</td></tr>
<tr><td>4.3.3.1</td><td>Continuous Rs Estimation</td><td>Enabled</td><td>428</td></tr>
</table>
</div>

To configure FVC+ control to a synchronous reluctance motor, additional parameters must be set. Setting 5.8.7.2 Estimated Speed Filter Tc and 5.8.2.1.2 Speed Controller Kp FVC+ stabilize the control, and setting 5.8.2.2.1 Virtual Friction Gain dampens the speed response.

<span id="page-87"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.3.3.5</td><td>Low-speed Mode</td><td>Low speed minimum current</td><td>2816</td></tr>
<tr><td>4.3.3.11</td><td>Minimum Current Speed Threshold</td><td>17700 RPM</td><td>2838</td></tr>
<tr><td>5.8.7.2</td><td>Estimated Speed Filter Tc</td><td>30 ms</td><td>4545</td></tr>
<tr><td>5.8.2.1.2</td><td>Speed Controller Kp FVC+</td><td>2.00 %/Hz</td><td>4020</td></tr>
<tr><td>5.8.2.2.1</td><td>Virtual Friction Gain</td><td>5.0</td><td>4549</td></tr>
</table>
</div>

NOTE:  For motor control principles VVC+ and U/f, the following applies:

   - ¢ Configure compensations for slip and different application conditions in parameter group 4.3.4 VVC+ & U/f Settings.

   - ¢ Enable and configure Automatic Energy Optimization (AEO) in parameter group 5.3.3 Torque & AEO.

   - ¢ For U/f, define the voltage and frequency points in parameter group 4.3.2 U/f Settings as required for the application.

5. Configure motor thermal protection.

The Electronic Thermal Relay (ETR) function protects the motor from thermal overload without connecting an external device, by estimating the motor temperature based on present load and time. The ETR function meets the relevant requirements of UL 61800-5-1, including the Thermal Memory Retention requirement, and ensures a class 20 protection level. ETR can be configured and the motor thermal load can be viewed using the following parameters:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.5.4</td><td>ETR Overtemperature Response</td><td>Fault, ramp to coast</td><td>2825</td></tr>
<tr><td>4.1.16</td><td>Motor Thermal Load (ETR)</td><td>Varies (Readout)</td><td>2951</td></tr>
</table>
</div>

The fault 0x7120-4177 Motor Thermal Overload is issued when the motor thermal load has reached 100%.
