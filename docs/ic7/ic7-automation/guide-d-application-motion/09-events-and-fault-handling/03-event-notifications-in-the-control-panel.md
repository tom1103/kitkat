# 9.3 Event Notifications in the Control Panel

Events are shown in the control panel in different ways.

1. Status indicators for warnings and faults

If a warning or fault becomes active, the status indicators (the Halo and the status LEDs above the Halo) light up.

- ¢ The status LED [WARN] and the Halo are yellow when a warning is active.

- ¢ The status LED [FAULT] and the Halo are red when a fault is active.

NOTE: See Chapter 3 for more information about the control panel elements.

<span id="page-422"></span>

2. Overlay for warnings and faults

   - a. Toasts for warnings

A toast notification is shown in the bottom of the status screens for as long as a warning condition is present.

![](../_img/p0422-04.png){width=164px}

- b. Fault overlays

If a fault is triggered, a fault overlay is shown.

The content of the overlay depends on the fault level (fault or protected fault) and on whether automatic reset has been enabled with parameter group 6.4.4 Auto Reset. If auto reset is enabled, the number of reset attempts and the time until the next attempt is shown. If resetting has not been successful, a failure notification is also shown.

Digital buttons are shown when applicable.

![](../_img/p0422-09.png){width=638px}

**Figure 143: Fault (Auto Reset not Enabled)**

<span id="page-423"></span>

![](../_img/p0423-01.png){width=638px}

**Figure 144: Fault (Auto Reset Enabled)**

![](../_img/p0423-03.png){width=638px}

**Figure 145: Protected Fault**
