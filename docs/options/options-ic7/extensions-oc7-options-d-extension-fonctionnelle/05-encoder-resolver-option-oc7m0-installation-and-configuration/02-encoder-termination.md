# 5.2 Encoder Termination

Each of the 4 tracks (A, B, Z, and D) has a termination resistor, which is enabled or disabled depending on the selected interface configuration for device 1 (parameter 9.4.3 Interface Configuration for Device 1) and device 2 (parameter 9.4.6 Interface Configuration for Device 2). The termination is a 120 Ω resistor connected between + and – on each track.

The termination can also be enabled or disabled manually via parameters 9.5.2 Encoder Termination for Device 1 and 9.5.4 Encoder Termination for Device 2. Termination is enabled by default and must be disabled for HTL incremental encoders as voltage > 6.95 V overloads the termination resistor. If the voltage exceeds 6.95 V while termination is enabled, the termination is disabled and the drive issues a fault (Feedback Option Fault). Bits 8, 9, 10, and 11 of parameter 9.1.9 Encoder Status Word indicate overload for tracks A, B, Z, and D, respectively.

With encoder termination enabled, a single wire break is detected for differential incremental signals (TTL), which means that encoder termination must be disabled for single-line TTL encoders.

<span id="page-18"></span>

When interconnecting several drives with a TTL encoder signal, for example, as a common master for synchronization, the termination can be disabled as shown in Figure 5 to avoid overloading the encoder output.

![](../_img/p0018-02.png){width=56px}

![](../_img/p0018-03.png){width=56px}

![](../_img/p0018-04.png){width=236px}

![](../_img/p0018-05.png){width=56px}

![](../_img/p0018-06.png){width=8px}

![](../_img/p0018-07.png){width=157px}

**Figure 5: Disabling Encoder Termination**

1 Termination on 2 Termination off
