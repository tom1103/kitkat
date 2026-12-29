# 3 Functional Safety with STO, Not Upgradable (+BEG1)

## 3.1 iC7 Functional Safety

### 3.1.1 Overview

Frequency converters with the functional safety option **STO, not upgradable (+BEG1)** provide the Safe Torque Off (STO) safety function with a dual-channel, galvanically isolated input, and an STO feedback signal for diagnostic purposes.

The drive integrates the STO functionality via the functional safety I/O terminals as described in <u>Table 3.</u>

The iC7 drive with STO functionality is designed and approved suitable for the requirements of:

- Category 3 in EN ISO 13849-1

- Performance Level "e" in EN ISO 13849-1

- SIL 3 in IEC 61508 and 61800-5-2

The STO safety function is active if one or both of the STO inputs are not connected to a +24 V signal. The frequency converter is not able to go to the RUN state. For more information, see Table 4.

Prerequisites for normal operation (STO function is not active) are:

- STO A and STO B signals are energized.

- No internal faults are active.

All control inputs and outputs are galvanically isolated from supply voltage (PELV) and other high voltage terminals, unless otherwise specified.

**Table 3: Functional Safety I/O Terminals in Frequency Converters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Terminal X31</strong></th><th colspan="3"><strong>Terminal X32</strong></th></tr>
<tr><td><strong>Numbering</strong></td><td><strong>Terminal name</strong></td><td><strong>Functions</strong></td><td><strong>Numbering</strong></td><td><strong>Terminal name</strong></td><td><strong>Functions</strong></td></tr>
<tr><td>41</td><td>24 V</td><td>+ 24 V DC Output</td><td>45</td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>42</td><td>S.INA+</td><td>+ STO Input Channel A</td><td>46</td><td>S.INA–</td><td>- STO Input Channel A</td></tr>
<tr><td>43</td><td>S.INB+</td><td>+ STO Input Channel B</td><td>47</td><td>S.INB–</td><td>- STO Input Channel B</td></tr>
<tr><td>44</td><td>S.FB+</td><td>+ STO Feedback</td><td>48</td><td>S.FB–</td><td>- STO Feedback</td></tr>
</table>
</div>

**Table 4: Instances of the STO Function and STO Feedback Output**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>STO inputs</strong></th><th><strong>Operating conditions</strong></th><th><strong>STO function</strong></th><th><strong>STO feedback signal</strong></th><th><strong>Fault or warning text</strong></th></tr>
<tr><td>Both inputs energized with 24 V DC</td><td>Normal operation</td><td>Deactivated</td><td>Deactivated</td><td>No faults or warnings</td></tr>
<tr><td>Power removed from both inputs</td><td>STO demand</td><td>Activated</td><td>Activated</td><td>"STO activated"<sup>(1)</sup></td></tr>
<tr><td>Only 1 input energized</td><td>Failure in demand or due to internal fault</td><td>Activated</td><td>Activated</td><td>"I/O failure detected"<sup>(2)</sup></td></tr>
</table>
</div>

_1) Regular STO demand: Can be either fault or warning depending on restart settings._

_2) Failure in demand or due to internal fault (always a “fault”, not configurable). Indicated after discrepancy timer (700 ms) elapsed._

<span id="page-9"></span>

### 3.1.2 System Configuration Security

iC7 drives are equipped with mandatory and configurable security features that prevent unauthorized access to the drive, ensure secure connectivity to the drive, and protect the drive against unauthorized software modifications.

For more details on the security features included in the application software, refer to application software documentation.

Configurable security features can be adjusted according to application requirements.

### 3.1.3 Safe Torque Off (STO)

**NOTICE**

- Select and apply the components in the safety control system appropriately to achieve the required level of operational safety. Before integrating and using STO in an installation, carry out a thorough risk analysis on the installation to determine whether the STO functionality, and safety levels are appropriate and sufficient.

The Safe Torque Off (STO) function is a component in a safety control system. STO prevents the unit from generating the power required to rotate the motor, which is defined as safe state.

The iC7 drives are available with:

- Safe Torque Off (STO), as defined by EN IEC 61800-5-2:2017

- Stop category 0, as defined in EN IEC 60204-1:2018

### 3.1.4 STO Activation

The STO function is activated by removing the voltages at the STO inputs of the frequency converter. By connecting the frequency converter to external safety devices providing a safe delay, an installation for a Safe Stop 1 can be obtained. External safety devices must fulfill the required Cat./PL or SIL when connected to STO inputs.

The drive includes internal diagnostics that, in case of a fault detected, will cause a fault reaction entering the safe state.

With default settings, the frequency converter issues a fault, trips the unit and coasts the motor to a stop, when the STO function is activated. Manual restart is required.

Use the STO function to stop the frequency converter in a situation where a safety function is required. In normal operating mode when STO is not required, use the standard stop function instead.

### 3.1.5 Automatic/Manual Restart Behavior

The STO default state prevents unintended restarts (Restart Prevention Behavior).

**NOTICE**

The prevention of unintended restart after STO deactivation does not fulfill a SIL 2 or SIL 3 requirement.

- If unintended restart is critical to the installation, this has to be controlled by the use of STO, both after STO activation and at normal startup scenarios, for example, after normal power cycle.

**CAUTION**

l The default restart behavior is set to Manual. Before switching to Automatic, ensure that requirements of EN ISO 12100:2011 paragraph 6.3.3.2.5 are fulfilled.

**Terminating STO and resuming normal operation**

1. Reapply 24 V DC supply to safe inputs.

2. Give a reset signal via fieldbus, digital I/O, or the control panel.

<span id="page-10"></span>

Set the STO function to automatic restart by setting the value of parameter 7.3.1 Safe Torque Off Response from the default value Fault (manual reset) to value Warning (automatic reset). Automatic reset means that STO is terminated and normal operation is resumed, when the 24 V DC is applied to STO inputs. No reset signal is required.

### 3.1.6 STO Properties

For flexible adaptation to the safety system, the STO inputs contain the following properties:

- **Galvanic isolation of terminals** : The functional safety I/O terminal blocks on the control board (X31, X32) have separate, galvanically isolated inputs to allow, for example, interchanging of the polarities of the STO input terminals as shown in <u>Figure 7 and Figure 8.</u>

- **Test pulse filtering** : Several control modules test their safe outputs using Test Pulse Pattern (on/off tests), to identify faults due to either short- or cross-circuiting. When connecting the STO inputs with a safe output of a control module, test pulses shall not activate STO. For that reason, test pulses for no longer than 2 ms is ignored on the STO input lines.

![](_img/p0010-06.png){width=661px}

**Figure 1: Test Pulse Filtering**

- **Asynchronous input tolerance** : The input signals at the STO terminals are not always synchronous. If the discrepancy between the 2 signals is longer than 700 ms, the drive indicates an STO fault as described in <u>Table 4. This feature does not delay the activation of</u> the STO function.

![](_img/p0010-09.png){width=661px}

**Figure 2: Discrepancy Time**

<span id="page-11"></span>

### 3.1.7 STO Feedback

STO feedback is a single-channel feedback signal which can be used for diagnostic purposes, and for providing an indication of an active STO. It can help to achieve better safety capability on system level, for example, in retrofit cases, where a diagnostic feedback to the safety system is required.

**CAUTION**

l The feedback signal is not designed to be a part of the safety function, and it does not have a Safety Integrity Level.

![](_img/p0011-05.png){width=682px}

**Figure 3: STO Feedback Example for iC7 Frequency Converters**

It can also be used as a digital output for providing a status signal. In this case, the load could be a digital input of a PLC.

![](_img/p0011-08.png){width=682px}

**Figure 4: STO Feedback Example for iC7 Frequency Converters**

The STO feedback works similar to a contactor which is closed as soon as both STO input channels are de-energized.

## 3.2 Installation

### 3.2.1 STO Installation for Frequency Converters with Functional Safety Group 1 (STO - Not Upgradable)

###### Prerequisites:

For motor connection, AC mains connection, and control wiring, follow the instructions for safe installation in the documentation shipped with the drive.

All functional safety related wiring must be done on terminal blocks X31 and X32. See <u>Figure 5</u> for the location of the terminals.

**NOTICE**

If multi-stranded wires are used in the installation, ferrules or other suitable means must be used to prevent a single core from short-circuiting with adjacent pins.

<span id="page-12"></span>

![](_img/p0012-01.png){width=682px}

**Figure 5: Functional Safety Terminals**

**Table 5: Functional Safety I/O Terminals in Frequency Converters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Terminal X31</strong></th><th colspan="3"><strong>Terminal X32</strong></th></tr>
<tr><td><strong>Numbering</strong></td><td><strong>Terminal name</strong></td><td><strong>Functions</strong></td><td><strong>Numbering</strong></td><td><strong>Terminal name</strong></td><td><strong>Functions</strong></td></tr>
<tr><td>41</td><td>24 V</td><td>+ 24 V DC Output</td><td>45</td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>42</td><td>S.INA+</td><td>+ STO Input Channel A</td><td>46</td><td>S.INA–</td><td>- STO Input Channel A</td></tr>
<tr><td>43</td><td>S.INB+</td><td>+ STO Input Channel B</td><td>47</td><td>S.INB–</td><td>- STO Input Channel B</td></tr>
<tr><td>44</td><td>S.FB+</td><td>+ STO Feedback</td><td>48</td><td>S.FB–</td><td>- STO Feedback</td></tr>
</table>
</div>

The frequency converter is shipped without any wiring to the functional safety I/O terminals. As a result, all safe inputs are de-energized and STO is active.

1. If the STO safety function is not needed, wire the terminal block as shown in Figure 6, or use the STO jumper clips from the accessory bag and mount them on X31 and X32. This ensures that both STO inputs are energized with 24 V DC for enabling normal operation.

![](_img/p0012-07.png){width=638px}

**Figure 6: Wired Terminal Block (on the Left) and STO Jumper Clip (on the Right)**

<span id="page-13"></span>

### 3.2.2 Connection Examples

Due to the galvanic isolation of the STO inputs, various connections and different polarities are possible in the wiring. For example, connect a safety actuator to STO input terminals, and set the voltage references as shown in Figure 7 and Figure 8. Setups with the same voltage level on both channels (+24 V) are supported, but also setups with different voltage levels (+24 V and GND) are supported.

![](_img/p0013-03.png){width=700px}

**Figure 7: STO Connection Example for Using the Same Polarities (Channel A and Channel B = 24 V)**

![](_img/p0013-05.png){width=682px}

**Figure 8: STO Connection Example for Using Different Polarities**

For other wiring examples, see application software documentation.

## 3.3 Commissioning

### 3.3.1 Safety Instructions for Commissioning

See <u>2.2 General Safety Considerations</u> and the relevant product-specific guides for more instructions on safety. Always observe the instructions provided by the motor manufacturer.

<span id="page-14"></span>

**WARNING**

##### RESIDUAL ROTATION

The STO function can be used for any type of motors. 2 faults can occur in the power semiconductor of the drive. A residual rotation can result from the faults. The rotation can be calculated to angle = 360/(number of pole pairs).

l Ensure that this residual rotation does not pose a safety risk. The situation is not relevant for induction motors.

### 3.3.2 Commissioning Test

#### 3.3.2.1 Overview

After installation and before 1st operation, a commissioning test using STO is required. The commissioning test is also required after each modification of the installation or application that involves STO.

**NOTICE**

##### COMMISSIONING TEST

After installing the safety functions, perform a commissioning test.

A successful commissioning test is required after the initial installation, and after each change to the installation or application involving functional safety.

If the commissioning test fails, safe operation cannot be guaranteed.

To perform a commissioning test:

- See <u>3.3.2.2 Commissioning Test for STO Applications in Manual Restart Mode</u> if STO is set to manual restart mode (parameter 7.3.1 Safe Torque Off Response is set to default setting Fault, reset required (manual reset).

- See 3.3.2.3 <u>Commissioning Test for STO Applications in Automatic Restart Mode</u> if STO is set to automatic restart mode (parameter 7.3.1 Safe Torque Off Response is set to Warning, no reset required (automatic reset).

#### 3.3.2.2 Commissioning Test for STO Applications in Manual Restart Mode

**Table 6: Commissioning Test in Manual Restart Mode**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Test procedure</strong></th><th><strong>Approved</strong></th></tr>
<tr><td>1</td><td>Power on the frequency converter.</td><td>☐</td></tr>
<tr><td>2</td><td>Check that no safety faults are present.</td><td>☐</td></tr>
<tr><td>3</td><td>Start the motor.</td><td>☐</td></tr>
<tr><td>4</td><td>Remove the 24 V DC voltage supply to both STO input terminals using the safety device while the frequency converter drives the motor (that is, the mains supply is not interrupted).</td><td>☐</td></tr>
<tr><td>5</td><td>Verify that the motor coasts.<br>It may take a long time for the motor to stop.</td><td>☐</td></tr>
<tr><td rowspan="2">6</td><td>If a control panel is mounted, check if <strong>STO activated</strong> is shown on the control panel.</td><td rowspan="2">☐</td></tr>
<tr><td>If the control panel is not mounted, check if <strong>STO activated</strong> is listed in the event log.</td></tr>
<tr><td>7</td><td>If the STO feedback is used, verify that STO is activated by checking the state of the STO Feedback.</td><td>☐</td></tr>
<tr><td>8</td><td>Reapply 24 V DC to STO inputs.</td><td>☐</td></tr>
<tr><td>9</td><td>Ensure that the motor remains in the coasted state, and any connected relays remain activated.</td><td>☐</td></tr>
<tr><td>10</td><td>Send a reset signal via fieldbus, digital I/O, or the control panel.</td><td>☐</td></tr>
<tr><td>11</td><td>Ensure that the motor becomes operational and runs within the original speed range.</td><td>☐</td></tr>
</table>
</div>

<span id="page-15"></span>

#### 3.3.2.3 Commissioning Test for STO Applications in Automatic Restart Mode

**Table 7: Commissioning Test in Automatic Restart Mode**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Test procedure</strong></th><th><strong>Approved</strong></th></tr>
<tr><td>1</td><td>Power on the frequency converter.</td><td>☐</td></tr>
<tr><td>2</td><td>Check that no safety faults are present.</td><td>☐</td></tr>
<tr><td>3</td><td>Start the motor.</td><td>☐</td></tr>
<tr><td>4</td><td>Remove the 24 V DC voltage supply to both STO input terminals using the safety device while the frequency converter drives the motor (that is, the mains supply is not interrupted).</td><td>☐</td></tr>
<tr><td>5</td><td>Verify that the motor coasts.<br>It may take a long time for the motor to stop.</td><td>☐</td></tr>
<tr><td rowspan="2">6</td><td>If a control panel is mounted, check if <strong>STO activated</strong> is shown on the control panel.</td><td rowspan="2">☐</td></tr>
<tr><td>If the control panel is not mounted, check if <strong>STO activated</strong> is listed in the event log.</td></tr>
<tr><td>7</td><td>If the STO feedback is used, verify that STO is activated by checking the state of the STO Feedback.</td><td>☐</td></tr>
<tr><td>8</td><td>Reapply 24 V DC to STO inputs.</td><td>☐</td></tr>
<tr><td>9</td><td>Ensure that the motor becomes operational and runs within the original speed range.</td><td>☐</td></tr>
</table>
</div>

## 3.4 Operation and Maintenance

### 3.4.1 Functional Tests

#### 3.4.1.1 Overview of Functional Tests

To comply with EN IEC 61800-5-2 and system level safety standards and to avoid accumulation of potential sleeping faults within the drive, periodic testing of the safety function, by requesting it, is required.

- It is **required** for PL e or SIL 3 to conduct a functional test every 3 months to detect any failure or malfunction of the safety function.

- It is **required** for PL d or SIL 2 to conduct a functional test every 12 months to detect any failure or malfunction of the safety function.

The drive safety system mission time is 20 years. After 20 years, the whole unit must be replaced.

Conduct the functional test like a commissioning test as described in <u>3.3.2.2 Commissioning Test for STO Applications in Manual Restart Mode and 3.3.2.3 Commissioning Test for STO Applications in Automatic Restart Mode.</u>

**NOTICE**

If the functional test fails, safe operation cannot be guaranteed.

**WARNING**

##### COMPONENT FAILURE IN FUNCTIONS RELATED TO SAFETY

If a component failure occurs in functions related to safety, the drive must be replaced by authorized personnel.

l It is not allowed to modify or repair the safety circuitry in any way.

## 3.5 Specifications

### 3.5.1 Functional Safety Standards and Performance

All safety functions in the iC7 drives meet the requirements of the standards listed in this chapter.

<span id="page-16"></span>

For STO cables (X31 and X32) with lengths above 30 m (98.4 ft) or cables which are located outside of a building, the safety specifications are only valid for shielded cables.

**Table 8: Functional Safety Standards and Performance**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Directive or Standard</strong></th><th><strong>Version</strong></th></tr>
<tr><td rowspan="5"><strong>European Union directives</strong></td><td rowspan="2">Machinery Directive (2006/42/EC)</td><td>EN ISO 13849-1:2015, EN ISO 13849-2:2012</td></tr>
<tr><td>EN IEC 61800-5-2:2007</td></tr>
<tr><td rowspan="2">EMC Directive (2014/30/EU)</td><td>EN IEC 61800-3:2018 – second environment</td></tr>
<tr><td>EN IEC 61326-3-1:2017</td></tr>
<tr><td>Low Voltage Directive (2014/35/EU)</td><td>EN IEC 61800-5-1:2017</td></tr>
<tr><td rowspan="2"><strong>Safety standards</strong></td><td>Safety of Machinery</td><td>EN ISO 13849-1:2023, IEC 60204-1:2018</td></tr>
<tr><td>Functional Safety</td><td>IEC 61508-1:2010, IEC 61508-2:2010,<br>EN IEC 61800-5-2:2017</td></tr>
<tr><td rowspan="2" colspan="2"><strong>Safety function</strong></td><td>EN IEC 61800-5-2:2017 Safe Torque<br>Off (STO)</td></tr>
<tr><td>IEC 60204-1:2018 Stop Category 0</td></tr>
<tr><td rowspan="13"><strong>Safety performance</strong></td><td colspan="2"><strong>EN ISO 13849-1:2023</strong></td></tr>
<tr><td>Category</td><td>Cat 3</td></tr>
<tr><td>Coverage of diagnostic (functional) test</td><td>&gt;90% (Medium)</td></tr>
<tr><td>Performance Level</td><td>Up to PL e</td></tr>
<tr><td>Mean Time to Dangerous Failure</td><td>High (100 years per channel)</td></tr>
<tr><td colspan="2"><strong>IEC 61508:2010</strong></td></tr>
<tr><td>Safety Integrity Level</td><td>Up to SIL 3</td></tr>
<tr><td>Probability of Dangerous Failure per Hour</td><td>PFH: &lt; 8 FIT</td></tr>
<tr><td>Probability of Dangerous Failure on De-mand</td><td>PFD: &lt; 5·10<sup>-4</sup></td></tr>
<tr><td>HFT</td><td>Hardware Fault Tolerance = 1</td></tr>
<tr><td>Subsystem Classification</td><td>Type A</td></tr>
<tr><td>Proof Test Interval T1</td><td>20 years</td></tr>
<tr><td>Mission time TM</td><td>20 years</td></tr>
<tr><td rowspan="2">Reaction time</td><td>Input to output response time</td><td>&lt; 30 ms</td></tr>
<tr><td>Internal fault reaction time of the drive</td><td>&lt; 1 s</td></tr>
<tr><td>Mode of operation</td><td colspan="2">High demand, Low demand, and Continuous</td></tr>
</table>
</div>

### 3.5.2 Technical Data

Control input and outputs are galvanically isolated from supply voltage (PELV) and other high voltage terminals, unless otherwise specified.

**Table 9: 24 V Digital Input for STO Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Input type</td><td>Single-ended/floating</td></tr>
<tr><td>Logic</td><td>PNP</td></tr>
</table>
</div>

<span id="page-17"></span>

iC7-Aqua and iC7-HVACR Functional Safety > Operating Guide > Functional Safety with STO, Not Upgradable (+BEG1)

**Table 9: 24 V Digital Input for STO Input -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Voltage level</td><td>0–24 V DC</td></tr>
<tr><td>Voltage level, logic 0 PNP</td><td>&lt;5 V</td></tr>
<tr><td>Voltage level, logic 1 PNP</td><td>&gt;11 V</td></tr>
<tr><td>Maximum voltage on input @ functional</td><td>30 V</td></tr>
<tr><td>Maximum voltage on input @ safe state</td><td>60 V</td></tr>
<tr><td>Input current</td><td>8 mA &gt; Ic &gt; 5 mA @ 24 V</td></tr>
<tr><td>Equivalent input resistance</td><td>3 kΩ &lt; Ri &lt; 4.7 kΩ @ 24 V</td></tr>
<tr><td>Isolation</td><td>Functional</td></tr>
<tr><td>Reverse polarity protection</td><td>Yes</td></tr>
<tr><td>Maximum input current off-state</td><td>0.1 mA</td></tr>
</table>
</div>

**Table 10: 24 V Digital Outputs for STO Feedback**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Output type</td><td>Sink/source</td></tr>
<tr><td>Voltage rating</td><td>24 V DC open collector/60 V maximum</td></tr>
<tr><td>Current rating</td><td>50 mA</td></tr>
<tr><td>Isolation</td><td>Functional</td></tr>
<tr><td>Overload protection</td><td>Yes</td></tr>
<tr><td>Reverse polarity protection</td><td>Yes</td></tr>
<tr><td>ON state voltage</td><td>&gt;17.4 V</td></tr>
<tr><td>Off state leakage current</td><td>0.1 mA</td></tr>
</table>
</div>

**Table 11: Auxiliary Voltages**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td rowspan="2">24 V output, functional safety (X31, X32)</td><td>Output voltage</td><td>24 V ±15%</td></tr>
<tr><td>Maximum load</td><td>100 mA</td></tr>
</table>
</div>

### 3.5.3 Operating Conditions

**Table 12: Operating Conditions for Functional Safety**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Operating temperature</td><td>According to the drive specifications.</td></tr>
<tr><td>Storage temperature</td><td>-40 °C...+70 °C (-40 °F...+158 °F)</td></tr>
<tr><td>Air humidity</td><td>According to the drive specifications (non-condensing).</td></tr>
<tr><td>Operating altitude</td><td>According to the drive specifications.</td></tr>
<tr><td>Environmental conditions</td><td>The product must be installed in an environment corresponding to<br>EN IEC 61800-5-1:2017 PD2 – non-condensing.<br>For PD2 condensing environments, the product must be installed in IP54/NEMA 12 cabi-net as per EN IEC 60529 AMD 2:2013, or equivalent.</td></tr>
</table>
</div>

<span id="page-18"></span>

Check the operating conditions for each drive from the product-specific design guide or operating guide. Latest versions of Danfoss [product guides are available for download at https://www.danfoss.com/en/service-and-support/documentation/.](https://www.danfoss.com/en/service-and-support/documentation/)

### 3.5.4 Cable Specifications

**Table 13: Cable Sizing for Connectors X31, X32**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Wire type</strong></th><th><strong>Cross-section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Stripping length [mm (in)]</strong></th></tr>
<tr><td>Solid</td><td>0.5–1.5 (24–16)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible</td><td>0.5–1.5 (24–16)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible with ferrule w/o plastic sleeve</td><td>0.5–1.5 (24–16)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible with ferrule w plastic sleeve</td><td>0.5 (24)</td><td>10 (0.4)</td></tr>
</table>
</div>

<span id="page-19"></span>

<span id="page-20"></span>

![](_img/p0020-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
