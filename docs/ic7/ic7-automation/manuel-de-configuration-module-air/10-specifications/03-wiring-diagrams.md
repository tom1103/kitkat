# 10.3 Wiring Diagrams

## 10.3.1 Wiring Diagram, NFE Modules

![](../_img/p0141-06.png){width=682px}

**Figure 132: Wiring Diagram, NFE Modules**

![](../_img/p0141-08.png){width=696px}

<span id="page-142"></span>

## 10.3.2 Wiring Diagram, NFE Modules with Parallel Power Units

![](../_img/p0142-02.png){width=660px}

![](../_img/p0142-03.png){width=9px}

**Figure 133: Wiring Diagram, NFE Modules with Parallel Power Units**

![](../_img/p0142-05.png){width=696px}

<span id="page-143"></span>

## 10.3.3 Wiring Diagram, AFE Modules

![](../_img/p0143-02.png){width=682px}

**Figure 134: Wiring Diagram, AFE Modules**

![](../_img/p0143-04.png){width=696px}

## 10.3.4 Wiring Diagram, AFE Modules and LC Filter

![](../_img/p0143-06.png){width=682px}

**Figure 135: Wiring Diagram, AFE Modules and LC Filter**

![](../_img/p0143-08.png){width=696px}

<span id="page-144"></span>

## 10.3.5 Wiring Diagram, AFE Modules, LC Filter, and Transformer

![](../_img/p0144-02.png){width=682px}

**Figure 136: Wiring Diagram for AFE Modules, LC Filter, and Transformer**

- 1 Transformer 2 AC fuses 3 LC filter 4 AFE module 5 DC fuses

   - 4 AFE module

<span id="page-145"></span>

## 10.3.6 Wiring Diagram, AFE Modules with Parallel Power Units

![](../_img/p0145-02.png){width=696px}

*Figure 137: Wiring Diagram, AFE Modules with Parallel Power Units*

<span id="page-146"></span>

## 10.3.7 Wiring Diagram, AFE Modules with Parallel Power Units, LC Filters, and Transformers

![](../_img/p0146-02.png){width=682px}

**Figure 138: Wiring Diagram for AFE Modules with Parallel Power Units, LC Filters, and Transformers**

![](../_img/p0146-04.png){width=696px}

## 10.3.8 Wiring Diagram, Inverter Modules

![](../_img/p0146-06.png){width=682px}

**Figure 139: Wiring Diagram, Inverter and dU/dt Filter**

<span id="page-147"></span>

iC7 Series Air-cooled System Modules > Design Guide > Specifications

- 1 DC fuses 2 Inverter module 3 dU/dt Filter 4 Common-mode Filter

- 5 Motor

## 10.3.9 Wiring Diagram, Inverter Modules with Parallel Power Units

![](../_img/p0147-04.png){width=682px}

**Figure 140: Wiring Diagram, Inverter and dU/dt Filter with Parallel Power Units, with a Common DC Bus**

- 1 DC fuses

   - 2 Inverter modules

- 3 dU/dt Filters 4 Common-mode Filters

- 5 Motor

<span id="page-148"></span>

## 10.3.10 Pre-charging Wiring Diagram, AFE Modules

![](../_img/p0148-02.png){width=682px}

**Figure 141: Pre-charging Wiring Diagram, AFE Modules**

![](../_img/p0148-04.png){width=696px}

<span id="page-149"></span>

## 10.3.11 Pre-charging Control Wiring Diagrams

![](../_img/p0149-02.png){width=682px}

**Figure 142: Pre-charging Control Wiring Diagram**

![](../_img/p0149-04.png){width=696px}

<span id="page-150"></span>

![](../_img/p0150-01.png){width=682px}

**Figure 143: Pre-charging Control Wiring Diagram**

![](../_img/p0150-03.png){width=696px}

## 10.3.12 The Pre-charging Function

NOTE: The NFE module has built-in pre-charging. This information is for the AFE and GC modules with a pre-charging unit.

To avoid high inrush current to drive capacitors, pre-charge the drive before switching on main power.

The pre-charging function uses AFE or GC control unit I/Os and relays. The pre-charging function requires auxiliary voltage for the control unit and the pre-charging circuit. Pre-charging can be operated either locally (manually or automatically) or remotely (manually). Pre-charging is enabled by activating Digital Input 2. Select the MANUAL or AUTO mode by activating/deactivating Digital Input 3 (activated = AUTO). Select remote operation by activating Digital Input 1. Connect the input device, the contactor, or the circuit breaker, the auxiliary contacts to the control unit as described in 10.3.11 <u>Pre-charging Control Wiring Diagrams. Connect also the</u> cooling supervision signal from the cooling module if possible. The charging circuit is protected by fuses installed in the fuse-switch disconnector. Turn the switch ON.

### Manual operation

Enable pre-charging and switch it to MANUAL mode. To start pre-charging, press [Run] on the control panel of the AFE or grid converter module. The pre-charging contactor closes. When charging is done, the main input device closes, and the pre-charging contactor opens. After a power outage, perform charging again.

### Auto operation

Enable pre-charging and switch it to AUTO mode. Pre-charging starts immediately. The pre-charging contactor closes. When charging is done, the main input device closes, and the pre-charging contactor opens. Charging is performed automatically after a power outage.

### Remote operation

<span id="page-151"></span>

Enable pre-charging and set it to MANUAL mode. To start pre-charging, activate Digital Input 1. The AFE or grid converter module starts, and the pre-charging contactor closes. When charging is done, the main input device closes, and the pre-charging contactor opens. After a power outage, perform charging again.

## 10.3.13 Wiring Diagrams of the +24 V Supply for the Control Unit

![](../_img/p0151-03.png){width=682px}

**Figure 144: Wiring Diagram of Redundant Supplies**

![](../_img/p0151-05.png){width=696px}

<span id="page-152"></span>

![](../_img/p0152-01.png){width=682px}

**Figure 145: Wiring Diagram of a Daisy-chained +24 V Supply for the Control Units**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Normal external supply</td><td>B</td><td>Reference design, daisy-chained +24 V power</td></tr>
<tr><td>C</td><td>Fuse (Fuse rating depends on the complete daisy-chained system configuration. Maximum 10 A.)</td><td>D</td><td>Control board</td></tr>
<tr><td>E</td><td>Power daisy-chaining</td><td></td><td></td></tr>
</table>
</div>
