# 7.9 Ground Leakage Current

## 7.9.1 Overview of Ground Leakage Current

Follow national and local codes regarding protective earthing of equipment where leakage current exceeds 3.5 mA. Drive technology implies high frequency switching at high power. This generates a leakage current in the ground connection.

The ground leakage current is made up of several contributions and depends on various system configurations, including:

- RFI filtering.

- Motor cable length.

- Motor cable shielding.

- Drive power.

![](../_img/p0079-12.png){width=684px}

**Figure 78: Influence of the Cable Length and Power Size on Leakage Current, Power Size a > Power Size b**

The leakage current also depends on the line distortion.

<span id="page-80"></span>

![](../_img/p0080-01.png){width=684px}

**Figure 79: Influence of Line Distortion on Leakage Current**

If the leakage current exceeds 3.5 mA, compliance with EN/IEC 61800-5-1 (power drive system product standard) requires special care.

Reinforce grounding with the following protective earth connection requirements:

- Ground wire (terminal 95) of at least 10 mm<sup>2</sup> (8 AWG) cross-section.

- Two separate ground wires both complying with the dimensioning rules.

See EN/IEC 61800-5-1 and IEC EN 62477-1 for further information.

**WARNING**

#### DISCHARGE TIME

Touching the electrical parts, even after the equipment has been disconnected from mains, could be fatal.

- Make sure that other voltage inputs have been disconnected, such as load sharing (linkage of DC link), and the motor connection for kinetic backup.

- Before touching any electrical parts, wait at least the amount of time indicated in the safety chapter. Shorter time is allowed only if indicated on the nameplate for the specific unit.

**WARNING**

#### LEAKAGE CURRENT HAZARD

Leakage currents exceed 3.5 mA. Failure to ground the drive properly can result in death or serious injury.

l Ensure the correct grounding of the equipment by a certified electrical installer.

## 7.9.2 Using a Residual Current Device (RCD)

Where residual current devices (RCDs), also known as earth leakage circuit breakers (ELCBs), are used, comply with the following:

- Use RCDs of type B only, which are capable of detecting AC and DC currents.

- Use RCDs with an inrush delay to prevent faults caused by transient ground currents.

- Dimension RCDs according to the system configuration and environmental considerations.

<span id="page-81"></span>

The leakage current includes several frequencies originating from both the mains frequency and the switching frequency. Whether the switching frequency is detected depends on the type of RCD used.

![](../_img/p0081-02.png){width=684px}

**Figure 80: Mains Contributions to Leakage Current**

The amount of leakage current detected by the RCD depends on the cut-off frequency of the RCD.

![](../_img/p0081-05.png){width=684px}

**Figure 81: Influence of Cut-off Frequency of the RCD on what is Responded to/Measured**

For more details, refer to the RCD Application Note.

**WARNING**

#### RESIDUAL CURRENT DEVICE PROTECTION

This product can cause a DC current in the protective conductor. Where a residual current device (RCD) is used for protection in case of direct or indirect contact, only an RCD of Type B is allowed on the supply side of this product. Otherwise, apply another protective measure, such as separation from the environment by double or reinforced insulation, or isolation from the supply system by a transformer. See also application note Protection against Electrical Hazards.

l Protective grounding of the drive and the use of RCDs must always follow national and local regulations.
