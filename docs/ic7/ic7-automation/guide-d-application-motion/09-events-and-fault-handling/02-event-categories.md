# 9.2 Event Categories

The events are categorized in 4 types, with increasing criticality.

#### Info

Info events are notifications of a specific situation, or they log an event in the history log. Info events are not highlighted by any indicator LEDs. An active info and related details can be viewed in the active events list and the same information is stored in the event history. An info event is automatically reset once the conditions triggering it are no longer active.

**Warning**

Warning events notify and make the operator aware of situations that can influence the operation of the drive. To avoid a more critical situation (fault), attention to the warning is usually required.

When a warning event occurs, status indicators turn yellow, and a triangular warning symbol appears in MyDrive® Insight. An active warning can be viewed in the active events list and the same information is stored in the event history. The drive remains operational while the warning is active. A warning event is reset automatically once the conditions triggering it are no longer active.

#### Fault

Fault events are critical to the continuing operation of the drive and require attention and action from the operator. Continuing operation is only possible if the issue causing the event is removed.

When a fault event occurs, status indicators turn red, and a red bell-shaped fault symbol appears in MyDrive® Insight. An active fault can be viewed in the active events list and the same information is stored in the event history. The drive stops operation when a fault occurs. To reset a fault event, the conditions triggering the fault must be removed and a reset command must be given.

#### Protected fault

A protected fault is comparable to the fault event, with the exception that it requires a power cycling of the drive to be reset. The event type is used for situations that are critical to continued operation and require extra attention before a reset.

Each event is described by a short descriptive heading and info about the event. If the event is a warning or fault, additional information on the possible cause and mitigation is provided as well.

Further details can be found in the following chapters about events and their causes.
