# 2. Installation

**CAUTION**

Remove mains and control voltage from the soft starter before attaching or removing accessories.  Failure to do so may damage the equipment.

Install the DeviceNet Module using the following procedure:

1. Remove control power and mains supply from the soft starter.

2. Attach the module to the soft starter as illustrated.

3. Set the DeviceNet Module Node Address (MAC ID) and Data Rate.

4. Apply control power to the soft starter.

5. Insert the network connector into the module and power up the DeviceNet network.

## 2.1. Physical Installation

1. Fully pull out the top and bottom retaining clips on the module.

2. Line up the module with the comms port slot.

3. Push in the top and bottom retaining clips to secure the module to the starter.

![](_img/p0001-20.png){width=72px}

Remove the module using the following procedure:

1. Take the module off-line.

2. Remove the DeviceNet connector.

3. Remove control power and mains supply from the soft starter.

4. Fully pull out the top and bottom retaining clips on the module.

5. Pull the module away from the soft starter.

<span id="page-2"></span>

**CAUTION**

Network designs must decrease the maximum allowable cumulative dropline length by 400 mm for every module installed on the network. Failure to do so may result in network communication errors and decreased reliability.

Example: ODVA specifies a maximum cumulative dropline length of 156 m on a network operating at 125 kb/s. If six modules were installed on this network, the total cumulative dropline length would need to be decreased to 153.6 m.
