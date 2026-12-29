# Step 3: Motor Settings

Parameter group 4 Motor is used to specify the motor type and nameplate data, motor control settings, and methods to protect the motor. The required configuration steps depend on the motor type selected. The drive supports these motor types:

- Induction motors

- Permanent magnet (PM) motors

- Synchronous reluctance motors

**NOTICE**

The parameters specified in the motor configuration cannot be adjusted when the motor is running.

1. Configure basic motor data. Go to parameter group 4.2 Motor Data and specify the following:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.1.1</td><td>Motor Type</td><td>Induction motor, permanent magnet motor, or synchronous reluctance mo-tor.</td><td>407</td></tr>
<tr><td>4.2.2.1</td><td>Nominal Power</td><td>See motor nameplate.</td><td>405</td></tr>
<tr><td>4.2.2.2</td><td>Nominal Current</td><td>See motor nameplate.</td><td>400</td></tr>
<tr><td>4.2.2.3</td><td>Nominal Speed</td><td>See motor nameplate.</td><td>402</td></tr>
<tr><td>4.2.2.4</td><td>Nominal Frequency</td><td>See motor nameplate.</td><td>403</td></tr>
<tr><td>4.2.2.5</td><td>Nominal Voltage</td><td>See motor nameplate.</td><td>401</td></tr>
</table>
</div>

<span id="page-51"></span>

iC7 Series HVACR > Application Guide > Configuring the Drive

NOTE: Changing the product label data causes a reset of the advanced motor data to default values, and the loss of AMA results.

2. Perform Automatic Motor Adaptation (AMA).

The advanced motor data, which are needed for optimal motor control performance and which are described in step 3, can be entered manually or measured and calculated based on AMA. The data measurement must be conducted in standstill with the following parameter:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.1.3</td><td>AMA Mode</td><td>Motor data</td><td>420</td></tr>
</table>
</div>

NOTE: AMA requires an active start signal for execution. After AMA is performed, the setting of AMA Mode automatically switches to Off, and a notification must be confirmed. A new start signal is required for starting the motor. This is to avoid an unintended start caused by the active start signal. Consult the _iC7 Series Frequency Converters Installation Safety Guide_ for safety information on unintended start.

NOTE: Running AMA for most motors takes a few seconds, but for synchronous reluctance motors it takes longer (up to 20 minutes for very large motors).

NOTE: If a sine-wave filter is connected to the output of the drive, set parameter 4.2.1.3 AMA Mode to Reduced Motor Data (Rs).

3. Configure the advanced motor data if AMA is not performed. Setting these parameters is recommended for optimal motor control performance.

**Table 10: Asynchronous Induction Motors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.3.1</td><td>Stator Resistance Rs</td><td>AMA result or as on motor nameplate.</td><td>408</td></tr>
<tr><td>4.2.3.2</td><td>Rotor Resistance Rr</td><td>AMA result or as on motor nameplate.</td><td>409</td></tr>
<tr><td>4.2.3.3</td><td>Iron Loss Resistance Rfe</td><td>AMA result or as on motor nameplate.</td><td>413</td></tr>
<tr><td>4.2.3.4</td><td>Stator Leakage Reactance Xls</td><td>AMA result or as on motor nameplate.</td><td>440</td></tr>
<tr><td>4.2.3.5</td><td>Rotor Leakage Resistance Xlr</td><td>AMA result or as on motor nameplate.</td><td>441</td></tr>
<tr><td>4.2.3.6</td><td>Magnetizing Reactance Xm</td><td>AMA result or as on motor nameplate.</td><td>442</td></tr>
</table>
</div>

**Table 11: Permanent Magnet Motors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.4.2</td><td>Stator Resistance Rs</td><td>AMA result or as on motor nameplate.</td><td>408</td></tr>
<tr><td>4.2.4.3</td><td>d-axis Inductance Ld</td><td>AMA result or as on motor nameplate.</td><td>417</td></tr>
<tr><td>4.2.4.4</td><td>d-axis Inductance LdSat</td><td>AMA result or as on motor nameplate.</td><td>418</td></tr>
</table>
</div>

<span id="page-52"></span>

**Table 11: Permanent Magnet Motors -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.4.5</td><td>Ld Saturation Point</td><td>AMA result or as on motor nameplate.</td><td>426</td></tr>
<tr><td>4.2.4.6</td><td>q-axis Inductance Lq</td><td>AMA result or as on motor nameplate.</td><td>427</td></tr>
<tr><td>4.2.4.7</td><td>q-axis Inductance LqSat</td><td>AMA result or as on motor nameplate.</td><td>422</td></tr>
<tr><td>4.2.4.8</td><td>Lq Saturation Point</td><td>AMA result or as on motor nameplate.</td><td>424</td></tr>
<tr><td>4.2.4.1</td><td>Back EMF</td><td>Only for Permanent Magnet Motors.<br>As on motor data sheet, as specified at 1000 RPM.</td><td>415</td></tr>
</table>
</div>

4. Configure motor control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.3.1.1</td><td>Motor Control Principle</td><td>VVC+ Control</td><td>2503</td></tr>
<tr><td>4.3.3.1</td><td>Continuous Rs Estimation</td><td>Enabled</td><td>428</td></tr>
</table>
</div>

NOTE: For motor control principles VVC+ and U/f, the following applies:

- ¢ Configure compensations for slip and different application conditions in parameter group 4.3.4 VVC+ & U/f Settings.

- ¢ Enable and configure Automatic Energy Optimization (AEO) in parameter group 5.3.3 Torque & AEO.

- ¢ For U/f, define the voltage and frequency points in parameter group 4.3.2 U/f Settings as required for the application.

NOTE: Synchronous Reluctance Motors can only operate in Flux Vector Control (FVC+). When the motor type is changed, the control principle is adjusted automatically:

   - ¢ **Switching to SynRM** (from IM or PM): the control principle is set to FVC+.

   - ¢ **Switching away from SynRM** (to IM or PM): the control principle is set to VVC+.

5. Configure motor thermal protection and other protections.

The Electronic Thermal Relay (ETR) function protects the motor from thermal overload without connecting an external device by estimating the motor temperature based on present load and time. The ETR function meets the relevant requirements of UL 61800-5-1, including the Thermal Memory Retention requirement, and ensures a class 20 protection level. ETR can be configured and the motor thermal load can be viewed using the following parameters:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.5.4</td><td>ETR Overtemperature Response</td><td>Fault, ramp to coast</td><td>2825</td></tr>
<tr><td>4.1.16</td><td>Motor Thermal Load (ETR)</td><td>Varies (Readout)</td><td>2951</td></tr>
</table>
</div>

The fault 0x7120-4177 Motor Thermal Overload is issued when the motor thermal load reaches 100%.

6. Check motor rotation and perform a test run.

The purpose of the rotation check is to run the motor with a low frequency (5 Hz) and visually inspect the rotation direction.

<span id="page-53"></span>

Perform the check:

- a. Switch the operation of the drive to local mode by pressing the [ _REM/LOC_ ] button of the control panel or by controlling the drive with MyDrive® Insight, in the view _Open device control_ .

- b. Set parameter 4.2.1.7 Motor Rotation Check to On.

The check begins. Messages appearing on the control panel or MyDrive® Insight provide instructions through the process.

The motor keeps rotating until stopped by the [ _Stop_ ] button on the control panel or _STOP_ button in MyDrive® Insight. Once the motor is stopped, the drive asks if the rotation direction must be changed. If necessary, the rotation direction is changed in the background by swapping the output phase sequence in parameter 4.2.1.6 Output Phase Sequence.
