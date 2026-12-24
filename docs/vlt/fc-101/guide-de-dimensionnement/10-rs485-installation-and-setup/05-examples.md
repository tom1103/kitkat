# 10.5 Examples

## 10.5.1 Writing a Parameter Value

Change parameter 4-14 Motor Speed High Limit [Hz] to 100 Hz.

Write the data in EEPROM.

PKE = E19E hex - Write single word in parameter 4-14 Motor Speed High Limit [Hz]:

- IND = 0000 hex.

- PWEHIGH = 0000 hex.

- PWELOW = 03E8 hex.

Data value 1000, corresponding to 100 Hz, see the chapter <u>10.4.12 Conversion.</u>

The telegram looks like Figure 110.

<span id="page-112"></span>

![](../_img/p0112-01.png){width=684px}

**Figure 110: Telegram**

**NOTICE**

Parameter 4-14 Motor Speed High Limit [Hz] is a single word, and the parameter command for write in EEPROM is E. Parameter 4-14 Motor Speed High Limit [Hz] is 19E in hexadecimal.

The response from the follower to the master is shown in Figure 111.

![](../_img/p0112-06.png){width=684px}

**Figure 111: Response from Master**

## 10.5.2 Reading a Parameter Value

Read the value in parameter 3-41 Ramp 1 Ramp Up Time.

PKE = 1155 hex - Read parameter value in parameter 3-41 Ramp 1 Ramp Up Time:

- IND = 0000 hex.

- PWEHIGH = 0000 hex.

- PWELOW = 0000 hex.

![](../_img/p0112-14.png){width=684px}

**Figure 112: Telegram**

If the value in parameter 3-41 Ramp 1 Ramp Up Time is 10 s, the response from the follower to the master is shown in Figure 113.

![](../_img/p0112-17.png){width=684px}

**Figure 113: Response**

3E8 hex corresponds to 1000 decimal. The conversion index for parameter 3-41 Ramp 1 Ramp Up Time is -2, that is, 0.01.

Parameter 3-41 Ramp 1 Ramp Up Time is of the type Unsigned 32.
