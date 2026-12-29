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

## 2.2 Safety Precautions

**WARNING**

##### LACK OF SAFETY AWARENESS

This guide provides important information on preventing injury and damage to the equipment or the system. Ignoring this information can lead to death, serious injury, or severe damage to the equipment.

l Make sure to fully understand the dangers and safety measures present in the application. l Before performing any electrical work on the drive, lock out and tag out all power sources to the drive.

<span id="page-18"></span>

**WARNING**

##### HAZARDOUS VOLTAGE

AC drives contain hazardous voltage when connected to the AC mains or connected on the DC terminals. Failure to perform installation, start-up, and maintenance by qualified personnel can result in death or serious injury.

l Only qualified personnel must perform installation, start-up, and maintenance.

**WARNING**

##### UNINTENDED START

When the drive is connected to AC mains, DC supply, or load sharing, the motor may start at any time. The motor may start by activation of an external switch, a fieldbus command, an input reference signal from the LCP or LOP, via remote operation using MCT 10 Set-up software, or after a cleared fault condition. Unintended start during programming, service, or repair work can result in death, serious injury, or property damage.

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

- Use a measuring device to make sure that there is no voltage before opening the drive or performing any work on the cables.

**NOTICE**

##### USING THE SAFE TORQUE OFF

When using the Safe Torque Off, always follow the instructions in the VLT® Frequency Converters - Safe Torque Off Operating Guide.

**NOTICE**

##### CONTROL SIGNALS

Control signals from, or internally within, the drive may in rare cases be activated in error, be delayed, or fail to occur entirely. When used in situations where safety is critical, for example, when controlling the electromagnetic brake function of a hoist application, do not rely on these control signals exclusively.

<span id="page-19"></span>

**NOTICE**

##### HAZARDOUS SITUATIONS

Hazardous situations must be identified by the machine builder/integrator who is responsible for considering the necessary preventive means. More monitoring and protective devices may be included, always according to valid national safety regulations, for example, law on mechanical tools and regulations for the prevention of accidents.

## 2.3 Protection Mode

Once a hardware limit on motor current or DC-link voltage is exceeded, the drive enters protection mode. Protection mode means a change of the PWM modulation strategy and a low switching frequency to minimize losses. This continues for 10 s after the last fault and increases the reliability and robustness of the drive while re-establishing full control of the motor.

The following situations cause the drive to enter protection mode:

- Undervoltage, the voltage has dropped below the low limit.

- Overvoltage, the voltage has exceeded the upper limit. Protection mode can be avoided by activating overvoltage control in parameter 2-17 Overvoltage Control. However, activating overvoltage control extends the ramp times.

- Overcurrent, the current has exceeded the limit defined in parameter 4-18 Current Limit.

- Ground fault, a ground fault has appeared.

To remove protection mode, set parameter 14-26 Trip Delay at Inverter Fault to 0.

<span id="page-20"></span>
