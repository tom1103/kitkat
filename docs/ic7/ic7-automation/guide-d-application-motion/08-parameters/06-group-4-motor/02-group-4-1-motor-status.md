# 8.6.2 Group 4.1 Motor Status

### P 4.1.1 Motor Current

Shows the actual motor current.

<span id="page-150"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9000|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.2 Relative Motor Current

Shows the actual motor current in % of the nominal motor current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 200)|
|---|---|---|---|
|**Parameter Number:**|9001|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.3 U-phase RMS Current

Shows the U-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9020|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.4 V-phase RMS Current

Shows the V-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9021|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.5 W-phase RMS Current

Shows the W-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9022|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.6 Motor Voltage

Shows the actual motor voltage.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9005|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.7 Relative Motor Voltage

Shows the actual motor voltage in % of the nominal motor voltage.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 200)|
|---|---|---|---|
|**Parameter Number:**|9006|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

![](../../_img/p0150-20.png){width=701px}

<span id="page-151"></span>

## P 4.1.11 Motor Torque

Shows the actual motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (-10000000 — 10000000)|
|---|---|---|---|
|**Parameter Number:**|9009|**Unit:**|Nm|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 4.1.12 Relative Motor Torque

Shows the motor torque in % of the nominal motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1708|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 4.1.13 Motor Shaft Power

Shows the actual power at the motor shaft.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9008|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 4.1.14 Relative Motor Shaft Power

Shows the actual motor shaft power in % of the nominal motor shaft power.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|1707|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 4.1.15 Motor Electrical Power

Shows the actual motor power.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9043|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 4.1.16 Motor Thermal Load (ETR)

Shows the estimated thermal load of the motor calculated by the ETR function.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2951|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 4.1.17 Motor Current Output

Select an output for the motor current signal. The scale of the signal is 0–100% of the nominal current.

**Default Value:** – **Parameter Type:** Selection

<span id="page-152"></span>

|**Parameter Number:**|2302|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 4.1.18 Motor Voltage Output

Select an output for the motor voltage signal. The scale of the signal is 0–100% of the nominal voltage.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2303|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 4.1.19 Absolute Motor Torque Output

Select an output for the motor torque signal. The scale of the signal is 0–100% of the absolute value of the nominal torque.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2306|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 4.1.20 Extended Motor Torque Output

Select an output for the motor torque signal. The scale of the signal is -200...200% of the nominal torque.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2310|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 4.1.21 Absolute Motor Speed Output

Select an output for the motor speed signal. The scale of the signal is 0–100% of the absolute value of the nominal speed.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2301|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-153"></span>

## P 4.1.22 Extended Motor Speed Output

Select an output for the motor speed signal. The scale of the signal is -200...200% of the nominal speed.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2309|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 4.1.23 Motor Power Output

Select an output for the motor power signal. The scale of the signal is 0–100% of the nominal power.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2305|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 4.1.24 AMA Progress

Shows the progress of the Automatic Motor Adaptation (AMA).

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|429|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 4.1.26 Motor Temperature

Shows the actual temperature of the motor.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|1630|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 4.1.28 Rs Measured

When a Rs measurement is stored for use after drive power recycle, the value is shown here; otherwise it is zero.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|433|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read Only|

<span id="page-154"></span>

## P 4.1.29 Back EMF Measured Coast

Shows the measured back EMF constant of PM motors. The voltage is measured right after a coast signal has been applied. The value is given as line-line RMS at 1000 RPM. To make use of this measurement, the motor must run above 15 % of the motor nominal speed when the coast signal is applied. This measurement does not work for motors that cannot spin freely after coast.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|1631|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|
