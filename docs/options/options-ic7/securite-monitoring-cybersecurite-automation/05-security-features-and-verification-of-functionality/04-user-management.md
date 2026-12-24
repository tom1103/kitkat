# 5.4 User Management

## 5.4.1 User Access and Configuration Management

The iC7-Automation supports user management with role-based access control (RBAC). Users can be assigned 1 or more roles that determine their permissions for accessing functions in the iC7-Automation. User management is performed using the MyDrive® Insight tool and uploading the configuration to the device.

The number of concurrent sessions is limited to 5 to prevent resource exhaustion attacks. Sessions are isolated from each other, and the same user can log in via multiple sessions or interfaces simultaneously.

IMPORTANT: There is no resource locking mechanism on parameters or configurations. The fieldbus and multiple users can all have write access to the same parameters and are responsible for coordinating their changes themselves.

<span id="page-25"></span>

## 5.4.2 Available Roles

The iC7-Automation supports 5 distinct roles with fixed permissions. Role permissions cannot be customized. Any user account can be assigned any or all available roles.

IMPORTANT: The security administrator role is required to create other users and add roles to them.

**Table 8: Available Roles**

|**Role**|**Purpose**|**Permissions**|
|---|---|---|
|Observer|This role provides read-only access to drive data.|l<br>View parameters and their values<br>l<br>Read live data<br>l<br>Read historical data and events|
|Operator|This role provides control of the drive.|l<br>Start<br>l<br>Stop<br>l<br>Reset faults<br>l<br>Set the reference|
|Configurator|This role allows the configuration of the drive, except for<br>the safety-related configuration.|l<br>Configure drive parameters<br>l<br>Modify other drive settings<br>l<br>Perform firmware updates<sup>(1)</sup>|
|Security administrator|This role allows to manage the user accounts and to con-<br>trol the access of the users.|l<br>Add new users<br>l<br>Delete users<br>l<br>Modify existing users and manage user<br>role assignment|
|Safety administrator|This role allows to manage the safety-related configura-<br>tion.|l<br>Change safety configuration<sup>(2)</sup>|

_1) This role is required for standard firmware updates._

_2) This role is required to perform firmware updates when a safety module is present._

## 5.4.3 Setting up Additional Users

The special non-account named Anonymous is applied to all connections that have not yet been authenticated or sessions where a user has logged out. The roles assigned to it are given to all unauthenticated users. Anonymous is the absence of a user account, therefore it cannot be deleted, and no credentials can be assigned to it.

IMPORTANT: After setting up other accounts, it is recommended to remove as many roles as possible from Anonymous. For example, if all roles are removed, users must log in before they can access information or functionality of the device.

By default, the Anonymous user account has the Security Administrator, Configurator, Observer, and Operator roles assigned, which means the iC7-Automation does not require authentication to access these functionalities. Change this to limit unauthenticated access.

<u>Figure 15 shows how to access the user management from the MyDrive® Insight tool. In the</u> _User Mangement_ menu, select _+ADD USER_ to add a new user account.

<span id="page-26"></span>

![](../_img/p0026-01.png){width=682px}

**Figure 15: Accessing User Management and Creating a New User**

Enter the details for the new user as shown in <u>Figure 16. In the example, the new user is named</u> _admin_ , and a password is configured as the authenticator for that user. Other authenticators may also be available. Roles can be assigned at the time of account creation, or can be modified later by clicking the arrow in the Roles box next to the username.

![](../_img/p0026-04.png){width=682px}

**Figure 16: Add User Dialog (Example)**

After creating the user, add all relevant roles to that user.

IMPORTANT: Only users with the Security Administrator role are able to list all users and modify them. Other users can only see their own user account when logged in.

It is recommended to remove as many roles as possible from the Anonymous user to ensure that unauthenticated users gain minimal default access. In the example, the Anonymous user is assigned only the Observer role, so the user can view all parameters but not change them.

Ensure that there is always at least 1 user with the Security Administrator role as shown in Figure 17. The Security Administrator role can create, modify, or recover any other account.

<span id="page-27"></span>

![](../_img/p0027-01.png){width=682px}

**Figure 17: Accessing User Management as Admin (Example)**

## 5.4.4 Setting Additional Authenticators on an Account

For convenience, when users interact with the physical control panel on the iC7-Automation, an additional authenticator named PIN may be added. This authenticator is only valid on the control panel interface.

Select the _arrow_ in the _PIN_ field next to the username to create a pin code, see <u>Figure 18.</u>

![](../_img/p0027-06.png){width=682px}

**Figure 18: Create PIN Code**

Enter a PIN code authenticator consisting of 6 digits. Confirm the PIN by entering the 6-digit PIN code and select _CREATE PIN_

![](../_img/p0027-10.png){width=271px}

**Figure 19: Creating a 6-digit PIN Code**

## 5.4.5 Removing Users

To remove a user, go to the _User Management_ menu to see users and select the _bin_ icon next to the user to be removed.

<span id="page-28"></span>

|IMPORTANT: Only users with the security administrator role can list all users in a device and remove them.||
|---|---|
||e30bn851.10|

**Figure 20: Removing a User by Selecting the Bin Icon**

## 5.4.6 Changing User Passwords

To change the password for a user, go to the _User Management_ menu and select the _key_ icon next to the user.

IMPORTANT: Changing the password does not close active connections the change is only effective upon the next connection attempt.

![](../_img/p0028-07.png){width=663px}

**Figure 21: Change User Password by Selecting the Key Icon**

Follow the instructions to change the password.

![](../_img/p0028-10.png){width=269px}

**Figure 22: Change Password Dialog Box**

IMPORTANT: Accounts with the security administrator role can recover other accounts by changing their passwords. Users without this role can only change their own password.

<span id="page-29"></span>

## 5.4.7 User Login via MyDrive® Insight

To log in with a user account, open the MyDrive® Insight tool and establish a connection to the iC7-Automation product. Select a menu, for example _Parameters_ , and the user login icon becomes visible in the top right corner.

![](../_img/p0029-03.png){width=682px}

**Figure 23: Select a Menu on the Left and Login by Selecting the User Icon**

Follow the instructions in the dialog box to enter the username and provide the authenticator requested, in this example a password.

![](../_img/p0029-06.png){width=682px}

**Figure 24: Insert Username and Authenticator (Password) to Log In**

When successfully logged in, a user icon appears next to the identifier of the device. Hovering over this user icon, the current username is shown.

<span id="page-30"></span>

![](../_img/p0030-01.png){width=664px}

**Figure 25: User Status Icon (Logged In)**

## 5.4.8 Login Failure Error Message

If the login operation fails for any reason, the error message in <u>Figure 26</u> appears.

## 14:26:49 Login to ic7-70cvb0199024011500001 failed

**Figure 26: Example of a Failed Login Attempt**

Due to security precautions, error messages are not specific about why the login operation failed, but details may be found in the Audit log entry. Usually, a failure is due to mismatched or incorrect authenticators. It can also occur because the threshold for failed logins has been exceeded and the iC7-Automation product has activated a cooldown period to prevent brute-force attacks.

## 5.4.9 Cooldown Period After Repeated Failed Logins

To protect against brute-force credential attacks, the iC7-Automation will deny login attempts after a threshold of consecutive failed login attempts is exceeded. This activates a cooldown time during which all login attempts are denied, even if they are legitimate or valid. The iC7-Automation does not indicate to the attacker whether the cooldown is active or not.

The cooldown period and threshold for activation are configurable in the parameters 6.10.2.1 Max. Login Attempts and 6.10.2.2 Login Cooldown Time, see <u>Figure 27.</u>

![](../_img/p0030-13.png){width=618px}

|e30bo081.10|
|---|

**Figure 27: Configuration of Cooldown Mode**

It is recommended to set these values to reflect the risk profile of the system. Set the parameter 6.10.2.2 Login Cooldown Time to the maximum time (in minutes) that it is acceptable for legitimate users to be denied access to the iC7-Automation. When the cooldown timer expires, the _Max.Login Attempts_ counter is reset, and the iC7-Automation processes the login attempts again. Set the parameter 6.10.2.1 Max. Login Attempts to a value where it is unlikely for legitimate users to accidentally trigger a cooldown. The iC7-Automation counts all failed login attempts from any connection towards the _Max. Login Attempts_ value to ensure that attackers do not gain additional attempts by using multiple interfaces or concurrent sessions. The counter is reset upon any successful login. Setting the parameter 6.10.2.1 Max. Login Attempts value to 0 disables this function.

<span id="page-31"></span>

## 5.4.10 User Logout via MyDrive® Insight

To log out of a user account, select a menu in the MyDrive® Insight tool. Select the user icon in the top right corner that was used for the login operation.

Select a menu on the left and logout by selecting the user icon

![](../_img/p0031-04.png){width=682px}

**Figure 28: Logging Out of User Account via MyDrive® Insight**

A _Device login_ window opens. Select _LOG OUT_ .

![](../_img/p0031-07.png){width=269px}

**Figure 29: Logging Out the Current User**

<span id="page-32"></span>

## 5.4.11 User Login via Control Panel

A user account must have a PIN authenticator set to log in via the control panel. When no user is assigned a PIN, the user icon in the top-right corner of the home screen is not visible, and the login option is unavailable.

1. When a user is assigned a PIN but no user is logged in via the control panel.

The icon is visible with a strike-through.

![](../_img/p0032-05.png){width=207px}

**Figure 30: No User Account is Logged In**

2. To log in, use the [▲ _/_ ▼] buttons and select _Log in_ from the main menu. Press [ _OK_ ].

![](../_img/p0032-09.png){width=209px}

**Figure 31: Log In Menu**

3. Use the [▲ _/_ ▼] buttons to select the account name to log in as. Press [ _OK_ ] and press the [►] button to continue.

<span id="page-33"></span>

If a System Use Notification is set up, it appears on screen, see Figure 33. Use the [▲ _/_ ▼] buttons to read the full notification and confirm with [►] button to continue.

![](../_img/p0033-04.png){width=212px}

**Figure 32: Select a User Account**

![](../_img/p0033-06.png){width=214px}

**Figure 33: System Use Notification**

4. Enter the 6-digit PIN code for the selected user account. After entering the 6 digits, press [ _OK_ ] and then press the [►] button to continue.

Select numbers by using [▲ _/_ ▼] buttons. The previous digit is obscured.

<span id="page-34"></span>

![](../_img/p0034-01.png){width=701px}

**Figure 34: Enter PIN**

5. If the login fails, the _Failed_ message is shown. Press the [◄] button to retry login again.

![](../_img/p0034-04.png){width=211px}

**Figure 35: Failed Login Attempt**

6. If the login succeeds, the _Done_ message is shown.

<span id="page-35"></span>

![](../_img/p0035-01.png){width=210px}

**Figure 36: Successful Login**

7. When the user is logged in, the home-screen user icon in the top-right corner changes.

The user icon is visible without a strike-through.

![](../_img/p0035-06.png){width=638px}

**Figure 37: User Account is Logged In**

## 5.4.12 User Logout via Control Panel

1. Press the [ _Home_ ] button and move to the home screen.

2. To log out, use the [▲ _/_ ▼] buttons and select _Log out_ from the main menu. Press [ _OK_ ].

<span id="page-36"></span>

![](../_img/p0036-01.png){width=209px}

**Figure 38: Log Out Menu**

3. When the _Close_ and _Log out_ appear on the screen, use the [◄ _/_ ►] buttons and select _Log out_ . Press [ _OK_ ] to confirm.

![](../_img/p0036-05.png){width=212px}

**Figure 39: Confirm Log Out**

4. When the screen shows _Done_ , the user is logged out. Press [ _OK_ ] to exit.

<span id="page-37"></span>

![](../_img/p0037-01.png){width=210px}

**Figure 40: User Logged Out**

## 5.4.13 System Use Notification

The System Use Notification is a configurable message that can be shown on human user interfaces before authenticating to the iC7Automation. This can be used to provide critical security warnings and to warn that usage of the device is monitored and unauthorized access is prohibited.

Configure the System Use Notification in the device parameters. Find the parameters via the search function in the menu _Setup & Device_ > _Parameters_ > _Search bar_ .

![](../_img/p0037-07.png){width=682px}

*Figure 41: Search Bar for Parameters*

**Figure 42: Adding Value to System User Notification Parameter**

<span id="page-38"></span>

When configured, all users will be shown the notification at login before authentication.

![](../_img/p0038-02.png){width=682px}

**Figure 43: Viewing a System Use Notification (Example)**

## 5.4.14 Verify the Active User Account Configuration

Connect to the iC7-Automation using the MyDrive® Insight tool. Ensure that the connection is active by observing the green arrow next to the device identity, see <u>Figure 44.</u>

To view all accounts and their assigned roles, select the _Setup & Service_ > _User management_ menu. Log in to the device with an account with the security administrator roles.

![](../_img/p0038-07.png){width=682px}

**Figure 44: Viewing the Current User Configuration**

## 5.4.15 Procedure for Recovering Lost Login Credentials

If the login credentials for a user are lost, another user with the Security Administrator role can view the full list of user names, and can set the login authenticators of any user.

If the login credentials for all users are lost, the device can be recovered by performing a secure factory reset that wipes all configurations. For further information regarding factory reset, see chapter <u>6 Decommissioning.</u>
