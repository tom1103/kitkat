# 2 Safety

## 2.1 Safety

When designing variable frequency drives, some residual dangers cannot be avoided. One example is the discharge time, which must be observed to avoid potential death or serious injury. The discharge time is shown on the danger label on the drive.

For further information on safety precautions related to the installation, operation, or maintenance of products, refer to the productspecific installation, safety, and operating guides.

## 2.2 Safety Symbols

The following symbols are used in Danfoss documentation and products.

**DANGER**

Indicates a hazardous situation which, if not avoided, will result in death or serious injury.

**WARNING**

Indicates a hazardous situation which, if not avoided, could result in death or serious injury.

**CAUTION**

Indicates a hazardous situation which, if not avoided, could result in minor or moderate injury.

**NOTICE**

|Indicates information considered important, but not hazard-related (for example, messages relating to property damage).|
|---|
|ISO warning symbol for general warnings|
|ISO warning symbol for hot surfaces and burn hazard|
|ISO warning symbol for high voltage and electric shock|
|Symbol for indicating the required discharge time of the capacitors in the product.|
|ISO action symbol for referring to the instructions|

## 2.3 General Safety Considerations

**WARNING**

LACK OF SAFETY AWARENESS This guide provides important information on preventing injury and damage to the equipment or the system. Ignoring this information can lead to death, serious injury, or severe damage to the equipment. l Make sure to fully understand the dangers and safety measures present in the application.

<span id="page-13"></span>

**DANGER**

##### DISCHARGE TIME (5 OR 20 MINUTES)

The drive contains capacitors, which can remain charged even when the drive is not powered. High voltage can be present even when the warning indicator lights are off.

Failure to wait for the given discharge time after power has been removed before performing service or repair work can result in death or serious injury.

- Stop the system.

- Disconnect all inputs and outputs that can supply energy to the drive.

- Wait for the capacitors to discharge fully before performing any service on the equipment. The exact discharge time is also shown on the front cover of the drive. If the device is broken or fuses have tripped, the discharge time is longer.

###### Discharge time

AE10, AE11, IE10, IE11: 5 minutes

FE9, FE10: 20 minutes

- Measure the voltage level to verify full discharge.

**DANGER**

##### ELECTRIC SHOCK

The drive contains hazardous voltage when a power source is connected to the AC or DC terminals. Failure to disconnect all power sources can result in death or serious injury.

- Before performing any electrical work on the drive, disconnect, lock out, and tag out all power sources to the drive.

- There is more than 1 live circuit. See the relevant wiring diagrams in the product guide and the diagrams delivered with the product.

**WARNING**

##### SHOCK HAZARD FROM PE CONDUCTOR

The drive can cause a DC current in the PE conductor. Failure to use a residual current-operated protective device (RCD) Type B or a residual current-operated monitoring device (RCM) can lead to the RCD not providing the intended protection and therefore can result in death or serious injury.

- Use a type B RCD or RCM device on the mains side of the drive.

**WARNING**

##### UNINTENDED START

When the drive is connected to a power source, the system may start at any time, causing risk of death, serious injury, and equipment or property damage.

- Stop the drive and motor before configuring parameters.

- Make sure that the drive cannot be started by an external switch, a fieldbus command, an input reference signal from the control panel, or after a cleared fault condition.

- Disconnect the drive from the power source whenever safety considerations make it necessary to avoid unintended start.

- Check that the drive, motor, and any driven equipment are in operational readiness.

<span id="page-14"></span>

**CAUTION**

##### AUTOMATIC RESTART

The automatic restart function can cause danger.

- Before activating any automatic fault reset functions or changing limit values, make sure that no dangerous situations can occur after restart. If the auto reset function is activated, the motor starts automatically after an automatic fault reset.

- For more information on configuring automatic restart, refer to the application guide.

## 2.4 Target Group and Necessary Qualifications

Correct and reliable transport, storage, installation, operation, and maintenance are required for the trouble-free and safe operation of the products. Only qualified personnel are allowed to perform all related activities for these tasks. Qualified personnel are defined as properly trained staff, who are familiar with and authorized to install, commission, and maintain the equipment/systems and circuits in accordance with pertinent laws and regulations. Also, the qualified personnel must be familiar with the instructions and safety measures described in this guide and other relevant guides. Non-qualified electricians are not allowed to perform any electrical installation or troubleshooting activities.

Specialized training is required for repair. Only Danfoss authorized, qualified personnel are allowed to repair this equipment.

<span id="page-15"></span>
