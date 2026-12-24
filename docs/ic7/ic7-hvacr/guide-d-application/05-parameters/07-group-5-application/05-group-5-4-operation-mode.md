# Group 5.4 Operation Mode

## Group 5.4.2 Settings

### P 5.4.2.16 Operation Mode

Select the drive operation mode.

|**Default Value:**|0 (Speed control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2500|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Speed control|The drive controls the motor speed.|
|21|Process control|The drive controls a process variable based on feedback to the<br>process controller.|
|22|Multi pump control|The drive controls a system where multiple pumps contribute to<br>generating flow and pressure in the system. A process controller is<br>used to control the process variable based on feedback.|

### P 5.4.2.20 Rotational Direction Limit

Sets the limit for directional rotation of the motor.

|**Default Value:**|1 (Positive Direction)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2501|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Both Directions|Allow the motor to spin both clockwise and counterclockwise.|
|1|Positive Direction||

<span id="page-153"></span>
