# 7.2 G1 Monitoring

This group contains readouts for monitoring the operation of the converter.

## 7.2.1 Basic Monitoring

This group contains readouts for monitoring the basic operation of the converter.

## P1.1.1 Grid Voltage

## No. 9040

Shows grid line-to-line voltage (RMS) at the point of common coupling. If the converter is equipped with a voltage measurement option OC7V0 the voltage is measured via the option board. Otherwise, the voltage is measured from drive output terminals.

## P1.1.2  Grid Frequency No. 9041

Shows the actual grid frequency. If the converter is equipped with a voltage measurement option OC7V0 the frequency is measured via the option board. Otherwise, the frequency is measured from drive output terminals.

## P1.1.3  DC-Link Voltage

## No. 9044

Shows the actual DC-link voltage.

## P1.1.4 Application Status Word 1 No. 6201

Shows the status of the Application Status Word 1. The meaning of the bits is described in the following table.

<span id="page-82"></span>

![](../_img/p0082-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Ready to Run</td><td>0: The unit is not ready to start modulation.<br>1: The unit is ready to start modulation.</td></tr>
<tr><td>1</td><td>Run</td><td>0: The unit is not running (modulating)<br>1: The unit is running (modulating)</td></tr>
<tr><td>2</td><td>Info</td><td>0: No info level event is active.<br>1: One or more info level events are active.</td></tr>
<tr><td>3</td><td>Warning</td><td>0: No warning level events are active.<br>1: One or more warning level events are active.</td></tr>
<tr><td>4</td><td>Fault</td><td>0: No fault level events are active.<br>1: One or more fault level events are active.</td></tr>
<tr><td>5</td><td>PC Control</td><td>0: The active control place is not PC.<br>1: The active control place is PC.</td></tr>
<tr><td>6</td><td>CP Control</td><td>0: The active control place is not the control panel.<br>1: The active control place is the control panel.</td></tr>
<tr><td>7</td><td>IO Control</td><td>0: The active control place is not I/O.<br>1: The active control place is I/O.</td></tr>
<tr><td>8</td><td>Fieldbus Control</td><td>0: The active control place is not fieldbus.<br>1: The active control place is fieldbus.</td></tr>
<tr><td>9</td><td>Reserved</td><td>--</td></tr>
<tr><td>10</td><td>Reserved</td><td>--</td></tr>
<tr><td>11</td><td>Run Enable</td><td>0: Run enable input is false.<br>1: Run enable input is true.</td></tr>
<tr><td>12</td><td>Start Active</td><td>0: Start command is not active.<br>1: Start command is active.</td></tr>
<tr><td>13</td><td>Quick Stop</td><td>0: Quick stop is not active.<br>1: Quick stop is active.</td></tr>
<tr><td>14…15</td><td>Reserved</td><td>--</td></tr>
</table>
</div>

## P1.1.5 Application Status Word 2 No. 6202

Shows the status of the Application Status Word 2. The meaning of the bits is described in the following table.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Toggled Info</td><td>0 (steady): No info level event is active.<br>1: One or more info level events are active.<br>If a new info level event becomes active when this bit is high, it is lowered for one second before being raised again.</td></tr>
<tr><td>1</td><td>Toggled warning</td><td>0 (steady): No warning level event is active.<br>1: One or more warning level events are active.<br>If a new warning level event becomes active when this bit is high, it is lowered for one second before being raised again.</td></tr>
<tr><td>2</td><td>Toggled Fault</td><td>0 (steady): No fault level event is active.<br>1: One or more fault level events are active.</td></tr>
</table>
</div>

<span id="page-83"></span>

![](../_img/p0083-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td>If a new fault level event becomes active when this bit is high, it is lowered for one second before being raised again.</td></tr>
<tr><td>3</td><td>Ready to Start Pre-Charge</td><td>0 (steady): Pre-charging is not allowed.<br>1: Pre-charging is allowed.</td></tr>
<tr><td>4</td><td>Ready to Close MCB</td><td>0 (steady): Closing the main circuit breaker is not allowed when DC Link pre-charging is complete.<br>1: Closing the main circuit breaker is allowed when DC Link pre-charging is complete.</td></tr>
<tr><td>5</td><td>Pre-Charge Detected</td><td>0 (steady): Pre-charging is not detected.<br>1: Pre-charging is detected.</td></tr>
<tr><td>6</td><td>Pre-Charge Command</td><td>0 (steady): The pre-charging relay output command is not active.<br>1: The pre-charging relay output command is active.</td></tr>
<tr><td>7</td><td>MCB Close Command</td><td>0 (steady): The main circuit breaker closing relay output command is not active.<br>1: The main circuit breaker closing relay output command is active.</td></tr>
<tr><td>8</td><td>MCB Feedback</td><td>0 (steady): The main circuit breaker is open.<br>1: The main circuit breaker is closed.</td></tr>
<tr><td>9</td><td>Switch Off Request</td><td>0 (steady): Switch off interlock is not active.<br>1: Switch off interlock is active.</td></tr>
<tr><td>10</td><td>Pre-Charge Ready</td><td>0: The unit is not pre-charged.<br>1: The unit is pre-charged.</td></tr>
<tr><td>11…15</td><td>Reserved</td><td>--</td></tr>
</table>
</div>

## P1.1.6 Fault Status Word 1 No. 6203

Shows the fault status word 1. The meaning of the bits is described in the following table.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Over Current</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 8320.</td></tr>
<tr><td>1</td><td>DC Link Over Voltage</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 12816.</td></tr>
<tr><td>2</td><td>DC Link Under Voltage</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 12832.</td></tr>
<tr><td>3</td><td>Unit over temperature</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 17168.</td></tr>
<tr><td>4</td><td>Unit Under Temperature</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 17184.</td></tr>
<tr><td>5</td><td>Control card over temp</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 17406.</td></tr>
</table>
</div>

<span id="page-84"></span>

![](../_img/p0084-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>6</td><td>Grid Phase</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 12592.</td></tr>
<tr><td>7</td><td>Reserved</td><td>--</td></tr>
<tr><td>8</td><td>Earth</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 9008.</td></tr>
<tr><td>9</td><td>Fan failure</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 28927.</td></tr>
<tr><td>10</td><td>Fieldbus issue</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 33024.</td></tr>
<tr><td>11</td><td>HMI control lost</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 30080.</td></tr>
<tr><td>12</td><td>Feedback failure</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 32767.</td></tr>
<tr><td>13</td><td>Thermistor</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 17025.</td></tr>
<tr><td>14</td><td>Auxiliary device</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 17151.</td></tr>
<tr><td>15</td><td>External temp meas</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 17024.</td></tr>
<tr><td>16</td><td>Overvoltage</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 12560.</td></tr>
<tr><td>17</td><td>Undervoltage</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events in group number 12576.</td></tr>
</table>
</div>

## P1.1.7 Fault Status Word 2 No. 6204

Shows the Fault Status Word 2. The meaning of the bits is described in the following table.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Reserved</td><td>--</td></tr>
<tr><td>1</td><td>Pre-Charge Failed</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 5380.</td></tr>
</table>
</div>

<span id="page-85"></span>

![](../_img/p0085-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>2</td><td>MCB Feedback Error</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 5376.</td></tr>
<tr><td>3</td><td>Quick Stop Active</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 5130.</td></tr>
<tr><td>4</td><td>Thermistor Over Temperature</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: events number 5143, 5144, 5145.</td></tr>
<tr><td>5</td><td>MCB Trip</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 5378.</td></tr>
<tr><td>6</td><td>External Event</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: events number 5123, 5124.</td></tr>
<tr><td>7</td><td>Cooling Supervision Fault</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 1061.</td></tr>
<tr><td>8</td><td>Fieldbus Watchdog</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 5120.</td></tr>
<tr><td>9</td><td>Line Synchronization Fault</td><td>0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: events number 4160, 4161, 4166.</td></tr>
<tr><td>10</td><td>Not Applicable</td><td>Not used for AFE.</td></tr>
<tr><td>11…15</td><td>Reserved</td><td>--</td></tr>
</table>
</div>

**P1.1.8 Warning Status Word 1 No. 6203** Shows the warning status word 1. The meaning of the bits is described in the following table.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Over Current</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 8320.</td></tr>
<tr><td>1</td><td>DC Link Over Voltage</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 12816.</td></tr>
<tr><td>2</td><td>DC Link Under Voltage</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 12832.</td></tr>
<tr><td>3</td><td>Unit over temperature</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 17168.</td></tr>
</table>
</div>

<span id="page-86"></span>

![](../_img/p0086-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>4</td><td>Unit Over Temperature</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 17184.</td></tr>
<tr><td>5</td><td>Control card over temp</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 17406.</td></tr>
<tr><td>6</td><td>Grid Phase</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 12592.</td></tr>
<tr><td>7</td><td>Reserved</td><td>--</td></tr>
<tr><td>8</td><td>Earth</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 9008.</td></tr>
<tr><td>9</td><td>Fan failure</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 28927.</td></tr>
<tr><td>10</td><td>Fieldbus issue</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 33024.</td></tr>
<tr><td>11</td><td>HMI control lost</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 30080.</td></tr>
<tr><td>12</td><td>Feedback failure</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 32767.</td></tr>
<tr><td>13</td><td>Thermistor</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 17025.</td></tr>
<tr><td>14</td><td>Auxiliary device</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 17151.</td></tr>
<tr><td>15</td><td>External temp meas</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 17024.</td></tr>
<tr><td>16</td><td>Overvoltage</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 12560.</td></tr>
<tr><td>17</td><td>Undervoltage</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events in group number 12576.</td></tr>
</table>
</div>

**P1.1.9 Warning Status Word 2**

Shows the Warning Status Word 2. The meaning of the bits is described in the following table.

<span id="page-87"></span>

![](../_img/p0087-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Reserved</td><td>--</td></tr>
<tr><td>1</td><td>Pre-Charge Failed</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5380.</td></tr>
<tr><td>2</td><td>MCB Feedback Error</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5376.</td></tr>
<tr><td>3</td><td>Quick Stop Active</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5130.</td></tr>
<tr><td>4</td><td>Thermistor Over Temperature</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: events number 5143, 5144, 5145.</td></tr>
<tr><td>5</td><td>MCB Trip</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5378.</td></tr>
<tr><td>6</td><td>External Event</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: events number 5123, 5124.</td></tr>
<tr><td>7</td><td>Cooling Supervision Fault</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 1061.</td></tr>
<tr><td>8</td><td>Fieldbus Watchdog</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5120.</td></tr>
<tr><td>9</td><td>Line Synchronization Fault</td><td>0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: events number 4160, 4161, 4166.</td></tr>
<tr><td>10</td><td>Not Applicable</td><td>Not used for AFE.</td></tr>
<tr><td>11…15</td><td>Reserved</td><td>--</td></tr>
</table>
</div>

## P1.1.10 Last Fault Number No. 1610

Shows the number of the most recent active fault.

## P1.1.11 Last Warning Number No. 1609

Shows the number of the most recent active warning.

## P1.1.12 Grid Ctrl. Status Word

## No. 6540

Shows the current state of Grid Control Status Word. The meaning of the bits is described in the following table.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Ready</td><td>0: Converter is not ready (one of the bits of Grid Ctrl. Ready Status word is not true,</td></tr>
</table>
</div>

<span id="page-88"></span>

![](../_img/p0088-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td>or McbClosed is false).<br>1: Converter is ready.</td></tr>
<tr><td>1</td><td>Running</td><td>0: Converter is not running.<br>1: Converter is running.</td></tr>
<tr><td>2</td><td>Reserved</td><td>--</td></tr>
<tr><td>3</td><td>Fault Active</td><td>0: No faults are active.<br>1: One or more faults are active.</td></tr>
<tr><td>4</td><td>Reserved</td><td>--</td></tr>
<tr><td>5</td><td>Reserved</td><td>--</td></tr>
<tr><td>6</td><td>DC-Link Pre-Charge Ready</td><td>0: DC-link pre-charge is not ready.<br>1: DC-link pre-charge is ready.</td></tr>
<tr><td>7</td><td>LCL-Filter Pre-Charge Ready</td><td>0: LCL-filter pre-charge is not ready.<br>1: LCL-filter pre-charge is ready.</td></tr>
<tr><td>8…15</td><td>Reserved</td><td>--</td></tr>
</table>
</div>

## P1.1.13 Grid Ctrl. Ready Status Word No. 5096

Shows the current state of Grid Control Ready Status Word. The meaning of the bits is described in the following table.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Run Enabled</td><td>0: Run Enable is missing.<br>1: Run Enable is active.</td></tr>
<tr><td>1</td><td>Fault Active Inverse</td><td>0: One or more faults are active.<br>1: No active faults.</td></tr>
<tr><td>2</td><td>Pre-Charged</td><td>0: Pre-charge is not completed.<br>1: Pre-charge is completed.</td></tr>
<tr><td>3</td><td>DC-Link Voltage Supervision</td><td>0: DC-link voltage is not within the undervoltage and overvoltage fault limits.<br>1: DC-link voltage is within the undervoltage and overvoltage fault limits.</td></tr>
<tr><td>4</td><td>Power Unit Ready</td><td>0: Power unit is not ready.<br>1: Power unit is ready.</td></tr>
<tr><td>5</td><td>Successful Phase Sync.</td><td>0: Error in grid voltage phase-locked loop.<br>1: No error in grid voltage phase-locked loop.</td></tr>
<tr><td>6</td><td>Frequency Supervision</td><td>0: Grid frequency is not within the instantaneous trip limits.<br>1: Grid frequency is within the instantaneous trip limits.</td></tr>
<tr><td>7</td><td>Grid Voltage Supervision</td><td>0: Grid voltage is not within the instantaneous stop limits.<br>1: Grid voltage is within the instantaneous stop limits.</td></tr>
<tr><td>8</td><td>Correct Voltage Measurement<br>Option Wiring</td><td>0: The phase orders of the converter terminal voltage and the voltage measurement option are different.<br>1: The phase orders of the converter terminal voltage and the voltage measurement option are the same.</td></tr>
<tr><td>9</td><td>Valid LCL Filter Values</td><td>0: LCL-filter data is not correct.<br>1: LCL-filter data is correct.</td></tr>
<tr><td>10</td><td>Valid Control Configuration</td><td>0: DC-link under &amp; over-voltage limits are very close to each other.<br>1: DC-link under &amp; over-voltage limits are wide enough for operation.</td></tr>
</table>
</div>

<span id="page-89"></span>

![](../_img/p0089-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>11</td><td>Reserved</td><td>--</td></tr>
<tr><td>12</td><td>Reserved</td><td>--</td></tr>
<tr><td>13</td><td>EV Measurement Ready</td><td>0: External voltage measurement is not ready for closed-loop control<br>1: External voltage measurement is ready for closed-loop control</td></tr>
<tr><td>14–15</td><td>Reserved</td><td>--</td></tr>
</table>
</div>

## P1.1.14 Application Ready Status Word No. 6525 Shows the status of the application regarding the ability to start modulating.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Switch On Enabled</td><td>0: The “Switch On Enabled” signal (parameter <strong>No. 4728</strong>) is inactive.<br>1: The “Switch On Enabled” signal (parameter <strong>No. 4728</strong>) is active.</td></tr>
<tr><td>1</td><td>Main Circuit Breaker Close Enabled</td><td>0: The “Main Circuit Breaker Close Enable” (parameter <strong>No. 6557</strong>) signal is inactive. 1: The “Main Circuit Breaker Close Enable” (parameter <strong>No. 6557</strong>) signal is active.</td></tr>
<tr><td>2</td><td>Main Circuit Breaker Ready</td><td>0: Main Circuit Breaker is either open, or the LCL Filter is not energized if the MCB Closing Mode (parameter <strong>No. 6559</strong>) is set to be based on it<br>1: Main Circuit Breaker is closed, or the LCL Filter is energized if the MCB Closing Mode (parameter <strong>No. 6559</strong>) is set to be based on it.</td></tr>
<tr><td>3</td><td>Quick Stop</td><td>0: The “Quick Stop” signal (parameter <strong>No. 212</strong>) is active.<br>1: The “Quick Stop” signal (parameter <strong>No. 212</strong>) is inactive.</td></tr>
<tr><td>4–15</td><td>Reserved</td><td>--</td></tr>
</table>
</div>

## 7.2.2 Control Mode and Reference Monitoring

## P1.2.1 Reactive Current Ref. No. 2875

Reactive current reference in % of grid nominal current.

## P1.2.2 DC-link Voltage Ref. % Actual No. 6543

Shows the actual DC-link voltage reference in % of the grid nominal voltage (peak amplitude).

## 7.2.3 Limit Monitoring

## P1.3.1 Current Limit (Actl.) No. 2882

Grid total output current limit in % of the grid nominal current.

## P1.3.2 Neg. Active Current Limit (Actl.) No. 2878

Shows the active current limit in negative direction in % of the grid nominal current. See parameter **No. 2947** for sign convention to be used for positive current direction.

## P1.3.3 Pos. Active Current Limit (Actl.) No. 2880

Shows the active current limit in positive direction in % of the grid nominal current. See parameter **No. 2947** for sign convention to be used for positive current direction.

## P1.3.4 Neg. Active Power Limit (Actl.) No. 2879

Shows the active power limit in negative direction in % of the grid nominal power. See parameter **No. 2947** for sign convention to be used for positive power direction.

<span id="page-90"></span>

![](../_img/p0090-02.png){width=92px}

## P1.3.5 Pos. Active Power Limit (Actl.) No. 2881

Shows the active power limit in positive direction in % of the grid nominal power. See parameter **No. 2947** for sign convention to be used for positive power direction.

## 7.2.4 Start and Stop Monitoring

## P1.4.1 Pre-Charge Active

## No. 6561

Shows when pre-charge is active.

**P1.4.2 Pre-Charge Ready** Shows when the pre-charge is ready.

**No. 6562**

**P1.4.3 MCB Close Active** Shows main circuit breaker close request.

## No. 171

**P1.4.4 MCB Feedback No. 172**

Show Main circuit breaker close feedback.

## 7.2.5 Control Place Monitoring

## P1.5.1 Active Control Place No. 113

Shows the control place that controls the converter. The indication numbers are presented in the following table.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>PC control</td><td>PC (MyDrive® Insight) is the active control place commanding the converter.</td></tr>
<tr><td>1</td><td>Local control</td><td>Local (control panel) is the active control place commanding the converter.</td></tr>
<tr><td>2</td><td>Fieldbus control</td><td>Fieldbus is the active control place commanding the converter.</td></tr>
<tr><td>3</td><td>I/O control</td><td>I/O is the active control place commanding the converter.</td></tr>
</table>
</div>

## P1.5.2 FB Forcing Requested No. 116

Shows the status of the fieldbus control place forcing request.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>FB forcing is not requested.</td></tr>
<tr><td>1</td><td>Active</td><td>FB forcing is requested.</td></tr>
</table>
</div>

**P1.5.3 I/O Forcing Requested No. 117** Shows the status of the I/O-control place forcing request.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>I/O forcing is not requested.</td></tr>
<tr><td>1</td><td>Active</td><td>I/O forcing is requested.</td></tr>
</table>
</div>

## P1.5.4 Local Control Forcing Requested No. 124

Shows the status of the local control place forcing request (made from control panel REM/LOC button).

<span id="page-91"></span>

![](../_img/p0091-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>Local (panel) control forcing is not requested.</td></tr>
<tr><td>1</td><td>Active</td><td>Local (panel) control forcing is requested.</td></tr>
</table>
</div>

## 7.2.6 Converter Output Monitoring

## P1.6.1 Converter Output Current

## No. 9000

Shows the converter output current.

## P1.6.2 Converter Output Current % No. 9001

Shows the converter output current in % of grid nominal current.

**P1.6.3 Converter Output Voltage** Shows the converter output voltage.

## No. 9005

## 7.2.7 Grid Monitoring

## P1.7.1 Grid Frequency

## No. 9041

Shows the actual grid frequency. If the converter is equipped with a voltage measurement option OC7V0, the frequency is measured via the option board. Otherwise, the frequency is measured from drive output terminals.

## P1.7.2 Grid Voltage No. 9040

Shows grid line-to-line voltage (RMS) at the point of common coupling. If the converter is equipped with a voltage measurement option OC7V0, the voltage is measured via the option board. Otherwise, the voltage is measured from drive output terminals.

## P1.7.3 Grid Voltage Imbalance No. 9047

Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.

## P1.7.4 Grid Current No. 9060

Shows the current at the point of common coupling.

## P1.7.5 Grid Current % No. 9061

Shows the current at the point of common coupling in % of grid nominal current. The grid nominal current is defined in Grid Settings.

## P1.7.6 Grid Active Current % No. 9062

Shows the active current in % of grid nominal current.

**P1.7.7 Grid Reactive Current % No. 9063** Shows the reactive current in % of grid nominal current.

**P1.7.8 Grid Active Power No. 9064**

Shows grid active power.

## P1.7.9 Grid Active Power % No. 9065 Shows grid active power in % of grid nominal power.

<span id="page-92"></span>

![](../_img/p0092-01.png){width=92px}

### Application Guide

**P1.7.10 Grid Reactive Power % No. 9052** Shows grid reactive power in % of grid nominal power.

**P1.7.11 L1-L2 Line Voltage (RMS) No. 9048** Shows the L3-L1 line voltage (RMS). **P1.7.12 L2-L3 Line Voltage (RMS) No. 9049** Shows the L3-L1 line voltage (RMS).

**P1.7.13 L3-L1 Line Voltage (RMS) No. 9050** Shows the L3-L1 line voltage (RMS).

**7.2.8 DC-Link Monitoring P1.8.1 DC-link Voltage No. 9044**

Shows the actual DC-link voltage.

**P1.8.2 DC-link Voltage % No. 6542**

Shows the actual DC-link voltage in % of the grid nominal voltage rectified value.

## 7.2.9 Converter Control Monitoring

## P1.9.1 Actual Switching Frequency No. 2923

Shows the actual switching frequency. The actual switching frequency of the converter can be varied by some of the internal overriding functions (for example derating). This value shows the actual switching frequency after the override functions.

## P1.9.2 Modulation Index No. 5101

Shows the modulation index, which is the ratio between the peak value of the phase-to-phase voltage fundamental wave and the DC-link voltage.

## P1.9.3 Control Unit Temperature No. 2952

Shows the temperature of the control unit.

## 7.2.10 Protection Monitoring

### 7.2.10.1 Measured Temp. Protection Status

This group contains the readout values for the temperature values measured by the temperature sensors, which are connected to the Temperature Measurement option board OC7T0.

**P1.10.1.1 Protection 1 Temp. No. 5200**

Shows the temperature measured for the temperature protection.

**P1.10.1.2 Protection 2 Temp. No. 5201** Shows the temperature measured for the temperature protection. **P1.10.1.3 Protection 3 Temp. No. 5202** Shows the temperature measured for the temperature protection.

## P1.10.1.4 Protection 4 Temp. No. 5203

<span id="page-93"></span>

![](../_img/p0093-02.png){width=92px}

Shows the temperature measured for the temperature protection.

**P1.10.1.5 Protection 5 Temp. No. 5204** Shows the temperature measured for the temperature protection.

## P1.10.1.6 Protection 6 Temp. No. 5205

Shows the temperature measured for the temperature protection.

**P1.10.1.7 Protection 7 Temp. No. 5273** Shows the temperature measured for the temperature protection.

**P1.10.1.8 Protection 8 Temp. No. 5274** Shows the temperature measured for the temperature protection.

**P1.10.1.9 Protection 9 Temp. No. 5275** Shows the temperature measured for the temperature protection.

## P1.10.1.10 Protection 10 Temp. No. 5276

Shows the temperature measured for the temperature protection.

## 7.2.11 Power Unit Monitoring

**P1.11.1 Power Capacity**

## No. 2836

Shows the power capacity of the converter as a percentage. The value is derived from the number of active power units compared to the nominal power unit count of the converter.

**P1.11.2 Unit Nominal Voltage No. 2830**

Shows the nominal voltage setting as a result of the setting of parameter **Unit Voltage Class (No. 2832)** .

**P1.11.3 Unit Nominal Current**

**No. 2831**

Shows the nominal current of the unit.

**P1.11.4 Heat Sink Temperature**

## No. 2950

Shows the temperature of the power unit heat sink.

## P1.11.5 Active Power Unit Mask No. 249

Bit mask that represents which of the power units are active.

|**NOTICE**|
|---|

|This parameter is only visible in drives with star coupler board units.|
|---|

**7.2.12 Cooling Fan Monitoring P1.12.1 Main Fan Speed No. 2931** Shows the speed of the main cooling fan.

**P1.12.2 Internal Fan Speed No. 2926**

<span id="page-94"></span>

![](../_img/p0094-02.png){width=92px}

Shows the speed of the internal cooling fan.

## 7.2.13 Fieldbus Process Data Monitoring

## P1.13.1 Fieldbus Control Word No. 1335

Shows the fieldbus control word process data signal value. See 2.3.1 Fieldbus Control Word and Bit Description for further information.

## P1.13.2 FB Status Word No. 1307

Shows the fieldbus status word process data signal value. See 2.3.2 Fieldbus Status Word and Bit Description for further information.

## P1.13.3 FB DC-link Voltage Ref. No. 6533

Shows the incoming fieldbus process data DC-link voltage reference in % of the grid nominal voltage (peak amplitude).

## 7.2.14 Logic Monitoring

## P1.14.1 Logic Speed Reference

## No. 21110

Shows Logic dc-link voltage reference.

## P1.14.2 Logic State No. 21094 Shows the current active state in Logic.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No State</td><td>No state active.</td></tr>
<tr><td>1</td><td>State 1</td><td>State 1 active.</td></tr>
<tr><td>2</td><td>State 2</td><td>State 2 active.</td></tr>
<tr><td>3</td><td>State 3</td><td>State 3 active.</td></tr>
<tr><td>4</td><td>State 4</td><td>State 4 active.</td></tr>
<tr><td>5</td><td>State 5</td><td>State 5 active.</td></tr>
</table>
</div>

## P1.14.3 Time in current state No. 21095

Shows the time that the current state in Logic has been active.

## P1.14.4 Logic Running Mode No. 21091

Shows the current running mode for Logic.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Running</td><td>Logic is in execution mode</td></tr>
<tr><td>1</td><td>Programming</td><td>Logic is in programming mode.</td></tr>
<tr><td>2</td><td>Disabled</td><td>Logic is disabled. Change to Programming mode to edit the configuration.</td></tr>
</table>
</div>
