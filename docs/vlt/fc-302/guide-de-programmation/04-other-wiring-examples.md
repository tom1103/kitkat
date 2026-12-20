# 4 Other Wiring Examples

## 4.1 Start/Stop

Terminal 18 = Parameter 5-10 Terminal 18 Digital Input, [8] Start.

Terminal 27 = Parameter 5-12 Terminal 27 Digital Input, [0] No Operation (default [2] Coast inverse).

Terminal 37 = Safe Torque Off (where available).

![](_img/p0023-06.png){width=682px}

**Figure 5: Start/Stop**

## 4.2 Pulse Start/Stop

Terminal 18 = Parameter 5-10 Terminal 18 Digital Input, [9] Latched start. Terminal 27 = Parameter 5-12 Terminal 27 Digital Input, [6] Stop inverse. Terminal 37 = Safe Torque Off (where available).

<span id="page-24"></span>

![](_img/p0024-01.png){width=682px}

**Figure 6: Pulse Start/Stop**

## 4.3 Speed Up/Down

##### Terminals 29/32 = Speed up/down

Terminal 18 = Parameter 5-10 Terminal 18 Digital Input, [9] Start (default). Terminal 27 = Parameter 5-12 Terminal 27 Digital Input, [19] Freeze reference. Terminal 29 = Parameter 5-13 Terminal 29 Digital Input, [21] Speed up Terminal 32 = Parameter 5-14 Terminal 32 Digital Input, [22] Speed down

<span id="page-25"></span>

![](_img/p0025-01.png){width=682px}

**Figure 7: Speed Up/Down**

## 4.4 Potentiometer Reference

**Voltage reference via a potentiometer**

Reference source 1= [1] Analog input 53 (default). Terminal 53, Low Voltage = 0 V. Terminal 53, High Voltage = 10 V. Terminal 53, Low Ref./Feedback = 0 RPM. Terminal 53, High Ref./Feedback = 1500 RPM. Switch S201 = OFF (U).

![](_img/p0025-06.png){width=682px}

**Figure 8: Potentiometer Reference**

<span id="page-26"></span>
