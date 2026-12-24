# 10.2 FC Protocol

## 10.2.1 Overview

The FC protocol, also referred to as FC bus or standard bus, is the Danfoss standard fieldbus. It defines an access technique according to the master/follower principle for communications via a fieldbus.

One master and a maximum of 126 followers can be connected to the bus. The master selects the individual followers via an address character in the telegram. A follower itself can never transmit without first being requested to do so, and direct telegram transfer between the individual followers is not possible. Communications occur in the half duplex mode.

The master function cannot be transferred to another node (single-master system).

The physical layer is RS485, thus utilizing the RS485 port built into the drive. The FC protocol supports different telegram formats:

- A short format of 8 bytes for process data.

- A long format of 16 bytes that also includes a parameter channel.

- A format used for texts.

## 10.2.2 FC with Modbus RTU

The FC protocol provides access to the control word and bus reference of the drive.

The control word allows the Modbus master to control several important functions of the drive:

- Start.

- Stop of the drive in various ways:

   - ¢ Coast stop.

   - ¢ Quick stop.

<span id="page-106"></span>

- ¢ DC brake stop.

   - ¢ Normal (ramp) stop.

- Reset after a fault trip.

- Run at various preset speeds.

- Run in reverse.

- Change of the active setup.

- Control of the 2 relays built into the drive.

The bus reference is commonly used for speed control. It is also possible to access the parameters, read their values, and where possible, write values to them. Accessing the parameters offers a range of control options, including controlling the setpoint of the drive when its internal PI controller is used.
