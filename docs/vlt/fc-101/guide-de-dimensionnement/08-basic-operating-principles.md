# 8 Basic Operating Principles

## 8.1 Introduction

This chapter provides an overview of the primary assemblies and circuitry of a Danfoss VLT® drive. It describes the internal electrical and signal processing functions. A description of the internal control structure is also included.

## 8.2 Overview of Drive Controls

A drive is an electronic controller that supplies a regulated amount of AC power to a 3-phase inductive motor. By supplying variable frequency and voltage to the motor, the drive varies the motor speed or maintains a constant speed as the load on the motor changes. Also, the drive can stop and start a motor without the mechanical stress associated with a line start.

In its basic form, the drive can be divided into 4 main areas:

- A rectifier consisting of SCRs or diodes that convert 3-phase AC voltage to pulsating DC voltage.

- A DC link consisting of inductors and their capacitor banks that stabilize the pulsating DC voltage.

- An inverter using IGBTs to convert the DC voltage to variable voltage and variable frequency AC.

- A control area consisting of software that runs the hardware to produce the variable voltage that controls and regulates the AC motor.

![](_img/p0091-11.png){width=684px}

**Figure 88: Internal Processing**

- **1** Rectifier (SCR/diodes) **2** DC link (DC bus) **3** Inverter (IGBTs) **4** Control area

## 8.3 Control Structures

### 8.3.1 Introduction

There are 2 control modes for the drive:

- Open loop.

- Closed loop.

Select [0] Open loop or [1] Closed loop in parameter 1-00 Configuration Mode.

<span id="page-92"></span>

### 8.3.2 Control Structure Open Loop

![](_img/p0092-02.png){width=684px}

**Figure 89: Open-loop Structure**

In the configuration shown in <u>Figure 89, parameter 1-00 Configuration Mode is set to [0] Open loop. The resulting reference from the</u> reference handling system or the local reference is received and fed through the ramp limitation and speed limitation before being sent to the motor control. The output from the motor control is then limited by the maximum frequency limit.

### 8.3.3 PM/EC+ Motor Control

The Danfoss EC+ concept provides the possibility for using high-efficient PM motors (permanent magnet motors) in IEC standard enclosure sizes operated by Danfoss drives.

The commissioning procedure is comparable to the existing one for asynchronous (induction) motors by using the Danfoss VVC+ PM control strategy.

Customer advantages:

- Free choice of motor technology (permanent magnet or induction motor).

- Installation and operation are as known on induction motors.

- Manufacturer independent when selecting system components (for example, motors).

- Best system efficiency by selecting the best components.

- Possible retrofit of existing installations.

- Power range: 45 kW (60 hp) (200 V), 0.37–90 kW (0.5–121 hp) (400 V), 90 kW (125 hp) (600 V) for induction motors and 0.37–22 kW (0.5–30 hp) (400 V) for PM motors.

Current limitations for PM motors:

- Currently only supported up to 22 kW (30 hp).

- LC filters are not supported with PM motors.

- Kinetic backup algorithm is not supported with PM motors.

- Support only complete AMA of the stator resistance Rs in the system.

- No stall detection (supported from software version 2.80).

### 8.3.4 Local (Hand On) and Remote (Auto On) Control

The drive can be operated manually via the local control panel (LCP) or remotely via analog/digital inputs or serial bus. If allowed in parameter 0-40 [Hand on] Key on LCP, parameter 0-44 [Off/Reset] Key on LCP, and parameter 0-42 [Auto on] Key on LCP, it is possible to start and stop the drive via LCP by pressing [Hand On] and [Off/Reset]. Alarms can be reset via the [Off/Reset] key.

<span id="page-93"></span>

![](_img/p0093-01.png){width=684px}

**Figure 90: LCP Keys**

Local reference forces the configuration mode to open loop, independent on the setting of parameter 1-00 Configuration Mode. Local reference is restored at power-down.

### 8.3.5 Control Structure Closed Loop

The internal controller allows the drive to become a part of the controlled system. The drive receives a feedback signal from a sensor in the system. It then compares this feedback to a setpoint reference value and determines the error, if any, between these 2 signals. It then adjusts the speed of the motor to correct this error.

For example, consider a pump application where the speed of a pump is to be controlled to ensure a constant static pressure in a pipe. The static pressure value is supplied to the drive as the setpoint reference. A static pressure sensor measures the actual static pressure in the pipe and supplies this data to the drive as a feedback signal. If the feedback signal is greater than the setpoint reference, the drive slows the pump down to reduce the pressure. In a similar way, if the pipe pressure is lower than the setpoint reference, the drive automatically speeds the pump up to increase the pressure provided by the pump.

![](_img/p0093-07.png){width=684px}

**Figure 91: Control Structure Closed Loop**

While the default values for the closed-loop controller of the drive often provide satisfactory performance, the control of the system can often be optimized by adjusting parameters.

### 8.3.6 Feedback Conversion

In some applications, it may be useful to convert the feedback signal. One example of this is using a pressure signal to provide flow feedback. Since the square root of pressure is proportional to flow, the square root of the pressure signal yields a value proportional to the flow. See the <u>Figure 92.</u>

![](_img/p0093-12.png){width=684px}

**Figure 92: Feedback Signal Conversion**

<span id="page-94"></span>

### 8.3.7 Reference Handling

Details for open-loop and closed-loop operation.

![](_img/p0094-03.png){width=684px}

**Figure 93: Block Diagram Showing Remote Reference**

The remote reference consists of:

- Preset references.

- External references (analog inputs and serial communication bus references).

- The preset relative reference.

- Feedback-controlled setpoint.

Up to 8 preset references can be programmed in the drive. The active preset reference can be selected using digital inputs or the serial communications bus. The reference can also be supplied externally, most commonly from an analog input. This external source is selected by 1 of the 3 reference source parameters (parameter 3-15 Reference 1 Source, parameter 3-16 Reference 2 Source, and parameter 3-17 Reference 3 Source). All reference resources and the bus reference are added to produce the total external reference. The external reference, the preset reference, or the sum of the 2 can be selected to be the active reference. Finally, this reference can by be scaled using parameter 3-14 Preset Relative Reference.

The scaled reference is calculated as follows:

Where X is the external reference, the preset reference or the sum of these and Y is parameter 3-14 Preset Relative Reference in [%].

If Y, parameter 3-14 Preset Relative Reference, is set to 0%, the reference is not affected by the scaling.

<span id="page-95"></span>

### 8.3.8 Tuning the Drive Closed-loop

Once the drive's closed-loop controller has been set up, test the performance of the controller. Often, its performance may be acceptable using the default values of parameter 20-93 PI Proportional Gain and parameter 20-94 PI Integral Time. However, sometimes it may be helpful to optimize these parameter values to provide faster system response while still controlling speed overshoot.

### 8.3.9 Adjusting the Manual PI

**1.** Start the motor.

**2.** Set parameter 20-93 PI Proportional Gain to 0.3 and increase it until the feedback signal begins to oscillate. If necessary, start and stop the drive or make step changes in the setpoint reference to attempt to cause oscillation.

**3.** Reduce the PI proportional gain until the feedback signal stabilizes.

**4.** Reduce the proportional gain by 40–60%.

**5.** Set parameter 20-94 PI Integral Time to 20 s and reduce it until the feedback signal begins to oscillate. If necessary, start and stop the drive or make step changes in the setpoint reference to attempt to cause oscillation.

**6.** Increase the PI integral time until the feedback signal stabilizes.

**7.** Increase the integral time by 15–50%.

<span id="page-96"></span>
