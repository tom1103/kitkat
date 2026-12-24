# Configuring Condition-based Monitoring in the Drive

Condition-based monitoring in Danfoss iC7 drives continuously monitors the application condition and performance to detect potential mechanical, motor, or application failures before they occur. Monitoring enables planning for service based on drive condition in addition to regular maintenance.

There are 3 functions in condition-based monitoring. All monitoring functions can be enabled and run simultaneously.

- **Motor stator winding monitoring:** For this type of monitoring capability, additional equipment is not required. Damage caused by motor stator winding insulation occurs over time. Stator winding monitoring detects inter-turn short circuits or imbalances in motor winding in the drive.

- **Load envelope:** For this type of monitoring capability, additional equipment is not required. The mechanical load of an application is monitored by comparing the current load curve with the reference load curve based on data gathered during commissioning. Monitoring detects both overload and underload deviations.

- **Sensor monitoring:** For this type of monitoring capability, install sensors. Although any type of sensor can be selected, vibration sensors are typically used. Sensor monitoring detects unbalanced misalignments, looseness, or resonance problems via RMS sensors, or bearing problems via peak-peak sensors.

Motor stator winding monitoring is included in the drive as standard. To get the other condition-based monitoring features, select Cond. Based Monitor - Standard (+DD30) when ordering the drive.

To set up motor stator winding monitoring, follow these general steps. For detailed configuring instructions, see the _iC7 Condition-based Monitoring Application Guide_ .

1. Configure the baseline.

A baseline signature is required to determine any deterioration in the stator winding, load operating point, or vibration or sensor level of the application. A baseline is recorded for each of the CBM functions, regardless of whether the function is enabled.

<span id="page-85"></span>

The baseline is created during normal operation of the application. The drive records signal data within a speed interval in order to form the baseline. The speed range is defined during baseline configuration. The baseline stops when it reaches the defined window or is interrupted.

2. Generate the threshold.

Thresholds are created from recorded baseline values because condition-based monitoring detects deviations from normal operation over time. For stator winding monitoring, the default threshold generation and selection of parameters must not be changed.

3. Start monitoring.

It is possible to define activation stages for warnings and faults. Condition-based monitoring uses the following fault and warning color codes:

- ¢ **Green:** Condition-based monitoring did not observe operation conditions where actual values crossed the defined thresholds levels. There are no fault, warning, or info notifications.

- ¢ **Blue:** The first indication of a stage 1 warning is visible, and an info event is issued. The stage 1 warning is a notification to plan for maintenance operations. Condition-based monitoring and drive operation continue.

- ¢ **Orange:** A clear indication of a stage 2 warning is visible and a warning event is issued. The stage 2 warning is a notification to act as soon as possible before the warning becomes critical. Condition-based monitoring and drive operation continue.

- ¢ **Red:** A fault has occurred and stopped the drive. Condition-based monitoring continues.
