# 5.5 Session Timeout

iC7-Automation supports a session inactivity timeout on human machine interfaces. The session timeout is configurable in the menu _parameters_ as shown in Figure 45.

<span id="page-39"></span>

![](../_img/p0039-01.png){width=614px}

**Figure 45: Session Inactivity Timeout Parameter**

The timeout is reset whenever there is human activity on an interface, for example, pressing a button on the control panel. Setting the timeout value to 0 disables the timeout. The timeout value may not work in some environments. There can be network devices or protocols in between the user and the iC7-Automation which have a shorter timeout and terminate the connection independently. If connections terminate earlier than the timeout value set, begin troubleshooting by examining the connectivity environment.

Session timeout is not supported for MyDrive®Insight connections. Disconnect or log out manually.
