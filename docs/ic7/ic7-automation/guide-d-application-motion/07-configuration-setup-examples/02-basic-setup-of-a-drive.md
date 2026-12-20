# 7.2 Basic Setup of a Drive

The basic setup of the drive consists of the following configuration steps.

1. Configure the grid settings.

<span id="page-84"></span>

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|1.2.1|Grid Type|TN|2942|

2. Configure the power unit settings.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|2.2.1.1|Unit Voltage Class|Low-voltage range|2832|
|2.2.1.2|Overload Mode|High overload (HO1)|2833|

3. Configure the operating mode.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.4.2.16|Operation Mode|Speed control|2500|
|4.3.1.5|Motor Feedback Mode|Open loop|2502|

4. Configure the control place settings.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.5.2.1|Control Place Selection|Advanced control|114|
|5.5.3.1.2|Local Control Mode|Allow local control|107|
|5.5.6.1.1|Advanced Start Input|Fieldbus start, Basic I/O T13|4722|
|5.5.6.1.2|Advanced Start Logic|Source 1|1933|
|5.5.6.1.7|Advanced Coast Inverse Input|Fieldbus coast, Basic I/O T16|4724|
|5.5.6.1.8|Advanced Coast Inverse Logic|Source 1|1936|

5. Configure the fieldbus communications (if available). See the relevant fieldbus guide.

6. Configure the readouts in the control panel. See .
