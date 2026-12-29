# 3 Installation

## 3.1 Installation Safety

See <u>Safety</u> for general safety instructions. Also, always observe the drive-specific installation and safety guides, and the instructions provided by the motor manufacturer.

**WARNING**

##### DISCHARGE TIME

The drive contains DC-link capacitors, which can remain charged even when the drive is not powered. High voltage can be present even when the warning indicator lights are off.

Failure to wait the specified time after power has been removed before performing service or repair work could result in death or serious injury.

- Stop the motor.

- Disconnect AC mains, permanent magnet type motors, and remote DC-link supplies, including battery backups, UPS, and DC-link connections to other drives.

- Wait for the capacitors to discharge fully before performing any service or repair work. The discharge time is printed on the product.

- Use a measuring device to make sure that there is no voltage, before opening the drive or performing any work on the cables.

**CAUTION**

##### RISK OF OVERVOLTAGE

Long cables (voltage peaks) or increased mains voltage may lead to overvoltage at the motor terminals and damage the equipment.

- Install a sine-wave filter.

IMPORTANT: For motor connection, AC mains connection, and control wiring, follow the instructions for safe installation in the drive-specific installation guide and functional safety operating guide.

## 3.2 Verifying the Shipment and the Contents

Make sure that the items supplied and the information on the product label correspond to the order confirmation. The product label is placed on the front and right side of the option casing

![](_img/p0015-19.png){width=422px}

**Figure 2: Example of a Product Label**

<span id="page-16"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Product name of the functional extension</td><td>2</td><td>Code number identifying the option</td></tr>
<tr><td>3</td><td>Serial number</td><td>4</td><td>2D code containing code number, serial number, production year and week, and product name.</td></tr>
<tr><td>5</td><td>Identification of I/O connections on the option</td><td>6</td><td>Order number identifying the option kit that was ordered</td></tr>
<tr><td>7</td><td>Compliance and approval markings (if not covered by drive approvals).</td><td></td><td></td></tr>
</table>
</div>

## 3.3 Items Supplied

Functional extension options can be ordered as a preinstalled option by using the dedicated model code, or as a separate option for field mounting by using the code number.

When the option is not mounted at the factory, the following items are included in the shipment:

- Option board + connector(s)

- EMC plate

- Screw

- Option connector

- Metal clamp

- This operating guide

## 3.4 Required Tools

- Torx 20 screwdriver for mounting EMC plate Slot C-E.

- Slotted screwdriver (maximum 3 mm) for releasing the spring-loaded terminals of the plug connector.

- Wire crimpers may be needed for certain sensor cable types.

## 3.5 Installing Functional Extensions in Frequency Converters

The instructions in this chapter apply to frequency converters with an integrated control board.

**DANGER**

##### SHOCK HAZARD FROM THE DRIVE

Touching electrical parts of the drive can cause death or serious injury even after the equipment has been disconnected from AC or DC supply.

- Perform the following steps before touching any internal components:

   - Disconnect the AC or DC supply from the drive. Disconnect the devices from the drive output. If there is a brake option, disconnect the brake.

If there is a load share/regeneration option, disconnect it.

Wait for the capacitors to discharge fully. Refer to the label on the drive for the correct discharge time. Use a voltage meter to ensure that the capacitors in the drive have discharged fully.

1. Remove the control panel, terminal cover, and control panel cradle.

<span id="page-17"></span>

![](_img/p0017-01.png){width=638px}

**Figure 3: Removing the Control Panel, Terminal Cover, and Control Panel Cradle**

2. Remove the interface board, place the option board (A) in the slot, and reinstall the interface board.

<span id="page-18"></span>

![](_img/p0018-01.png){width=701px}

IMPORTANT: The interface boards are not interchangeable between drives. Reinstall the interface board in the same drive it was removed from.

![](_img/p0018-03.png){width=638px}

**Figure 4: Removing the Interface Board, Installing the Option Board, and Reinstalling the Interface Board**

<span id="page-19"></span>

## 3.6 Installing Boards to the Modular Control Unit

Use these instructions to install a board, for example an option board, to the mounting plate of the modular control unit.

IMPORTANT: The iC7 Series ATEX Temperature Monitor option must be installed on the right side of the control board.

**NOTICE**

##### DAMAGE TO OPTION BOARDS

Do not install, remove, or replace option boards on the drive or converter when the power is on. Doing this can damage the boards.

l Switch off the drive or converter before installing, removing, or replacing option boards.

1. Remove the screw that is pre-attached to the fixing point at the top of the mounting plate and keep it.

2. Slide the lower edge of the board to the mounting plate fixing point.

![](_img/p0019-10.png){width=342px}

![](_img/p0019-11.png){width=438px}

**Figure 5: Installing a Board to the Modular Control Unit Mounting Plate**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Option connector</td><td>2</td><td>Option terminal cover</td></tr>
<tr><td>3</td><td>Option board</td><td>4</td><td>Fixing point at the top</td></tr>
<tr><td>5</td><td>Fixing point at the middle</td><td>6</td><td>Fixing point at the bottom</td></tr>
</table>
</div>

3. Use the screw to attach the board to the fixing point at the top.

4. Attach an option connector to the newly installed board and the board next to it.

<span id="page-20"></span>

5. Attach option terminal covers to the empty terminals.

## 3.7 Sensor Circuit Wire Requirements

**WARNING**

##### NO SAFE FUNCTION

Using sensor wires with a resistance >20 Ω causes the safe function not to work.

l To ensure a properly working safe function, only use sensor circuit wires with a resistance <20 Ω.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Wire cross-section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Wire length [m (ft)]</strong></th></tr>
<tr><td>2.5 (14)</td><td>2x1250 (2x3175)</td></tr>
<tr><td>1.5 (16)</td><td>2x800 (2x2625)</td></tr>
<tr><td>1 (17)</td><td>2x500 (2x1640)</td></tr>
<tr><td>0.75 (18)</td><td>2x300 (2x984)</td></tr>
<tr><td>0.5 (20)</td><td>2x250 (2x820)</td></tr>
</table>
</div>

## 3.8 Connecting Sensor Circuit Wires

IMPORTANT: Route the sensor circuit wires as separate control wires. It is not allowed to use wires from the supply cable or any other mains cables. Use shielded control wires. See <u>3.9 Wiring Diagram</u> for correct wiring.

IMPORTANT: The connections are not pre-wired from the factory.

![](_img/p0020-11.png){width=682px}

**Figure 6: ATEX Temperature Monitor OC7T1 Terminals**

**Table 2: Functions for ATEX Temperature Monitor OC7T1 Terminals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Function</strong></th></tr>
<tr><td>1</td><td>STO A+</td></tr>
<tr><td>2</td><td>STO B+</td></tr>
<tr><td>3</td><td>Logic out<sup>(1)</sup></td></tr>
</table>
</div>

<span id="page-21"></span>

**Table 2: Functions for ATEX Temperature Monitor OC7T1 Terminals -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Function</strong></th></tr>
<tr><td>4</td><td>NC (Not connected)</td></tr>
<tr><td>5</td><td>PTC</td></tr>
<tr><td>6</td><td>PTC</td></tr>
</table>
</div>

- _1) The logic out signal (Logic 1 indicates active motor protection) does not have any safety level and is intended for non-safety-related indication for STO activation, triggered by the ATEX option._

Connect the sensor circuit wires for the ATEX Temperature Monitor OC7T1 as follows:

1. Select the appropriate sensor wires.

2. Route the sensor wires.

3. Remove the shielding in the area of the shielding clamps.

4. Measure the sensor resistance.

5. Connect the sensor circuit wires to terminal 5 and 6 of the ATEX Temperature Monitor OC7T1.

IMPORTANT: Only check PTCs with measuring voltages of <2.5 V.

6. At commissioning and after modification of the plant, check the sensor resistance with a suitable measuring instrument. If the resistance between terminals 1 and 2 is <50 Ω, examine the sensor circuit for a short circuit.

<span id="page-22"></span>

## 3.9 Wiring Diagram

![](_img/p0022-02.png){width=682px}

**Figure 7: Wiring Diagram for ATEX Temperature Monitor OC7T1 with iC7 Drives**

![](_img/p0022-04.png){width=696px}

**Table 3: Functional Safety I/O Terminals in iC7 Drives**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Terminal X31 (integrated control) or X33 (modular control)</strong></th><th colspan="3"><strong>Terminal X32 (integrated control) or X33 (modular control)</strong></th></tr>
<tr><td><strong>Numbering</strong></td><td><strong>Terminal name</strong></td><td><strong>Functions</strong></td><td><strong>Numbering</strong></td><td><strong>Terminal name</strong></td><td><strong>Functions</strong></td></tr>
<tr><td>41</td><td>24 V</td><td>+ 24 V DC Output</td><td>45</td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>42</td><td>S.INA+</td><td>+ STO Input Channel A</td><td>46</td><td>S.INA–</td><td>- STO Input Channel A</td></tr>
</table>
</div>

<span id="page-23"></span>

**Table 3: Functional Safety I/O Terminals in iC7 Drives -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Terminal X31 (integrated control) or X33 (modular control)</strong></th><th colspan="3"><strong>Terminal X32 (integrated control) or X33 (modular control)</strong></th></tr>
<tr><td><strong>Numbering</strong></td><td><strong>Terminal name</strong></td><td><strong>Functions</strong></td><td><strong>Numbering</strong></td><td><strong>Terminal name</strong></td><td><strong>Functions</strong></td></tr>
<tr><td>43</td><td>S.INB+</td><td>+ STO Input Channel B</td><td>47</td><td>S.INB–</td><td>- STO Input Channel B</td></tr>
<tr><td>44</td><td>S.FB+</td><td>+ STO Feedback</td><td>48</td><td>S.FB–</td><td>- STO Feedback</td></tr>
</table>
</div>

## 3.10 Wiring of STO

1. Remove any existing wiring from terminals X31 and X32 in drives with the integrated control board, or from terminal X33 in drives with the modular control board.

2. Connect terminals 45, 46, and 47 with jumper wires, or mount the STO jumper clip from the accessory bag, as illustrated in <u>Figure 8, on X32.</u>

IMPORTANT: The jumper clip is only available for frequency converters.

![](_img/p0023-07.png){width=638px}

**Figure 8: STO Jumper Clip**

3. Connect terminals 1 and 2 of the option to terminals 42 and 43 on the control board.

4. Optional: Connect terminal 3 (Logic out) to an external device for indication of a failure, activated by the ATEX Temperature Monitor option.

## 3.11 Assembly

1. Reinstall all components, including the control panel and all protective covers, that may have been removed when mounting and wiring the option.

2. Ensure that all safety covers, panels, and doors are in place and securely fastened before applying power.

3. To indicate that the ATEX module is integrated, apply the delivered sticker to the front of the drive, see 1.5.2 <u>Markings of the Drive.</u>

4. Connect power to the drive.

5. Perform risk assessment and a commissioning test according to EN ISO 12100.

<span id="page-24"></span>
