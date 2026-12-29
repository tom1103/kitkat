# 8.8.4 Events (Menu Index 6.4)

## 8.8.4.1 Group 6.4.3 Event Simulation

### P 6.4.3.1 Simulate Event

Select a response to trigger a simulated event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No Action)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1400</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No Action</td><td>No event is triggered.</td></tr>
<tr><td>1</td><td>Response 1</td><td>Activate event response 1.</td></tr>
</table>
</div>

![](../../_img/p0349-22.png){width=720px}

<span id="page-350"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Response 2</td><td>Activate event response 2.</td></tr>
<tr><td>3</td><td>Response 3</td><td>Activate event response 3.</td></tr>
<tr><td>4</td><td>Response 4</td><td>Activate event response 4.</td></tr>
<tr><td>5</td><td>Response 5</td><td>Activate event response 5.</td></tr>
<tr><td>6</td><td>Response 6</td><td>Activate event response 6.</td></tr>
<tr><td>7</td><td>Response 7</td><td>Activate event response 7.</td></tr>
<tr><td>8</td><td>Response 8</td><td>Activate event response 8.</td></tr>
<tr><td>9</td><td>Response 9</td><td>Activate event response 9.</td></tr>
<tr><td>10</td><td>Response 10</td><td>Activate event response 10.</td></tr>
</table>
</div>

### P 6.4.3.2 Simulate Persisting Event

Select a response to trigger a persisting simulated event. Set back to 0 to allow a reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No Action)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1401</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No Action</td><td>No event is triggered.</td></tr>
<tr><td>1</td><td>Response 1</td><td>Activate event response 1.</td></tr>
<tr><td>2</td><td>Response 2</td><td>Activate event response 2.</td></tr>
<tr><td>3</td><td>Response 3</td><td>Activate event response 3.</td></tr>
<tr><td>4</td><td>Response 4</td><td>Activate event response 4.</td></tr>
<tr><td>5</td><td>Response 5</td><td>Activate event response 5.</td></tr>
<tr><td>6</td><td>Response 6</td><td>Activate event response 6.</td></tr>
<tr><td>7</td><td>Response 7</td><td>Activate event response 7.</td></tr>
<tr><td>8</td><td>Response 8</td><td>Activate event response 8.</td></tr>
<tr><td>9</td><td>Response 9</td><td>Activate event response 9.</td></tr>
<tr><td>10</td><td>Response 10</td><td>Activate event response 10.</td></tr>
</table>
</div>

### P 6.4.3.3 Simulate Event Number

Set the number of the event to be simulated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5260</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1402</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-351"></span>

## 8.8.4.2 Group 6.4.4 Auto Reset

The automatic reset function enables the resetting of events without the need for a manual reset operation. This function is enabled with parameter 6.4.4.1 Auto Reset.

When the function is enabled, a timer starts when an event requiring a reset is first triggered. An automatic reset is attempted at the end of each time interval. If any event requiring a reset is still active, the automatic reset attempt does not succeed, and the timer continues running. Once the maximum number of automatic reset attempts is reached, the automatic reset function stops, and a manual reset is required to clear the events.

If all events are reset (through either an automatic or manual reset), the function resets the number of attempts and stops the timer. The next event to trigger will begin a new cycle.

**NOTICE**

Before activating any automatic fault reset functions or changing limit values, make sure that no dangerous situations can occur after restart. If the auto reset function is activated, the device connected to the drive output starts automatically after an automatic fault reset.

**NOTICE**

A small set of events cannot be reset by the auto reset functionality, either because of safety reasons or because the events are critical for the lifetime of the drive.

### P 6.4.4.1 Auto Reset

Enable the automatic resetting of faults.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1405</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 6.4.4.2 Auto Reset Max Attempts

Set the maximum number of automatic resets that is allowed before a manual reset is required. 0 means the drive will auto reset infinite times. Some events can not be auto reset due to hardware protection or for safety reasons.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1406</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 6.4.4.3 Auto Reset Time Interval

Set the time interval from when an event happens to when it is automatically reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1407</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0351-20.png){width=720px}

<span id="page-352"></span>
