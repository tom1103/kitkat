# 8.2 Time-based Actions and Preventive Maintenance Plug-ins

## 8.2.1 Overview of Time-based Actions and Preventive Maintenance Plug-ins

For the VLT® HVAC Drive FC 102, VLT® AQUA Drive FC 202, and VLT® AutomationDrive FC 301/FC 302, the VLT® Motion Control Tool MCT 10 provides the following plug-ins:

- Clock features.

- Preventive maintenance.

- Time-based actions.

NOTE: Consult the product-specific design guide for detailed information about the drive.

## 8.2.2 Features of Time-based Actions

### 8.2.2.1 Clock Functions

The VLT® Motion Control Tool MCT 10 enables setup of the clock functions.

The clock functions are grouped in 2 sublevels:

- Date and time.

- Working days.

### 8.2.2.2 Date and Time

In the _Date and time_ dialog, the following groups of settings are available:

- Display format.

- Set date and time.

- Daylight saving time.

- Enable clock fault.

Display format in LCP

<span id="page-97"></span>

Select how date and time are presented in the LCP on the drive. In VLT® Motion Control Tool MCT 10 parameters, date and time format depends on PC regional options (date and time format).

#### Set date and time

Change the date and time in the drive from the PC. Normally, it should be set to use the date and time of the connected PC. When the time of the connected PC is in another time zone, it is beneficial to set the date and time manually. Date and time are changed in the VLT® Motion Control Tool MCT 10 project file or in the drive only when the _Change_ checkbox is ticked.

#### Daylight saving time

Set the date and time for daylight saving.

Daylight saving time begins for most of the United States at 2:00 a.m. on the first Sunday of April. Time reverts to standard time at 2:00 a.m. on the last Sunday of October. In the U.S., each time zone switches at a different time. In the European Union, summer time begins and ends at 1:00 a.m. Universal Time (Greenwich Mean Time). It begins the last Sunday in March and ends the last Sunday in October. In the EU, all time zones change at the same moment.

#### Enable clock fault

If the clock is not set up, the drive shows a specific warning. Enable or disable the clock fault function.

### 8.2.2.3 Defining Working Days

NOTE: Additional working days and non-working days include the year and must be updated every year.

##### Procedure

1. Select _First day of the week_ (Monday or Sunday).

2. Select working days and non-working days.

3. Set additional working days (maximum 5).

4. Set additional non-working days (maximum 15).

<span id="page-98"></span>

![](../_img/p0098-01.png){width=638px}

**Figure 107: Define Working Days**

## 8.2.3 Preventive Maintenance

The preventive maintenance feature supports the planning of periodic maintenance of both the drive and other technical equipment. If the defined date and time of preventive maintenance is passed, the item is marked red.

![](../_img/p0098-05.png){width=682px}

**Figure 108: Preventive Maintenance**

<span id="page-99"></span>

NOTE: Program the clock parameters (parameters in the Clock functions folder) for preventive maintenance to function correctly.

##### Procedure

1. Double-click the cells in the right view to specify application item, action, and interval.

2. Reset Maintenance Word (in parameter 23-15 Reset Maintenance Word) and write to the drive.

## 8.2.4 Timed Actions

The time-based actions function enables automation of real-time controlled events.

Actions, which can be programmed, are the same as known from the SLC (smart logic controller), see <u>8.1 Smart Logic Controller Plug-in.</u>

NOTE: The clock parameters (parameters in the Clock functions folder) must be correctly programmed for timed actions to function correctly.

![](../_img/p0099-09.png){width=622px}

**Figure 109: Time-based Actions**

##### Procedure

1. Select _Timed Actions_ in the product folder.

2. Double-click the cells in the right view to specify:

   - Action.

   - Time.

   - Recurrence.

<span id="page-100"></span>
