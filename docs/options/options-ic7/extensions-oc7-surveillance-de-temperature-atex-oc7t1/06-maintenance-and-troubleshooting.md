# 6 Maintenance and Troubleshooting

## 6.1 Maintenance

Performing repair work on the iC7 Series ATEX Temperature Monitor OC7T1 option is not allowed. If the option requires maintenance or replacement, contact Danfoss.

Observe EN 60079-17 Explosive atmospheres - Part 17: Electrical installations, inspection, and maintenance for the proof test interval (≤3 years) for electrical equipment.

## 6.2 Troubleshooting

### 6.2.1 Safe Use of STO Function

IMPORTANT: For the correct and safe use of the STO function, follow the related information and instructions in the functional safety operating guide for the drive in use:

- <u>[iC7-Automation Functional Safety Operating Guide (danfoss.com)](https://assets.danfoss.com/documents/latest/457444/AQ319741840653en-000501.pdf)</u>

- <u>[iC7 Series Air-cooled and Liquid-cooled System Modules Functional Safety Operating Guide](https://assets.danfoss.com/documents/latest/601564/AQ477043679710en-010501.pdf)</u>

### 6.2.2 Testing the Sensor Circuit and Relay Function

**WARNING**

#### AUTOMATIC RESTART

If parameter 7.3.1 Safe Torque Off Response is set to Warning (automatic restart), the motor restarts automatically when the conditions of the PTC circuit and/or emergency stop circuit have returned to normal.

l Verify parameter settings before testing the sensor circuit and relay function.

1. Test the resistance in the sensor circuit.

The resistance between terminals T5 and T6 must be 50 Ω <R <1500 Ω. The voltage between T5 and T6 must be <2.5 V with the resistors attached.

2. Test the relay function.

If terminal T1–T2 is open, the voltage level of both terminals T1 and T2 changes to low=0. The terminal voltage between T5 and T6 must be approximately 9 V.

<span id="page-29"></span>
