# Event Details

Each event has a unique event number, a short descriptive name, and a more detailed description. The events are grouped according to error codes defined in IEC 61800-7-201.

Unlike the individual event number, the groups are not unique, since multiple errors can be related to each other. As an example, different motor side ground faults share the same group number 0x2330.

![](../_img/p0368-07.png){width=682px}

**Figure 108: Parts of the Event Notification in the Control Panel**

|**Number**|**Explanation**|
|---|---|
|1|An icon indicating the event type.|
|2|An event group number (hexadecimal).|
|3|A unique event number.|

<span id="page-369"></span>

##### Number Explanation

- 4 A short descriptive headline.

- 5 A detailed description split in 1–3 elements:

   - A description of the event.

   - For warnings and faults:

      - A description of the potential cause of the event.

      - A short description of mitigating actions to avoid or clear the event.

In the example picture <u>Figure 108:</u>

- The bell icon indicates that the event is a fault.

- The event group is 3130h, and the event number is 4160.

- The event headline is Missing Grid Phase.

- The detailed description indicates that the fault is due to a missing grid phase and instructs to check the grid supply, cabling, and connections.
