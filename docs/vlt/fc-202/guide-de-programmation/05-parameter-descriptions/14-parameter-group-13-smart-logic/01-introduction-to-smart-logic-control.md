# 5.14.1 Introduction to Smart Logic Control

With SLC, it is possible to run up to 4 sequences in parallel. Link between the sequences to create customer- and application-specific behaviors by using logic rules. In active fire mode/emergency mode, operation related to the motor control is disabled.

Smart logic control (SLC) is a sequence of user-defined actions (see parameter 13-52 SL Controller 1 Action) executed by the SLC when the associated user-defined event (see parameter 13-51 SL Controller 1 Event) is evaluated as true by the SLC. The condition for an event can be a particular status, or that the output from a logic rule or a comparator operand becomes true. That leads to an associated action as illustrated:

<span id="page-281"></span>

![](../../_img/p0281-01.png){width=682px}

**Figure 73: Smart Logic Control (SLC)**

Events and actions are each numbered and linked in pairs (states). This means that when the 1st event is fulfilled (becomes true), the 1st action is executed. After this, the conditions of the 2nd event are evaluated and if evaluated true, the 2nd action is executed, and so on. Only 1 event is evaluated at any time. If an event is evaluated as false, nothing happens (in the SLC) during the current scan interval and no other events are evaluated. This means that when the SLC starts, it evaluates the 1st event (and only the 1st event) in each scan interval. Only when the 1st event is evaluated as true, the SLC executes the 1st action and starts evaluating the 2nd event. It is possible to program 1–20 events and actions. When the last event/action has been executed, the sequence starts over again from the 1st event/ action.

Four concurring sequences can be defined with each up to 20 event and action pairs. The sequences are executed at the same time but operate separately. For example, sequence 1 may have executed 3 actions, while sequence 2 still waits for its 1st event to occur. In this example, parameter 13-00 SL Controller Mode [0], parameter 13-01 Start Event [1], and parameter 13-02 Stop Event [2] correspond to sequence 1, sequence 2, sequence 3.

**NOTE:** Comparators, flip-flops, timers, and logic rules are shared between sequences.

![](../../_img/p0281-06.png){width=682px}

**Figure 74: Example of Events and Actions**

<span id="page-282"></span>

## Starting and stopping the SLC

Start and stop the SLC by selecting [1] On or [0] Off in parameter 13-00 SL Controller Mode. The SLC always starts in state 0 (where it evaluates event [0]). The SLC starts when the start event (defined in parameter 13-01 Start Event) is evaluated as true (provided that [1] On is selected in parameter 13-00 SL Controller Mode). The SLC stops when the stop event (parameter 13-02 Stop Event) is true. 13-03 Reset SLC resets all SLC parameters and starts programming from scratch.

**NOTE:** SLC is only active in auto-on mode, not in hand-on mode.
