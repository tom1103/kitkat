# 8.1 Smart Logic Controller Plug-in

From version 2.13, VLT® Motion Control Tool MCT 10 supports the smart logic controller plug-in. This feature enables quick setup of logical sequence programs.

The smart logic controller monitors a predetermined event. When the specified event occurs, it performs a predetermined act and starts monitoring the next predetermined event. The smart logic controller continues like this in up to 20 different steps until it returns to step 1 – monitoring the 1st specified event.

The smart logic controller can monitor any parameter that can be characterized as true or false. This includes digital commands and logic expressions, which allow sensor outputs to determine the operation. Temperature, pressure, flow, time, load, frequency, voltage, and other parameters combined with the operators >, <, =, AND, and OR form logic expressions that control the drive logically in any application.

The smart logic controller supports multiple controllers. The basic functionality is the same, but the appearance differs slightly due to multiple controllers being available in different tabs.

Refer to the relevant design guide for a full overview of the smart logic controller features.
