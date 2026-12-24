# 9.4 Options

## 9.4.1 Available Options for the Enclosed Drives

**Table 31: Options for the Enclosed Drives**

|**Option group**|**Plus code**|**Description**|
|---|---|---|
|Input options|+GACO|Mains contactor|
||+GAMS|Main switch|
||+GACB|Air circuit breaker fixed|
|Grounding device|+GCEP|Provision for grounding device|
||+GCES|Grounding switch|
|Motor heater control|+IAMH|Motor heater control|
|Cabinet heater|+IBCH|Cabinet heater|
|Motor fan control|+ICFC|Motor fan control|
||+ICF1|Motor fan ctrl/supply 2.5–4 A|
||+ICF2|Motor fan ctrl/supply 4–6.3 A|
||+ICF3|Motor fan ctrl/supply 6.3–10 A|
||+ICF4|Motor fan ctrl/supply 10–16 A|
|Motor brake control|+IDBC|Motor brake control|

<span id="page-149"></span>

**Table 31: Options for the Enclosed Drives -** (continued)

|**Option group**|**Plus code**|**Description**|
|---|---|---|
|24 V DC power supply|+IFCS|24 V DC power supply|
|Service socket|+IGS0|230 V AC socket CEE 7/3|
|Cabinet options power supply|+IHAT|Auxiliary AC voltage transformer|
||+IHAS|Auxiliary AC supply terminals|
|Door signal lights|+IICD|Run, ready, fault|
|Emergency stop|+ILSS|STO/SS1 push button on door|
|Mains cabling direction|+KCIB|Bottom-entry|
||+KCIT|Top-entry|
|Motor cabling direction|+KDOB|Bottom-entry|
||+KDOT|Top-entry|
|Cable entry plate|+KFCP|Plate with no holes|
|Output filter|+MAC2|Common-mode Filter|
||+MAU1|dU/dt Filter|
||+MAU2|dU/dt Filter w/ CM filter|
|Additional cabinets|+NAR4|Empty 400 mm cabinet, right side of the drive|
||+NAR6|Empty 600 mm cabinet, right side of the drive|
||+NAR8|Empty 800 mm cabinet, right side of the drive|
||+NAL4|Empty 400 mm cabinet, left side of the drive|
||+NAL6|Empty 600 mm cabinet, left side of the drive|
||+NAL8|Empty 800 mm cabinet, left side of the drive|
|Cooling options|+OABC|Back-channel cooling|
||+OAOF|Cooling air output flange|
|Power unit lifting|+QALS|Lifting support for power unit|
|Marine Construction|+AFMC|Marine Construction|
|Shipping package|+TAWP|Wooden package|
||+TASE|Sea container package|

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

|**Option**|**Fuse type**|**Maximum fuse rating**|
|---|---|---|
|+ICF1, +ICF2, +ICF3|gG/aM|16 A|
|+ICF4|gG/aM|25 A|

**Table 33: Selecting the Fuse, UL**

|**Option**|**Fuse type**|**Maximum fuse rating**|
|---|---|---|
|+ICF1|Class J|15 A|
|+ICF2, +ICF3, +ICF4|Class J or R|25 A|
