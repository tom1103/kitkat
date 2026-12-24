# 5.8 Denial of Service Protection

Denial of Service (DoS) is a type of attack that attempts to make devices or network resources unavailable to its intended users. This is commonly done by sending a flood of messages to overwhelm the interfaces or services so they can no longer respond to legitimate requests.

Adversaries may also attempt to exhaust the computational resources of the iC7-Automation, for example, by opening many concurrent connections that require dynamically allocated state information or that consume computing resources.

The iC7-Automation has separated the real-time operations:

- Spinning the motor

- Performing the control loop

- Checking electrical protections

- And so forth

<span id="page-44"></span>

From the asynchronous operations:

- Updating the control panel

- Writing configuration parameters

- Writing log files

- And so forth

If the resources of the asynchronous operations are exhausted, the real-time operations are unaffected because they are scheduled at a higher priority. The iC7-Automation also limits the number of operations that are typically resource-consuming, for example, the number of concurrent network connections.

When network traffic exceeds the resource limits of the iC7-Automation, messages are dropped/rejected to ensure that essential functions continue to work. Some fieldbuses detect connection disruptions and will cease operation and go to a failsafe state. It is recommended to use this function and to set the corresponding failsafe operation in the parameters, see Figure 51.

Set failsafe action: Select _Parameters_ > _Connectivity_ > _Protocols_ > _General Settings Process Data_ > 10.3.1.12 Process Data Timeout Response.

![](../_img/p0044-09.png){width=682px}

**Figure 51: Process Data Timeout Response - Parameter**

The setting of the parameter Process Data Timeout Response can be selected from the drop-down menu _Process Data Timeout Response_ .

![](../_img/p0044-12.png){width=216px}

**Figure 52: Process Data Timeout Response**

Details of the settings are available from the _?_ in the top right corner of the drop-down menu.

<span id="page-45"></span>

![](../_img/p0045-01.png){width=682px}

**Figure 53: Details from Process Data Timeout Response**
