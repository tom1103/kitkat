# 8.7.15 Group 5.15 Synchronous Modes

## 8.7.15.1 Group 5.15.1 Synchronous Modes Status

### P 5.15.1.1 Synchronizing Status

Shows the status of synchronizing.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>319</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Idle</td><td></td></tr>
<tr><td>1</td><td>Active</td><td></td></tr>
<tr><td>3</td><td>Error</td><td>FeatureStatusErrorText.</td></tr>
<tr><td>4</td><td>Aborted</td><td>FeatureStatusAbortedText.</td></tr>
<tr><td>5</td><td>In Sync</td><td>FeatureStatusInSyncText.</td></tr>
</table>
</div>

### P 5.15.1.2 Synchronizing Active Output

Select a digital output to signal that synchronizing is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>320</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.15.1.3 Synchronizing In Sync Output

Select a digital output to signal that the drive is in sync with the master. Tolerance for in sync is set by the synchronization window.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>321</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

#### <u>8.2.5 I/O Addressing.</u>

### P 5.15.1.4 Synchronizing Aborted Output

Select a digital output to signal that synchronizing has been aborted, for example, by a stop command.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>322</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0286-20.png){width=701px}

<span id="page-287"></span>

### P 5.15.1.5 Synchronizing Error Output

Select a digital output to signal that synchronizing has been aborted or not started due to an error.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>323</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.15.1.6 Synchronizing Error

Shows the synchronizing error which is active when correcting a position deviation at start, during catch up of a running master, or when superimposed movement is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>332</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## 8.7.15.2 Group 5.15.2 Configuration

### P 5.15.2.1 Start Synchronizing Input

Select a digital input for starting synchronization. Start behavior defines at which point the follower position is locked to the master position. The signal is level triggered.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>324</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.15.2.2 Synchronization Window

Set a synchronization window for activating the in-sync signal. The in sync is set when the difference between follower position and master position has been within +/- the synchronization window for the time set by synchronization window delay.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>325</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.15.2.3 Synchronization Window Delay

Set a delay for the in-sync signal. Relates to synchronization window.

<span id="page-288"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 16777216000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>326</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.15.3 Group 5.15.3 Gear Mode Settings

### P 5.15.3.1 Sync Mode & Start Behavior

Select synchronizing with or without marker correction and start behavior. This defines at which point the follower position is locked to the master position.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Relative Sync At Start)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>327</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Relative Sync At Start</td><td>Follower position is locked to the master position when operation mode is gear control, the drive is enabled and started, and start synchronizing is true.</td></tr>
<tr><td>1</td><td>Relative Sync</td><td>Follower position is locked to the master position when start synchronizing is true, independent of the operation mode and drive status.</td></tr>
<tr><td>2</td><td>Absolute Sync</td><td>With Start AND Start Synchronizing signals set the follower position is locked to the same master position.</td></tr>
<tr><td>3</td><td>Marker Catch Up</td><td>Start Synchronizing signal locks the follower position to the master position, and marker alignment is done when the first valid pair of markers is found. The first marker alignment is done by the follower catching up.</td></tr>
<tr><td>4</td><td>Marker Sync</td><td>Start Synchronizing signal locks the follower position to the master position and marker alignment is done when the first valid pair of markers is found. The first marker alignment is done by catching up or slowing down, depending on the order of detected markers.</td></tr>
<tr><td>5</td><td>Marker Slow Down</td><td>Start Synchronizing signal locks the follower position to the master position and marker alignment is done when the first valid pair of markers is found. The first marker alignment is done by the follower slowing down.</td></tr>
</table>
</div>

### P 5.15.3.2 Gear Ratio Numerator

Set the numerator for the gear ratio used in gear mode. Is used in combination with gear ratio denominator.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>328</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0288-11.png){width=701px}

<span id="page-289"></span>

### P 5.15.3.3 Gear Ratio Denominator

Set the denominator for the gear ratio used in gear mode. Is used in combination with gear ratio numerator.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>329</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.15.3.4 Superimposed Speed Difference

Set the speed reference for the superimposed motion which is added to the actual speed of the underlying motion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0.000000001 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>823</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.15.4 Group 5.15.4 Marker Correction Settings

### P 5.15.4.1 Master Marker Selection

Select which signal is used as master marker sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Touch Probe 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>330</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Touch Probe 1</td><td>Use Touch Probe 1 as the source.</td></tr>
<tr><td>1</td><td>Touch Probe 2</td><td>Use Touch Probe 2 as the source.</td></tr>
</table>
</div>

### P 5.15.4.2 Follower Marker Selection

Select which signal is used as the follower marker sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Touch Probe 2)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>331</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Touch Probe 1</td><td>Use Touch Probe 1 as the source.</td></tr>
<tr><td>1</td><td>Touch Probe 2</td><td>Use Touch Probe 2 as the source.</td></tr>
</table>
</div>

### P 5.15.4.3 Marker Distance

Set the distance between two consecutive instances of master markers. 0 disables the functionality and accepts every marker.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2147483647)</td></tr>
</table>
</div>

<span id="page-290"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>336</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.15.4.4 Marker Window

Set the marker position tolerance window around the marker distance. Signals detected outside the window are ignored.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>334</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
