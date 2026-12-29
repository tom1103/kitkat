# 6.14.5 13-2* Timers

Use the result (true or false) from timers directly to define an event (see parameter 13-51 Controller Event), or as boolean input in a logic rule (see parameter 13-40 Logic Rule Boolean 1, parameter 13-42 Logic Rule Boolean 2, or parameter 13-44 Logic Rule Boolean 3). A timer is only false when started by an action, for example, [29] Start timer 1, until the timer value entered in this parameter has elapsed. Then it becomes true again. All parameters in this parameter group are array parameters with indexes 0–9. Select index 0 to program timer 0, select index 1 to program timer 1, and so on.

## 13-20 SL Controller Timer

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Timediff w/o DateID</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the value to define the duration of the false output from the programmed timer. A timer is only false if it is started by an action (that is _[29] Start timer 1_ ) and until the given timer value has elapsed.
