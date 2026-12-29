# 3 Installation

## 3.1 Verifying the Shipment and the Contents

1. Make sure that the items supplied and the information on the product label correspond to the order confirmation.

The product label is placed on the front and right side of the option casing.

![](_img/p0008-05.png){width=637px}

**Figure 1: Example of a Product Label**

- 1 Product name of the functional extension 2 Code number identifying the option 3 Serial number 4 2D code containing code number, serial number, production year and week, and product name.

- 5 Identification of I/O connections on the option 6 Order number identifying the option kit that was ordered

- 7 Compliance and approval markings (if not covered by drive approvals).

## 3.2 Items Supplied

Functional extension options can be ordered as a preinstalled option by using the dedicated model code, or as a separate option for field mounting by using the code number.

When the option is not mounted at the factory, the following items are included in the shipment:

- Option board + connector(s)

- EMC plate

- Screw

- Option connector

- Metal clamp

- Installation guide

## 3.3 Required Tools

- Torx 20 screwdriver for mounting EMC plate Slot C-E.

- Slotted screwdriver (maximum 3 mm) for releasing the spring-loaded terminals of the plug connector.

- Wire crimpers may be needed for certain sensor cable types.

<span id="page-9"></span>

## 3.4 Installing Functional Extensions in Frequency Converters

The instructions in this chapter apply to frequency converters with an integrated control board. For more detailed information, see <u>[iC7](https://assets.danfoss.com/documents/latest/276344/AN389824059610en-000101.pdf) [Series Functional Extension Options Installation Guide (danfoss.com).](https://assets.danfoss.com/documents/latest/276344/AN389824059610en-000101.pdf)</u>

**DANGER**

##### SHOCK HAZARD FROM THE DRIVE

Touching electrical parts of the drive can cause death or serious injury even after the equipment has been disconnected from AC or DC supply.

- Perform the following steps before touching any internal components: Disconnect the AC or DC supply from the drive. Disconnect the devices from the drive output. If there is a brake option, disconnect the brake. If there is a load share/regeneration option, disconnect it.

Wait for the capacitors to discharge fully. Refer to the label on the drive for the correct discharge time. Use a voltage meter to ensure that the capacitors in the drive have discharged fully.

NOTE: The Encoder/Resolver Option OC7M0 must be installed in option slot A.

For more information on option slot locations in frequency converters, refer to the product-specific design guide. For information on slot identification in software, refer to the application guide.

1. Remove the control panel, terminal cover, and control panel cradle.

<span id="page-10"></span>

![](_img/p0010-01.png){width=638px}

2. Remove the interface board, place the option board in the slot, and reinstall the interface board.

<span id="page-11"></span>

**NOTICE**

The interface boards are not interchangeable between drives.

l Reinstall the interface board in the same drive that it was removed from.

![](_img/p0011-04.png){width=638px}

<span id="page-12"></span>

## 3.5 Installing Boards to the Modular Control Unit

Use these instructions to install a board, for example an option board, to the mounting plate of the modular control unit. For more detailed information, see <u>[iC7 Series Functional Extension Options Installation Guide (danfoss.com).](https://assets.danfoss.com/documents/latest/276344/AN389824059610en-000101.pdf)</u>

**CAUTION**

##### DAMAGE TO OPTION BOARDS

Do not install, remove, or replace option boards on the drive or converter when the power is on. Doing this can damage the boards.

l Switch off the drive or converter before installing, removing, or replacing option boards.

1. Remove the screw that is pre-attached to the fixing point at the top of the mounting plate and keep it.

2. Slide the lower edge of the board to the mounting plate fixing point.

![](_img/p0012-09.png){width=342px}

![](_img/p0012-10.png){width=438px}

**Figure 2: Installing a Board to the Modular Control Unit Mounting Plate**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Option connector</td><td>2</td><td>Option terminal cover</td></tr>
<tr><td>3</td><td>Option board</td><td>4</td><td>Fixing point at the top</td></tr>
<tr><td>5</td><td>Fixing point at the middle</td><td>6</td><td>Fixing point at the bottom</td></tr>
</table>
</div>

3. Use the screw to attach the board to the fixing point at the top.

4. Attach an option connector to the newly installed board and the board next to it.

5. Attach option terminal covers to the empty terminals.

<span id="page-13"></span>
