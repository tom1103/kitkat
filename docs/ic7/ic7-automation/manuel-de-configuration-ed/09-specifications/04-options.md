# 9.4 Options

## 9.4.1 Available Options for the Enclosed Drives

**Table 31: Options for the Enclosed Drives**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option group</strong></th><th><strong>Plus code</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="3">Input options</td><td>+GACO</td><td>Mains contactor</td></tr>
<tr><td>+GAMS</td><td>Main switch</td></tr>
<tr><td>+GACB</td><td>Air circuit breaker fixed</td></tr>
<tr><td rowspan="2">Grounding device</td><td>+GCEP</td><td>Provision for grounding device</td></tr>
<tr><td>+GCES</td><td>Grounding switch</td></tr>
<tr><td>Motor heater control</td><td>+IAMH</td><td>Motor heater control</td></tr>
<tr><td>Cabinet heater</td><td>+IBCH</td><td>Cabinet heater</td></tr>
<tr><td rowspan="5">Motor fan control</td><td>+ICFC</td><td>Motor fan control</td></tr>
<tr><td>+ICF1</td><td>Motor fan ctrl/supply 2.5–4 A</td></tr>
<tr><td>+ICF2</td><td>Motor fan ctrl/supply 4–6.3 A</td></tr>
<tr><td>+ICF3</td><td>Motor fan ctrl/supply 6.3–10 A</td></tr>
<tr><td>+ICF4</td><td>Motor fan ctrl/supply 10–16 A</td></tr>
<tr><td>Motor brake control</td><td>+IDBC</td><td>Motor brake control</td></tr>
</table>
</div>

<span id="page-149"></span>

**Table 31: Options for the Enclosed Drives -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option group</strong></th><th><strong>Plus code</strong></th><th><strong>Description</strong></th></tr>
<tr><td>24 V DC power supply</td><td>+IFCS</td><td>24 V DC power supply</td></tr>
<tr><td>Service socket</td><td>+IGS0</td><td>230 V AC socket CEE 7/3</td></tr>
<tr><td rowspan="2">Cabinet options power supply</td><td>+IHAT</td><td>Auxiliary AC voltage transformer</td></tr>
<tr><td>+IHAS</td><td>Auxiliary AC supply terminals</td></tr>
<tr><td>Door signal lights</td><td>+IICD</td><td>Run, ready, fault</td></tr>
<tr><td>Emergency stop</td><td>+ILSS</td><td>STO/SS1 push button on door</td></tr>
<tr><td rowspan="2">Mains cabling direction</td><td>+KCIB</td><td>Bottom-entry</td></tr>
<tr><td>+KCIT</td><td>Top-entry</td></tr>
<tr><td rowspan="2">Motor cabling direction</td><td>+KDOB</td><td>Bottom-entry</td></tr>
<tr><td>+KDOT</td><td>Top-entry</td></tr>
<tr><td>Cable entry plate</td><td>+KFCP</td><td>Plate with no holes</td></tr>
<tr><td rowspan="3">Output filter</td><td>+MAC2</td><td>Common-mode Filter</td></tr>
<tr><td>+MAU1</td><td>dU/dt Filter</td></tr>
<tr><td>+MAU2</td><td>dU/dt Filter w/ CM filter</td></tr>
<tr><td rowspan="6">Additional cabinets</td><td>+NAR4</td><td>Empty 400 mm cabinet, right side of the drive</td></tr>
<tr><td>+NAR6</td><td>Empty 600 mm cabinet, right side of the drive</td></tr>
<tr><td>+NAR8</td><td>Empty 800 mm cabinet, right side of the drive</td></tr>
<tr><td>+NAL4</td><td>Empty 400 mm cabinet, left side of the drive</td></tr>
<tr><td>+NAL6</td><td>Empty 600 mm cabinet, left side of the drive</td></tr>
<tr><td>+NAL8</td><td>Empty 800 mm cabinet, left side of the drive</td></tr>
<tr><td rowspan="2">Cooling options</td><td>+OABC</td><td>Back-channel cooling</td></tr>
<tr><td>+OAOF</td><td>Cooling air output flange</td></tr>
<tr><td>Power unit lifting</td><td>+QALS</td><td>Lifting support for power unit</td></tr>
<tr><td>Marine Construction</td><td>+AFMC</td><td>Marine Construction</td></tr>
<tr><td rowspan="2">Shipping package</td><td>+TAWP</td><td>Wooden package</td></tr>
<tr><td>+TASE</td><td>Sea container package</td></tr>
</table>
</div>

## 9.4.2 Air Circuit Breaker (+GACB)

At the factory, the network frequency of the circuit breaker trip unit is set to 50 Hz. If the network frequency is 60 Hz, the circuit breaker must be adjusted. Otherwise, the protection functions do not work correctly. Do not change the settings when the main supply is on.

NOTE: Do not operate the air circuit breaker directly from the ON/OFF push buttons on the air circuit breaker. If necessary, these buttons can be locked with a padlock with a maximum dimension of 8 mm.

Circuit breakers with a DIP switch-type trip unit:

l Select the correct network frequency with the DIP switch.

<span id="page-150"></span>

Circuit breakers with a touch screen:

1. Connect a USB-C cable between a laptop and the circuit breaker and the touch screen.

2. Navigate from the Home page to Settings -> Configuration -> Main Frequency.

The default PIN code to access the configuration settings is 000001.

3. Change the main frequency.

4. Confirm the changes.

5. Check that the frequency is updated in the upper part of the touch screen.

## 9.4.3 Grounding Switch (+GCES)

**WARNING**

#### GROUNDING SWITCH OPTION

The grounding switch does not ground the upstream circuit of the air circuit breaker.

l Follow the local safety rules and regulations when operating the grounding switch.

The grounding switch option is used for work grounding during service of the enclosed drive.

The positions of the grounding switch:

- OFF. The handle is in the horizontal position.

- ⏚ = Main circuit of the enclosed drive is connected to ground. The handle is in the vertical position.

It is possible to lock the handle of the grounding switch into each of the positions with a padlock.

The simultaneous closing of the air circuit breaker and the grounding switch is prevented by electrical interlocking. The air circuit breaker is equipped with an undervoltage coil that is de-energized when the grounding switch is in the ⏚ position. The grounding switch is equipped with a locking coil which prevents the closing of the grounding switch when the air circuit breaker is closed.

When the grounding switch is in the ⏚ position, it is not possible to pre-charge the AFE module.

The auxiliary control voltage must be on when operating the grounding switch. When the grounding switch is interlocked, turning the handle can damage the grounding switch.

For more details, see the circuit diagrams delivered with the product.

## 9.4.4 STO/SS1 Push Button on Door (+ILSS)

The STO inputs are wired to the (-SFG) emergency stop push button on the control compartment door. External emergency stop push buttons can be connected to the same circuit.

See more information in the _iC7 Series Emergency Stop Button (+ILSS) Operating Guide, Enclosed Drives_ .

## 9.4.5 Auxiliary AC supply (+IHAS)

A product with a maximum of 5 cabinet sections:

The Auxiliary AC supply (+IHAS) cable must be short-circuit and overload protected with a 16-A 2-pole C-curve miniature circuit breaker. In UL installations, the Auxiliary AC supply cable must be protected with a UL 489 16-A branch-circuit 2-pole miniature circuit breaker. The power requirement for the Auxiliary AC supply is a maximum of 1700 W.

A product with more than 5 cabinet sections:

The Auxiliary AC supply (+IHAS) cable must be short-circuit and overload protected with a 25-A 2-pole C-curve miniature circuit breaker. In UL installations, the Auxiliary AC supply cable must be protected with a UL 489 25-A branch-circuit 2-pole miniature circuit breaker. The power requirement for the Auxiliary AC supply is a maximum of 2000 W.

<span id="page-151"></span>

## 9.4.6 Motor Fan Control/Supply (+ICF1, +ICF2, +ICF3, +ICF4)

Motor fan control/supply (+ICF1, +ICF2, +ICF3, +ICF4) supply cable must be short-circuit protected according to the local regulations.

Protect the supply with an aM/gG fuse if the short circuit current is above these values:

- 690 V: above 3 kA

- 500 V: above 20 kA

- 440 V: above 30 kA

- 400 V: no limit

**Table 32: Selecting the Fuse, IEC**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Fuse type</strong></th><th><strong>Maximum fuse rating</strong></th></tr>
<tr><td>+ICF1, +ICF2, +ICF3</td><td>gG/aM</td><td>16 A</td></tr>
<tr><td>+ICF4</td><td>gG/aM</td><td>25 A</td></tr>
</table>
</div>

**Table 33: Selecting the Fuse, UL**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Fuse type</strong></th><th><strong>Maximum fuse rating</strong></th></tr>
<tr><td>+ICF1</td><td>Class J</td><td>15 A</td></tr>
<tr><td>+ICF2, +ICF3, +ICF4</td><td>Class J or R</td><td>25 A</td></tr>
</table>
</div>
