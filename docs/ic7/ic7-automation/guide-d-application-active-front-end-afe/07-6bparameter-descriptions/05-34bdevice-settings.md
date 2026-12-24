# 7.5 34BDevice Settings

<span id="page-140"></span>

![](../_img/p0140-02.png){width=92px}

### 7.4.5.2 Troubleshooting

**P3.5.2.1 Force Recommissioning No. 5904** Recommission all nodes by clearing and reloading configuration.

**NOTICE**

This resets node data.

**P3.5.2.2 Save Diagnostic Log** Save internal logs persistently for debugging.

**No. 5905**

**NOTICE**

It is important to disable this parameter when troubleshooting is complete.

**P3.5.2.3 Service Access**

## No. 5906

Temporarily enables special debug or service interfaces for maintenance. Automatically disabled after power cycle.

**NOTICE**

Use with care: May expose sensitive functions and information.

## 7.5 Device Settings

## 7.5.1 Date & Time

## P5.1.1 Date and Time

## No. 2800

Set the actual time and date. The format is YYYY-MM-DD and HH:MM:SS.

## P5.1.2 Time Mode No. 6232

Select the mode for defining the system time.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Manual|System time is set withparameter**No. 2800**.|
|1|Auto(NTP)|System time is set bya Network Time Protocol server.|

## P5.1.3 NTP Server 1 No. 6233

Set the IPv4 address of the requested NTP server 1.

## P5.1.4 NTP Server 2 No. 6234

Set the IPv4 address of the requested NTP server 2.

## 7.5.2 Control Panel

The parameters in this group are for selecting 1–5 signals for monitoring in the two control panel readout screens. These screens are visible in the panel’s home screen, which can be accessed by pressing the “Home”-button (the house icon). Readout Screen 1 appears first. By navigating downwards with the arrow buttons, Readout Screen 2 appears.

<span id="page-141"></span>

![](../_img/p0141-02.png){width=92px}

### 7.5.2.1 Readout Screen 1 P5.2.1.1 Readout Field 1.1 No. 300

Select the parameter for readout field (screen 1 field 1).

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None||
|9044|DC-link Voltage||
|9041|Grid Frequency||
|9040|Grid Voltage||
|2950|Heat Sink Temperature||
|2952|Control Unit Temperature||
|9053|Grid Power Factor||
|5115|DC-link Current||
|5117|DC-link Power||
|9060|Grid Current||
|9064|Grid Active Power||
|9051|Grid Reactive Power||

**P5.2.1.2 Readout Field 1.2 No. 301** Select the parameter for readout field (screen 1 field 2). Same selection as Field 1.1 ( **No. 300** ).

**P5.2.1.3 Readout Field 1.3 No. 302**

Select the parameter for readout field (screen 1 field 3). Same selection as Field 1.1 ( **No. 300** ).

**P5.2.1.4 Readout Field 1.4 No. 303** Select the parameter for readout field (screen 1 field 4). Same selection as Field 1.1 ( **No. 300** ).

**P5.2.1.5 Readout Field 1.5 No. 304**

Select the parameter for readout field (screen 1 field 5). Same selection as Field 1.1 ( **No. 300** ).

### 7.5.2.2 Readout Screen 2

**P5.2.2.1 Readout Field 2.1 No. 310**

Select the parameter for readout field (screen 2 field 1). Same selection as Field 1.1 ( **No. 300** ).

**P5.2.2.2 Readout Field 2.2 No. 311** Select the parameter for readout field (screen 2 field 2). Same selection as Field 1.1 ( **No. 300** ).

**P5.2.2.3 Readout Field 2.3 No. 312**

Select the parameter for readout field (screen 2 field 3). Same selection as Field 1.1 ( **No. 300** ).
