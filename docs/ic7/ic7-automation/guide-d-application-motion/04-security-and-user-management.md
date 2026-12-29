# 4 Security and User Management

## 4.1 Security

The iC7 series offers a secure and tamper-proof operational environment. It is designed for hardware-based security, which underpins every security feature of the iC7 series:

- **Network connectivity:** Communication between the drive and the MyDrive® Insight commissioning tool is end-to-end encrypted by using TLS/SSL cryptographic protocols as used by HTTPS in web browsers.

- **Secure connectivity via OPC UA:** Built-in, robust security features like encryption, authentication, and data integrity (using certificates and digital signatures) to protect sensitive industrial data from cyberattacks, ensuring confidential, authentic, and tamper-proof exchange between devices.

- **Tamper-proof hardware:** The drive hardware prevents unauthorized alteration and protection against physical and side-channel attacks.

- **Trusted firmware:** Firmware and applications are encrypted and only executed if they are genuine.

Drives must be installed by authorized and educated personnel, who are aware of the security risks in networks and can mitigate threats in the network.

[For best protection, refer to the Cybersecurity for iC7-Automation Frequency Converters User Guide.](https://assets.danfoss.com/documents/latest/463650/BC509235134171en-000101.pdf)

## 4.2 User Management

### 4.2.1 Introduction to User Management

The iC7 drive supports user management with role-based access control. The user management concept is derived from the OPC UA specification. For more information on OPC UA, see the <u>[iC7 Series OPC UA Operating Guide. Users can be assigned 1 or more roles that](https://assets.danfoss.com/documents/latest/519002/AQ513539982268en-000101.pdf)</u> determine their permissions and the actions they can perform on the drive.

User management is done in MyDrive® Insight.

- NOTE: Logging into MyDrive Insight with a Danfoss account is separate and unrelated to user login and management on the drive itself.

Clients are divided into 2 groups:

- When connecting to the drive, all users are considered Anonymous until an authentication handshake has been executed.

- When the authentication is completed successfully, the user transitions from Anonymous to AuthenticatedUser as shown in Figure 1. All users with the type AuthenticatedUser are allowed to modify their own password.

![](_img/p0017-18.png){width=682px}

**Figure 1: User Types**

<span id="page-18"></span>

**Table 1: OPC UA User Types**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>User type</strong></th><th><strong>Description</strong></th><th><strong>Conformance units</strong></th></tr>
<tr><td>Anonymous</td><td>A user that is not yet authenticated.</td><td>Security Role Well Known Group 2</td></tr>
<tr><td>AuthenticatedUser</td><td>A user that has authenticated and is known to the device.</td><td>Security Role Well Known Group 2</td></tr>
</table>
</div>

Core concepts

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Roles</strong></td><td>Roles define the permissions and rights granted to users. Each role allows specific actions on the drive.</td></tr>
<tr><td><strong>Users</strong></td><td>User accounts are created on the drive. A user account requires authentication. Each user must be assigned at least 1 role to define their access level.</td></tr>
<tr><td><strong>Anonymous</strong></td><td>Anonymous represents access to the drive without logging in. Anonymous is not a user account but a special designation for unauthenticated access. Roles can be assigned to or removed from Anonymous to control what can be done without authentication.</td></tr>
</table>
</div>

The supported roles are explained in the following table:

**Table 2: User Roles and Accounts**

|**Role**|**Description**|**Special requirements**|
|---|---|---|
|ConfigureAdmin|This role is allowed to change configuration<br>settings that are not related to security or<br>functional safety:<br>l<br>Configure drive parameters<br>l<br>Modify drive settings<br>l<br>Perform standard firmware updates|A user must have this role to be able to:<br>l<br>Perform firmware updates<br>l<br>Modify parameters|
|SafetyAdmin|This role is allowed to modify functional<br>safety-related settings.<br>l<br>Change the functional safety<br>configuration<br>l<br>Perform firmware updates when a<br>safety module is present|If an advanced safety unit is mounted in<br>the drive, only a user with this role can per-<br>form firmware updates.|
|SecurityAdmin|This role is allowed to change security-re-<br>lated settings, and manage certificates,<br>user accounts, and access control:<br>l<br>Add new users<br>l<br>Modify existing users<br>l<br>Delete users|–|
||l<br>Manage user role assignments||

<span id="page-19"></span>

**Table 2: User Roles and Accounts -** (continued)

|**Role**|**Description**|**Special requirements**|
|---|---|---|
|Observer|This role is allowed to have read-only ac-<br>cess to drive data.<br>Permissions:|–|
||l<br>View parameters<br>l<br>Read live data||
||l<br>Read historical data and events<br>Restrictions:<br>l<br>Cannot modify any parameters or<br>settings<br>l<br>Cannot perform firmware updates<br>l<br>Cannot change configuration||
|Operator|This role has the same features as the ob-<br>server role, with the following added per-<br>missions:|–|
||l<br>Start and stop the drive<br>l<br>Set references||

- NOTE: Role assignment rules: l Regular users: Must have at least 1 role assigned l Anonymous: Can have all 4 roles removed

These rules allow completely locking down unauthenticated access.

NOTE: Multiple Role Assignment:

- A single user can be assigned multiple roles

- Permissions are cumulative (the user gets all permissions from all assigned roles)

NOTE: Functional Safety Considerations:

- The SafetyAdmin role is specifically designed for safety-critical operations.

- Drives with upgradable Functional Safety (+BEF2) have the Advanced Safety Unit integrated. In this case, proper SafetyAdmin role management is critical for firmware updates.

- Assign the Safety Admin role to a limited number of trusted users!

##### Default configuration

When the drive is in its default state (that is, fresh from the factory or after a factory restore), the setting for guest users (Anonymous) includes the ConfigureAdmin and the SecurityAdmin roles, which enables users to configure the drive except for functional safety settings. This is to avoid that a user not requiring security access is affected by security settings.

After the required users have been created, removing the ConfigureAdmin and SecurityAdmin roles for Anonymous users is recommended.

<span id="page-20"></span>

### 4.2.2 User Management Operations

#### 4.2.2.1 Accessing User Management

1. Open MyDrive Insight.

2. Connect to the iC7 Drive.

3. Navigate to _Setup & Service_ > _User Management_ .

4. View and manage users, roles, and Anonymous access.

![](_img/p0020-07.png){width=638px}

**Figure 2: User Management**

#### 4.2.2.2 Adding a New User

At least 1 of the 4 roles must be assigned to a new user (SafetyAdmin, SecurityAdmin, ConfigureAdmin, or Observer).

All users of the type AuthenticatedUser are allowed to modify their own password. To see all users of the device, log in as a user with the SecurityAdmin role.

1. Log in as a user with the SecurityAdmin role.

2. Navigate to _Setup & Service_ > _User Management_ .

3. To create a new user account, click the + icon in the upper right corner.

All usernames must meet the following requirements:

   - ¢ Use only ASCII characters (Uppercase letters: A–Z, Lowercase letters: a–z, Numbers: 0–9, Symbols, such as: !@#$%^&*()_+=|;:’,.<>?/~‘

   - ¢ No spaces are allowed in usernames

   - ¢ Usernames are case-insensitive (for example, “Admin”, “admin”, and “ADMIN” are all considered the same username)

4. Set a password.

All user passwords must meet the following requirements:

- ¢ Must be 10–64 characters long

- ¢ Use only ASCII characters as listed in the previous step

<span id="page-21"></span>

- ¢ Whitespace is allowed in the middle, but no spaces are allowed at the beginning or end of the password

There are no password expiration policies or forced password change requirements. Users can keep the same password indefinitely unless they choose to change it.

5. Assign 1 or more roles to the user.

6. Save the user configuration.

![](_img/p0021-05.png){width=638px}

**Figure 3: Adding User Details**

There is no maximum number of users that can be created. However, it is recommended to keep the number of users below 10 for optimal management and performance.

##### Changing passwords

Users can change their own password at any time.

Users with the Security Admin role can change passwords for other users.

To change the password for a user, select the key symbol next to the user.

![](_img/p0021-12.png){width=682px}

**Figure 4: Accessing User Management as Admin**

<span id="page-22"></span>

Changing the password does not close active connections, and is effective the next time a connection is established.

IMPORTANT: When restoring factory settings, the preconfigured user accounts are reverted to original settings, and any additional users that have been added to the device during configuration are removed.

##### Setting up a PIN code

To facilitate logging in the drive from the control panel, it is possible to set up a PIN code to a user's account. The PIN code can only be used in the control panel.

![](_img/p0022-05.png){width=682px}

**Figure 5: PIN Code Field**

The PIN code must have 6 digits.

![](_img/p0022-08.png){width=682px}

**Figure 6: Creating a PIN Code**

#### 4.2.2.3 Modifying and Deleting Users

##### Modifying user roles

The role assignments of users can be modified at any time through the _User Management_ interface in MyDrive Insight by a user with the Security Admin role.

##### Deleting users

Users can be deleted through the _User Management_ interface in MyDrive Insight, by a user with the Security Admin role.

To delete a user, select the bin icon next to the user (see <u>Figure 4).</u>

#### 4.2.2.4 Common User Management Scenarios

##### Initial setup or replacing the drive

<span id="page-23"></span>

The drive is in the default state (no users, Anonymous has ConfigureAdmin + SecurityAdmin)

1. Access MyDrive Insight without logging in.

2. Create the administrator user with Configuration Admin + SecurityAdmin roles.

3. Create additional users as needed with appropriate roles.

4. Remove roles from Anonymous to secure the drive.

Firmware update of a drive with functional safety “STO, Not Upgradable” (+BEF1)

1. Log in as a user with the ConfigurationAdmin role.

2. Perform the firmware update through MyDrive Insight.

Firmware update of a drive with upgradable functional safety (+BEF2)

These drives have the integrated Advanced Safety Unit and require configuration of safety parameters. The update must be done by a user with the SafetyAdmin role.

1. Ensure a user with the SafetyAdmin role exists.

2. Log in with that user.

3. Perform the firmware update.

Read-only access for operators

Allow operators to view data but not modify anything.

1. Create operator user accounts.

2. Assign only the Observer role to these users.

3. Remove the Configuration Admin role from Anonymous.

4. Operators can now log in to view data without modification privileges.

<span id="page-24"></span>
