# 5.14.5 13-2* Timers

Use the result (true or false) form timers directly to define an event (see parameter 13-51 SL Controller Event), or as boolean input in a logic rule (see parameter 13-40 Logic Rule Boolean 1, parameter 13-42 Logic Rule Boolean 2, or parameter 13-43 Logic Rule Boolean 3). A timer is only false when started by an action, for example [29] Start timer 1, until the timer value entered in this parameter has elapsed. Then the timer becomes true again. All parameters in this parameter group are array parameters with index 0–2. Each index programs the equivalent timer, for example, index 0 programs timer 0.

## 13-20 SL Controller Timer

|**Default value:**|Size related|**Parameter type:**|Array [10]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-3|
|**Data type:**|Timediff w/o DateID|**Change during operation:**|True|

Enter the value to define the duration of the false output from the programmed timer. A timer is only false if it is started by an action (that is _[29] Start timer 1_ ) and until the given timer value has elapsed.

<span id="page-305"></span>
