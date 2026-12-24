# 8.4 Multi-motor Plug-in

## 8.4.1 Overview of Multi-motor Plug-in

In applications where 1 drive controls multiple motors/fans, a motor or motor/fan coupling failure may pass unnoticed due to missing feedback from the controlled fan. One or a few motor failures may be less critical during low or normal operating load, but it can lead to a full stop of the system in high-load situations. The multi-motor plug-in monitors and diagnoses the fan/motor state. The plug-in is limited to 8 motors of equal size and type. The multi-motor calculation tool is only for variable torque applications.

Find the multi-motor plug-in in the drive folder on the left side of the screen. Use the plug-in either online directly connected to a drive or offline for download later. Find the relevant parameters in parameter group 24-9* Application Functions 2.

NOTE: The multi-motor plug-in does not work on motors connected in parallel.

To get the right values, measure the current throughout the whole frequency band (from 0 Hz to maximum), also below the normal operating points.

Failures or underload of motors issue a missing motor warning. The drive continuously checks if the total motor current is below the expected value, which indicates situations where:

- One or more motors are missing/disconnected.

- One or more fans are loose.

<span id="page-105"></span>

Overload of motors issues a locked rotor warning. The drive continuously checks if the total motor current is above the expected value, which indicates situations where:

- A rotor is locked.

- A fan touches the enclosure.

NOTE: During start-up or dynamic events like changes in speed references, the current may be below/above the current threshold. Consider and evaluate whether such situations may occur.

## 8.4.2 Defining a Normal Operation Curve

The plug-in provides an easy way to find the coefficients of the 3rd order polynomial by measuring currents on different frequencies.

NOTE: To avoid wrong logical minimum in the 3rd order polynomial, enter the lowest possible frequency into the tool.

NOTE: Points can be inserted at any frequency, but the defaults are recommended as the points are not saved. Only calculated coefficients are saved and used to recalculate the points on default frequencies after closing and opening the view.

##### Procedure

1. Measure normal operation currents on 5 different frequencies.

2. Insert the frequencies in _Normal operation currents_ .

![](../_img/p0105-12.png){width=288px}

**Figure 118: Normal Operation Currents**

## 8.4.3 Threshold

Measured points show normal operation curves. Settings in _Motor Data_ define the threshold of the upper and lower limits.

![](../_img/p0105-17.png){width=291px}

**Figure 119: Threshold**

- Number of motors is a convenience value to reduce the tolerance bandwidth, dividing it by the number of motors used (maximum 8 motors).

- Tolerance defines the bandwidth as a percentage of the highest measured current.

<span id="page-106"></span>

NOTE: These settings are not saved and are recalculated after closing and opening the view. If the values are different after recalculation, they still define the same tolerance. Example: 4 motors with 20% tolerance produce the same bandwidth as 2 motors with 10% tolerance.

## 8.4.4 Coefficients

_Locked Rotor Detection_ and _Missing Motor Detection_ show parameter values exactly as they are written to the drive. The values are synchronized automatically.

![](../_img/p0106-04.png){width=288px}

**Figure 120: Locked Rotor Detection and Missing Motor Detection**

NOTE: Cubic and quadratic coefficients are multiplied by 1000 to overcome precision limitation of parameters.

## 8.4.5 Modified Curves

Changing the frequency of a measured point moves the point along the defined curve. As the point follows the previously defined curve, the change of frequency only causes a slight change to the curve.
