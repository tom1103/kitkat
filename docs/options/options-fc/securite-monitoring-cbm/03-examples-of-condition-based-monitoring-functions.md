# 3 Examples of Condition-based Monitoring Functions

## 3.1 Example 1: Motor Stator Winding Monitoring

The drive provides variable magnitude of voltage and frequency to the stator terminal of connected 3-phase induction motors. During healthy conditions of the motor with good stator winding insulation between inter-turn, the electrical signature shows consistency on the measurement. The electrical signature repeats the baseline value for repeated measurement.

However, if a weakened insulation or inter-turn short-circuit condition occurs, the electrical signatures deviate from their original baseline values. The function withstands a false positive if there is an AC mains imbalance.

**NOTE:** Ensure to perform AMA before baseline configuration to secure accurate motor data for monitoring.

**NOTE:** The motor stator winding monitoring is a purely technical function. The default Danfoss thresholds should not be changed as these settings are not related to application-related operations.

![](_img/p0023-07.png){width=682px}

**Figure 6: Example of Motor Stator Winding Monitoring**

## 3.2 Example 2: Load Envelope

The function monitors the torque and speed profiles of the application which is measured during the baseline measurement. The threshold configuration works similar to the other functions. Condition-based monitoring can detect underload and overload situations. Hence, there are 2 warning stages for high side (overload scenario) and 2 warning stages for underload scenarios.

<span id="page-24"></span>

![](_img/p0024-01.png){width=683px}

**Figure 7: Load Envelope Example**

**NOTE:** Each application has its own baseline. The baseline of an application depends on the process or production for which it is operating.

**NOTE:** The load envelope monitoring include application-related influence where the default Danfoss threshold settings have to be changed to avoid wrong detection related to special application-related operations.

## 3.3 Example 3: Vibration Monitoring

The standard ISO 10816/20816 states the recommendation for vibration monitoring. With VLT® condition-based monitoring, the speed reference relates to the vibration level instead of an absolute level. The absolute level can mislead in lower levels of the speed reference.

![](_img/p0024-07.png){width=683px}

**Figure 8: Vibration Monitoring Example**

<span id="page-25"></span>

**NOTE:** The vibration/bearing/lubrication sensor monitoring includes application-related influence where the default Danfoss threshold settings need to be changed to avoid wrong detection related to special application-related operations.

## 3.4 Example 4: Cavitation Monitoring

The turbulence of the pump, that is the cavitation signature, is mapped during baseline for a pump running at different speeds in normal operating conditions. During monitoring, the cavitation signature increases heavily when cavitation occurs. In this example, cavitation starts from a speed higher than 3000 RPM. As soon as the signature level crosses the imposed thresholds, an event is generated as warning.

![](_img/p0025-04.png){width=682px}

**Figure 9: Cavitation Signature Level**

<span id="page-26"></span>
