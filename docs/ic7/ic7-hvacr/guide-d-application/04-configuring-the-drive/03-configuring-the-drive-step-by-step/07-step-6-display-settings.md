# Step 6: Display Settings

The control panel supports the monitoring of the status and performance of the application in multiple ways. The visibility of values depends on the screen shown.

<span id="page-83"></span>

This section focuses on the configurable elements. For more information about the control panel and its usage, see chapter _3.2 Control Panel_ .

The _Home_ screen and the navigation screens show a status line in the upper screen area with up to 3 status values.

|iC7_Application<br>426.9 rpm<br>0.07 kW|REM<br>14.3 Hz|0bl736.13|
|---|---|---|
|**Main Menu**||e3|
|Status|||
|Events|||
|Setup & Service|||
|Control Panel|||
|About this Device|||

**Figure 66: The Status Line**

Configure the status line with parameter group 8.3.2 Status Line.

**Table 16: Example configuration**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Value/Setting</strong></th></tr>
<tr><td>8.3.2.1</td><td>Status Line Left</td><td>Actual Output Value</td></tr>
<tr><td>8.3.2.2</td><td>Status Line Right</td><td>Actual Reference Value</td></tr>
<tr><td>8.3.2.3</td><td>Status Line Center</td><td>Motor Shaft Power</td></tr>
</table>
</div>

The control panel supports 2 status screens. Each of them can display up to 5 status values. The layout of the status screens depends on the number of status values. If only the 1st status value is configured, it is shown as a donut. Otherwise, the values are shown as a list.

![](../../_img/p0083-09.png){width=682px}

**Figure 67: Donut View Example**

**Table 17: Donut View Example Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Value/Setting</strong></th></tr>
<tr><td>8.3.3.1</td><td>Status Value 1.1</td><td>Actual Output Value</td></tr>
<tr><td>8.3.3.2</td><td>Status Value 1.2</td><td>None</td></tr>
<tr><td>8.3.3.3</td><td>Status Value 1.3</td><td>None</td></tr>
<tr><td>8.3.3.4</td><td>Status Value 1.4</td><td>None</td></tr>
<tr><td>8.3.3.5</td><td>Status Value 1.5</td><td>None</td></tr>
</table>
</div>

<span id="page-84"></span>

|iC7_Application<br>Running at Reference|REM<br>14.3 Hz|bm508.10|
|---|---|---|
|**Status 2**||e30|
|Motor Shaft Speed|426.9 rpm||
|Motor Torque|1.85 Nm||
|Motor Shaft Power|0.08 kW||

**Figure 68: List View Example**

**Table 18: List View Example Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Value/Setting</strong></th></tr>
<tr><td>8.3.4.1</td><td>Status Value 2.1</td><td>Motor Shaft Speed</td></tr>
<tr><td>8.3.4.2</td><td>Status Value 2.2</td><td>Motor Torque</td></tr>
<tr><td>8.3.4.3</td><td>Status Value 2.3</td><td>Motor Shaft Power</td></tr>
<tr><td>8.3.4.4</td><td>Status Value 2.4</td><td>None</td></tr>
<tr><td>8.3.4.5</td><td>Status Value 2.5</td><td>None</td></tr>
</table>
</div>

NOTE: The right value of the status line is also shown on the status screens (see the preceding 2 examples).
