# 8 7BTroubleshooting

<span id="page-162"></span>

![](_img/p0162-02.png){width=92px}

## 8 Troubleshooting

## 8.1 Viewing and Resetting Events

The iC7 power converter series can produce three types of events. Info, Warning, and Fault type events.

Info events are events mainly notifications of situations, or for logging events into the event history. Info events are not highlighted through any indicator LEDs and so on. An active info and its details can be viewed in the Active Events list and the same information is stored into the Event History. An info event is reset automatically once the triggering conditions are no longer active.

When a warning event occurs, status indicators on the control panel and control board LEDs turn yellow, and a yellow, triangular warning symbol appears in the device status panel of MyDrive® Insight. An active warning and its details can be viewed in the Active Events list and the same information is stored into the Event History. While a warning is active, the converter remains operational. A warning event is reset automatically once the triggering conditions are no longer active.

When a fault event occurs, status indicators on the control panel and control board LEDs turn red, and a red, bell-shaped fault symbol appears in the device status panel of MyDrive® Insight. An active fault and its details can be viewed in the Active Events list and the same information is stored into the Event History. When a fault becomes active, the converter stops operation. Depending on the fault and the settings, the main circuit breaker can also be opened. To reset a fault event the fault triggering conditions must be inactive, and a reset command (fault acknowledgment) must be given to the converter.

To access the Active Events on the control panel, press the [Info] button on the home screen, or navigate to **3.2.1 Active Events** in the parameter menu **.** With MyDrive® Insight, establish a connection to the drive and navigate to Events > Live.

To access the Even History on the control panel, navigate to **3.2.2 Event History** in the parameter menu **.** With MyDrive® Insight, establish a connection to the drive and navigate to Events > Live.

## 8.2 Reading the Event Summary Table

The following chapter contains a summarized table of all the events in an Active Front End converter.

Events in iC7 converters have 2 different identifiers: Group numbers and Individual numbers. The group numbers for iC7 converters follow the DRIVECOM industry standard error code specification. [The specification originated with the Interbus communication profile. The Interbus V3.0 base profile](http://interbus.de/dl/Basisprofil_V3.0.pdf) [was released on 2018-04-19. The inverter specific profile](http://interbus.de/dl/InterbusProfile_driv_22_de.pdf) was released on 1997-12-15. The error code specification was adopted by CAN in Automation and ODVA and is used within their respective [Converter Profile. The list of standardized error codes can be found within IEC 61800-7-201.](https://sd.ds.dk/Account/LogOn?ReturnUrl=%2f#q=61800-7-201&t=ds)

Unlike individual numbers, the group numbers are not unique since multiple errors can be related to each other. An example is different ground faults which share the Group Number 0x2330.

The rest of the table shows a display name, brief description, possible causes for the event and associated mitigation actions (if applicable).
