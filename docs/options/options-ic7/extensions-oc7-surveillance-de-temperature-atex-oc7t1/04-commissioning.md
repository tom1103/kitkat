# 4 Commissioning

## 4.1 Commissioning the Drive

1. For commissioning the STO, follow the instructions in the section **Commissioning** of the product-specific functional safety operating guide or installation guide.

   - a. Read and understand the safety instructions.

   - b. Activate the STO.

   - c. Set the parameters (automatic or manual restart).

   - d. Perform STO commissioning test.

   - e. Ensure system configuration security.

2. Test the correct function of the ATEX Temperature Monitor OC7T1 by simulation of the sensor resistance at terminals T5 and T6. Perform this test at maintenance services.

   - a. Perform a short-circuit test: Resistance 20 Ω in parallel to sensor terminals T5 and T6.

   - b. Perform a line interruption test: Disconnect the sensor line at terminal T5 or T6.

   - c. Perform a temperature test: Increase resistance 50–1500 Ω to 4000 Ω. The tripping function is stated in the control panel and can be reset manually when the failure is removed. The output states of T1/T2 (STO A+ and STO B+) and T3 (Logic out) must be as shown in the illustration <u>Figure 9. Pay attention to the ambient conditions, see Specifications.</u>

## 4.2 Operation and Maintenance

### 4.2.1 Testing

Test the safety function with regular intervals.

Test within the required maintenance cycle of the plant.

For recurring examinations of electrical systems in hazardous areas, the inspection period must be kept within 3 years. The safety test recognizes 1 fault (1oo1 - 1 out of 1). One fault between safety tests can cause loss of protection.

### 4.2.2 Monitoring Sensor Resistance

![](_img/p0024-19.png){width=561px}

**Figure 9: Monitoring of Sensor Resistance**

- 1 Sensor wiring short circuit.

- 2

- The device will automatically restart after a power interruption.

<span id="page-25"></span>

A current continuously monitors the resistance of the sensors. In cold state, the resistance is <250 Ω per sensor (sensor circuit <1.5 kΩ). The output to terminals T1 and T2 is high=1. The resistance of the sensor rises rapidly at nominal response temperature TNF. At a resistance of 3–4 kΩ, output to terminals T1 and T2 changes to low=0. The devices also switch off if the sensor wire short-circuits (<20 Ω, or if the sensor or wire is interrupted. It switches back on automatically when the temperature has decreased by approximately 5 °C (9 °F).

Depending on the number of sensors, the following tripping and release temperatures are achieved with respect to TNF (nominal response temperature of the sensors).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Trip temperatures</strong></th><th><strong>Release temperatures</strong></th></tr>
<tr><td>3 sensors in series</td><td>TNF+5 K</td><td>TNF-5 K</td></tr>
<tr><td>6 sensors in series</td><td>TNF</td><td>TNF-20 K</td></tr>
</table>
</div>

## 4.3 Parameter Setup

### 4.3.1 Safe Torque Off Functionality

The desired Safe Torque Off functionality is specified in parameter 7.3.1 Safe Torque Off Response. The default value of this parameter is Fault. It is possible to set this value to Warning.

- Fault: The drive coasts. Reset the fault manually (via bus, digital I/O, or by the control panel), for resuming motor operation when the STO is no longer active.

- Warning: The drive coasts, but resumes operation when STO is no longer active.

If STO is activated by the ATEX Temperature Monitor OC7T1, this event detail is shown: ATEX Temperature Monitor activated the STO. Check motor temperature and PTC wiring.

IMPORTANT: When selecting a warning instead of a fault, automatic restart is enabled. Dependent on the iC7 drive variant (Functional safety upgradable or not upgradable), refer to the sections Configuring Restart and Acknowledgment Behavior or Automatic/Manual Restart Behavior in the functional safety operating guide for the drive in use:

- <u>[iC7-Automation Functional Safety Operating Guide (danfoss.com)](https://assets.danfoss.com/documents/latest/457444/AQ319741840653en-000501.pdf)</u>

- <u>[iC7 Series Air-cooled and Liquid-cooled System Modules Functional Safety Operating Guide](https://assets.danfoss.com/documents/latest/601564/AQ477043679710en-010501.pdf)</u>

<span id="page-26"></span>
