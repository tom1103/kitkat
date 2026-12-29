# 4 Fieldbus Cable Connections

## 4.1 Prerequisites for Installation

Communication interfaces are integrated in the control board in iC7 drives and power converters.

The position of the connections differs based on the control board concept and frame, for example. For more information on the location of the connections, cabling, and shielding, refer to the product-specific design guide.

## 4.2 Installation

One or more frequency converters can be connected to a control (or master) using the RS-485 interface. X4 Terminal 65 is connected to the A+ signal, while terminal 67 is connected to the B- signal. If more than 1 frequency converter is connected to a master, use parallel connections.

![](_img/p0033-07.png){width=682px}

**Figure 2: RS-485 Network Connection**

![](_img/p0033-09.png){width=682px}

**Figure 3: Location of the X4 Terminal in Frames FA02–FA12**

<span id="page-34"></span>

![](_img/p0034-01.png){width=682px}

**Figure 4: Location of the X4 Terminal in Frames FK03, FK05–FK12, FB03, and FB05–FB12**

![](_img/p0034-03.png){width=682px}

**Figure 5: X4 Connector**

**Table 41: X4 Terminal Functions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal number</strong></th><th><strong>Name</strong></th><th><strong>Function</strong></th></tr>
<tr><td>64</td><td>GND</td><td>The GND terminal is the isolated ground. This terminal can be used, for example, for adding external bias resistors if required.</td></tr>
<tr><td>65</td><td>A+</td><td>The positive or data+ of the RS-485 bus.</td></tr>
<tr><td>66</td><td>Shield</td><td>The shield terminal has an RC network connected internally to the ground ter-minal.</td></tr>
<tr><td>67</td><td>B-</td><td>The negative or data- of the RS-485 bus.</td></tr>
</table>
</div>

<span id="page-35"></span>

**Table 41: X4 Terminal Functions  -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal number</strong></th><th><strong>Name</strong></th><th><strong>Function</strong></th></tr>
<tr><td>68</td><td>5 V out</td><td>5 V out is the output to the isolated 5 V fieldbus supply. This terminal can be used, for example, for adding external bias resistors if required.</td></tr>
<tr><td>69</td><td>Dir</td><td>Dir is the direction pin. It is driven to +5 V whenever data is transmitted out.</td></tr>
</table>
</div>

Observe the following guidelines:

- Terminate each segment at both ends, using either the termination switch (S801) of the drives or a biased termination resistor network. The termination switch is located on the top of the control unit below the X4 socket. The control panel and its cradle must be removed to access the switch.

- Always use shielded twisted pair (STP) cable for bus cabling and follow good common installation practice.

- Low-impedance ground connection of the shield at every node is important, including at high frequencies. Sometimes, it is necessary to apply potential-equalizing cables to maintain the same ground potential throughout the network, particularly in installations with long cables.

- To prevent impedance mismatch, use the same type of cable throughout the entire network. When connecting a motor to the drive, always use a shielded motor cable.

**Table 42: Technical Specifications**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Cable type</td><td>Shielded twisted pair Cu, 75 °C (167 °F)</td></tr>
<tr><td>Flexible/rigid wire without cable end sleeves</td><td>0.2–1.5 mm<sup>2</sup> (24–16 AWG)</td></tr>
<tr><td>Flexible wire without cable end sleeves</td><td>0.2–1.5 mm<sup>2</sup> (24–16 AWG)</td></tr>
<tr><td>Supported baud rates</td><td>9600, 19200, 38400, 57600, 76800, 115200</td></tr>
<tr><td>Supported Modbus function codes</td><td>See 2.5.3.1 Supported Modbus RTU Function Codes.</td></tr>
</table>
</div>

The recommended maximum Modbus cable length between the device and the controller should not exceed 1200 meters (4000 ft). While the RS-485 specification does not specify cabling, the recommendation is 24 AWG shielded twisted-pair cable with a shunt capacitance of 16 pF/ft and 100 Ω impedance. Another choice is the same cable commonly used in the twisted pair Ethernet cabling. This cable is commonly referred to as a Category 5/5e cable. The cable has a maximum capacitance of 17 pF/ft (14.5 pF/ft typical) and characteristic impedance of 100 Ω.

To avoid potential equalizing currents in the shield, terminate the cable shield via the terminal which is connected to the frame via an RC link.

<span id="page-36"></span>
