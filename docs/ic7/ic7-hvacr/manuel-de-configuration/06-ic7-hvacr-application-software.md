# 6 iC7-HVACR Application Software

## 6.1 Basic Functions

### 6.1.1 I/O Control and Statuses

Depending on the hardware configuration of the drive, digital and analog inputs as well as digital, analog, and relay outputs are available. The I/Os can be configured and used to control the application from the drive.

If functional extension options are installed in the drive, the relevant parameters and I/O selections are automatically visible in the parameter structure.

### 6.1.2 Reference Handling

References from multiple sources can be defined, depending on the needs of the application.

Reference sources are:

- Analog inputs

- Digital inputs as pulse input

- Fieldbus

- Up to 8 speed presets, 4 torque presets, or 8 process presets, each individually configurable (selectable by parameter, fieldbus, or digital inputs)

- Local reference from control panel

- Logic reference

Reference signals can be individually configured and scaled for every operating mode (speed, torque, and process). They can be added, subtracted, and multiplied, generating the reference to the drive.

### 6.1.3 Ramps

Ramps provide a constant acceleration and deceleration. In addition, the drive supports pump-specific ramps, which are useful for lubrication-sensitive pumps and for protecting check valves from rapid closure.

### 6.1.4 Limit Rotation Direction

The motor can be preset to run in 1 rotational direction only (positive or negative), avoiding unintended rotation direction.

### 6.1.5 Speed Bypass

Specific motor speeds can be bypassed during operation. The feature helps to minimize or avoid mechanical resonance of the machine, limiting the vibration and noise of the system.

### 6.1.6 Flying Start

Flying start enables the drive to synchronize to a freely spinning motor, before taking control of the motor. Taking over control of the motor at the actual speed minimizes mechanical stress to the system. This feature is relevant in fan and centrifuge applications, for example.

### 6.1.7 Undervoltage Control

The undervoltage control feature enables the drive to remain in control in the event of a power outage if there is sufficient energy in the system, such as inertia or when lowering a load. The function allows a controlled stop of the machine.

<span id="page-29"></span>

### 6.1.8 Motor Preheating

In cold and damp environments, the motor must be preheated to avoid condensation and cold starts. The feature DC Start generates a DC current through the motor windings, keeping the temperature above the surrounding temperature.

## 6.2 Controllers

### 6.2.1 Speed Controller

A built-in speed controller provides accurate control of the rotational speed of the motor.

The speed controller does not require an external sensor for measuring the feedback signal. This allows easy installation and commissioning and eliminates the risk of defective sensors.

### 6.2.2 Process Controller

The process controller can control a process in a system where a constant pressure, flow, or temperature is needed, for example. Feedback from the application is connected to the drive, providing the actual process value. The controller ensures that the output matches the desired speed reference. The reference source and the feedback signals are converted and scaled to the actual values controlled. The controller provides full PID control, which includes PID parameter configuration, and is optimized by the built-in autotuning function.

## 6.3 HVAC and Refrigeration Features

### 6.3.1 Signal Converter

The drive can convert an input signal of a sensor to be used as an input to the process controller feedback signal, or as a readout. There are 3 configurable converters that can run at the same time. The conversions available are:

- **Pressure to flow via K-factor** : used to convert air pressure to flow in fan applications.

- **Pressure to temperature via refrigeration tables** : used to convert pressure to temperature in compressor applications.

### 6.3.2 Auxiliary PID with Autotuning

In addition to controlling, for example, the flow or pressure for a pump, the drive offers 3 auxiliary PID controllers. The auxiliary PID controllers can be used to control external valves without external control hardware.

The PID includes autotuning, making setup easy for the application.

### 6.3.3 Wet Bulb Temperature Reference and Dew Point

The wet bulb temperature reference and dew point feature is for controlling the setpoint of the process controller, ensuring an optimal cooling versus efficiency performance of the chiller. It is used in, for example, cooling towers.

Additionally, the dew point is calculated and given as a status for further use.

### 6.3.4 Initial, Final, and Check Valve Ramps

In addition to standard motor ramps, the drive provides extended ramp support to optimize use with pumps and compressors.

- The initial ramp enables a fast ramp-up to a minimum speed to avoid running below minimum speed for too long.

- The check valve ramp prevents water hammering when stopping the pump, by ensuring slow pump speed ramp-down just as the check valve is almost shut.

- The final ramp prevents running at low speed for too long.

### 6.3.5 Valve Fault Detection

The valve fault detection feature monitors a valve or actuator. It compares the control signal with the feedback signal from the valve or actuator. A mismatch indicates a jammed or stopped control motor of the valve or actuator.

<span id="page-30"></span>

### 6.3.6 Dry Run

The dry-run feature continuously monitors the pump and makes sure that the pump does not run dry on the suction side.

### 6.3.7 No-Flow Curve

A no-flow curve can be generated by a built-in power curve generation feature, or alternatively, by adding information on 2 load points on the pump curve. The curve provides the foundation for functionality related to the no-flow or low-flow conditions.

### 6.3.8 Sleep Mode

The sleep mode feature enables energy savings by not energizing the motor, when there is no need for flow. It still monitors and secures the needed pressure of the system and wakes up when flow is required.

### 6.3.9 End of Curve

If the drive detects that a given setpoint cannot be reached, for example, if there is a leakage in the pipe, it provides a message that it is not possible to reach the setpoint, and appropriate actions can be selected.

### 6.3.10 Low Reference Monitor

The low reference monitor is an energy-saving feature, which prevents energizing the motor, if it is not required. The feature detects if the speed is below a specified reference limit, and if it is, the motor is de-energized.

### 6.3.11 Run Permissive

The run permissive feature prevents the motor from starting before external conditions are fulfilled, for example, a valve is to be opened before the pump is started.

### 6.3.12 Multi-Pump Control

The drive offers a multi-pump control, enabling control of staging up to 5 fixed-speed pumps to provide an optimum output from the pumps. The use of each pump is managed to ensure a balanced run-time of the pumps.

### 6.3.13 Fire Mode

The fire mode feature secures continued operation of critical equipment by overriding faults and stop commands if a fire or other critical situation occurs. It is typically used with smoke extraction fans, stairwell pressurization fans, or fire pumps.

## 6.4 Motor Control Features

### 6.4.1 Motor Types

The drive supports standard available motors, such as:

- Induction motors (IM)

- Permanent magnet motors (PM)

### 6.4.2 Torque Characteristics

Different load characteristics are supported to match the actual application needs:

- **Variable torque:** Typical load characteristic of fans and centrifugal pumps, where the load is proportional to the square of the speed. This is the default torque characteristic.

- **Constant torque:** Load characteristic used in machinery where torque is needed across the full speed range. Typical applications are positive displacement pumps and compressors.

<span id="page-31"></span>

### 6.4.3 Motor Control Principles

Different control principles can be selected to control the motor, matching the needs of the application:

- U/f control for simple open-loop operation.

- VVC+ (Voltage Vector Control), in both open and closed loop, for general-purpose application needs.

### 6.4.4 Motor Nameplate Data

Typical motor data for the drive are preset at the factory, matching the size of the drive. The preset data allow operation of most motors. During commissioning, actual motor data are entered in the settings of the drive to optimize motor control.

### 6.4.5 Automatic Motor Adaptation (AMA)

Automatic Motor Adaptation (AMA) optimizes motor parameters for improved shaft performance and energy efficiency. Based on motor product label data and measurements of the motor at standstill, key motor parameters are recalculated to fine-tune the motor control algorithm.

### 6.4.6 Automation Energy Optimization (AEO)

The Automatic Energy Optimization (AEO) feature optimizes control with focus on lowering energy consumption at the actual load point.

### 6.4.7 Braking of Load

#### 6.4.7.1 Overview of Braking of Load

For controlled load braking performed by the drive, various functions can be used. The specific function is selected based on the application and how fast the load has to be stopped.

#### 6.4.7.2 Overvoltage Control (OVC)

If braking time is not critical or the load is varying, the overvoltage control (OVC) feature can be used to control the stopping of the application. The drive extends the ramp-down time when it is not possible to brake within the defined ramp-down period. This feature must not be used in high-inertia systems or applications where continuous braking is required.

#### 6.4.7.3 DC Brake

The DC brake feature is useful when braking at low speed. The drive offers configurable DC-braking for induction motor control. It injects a user-defined DC current.

#### 6.4.7.4 AC Brake

In applications where the operation of the motor is non-cyclic, AC braking can be used to shorten the braking time. Excess energy is dissipated by increasing losses in the motor during braking. Performance is motor type dependent and offers best performance on induction motors.

#### 6.4.7.5 DC Hold

The drive offers the possibility to configure the feature DC Start for DC holding before entering normal motor control.

## 6.5 Protection Features

### 6.5.1 Grid Protection

The drive protects the application against conditions in the power grid that can affect proper operation. The grid is monitored for phase imbalance and phase loss. When the imbalance exceeds specified limits, the drive issues a configurable response and appropriate actions can be taken.

<span id="page-32"></span>

The supply frequency is also monitored, and when it is outside acceptable limits, the drive responds in the configured way. Furthermore, the drive offers protections against low and high voltages.

### 6.5.2 Drive Protection

The drive monitors and protects itself at all times.

Built-in temperature sensors measure the temperature of relevant components. If the temperature is close to the maximum, derating of operational parameters is applied to keep the application running, though at a lower performance level. If the temperature is outside the allowed operating range, the drive stops operation.

The motor current is continuously monitored on all 3 phases. If there is a short circuit between 2 phases, or to ground, the drive detects the short circuit and immediately turns off. If the output current is exceeding its nominal values during operation for longer periods than allowed, the overload capability is reduced until the conditions are restored.

The DC-link voltage of the drive is monitored. If it exceeds critical levels, the drive issues a warning. If the situation is not resolved, the drive stops operation.

### 6.5.3 Motor Protection

The drive provides various features to protect the motor, and indirectly the application.

The output current measurement provides information to protect the motor. Overcurrent, short circuit, ground faults, and lost motor phase connections can be detected and relevant protections initiated.

The monitoring of speed, current, and torque limits provides an extra protection for the motor and the application. Under extreme load conditions, it also provides motor stall protection.

Locked-rotor protection secures that the drive does not start when the rotor of the motor is blocked.

Motor thermal protection is provided either as a calculation of the motor temperature based on the actual load, or by external temperature sensors connected to the drive. Supported sensor types are Pt100, Pt1000, Ni1000, KTY84, and KTY81.

### 6.5.4 Protection of External Filters

The drive can also monitor the temperature of externally connected filters.

### 6.5.5 Automatic Derating

Automatic derating of the drive allows continued operation even if the nominal operation conditions are exceeded. It is a response to exceeded limits in the grid, motor, and self protection features of the drive. Typical factors affecting operation are high temperature, high DC-link voltage, high motor load, or operation close to 0 Hz. Derating is typically applied as a reduction in switching frequency or change in switching pattern, resulting in lower thermal losses.

## 6.6 Monitoring, Logging, and History Log

### 6.6.1 Monitoring Features

The drive offers a wide range of monitoring features that provide information of actual operating conditions. Some examples are:

##### Speed monitoring

The motor speed can be monitored during operation. If the speed exceeds minimum or maximum limits, a notification is triggered and appropriate actions can be initiated.

##### Temperature monitoring

Temperatures of the drive and external connected sensors can be monitored. The temperature monitoring feature enables monitoring the operational conditions of the drive and the related application.

<span id="page-33"></span>

##### Grid monitoring

During operation, the drive is able to monitor the grid conditions. It measures the grid voltage for each supply phase and the grid frequency, and calculates the grid voltage imbalance and total harmonic distortion (THDv).

### 6.6.2 Event Log

An event log provides access to the latest registered warnings and faults, providing relevant information for analysis of the events that occur in the drive.

### 6.6.3 Logging and Storage of Data

Logging of operational data from the drive and the related process is possible during running. Logging can be continuous or triggered by specific events. Data is transferred directly to MyDrive Insight. This feature provides the opportunity to collect data for a detailed analysis of operation and the events happening during operation.

### 6.6.4 Preventive Maintenance

Elements in the application must be inspected and serviced periodically because of wear and tear during operation. For example, motor bearings, feedback sensors, seals, and filters are subject to wear and must be serviced or replaced. With preventive maintenance, the service intervals can be programmed into the drive. The drive issues a warning when maintenance is required.

10 preventive maintenance items can be programmed into the drive. The following information must be specified for each item:

- The type of the trigger that activates the maintenance (for example Running hours)

- Maintenance interval (for example 1000 hours)

The parameters can also be set individually via fieldbus.

## 6.7 Security Features

NOTE: Do not connect the drive directly to the internet, as end-to-end connectivity is not secured via Danfoss software tools. It is recommended that drives are installed by authorized and educated personnel, who are aware of the security risks in networks and can mitigate threats in the network. Typically, the drive can be accessed and configured by anyone with physical access.

The drive provides the following cybersecurity features:

- Secure boot chain

- Signed and encrypted firmware and application software

- Secure software updates

- License verification

- Secure connectivity for all communication interfaces

## 6.8 Software Tools

### 6.8.1 Overview

Danfoss offers a suite of desktop software tools which have been designed to provide easy operation and the highest level of customization of variable frequency drives.

The MyDrive® tools support the entire lifecycle of the drive, from system design to service. Some of the tools are available free of charge, and some require a subscription.

For more information about the MyDrive® tools, see MyDrive® documentation and <u>[https://suite.mydrive.danfoss.com/.](https://suite.mydrive.danfoss.com/)</u>

<span id="page-34"></span>

### 6.8.2 MyDrive® Select

MyDrive® Select performs frequency converter sizing based on calculated motor load currents, ambient temperature, and current limitations. The sizing results are available in graphical and numerical format, and include calculations of efficiency, power losses, and inverter load currents. The resulting documentation is available in .pdf or .xls format, and can be imported to MyDrive® Harmonics for evaluation of the harmonic distortion, or validation of compliance towards most recognized harmonic norms and recommendations.

[MyDrive® Select is available as a web-based tool at select.mydrive.danfoss.com](https://select.mydrive.danfoss.com) and as a mobile device app that can be downloaded from app stores.

### 6.8.3 MyDrive® Harmonics

MyDrive® Harmonics estimates the benefits of adding harmonic mitigation solutions to an installation and calculates system harmonic distortion. The evaluation can be done both for new installations and when extending an existing installation.

The free version provides a fast overview of the expected general performance of the system. The expert version of MyDrive® Harmonics requires a subscription, which opens up more features, including the possibility to save and share harmonic projects, import projects from MyDrive® Select, and the possibility to add Danfoss harmonic mitigation products.

[MyDrive® is available as a web-based tool at https://harmonics.mydrive.danfoss.com.](https://harmonics.mydrive.danfoss.com)

### 6.8.4 MyDrive® Energy

MyDrive® Energy combines drive system energy calculation and efficiency classification functionalities in 1 tool. It uses basic system parameters to generate efficiency metrics and estimate potential energy savings and CO₂ reduction for drive systems.

- The Efficiency Calculator (formerly MyDrive® ecoSmart) follows IEC 61800-9-2 standards for IE and IES class definitions, and calculates efficiency class and part load efficiency for Danfoss drives.

- The Energy Calculator enables system-level efficiency assessments, and analyzes energy consumption and savings. Additional parameters such as energy costs, CO₂ emissions, and system-specific load profiles can be added to obtain more precise results.

MyDrive® Energy is available as a web-based tool at <u>[https://energy.mydrive.danfoss.com/.](https://energy.mydrive.danfoss.com/)</u>

### 6.8.5 MyDrive® Insight

MyDrive® Insight is a software tool for commissioning, engineering, and monitoring drives. MyDrive® Insight can be used to configure parameters, upgrade software, and set up functional safety features and condition-based monitoring.

[MyDrive® Insight is available for download at https://suite.mydrive.danfoss.com/.](https://suite.mydrive.danfoss.com/)

##### Logic

The Logic feature in MyDrive® Insight enables the customization and control of drives through a graphical user interface without the need for a separate programming tool. It allows for conditional controls, fault detection and diagnostics, and the creation of sequencing and interlocking logic. Programmable function blocks with inputs and outputs can be connected to control the digital or analog outputs of the drive. For more information, see _MyDrive® Insight Logic Feature Application Guide_ .

<span id="page-35"></span>
