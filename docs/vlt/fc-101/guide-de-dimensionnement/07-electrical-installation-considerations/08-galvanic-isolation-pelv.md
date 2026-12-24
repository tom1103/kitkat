# 7.8 Galvanic Isolation (PELV)

PELV offers protection through extra low voltage. Protection against electric shock is ensured when the electrical supply is of the PELV type and the installation is made as described in local/national regulations on PELV supplies.

All control terminals and relay terminals 01-03/04-06 comply with PELV (protective extra low voltage) (does not apply to grounded delta leg above 440 V).

Galvanic (ensured) isolation is obtained by fulfilling requirements for higher isolation and by providing the relevant creepage/clearance distances. These requirements are described in the EN 61800-5-1 standard.

The components that make up the electrical isolation, as described, also comply with the requirements for higher isolation and the relevant test as described in EN 61800-5-1. The PELV galvanic isolation can be shown in Figure 77.

To maintain PELV, all connections made to the control terminals must be PELV, for example, thermistors must be reinforced/double insulated.

![](../_img/p0078-07.png){width=684px}

**Figure 76: Galvanic Isolation 0.25–22 kW (0.34–30 hp)**

![](../_img/p0078-09.png){width=706px}

**Figure 77: Galvanic Isolation 30–90 kW (40–125 hp)**

- **1** Supply (SMPS) including signal isolation of UDC, **2** Gate drive that runs the IGBTs (trigger transformers/ indicating the intermediate current voltage optocouplers)

- **3** Current transducers **4** Internal soft-charge, RFI, and temperature measurement circuits

- **5** Custom relays **a** Control card terminals

The functional galvanic isolation (see Figure 76) is for the RS485 standard bus interface.

<span id="page-79"></span>

**CAUTION**

#### INSTALLATION AT HIGH ALTITUDE

At altitudes above 2000 m (6500 ft), contact Danfoss regarding PELV.
