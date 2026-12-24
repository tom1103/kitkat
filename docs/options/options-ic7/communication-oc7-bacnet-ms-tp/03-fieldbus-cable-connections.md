# 3 Fieldbus Cable Connections

## 3.1 Prerequisites for Installation

Communication interfaces are integrated in the control board in iC7 drives and power converters.

The position of the connections differs based on the control board concept and frame, for example. For more information on the location of the connections, cabling, and shielding, refer to the product-specific design guide.

## 3.2 Installation

One or more frequency converters can be connected to a control (or master) using the RS-485 interface. X4 Terminal 65 is connected to the A+ signal, while terminal 67 is connected to the B- signal. If more than 1 frequency converter is connected to a master, use parallel connections.

![](_img/p0023-07.png){width=682px}

**Figure 1: RS-485 Network Connection**

![](_img/p0023-09.png){width=682px}

**Figure 2: Location of the X4 Terminal in Frames FA02–FA12**

<span id="page-24"></span>

![](_img/p0024-01.png){width=682px}

**Figure 3: Location of the X4 Terminal in Frames FK03, FK05–FK12, FB03, and FB05–FB12**

![](_img/p0024-03.png){width=682px}

**Figure 4: X4 Connector**

**Table 19: X4 Terminal Functions**

|**Terminal number**|**Name**|**Function**|
|---|---|---|
|64|GND|The GND terminal is the isolated ground. This terminal can be used, for example,<br>for adding external bias resistors if required.|
|65|A+|The positive or data+ of the RS-485 bus.|
|66|Shield|The shield terminal has an RC network connected internally to the ground ter-|
|||minal.|
|67|B-|The negative or data- of the RS-485 bus.|

<span id="page-25"></span>

**Table 19: X4 Terminal Functions  -** (continued)

|**Terminal number**|**Name**|**Function**|
|---|---|---|
|68|5 V out|5 V out is the output to the isolated 5 V fieldbus supply. This terminal can be|
|||used, for example, for adding external bias resistors if required.|
|69|Dir|Dir is the direction pin. It is driven to +5 V whenever data is transmitted out.|

Observe the following guidelines:

- Terminate each segment at both ends, using either the termination switch (S801) of the drives or a biased termination resistor network. The termination switch is located on the top of the control unit below the X4 socket. The control panel and its cradle must be removed to access the switch.

- Always use shielded twisted pair (STP) cable for bus cabling and follow good common installation practice.

- Low-impedance ground connection of the shield at every node is important, including at high frequencies. Thus, connect a large surface of the shield to ground, for example, with a cable clamp or a conductive cable gland. Sometimes, it is necessary to apply potential-equalizing cables to maintain the same ground potential throughout the network, particularly in installations with long cables.

- To prevent impedance mismatch, use the same type of cable throughout the entire network. When connecting a motor to the drive, always use a shielded motor cable.

**Table 20: Technical Specifications**

|**Function**|**Data**|
|---|---|
|Cable type|Shielded twisted pair Cu, 75 °C (167 °F)|
|Flexible/rigid wire without cable end|0.2–1.5 mm² (24–16 AWG)|
|sleeves||
|Flexible wire without cable end sleeves|0.2–1.5 mm² (24–16 AWG)|
|Supported Baud rates|9600, 19200, 38400, 57600, 76800, 115200|

<span id="page-26"></span>
