# 5.2 Secure Boot

On every power-up, hardware security features are used to validate the authenticity and integrity of the bootloader. This validates the signatures of the software packages loaded into memory before handing over execution to the firmware. If validation fails at any stage, the iC7-Automation does not start and switches to recovery mode.

The validation process in the iC7-Automation is fully automated. PC tools such as MyDrive® Insight also perform validation and warn the user if a software package is invalid before use. Software packages can be verified by loading them in the PC tool and attempting an update, as shown in the following steps:

1. Connect with MyDrive® Insight.

2. Select _Setup & Service_ > _Software update_ > _PLEASE SELECT A FILE_ .

<span id="page-22"></span>

![](../_img/p0022-01.png){width=638px}

**Figure 10: Software Package (Example)**

3. Select the respective software package and select _NEXT_ .

![](../_img/p0022-04.png){width=638px}

**Figure 11: Selecting Software Package (Example)**

4. Select _UPDATE_ in the following window.

<span id="page-23"></span>

![](../_img/p0023-02.png){width=638px}

**Figure 12: Update Software Package (Example)**

IMPORTANT: The update fails if any part of the software package does not have a valid signature. See the example of the failed update window in Figure 13.

![](../_img/p0023-05.png){width=613px}

**Figure 13: Failed Update (Example)**

5. An alert window appears. Select _YES_ in the alert window to start the software update process.

<span id="page-24"></span>

![](../_img/p0024-02.png){width=607px}

**Figure 14: Proceed the Update of the Software Package (Example)**
