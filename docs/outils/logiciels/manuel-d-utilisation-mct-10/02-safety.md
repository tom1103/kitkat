# 2 Safety

## 2.1 Safety Symbols

The following symbols are used in Danfoss documentation and products.

**DANGER**

Indicates a hazardous situation which, if not avoided, will result in death or serious injury.

**WARNING**

Indicates a hazardous situation which, if not avoided, could result in death or serious injury.

**CAUTION**

Indicates a hazardous situation which, if not avoided, could result in minor or moderate injury.

**NOTICE**

Indicates information considered important, but not hazard-related (for example, messages relating to property damage).

ISO warning symbol for general warnings ISO warning symbol for hot surfaces and burn hazard ISO warning symbol for high voltage and electric shock Symbol for indicating the required discharge time of the capacitors in the product. ISO action symbol for referring to the instructions

## 2.2 Safety Precautions

**WARNING**

HIGH VOLTAGE Drives contain high voltage when connected to AC mains input, DC supply, load sharing, or permanent motors. Failure to use qualified personnel to install, start up, and maintain the drive can result in death or serious injury.

l Only qualified personnel must install, start up, and maintain the drive.

- Before performing any service or repair work, use an appropriate voltage measuring device to make sure that there is no remaining voltage on the drive.

<span id="page-16"></span>

**WARNING**

##### UNINTENDED START

When the drive is connected to AC mains, DC supply, or load sharing, the motor may start at any time. The motor may start by activation of an external switch, a fieldbus command, an input reference signal from the LCP or LOP, via remote operation using VLT® Motion Control Tool MCT 10, or after a cleared fault condition. Unintended start during programming, service, or repair work can result in death, serious injury, or property damage.

- Disconnect the drive from the mains.

- Press _[Off/Reset]_ on the LCP before programming parameters.

- Ensure that the drive is fully wired and assembled when it is connected to AC mains, DC supply, or load sharing.

**WARNING**

##### DISCHARGE TIME

The drive contains DC-link capacitors, which can remain charged even when the drive is not powered. High voltage can be present even when the warning indicator lights are off.

Failure to wait the specified time after power has been removed before performing service or repair work could result in death or serious injury.

- Stop the motor.

- Disconnect AC mains, permanent magnet type motors, and remote DC-link supplies, including battery backups, UPS, and DC-link connections to other drives.

- Wait for the capacitors to discharge fully. The discharge time is specified on the drive nameplate.

- Measure the voltage level of the capacitors to verify that there is no voltage before opening the drive or performing any work on the drive.

<span id="page-17"></span>
