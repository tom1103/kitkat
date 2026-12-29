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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td>ISO warning symbol for general warnings</td></tr>
<tr><td></td><td>ISO warning symbol for hot surfaces and burn hazard</td></tr>
<tr><td></td><td>ISO warning symbol for high voltage and electric shock</td></tr>
<tr><td></td><td>Symbol for indicating the required discharge time of the capacitors in the product.</td></tr>
<tr><td></td><td>ISO action symbol for referring to the instructions</td></tr>
</table>
</div>

## 2.2 Qualified Personnel

To allow trouble-free and safe operation of the unit, only qualified personnel with proven skills are allowed to transport, store, assemble, install, program, commission, maintain, and decommission this equipment.

Persons with proven skills:

- Are qualified electrical engineers, or persons who have received training from qualified electrical engineers and are suitably experienced to operate devices, systems, plants, and machinery in accordance with pertinent laws and regulations.

- Are familiar with the basic regulations concerning health and safety/accident prevention.

- Have read and understood the safety guidelines given in all manuals provided with the unit, especially the instructions given in the operating guide.

- Have a good knowledge of the generic and specialist standards applicable to the specific application.

- Are cleared by the asset owner to have access to the work zone according to the security level in the zone.

<span id="page-10"></span>

## 2.3 Safety Precautions

**WARNING**

##### LACK OF SAFETY AWARENESS

This guide provides important information on preventing injury and damage to the equipment or the system. Ignoring this information can lead to death, serious injury, or severe damage to the equipment.

- Make sure to fully understand the dangers and safety measures present in the application.

- Before performing any electrical work on the drive, lock out and tag out all power sources to the drive.

**WARNING**

##### HAZARDOUS VOLTAGE

Drives contain hazardous voltage when connected to the AC mains or connected on the DC terminals. Failure to perform installation, start-up, and maintenance by qualified personnel can result in death or serious injury.

l Only qualified personnel must perform installation, start-up, and maintenance.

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

- Wait for the capacitors to discharge fully before performing any service or repair work. The discharge time is specified on the drive product label.

- Before performing any service or repair work, use a measuring device to make sure that capacitors are fully discharged.

<span id="page-11"></span>

**WARNING**

##### ELECTRICAL SHOCK HAZARD - HIGH LEAKAGE CURRENT

Leakage currents exceed 3.5 mA. Failure to connect the system properly to protective earth may result in death or serious injury.

- Ensure reinforced protective earthing conductor according to IEC 60364-5-54 cl. 543.7 or according to local safety regulations for high touch current equipment. The reinforced protective earthing of the converter can be done with:

- PE conductor with a cross-section of at least 10 mm<sup>2</sup> Cu or 16 mm<sup>2</sup> Al.

- PE conductor completely enclosed within an enclosure or otherwise protected throughout its length against mechanical damage.

**WARNING**

##### INTERNAL FAILURE HAZARD

An internal failure in the drive can result in serious injury when the drive is not properly closed.

- Ensure that all safety covers are in place and securely fastened before applying power.

<span id="page-12"></span>
