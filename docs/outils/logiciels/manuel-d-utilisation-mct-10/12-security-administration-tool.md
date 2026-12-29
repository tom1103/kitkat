# 12 Security Administration Tool

## 12.1 Getting Started

### 12.1.1 Overview of the Tool

The Security Administration Tool (SAT) is a desktop application for authoring, validating, and exporting security configuration files used by Danfoss drives. Configurations are written in YAML and exported to a binary format (.bsf) for deployment in the drive.

The tool does the following:

- Exports YAML security configurations in a syntax-highlighting editor.

- Validates account definitions, passwords, permissions, and credentials.

- Exports the validated YAML to a binary security file (.bsf).

- Opens reference example files shipped with the application.

![](_img/p0213-10.png){width=609px}

**Figure 271: Main Window**

NOTE: For more detailed security information, refer to <u>[Cybersecurity for Danfoss Drives User Guide.](https://assets.danfoss.com/documents/latest/562087/BC529529075529en-000101.pdf)</u>

### 12.1.2 Performing a Quick Start

Follow this procedure to quickly move from an empty editor to a working binary security file:

1. In the MCT 10 tool, right-click _Project_ > _Security Administration Tool_ .

<span id="page-214"></span>

![](_img/p0214-01.png){width=593px}

2. Press [Ctrl]+[E] to browse built-in examples.

Alternatively, press [Ctrl]+[N] to get an empty document and then start from scratch. When starting with an empty document, steps 3 and 4 can be skipped.

3. Press [Ctrl]+[A] to copy the selected example.

4. Click the _New Security File_ text panel and press [Ctrl]+[V] to paste the example in the new file.

5. Click either _Save_ or _Save as..._ , or press [Ctrl]+[S], to name the new file.

6. Edit the YAML directly in the editor. Syntax is highlighted during typing.

7. Save the YAML by pressing [Ctrl]+[S].

8. Press [Ctrl]+[B] to export to the binary format.

   -ÜValidation runs automatically before the .bsf file is written. Any errors are shown in the output panel.

The simplest practical configuration, named _simple_example_2_ in the _Examples_ browser, defines 1 unauthenticated and 2 authenticated accounts.

<span id="page-215"></span>

![](_img/p0215-02.png){width=606px}

**Figure 272: Example**

## 12.2 User Interface

### 12.2.1 Main Window

The main window has 4 functional areas that are all visible at the same time:

- Toolbar - file and export actions (at the top)

- YAML editor - central, syntax-highlighted editing area

- Output panel - validation and export messages (at the bottom)

- Status bar - current file path and cursor position

<span id="page-216"></span>

![](_img/p0216-01.png){width=682px}

**Figure 273: Main Window**

### 12.2.2 Toolbar Buttons

![](_img/p0216-04.png){width=682px}

**Figure 274: Toolbar as Shown in the Main Window**

**Table 27: Keyboard Shortcuts**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Button</strong></th><th><strong>Shortcut</strong></th><th><strong>Action</strong></th></tr>
<tr><td>New</td><td>[Ctrl]+[N]</td><td>Start a new, empty document.</td></tr>
<tr><td>Open...</td><td>[Ctrl]+[O]</td><td>Open an existing YAML file.</td></tr>
<tr><td>Save</td><td>[Ctrl]+[S]</td><td>Save the current file.</td></tr>
<tr><td>Save as...</td><td>[Ctrl]+[Shift]+[S]</td><td>Save under a different name/location.</td></tr>
<tr><td>Examples</td><td>[Ctrl]+[E]</td><td>Open the Examples browser dialog.</td></tr>
<tr><td>Export to binary...</td><td>[Ctrl]+[B]</td><td>Validate the YAML and write the binary .bsf file.</td></tr>
<tr><td>Copy output</td><td>[Ctrl]+[Shift]+[C]</td><td>Copy the output panel contents to the clipboard.</td></tr>
<tr><td>Clear output</td><td>[Ctrl]+[X]</td><td>Clear the output panel.</td></tr>
<tr><td>About</td><td>[F1]</td><td>Open the About dialog.</td></tr>
</table>
</div>

### 12.2.3 YAML Editor

The central editor is a full YAML text editor with syntax highlighting tailored to security-configuration files.

<span id="page-217"></span>

![](_img/p0217-03.png){width=623px}

**Figure 275: Overview of the Editor**

#### Syntax colors (WYSIWYG)

The colors used by the editor are the same in all YAML examples throughout the manual.

![](_img/p0217-07.png){width=617px}

**Figure 276: Syntax Colors**

<span id="page-218"></span>

**Table 28: Explanation of Syntax Colors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Token</strong></th><th><strong>Appearance</strong></th></tr>
<tr><td>Keys (field names)</td><td>paramDefaultAccess: (dark blue color)</td></tr>
<tr><td>String/identifier values</td><td>Operator (purple color)</td></tr>
<tr><td>Numbers</td><td>12 (light blue color)</td></tr>
<tr><td>Comments</td><td># a comment (green color)</td></tr>
</table>
</div>

#### Editor features

- Line numbers in the gutter.

- Current-line highlighting.

- Automatic indentation (YAML is indentation-sensitive).

- Undo/Redo with [Ctrl]+[Z]/[Ctrl]+[Y].

- Find with [Ctrl]+[F].

### 12.2.4 Editor Zoom

The editor font size can be increased or decreased at any time:

- Hold [Ctrl] and scroll the mouse wheel, or

- Use [Ctrl]+[+] and [Ctrl]+[-], or

- Reset to the default with [Ctrl]+[0].

![](_img/p0218-14.png){width=616px}

**Figure 277: Smallest Zoom**

<span id="page-219"></span>

![](_img/p0219-01.png){width=612px}

**Figure 278: Comparison Zoom**

### 12.2.5 Output Panel

The Security Administration Tool uses the output panel at the bottom of the main window to report the following:

- Validation results (success confirmation or errors with line numbers).

- Status messages when loading, saving, or exporting files.

- A dump of account/password hash information after a successful export.

![](_img/p0219-09.png){width=614px}

**Figure 279: The Output Panel**

The output panel is read-only. To copy its content, press [Ctrl]+[Shift]+[C]. To clear the content, press [Ctrl]+[X].

### 12.2.6 About Dialog

Press [F1] or click _About_ in the toolbar to see the tool version, build information, and links to the license and third-party license files.

<span id="page-220"></span>

![](_img/p0220-01.jpg){width=682px}

**Figure 280: The About Dialog**

## 12.3 Configuration File

### 12.3.1 YAML Format Overview

Keep the configuration as simple as possible:

- Instead of starting from scratch, use 1 of the included examples and adapt it.

- Only define the number of accounts needed. Extra accounts mean more password management.

- Select a _paramDefaultAccess_ (R, RW, or NA) that already matches most parameters.

- If the same rule applies to several consecutive parameters, use _paramRanges_ instead of long lists of _singleParams_ .

- Merge adjacent ranges, for example, replace 100...199: R + 200...299: R with 100...299: R.

- If creating a new account and another account has the exact needed permissions, use _VLT.USER.COPY_ACCESSRIGHTS_FROM.<Account>_ instead of duplicating the rules.

- Write as few rules as possible to reduce maintenance and risk of misconfiguration.

A security configuration is a single YAML document. It has 1 top-level key:

**Table 29: Security Configuration**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Type</strong></th><th><strong>Cardinality</strong></th><th><strong>Description</strong></th></tr>
<tr><td>accounts</td><td>list of Account</td><td>mandatory, 1</td><td>Add accounts defined in this configuration. The list must start with the Anonymous account.</td></tr>
</table>
</div>

<span id="page-221"></span>

![](_img/p0221-02.png){width=614px}

**Figure 281: Example of 1 Unauthenticated and 2 Authenticated Accounts**

**Table 30: Account, Top-level Fields**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Type</strong></th><th><strong>Cardinality</strong></th><th><strong>Description</strong></th></tr>
<tr><td>name</td><td>string</td><td>mandatory, 1</td><td>Account name. Maximum 16 ASCII characters; no whitespace or control characters. Must be unique.</td></tr>
<tr><td>id</td><td>integer 1–15</td><td>mandatory, 1</td><td>Account ID. Must be unique. Id 1 is reserved for Anonymous.</td></tr>
<tr><td>password</td><td>Password block</td><td>conditional, 0–1</td><td>Required for authenticated accounts. Do not define any password for Anonymous accounts.</td></tr>
<tr><td>permissions</td><td>Permissions block</td><td>conditional, 0–1</td><td>Defines parameter access. Required unless the account uses VLT.USER.COPY_ACCESSRIGHT_FROM.&lt;other&gt;.</td></tr>
<tr><td>credentialNames</td><td>list of string</td><td>optional, 0–1</td><td>Capabilities granted to the account. See 12.3.4 Credentials.</td></tr>
</table>
</div>

NOTE: Comments start with # and may appear on their own line or at the end of a line. The tool ignores comments.

### 12.3.2 Accounts

Every account has a _name_ and an _id_ . The configuration must define the _Anonymous_ account first; all other accounts are optional.

#### Reserved anonymous accounts

The tool recognizes 5 _Anonymous_ account names. The name selects the channel that the account applies to. Select a unique id in the range of 1–15. The account _Anonymous_ always uses id 1.

<span id="page-222"></span>

**Table 31: Overview of the Reserved Anonymous Accounts**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Type</strong></th><th><strong>Cardinality</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Anonymous</td><td>Account</td><td>mandatory, 1</td><td>Default rules when no channel-specific anonymous account applies. Must use id:1.</td></tr>
<tr><td>Anonymous_RS48 5</td><td>Account</td><td>optional, 0–1</td><td>Applies to the FC (RS-485) port.</td></tr>
<tr><td>Anonymous_USB</td><td>Account</td><td>optional, 0–1</td><td>Applies to the USB port.</td></tr>
<tr><td>Anonymous_LCP</td><td>Account</td><td>optional, 0–1</td><td>Applies to the LCP port.</td></tr>
<tr><td>Anonymous_Eth</td><td>Account</td><td>optional, 0–1</td><td>Applies to the Transparent Socket Channel (Ethernet).</td></tr>
</table>
</div>

##### Rules:

- The Anonymous account must be the 1st account and must use _id:1_ .

- Anonymous accounts must not require a password.

- Anonymous accounts must not use _VLT.USER.COPY_ACCEPTRIGHTS_FROM.*_ .

Example: An Anonymous account with custom per-channel overrides:

![](_img/p0222-08.png){width=682px}

**Figure 282: Example of an Anonymous Account with Custom Per-channel Overrides**

#### Authenticated account

Any account not being 1 of the 5 anonymous accounts is an authenticated account. All authenticated accounts must have a password. The same fields as for the Anonymous accounts apply to the authenticated accounts.

**Table 32: Overview of Authenticated Accounts**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Type</strong></th><th><strong>Cardinality</strong></th><th><strong>Description</strong></th></tr>
<tr><td>name</td><td>string</td><td>mandatory, 1</td><td>Maximum 16 ASCII characters; no whitespace.</td></tr>
<tr><td>id</td><td>integer 2–15</td><td>mandatory, 1</td><td>Unique within the file.</td></tr>
<tr><td>password</td><td>Password block</td><td>mandatory, 1</td><td>See 12.3.3 Passwords.</td></tr>
<tr><td>permissions</td><td>Permissions block</td><td>conditional, 0–1</td><td>Required unless credentialNames contains a VLT.USER.COPY_ACCESSRIGHTS_FROM.*entry.</td></tr>
<tr><td>credentialNames</td><td>list of string</td><td>optional, 0–1</td><td>See 12.3.4 Credentials.</td></tr>
</table>
</div>

<span id="page-223"></span>

![](_img/p0223-01.png){width=355px}

**Figure 283: Example of an Authenticated Operator Account**

#### Permissions block

The permission blocks define which drive parameters the account may read or write. The access level is always 1 of the following:

**Table 33: Types of Access Levels**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Type</strong></th><th><strong>Cardinality</strong></th><th><strong>Description</strong></th></tr>
<tr><td>NA</td><td>access level</td><td>–</td><td>No access.</td></tr>
<tr><td>R</td><td>access level</td><td>–</td><td>Read only.</td></tr>
<tr><td>RW</td><td>access level</td><td>–</td><td>Read/Write.</td></tr>
</table>
</div>

**Table 34: Content of Permission Blocks**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Type</strong></th><th><strong>Cardinality</strong></th><th><strong>Description</strong></th></tr>
<tr><td>paramDefaultAc-cess</td><td>NA | R | RW</td><td>mandatory, 1</td><td>Fallback access level for every parameter that is not overridden. There is no implicit default. This field must be stated.</td></tr>
<tr><td>paramRanges</td><td>list of range → ac-cess</td><td>optional, 0–1</td><td>Overrides for a range of parameter numbers. Entries use the form &lt;from&gt;...&lt;to&gt;: &lt;access&gt;.</td></tr>
<tr><td>singleParams</td><td>list of parmID → access</td><td>optional, 0–1</td><td>Overrides for individual parameter numbers. Entries use the form &lt;paramId&gt;: &lt;aacess&gt;.</td></tr>
</table>
</div>

Each _paramRanges_ entry and each _singleParams_ entry is a 1-line mapping. Any number of them may appear inside their list.

To write as few rules as possible, select a _paramDefaultAccess_ that matches most parameters and then only add the overrides that are needed. Prefer _paramRanges_ over long _singleParams_ lists and merge adjacent ranges having the same access level.

<span id="page-224"></span>

![](_img/p0224-01.png){width=360px}

**Figure 284: A Full Permissions Block**

#### Copy permissions from another account

Instead of declaring a permissions block, an account can inherit the permissions of another account by listing the directive _VLT.USER.COPY_ACCESSRIGHTS_FROM.<AccountName>_ in its _credentialNames_ .

![](_img/p0224-06.png){width=682px}

**Figure 285: Example of Copied Permissions**

Rules for the copy directive:

- Only 1 _VLT.USER.COPY_ACCESSRIGHTS_FROM.*_ per account.

- The source account must exist and must define its permissions directly (no chains).

- An account that uses the directive must not define a _permissions_ block.

- Anonymous accounts are not to use the directive.

#### Complete example

![](_img/p0224-14.png){width=682px}

**Figure 286: A Single Fully Featured Authenticated Account**

<span id="page-225"></span>

### 12.3.3 Passwords

**Table 35: Password Block for Authenticated Accounts**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Type</strong></th><th><strong>Cardinality</strong></th><th><strong>Description</strong></th></tr>
<tr><td>value</td><td>string</td><td>mandatory, 1</td><td>The password has 6–16 characters. Allowed characters are:<br>• ASCII letters<br>• capital letters (note that the tool is case-sensitive)<br>• digits<br>• !#%&amp;=￿&lt;&gt;@$+-<br>Stored plain text in YAML, hashed in the BSF.</td></tr>
<tr><td>isChangeable</td><td>boolean</td><td>mandatory, 1</td><td>true: the end user is allowed to change the password on the drive via the LCP.<br>false: the password is fixed until a new configuration is deployed.</td></tr>
</table>
</div>

![](_img/p0225-04.png){width=379px}

**Figure 287: Password Example**

#### Constraints

- Length: 6–16 characters.

- Allowed characters: ASCII letters, digits, and !#%&=￿<>@$+-

- Anonymous accounts are not allowed to have passwords.

NOTE: Passwords are visible in the YAML source. To keep the plaintext YAML files protected:

- Treat the YAML configuration files as sensitive material and distribute only the exported binary (.bsf) file, in which passwords are hashed.

### 12.3.4 Credentials

A credential is a named capability granted to an account via the _credentialNames_ list. The list is optional, but when present, it contains any number of credential names. Credential names are case-sensitive.

**Table 36: Overview of credentialNames**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Type</strong></th><th><strong>Cardinality</strong></th><th><strong>Description</strong></th></tr>
<tr><td>credentialNames</td><td>list of string</td><td>optional, 0–1</td><td>Each entry is either 1 of the supported credentials (see Table 37) or a sin-gle VLT.USER.COPY_ACCESSRIGHT_FROM.&lt;Accountname&gt;directive.</td></tr>
</table>
</div>

![](_img/p0225-17.png){width=356px}

**Figure 288: Example**

<span id="page-226"></span>

**Table 37: Supported Credentials**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Type</strong></th><th><strong>Cardinality</strong></th><th><strong>Description</strong></th></tr>
<tr><td>VLT.ALLOW.UPDAT E_FIRMWARE</td><td>capability</td><td>0–1 per account</td><td>The account can put the drive into boot mode to update the firmware.</td></tr>
<tr><td>VLT.ALLOW.UPDAT E_SECURITY_CONF IGURATION</td><td>capability</td><td>0–1 per account</td><td>The account can upload a new security configuration when 1 is already present.</td></tr>
<tr><td>VLT.ALLOW.CLEAR _LICENSE</td><td>capability</td><td>0–1 per account</td><td>The account can clear licensed software features.</td></tr>
<tr><td>VLT.ALLOW.START UP_WIZARD</td><td>capability</td><td>0–1 per account</td><td>The account can rerun the Smart Setup Wizard.</td></tr>
<tr><td>VLT.SERVICE_COD ES.TESTING</td><td>capability</td><td>0–1 per account</td><td>Testing the service codes in parameter 14-29 Service Code.</td></tr>
<tr><td>VLT.SERVICE_COD ES.USER</td><td>capability</td><td>0–1 per account</td><td>Customer/user service codes in parameter 14-29 Service Code.</td></tr>
<tr><td>VLT.SERVICE_COD ES.DANFOSS_SERV ICE</td><td>capability</td><td>0–1 per account</td><td>Both customer and Danfoss service codes in parameter 14-29 Service Code.</td></tr>
</table>
</div>

##### Copy-access-rights directive

In addition to the capability credentials, the following special directive is recognized:

**Table 38: Special Credential Directive**

|**Field**<br>**Type**|**Cardinality**|**Description**|
|---|---|---|
|_VLT.USER.COPY_A_<br>_CCESSRIGHTS_FRO_<br>directive|0–1 per account|Reuse the permissions block of the named account. See12.3.2<br>Accounts<br>.|
|_M.<AccountName_|||
|_>_|||
|||e30bo135.10|

**Figure 289: Example of Admin Account with all Capabilities**

<span id="page-227"></span>

## 12.4 Operations

### 12.4.1 File Operations

New, open, save

- New ([Ctrl]+[N]): empties the editor.

- Open... ([Ctrl]+[O]): opens a YAML file from the disk.

- Save ([Ctrl]+[S]): saves the current file.

- Save as... ([Ctrl]+[Shift]+[S]): saves under a new name.

##### Examples browser

1. Press [Ctrl]+[E] to open the examples browser.

2. Select any entry.

3. Click _Open_ to load the selected example into the editor.

![](_img/p0227-12.png){width=611px}

**Figure 290: Examples Browser**

##### Legacy YAML conversion

Version 1.1 changed the writing of passwords in YAML. If the tool opens a file with the old password format, it prompts to convert the file to the current nested from ( _password.value_ / _password.isChangeable_ ).

### 12.4.2 Text Search

1. Press [Ctrl]+[F] in the editor to search the current document.

The editor highlights the matches during typing.

<span id="page-228"></span>

2. Press [Enter] to move to the next match, or press [Esc] to close the search bar.

![](_img/p0228-02.png){width=682px}

**Figure 291: Search View**

### 12.4.3 Validation

Validation runs automatically on every export to binary ([Ctrl]+[B]). Errors are printed in the output panel with the YAML line number where the problem was detected.

The following is checked during validation:

- Presence of an Anonymous account with id 1.

- Assignment of unique IDs and unique names to all accounts.

- All unique IDs are in the range of 1–15, where 1 is used for the anonymous account.

- No password is assigned to the Anonymous account.

- Passwords of 6–16 characters are assigned to all authenticated accounts.

- Access levels are either _NA_ , _R_ , or _RW_ .

- All credential names are recognized (either 1 of the supported credentials or of the form _VLT.USER.COPY_ASSIGNMENTS_FROM.<name>_ pointing to an existing account).

- Per-account data remains within the 1280-byte BSF budget.

### 12.4.4 Binary Format (BSF)

BSF is the binary security file consumed by the drive. It is produced from the YAML source using _Export to binary..._ ([Ctrl]+[B]).

<span id="page-229"></span>

![](_img/p0229-01.png){width=612px}

**Figure 292: Save as Binary Dialog Box**

The export does the following:

- Validates the YAML (see <u>12.4.3 Validation).</u>

- For each authenticated account, derives a salted HKDF-SHA256 key from the password. The plaintext password is never written to the BSF.

- Serializes account data, permissions, and credential flags into the binary layout that the drive expects.

- Enforces a per-account size limit of 1280 bytes.

- Writes a .bsf file next to the YAML (or at a selected path).

##### Deployment

Deploy the .bsf file, not the YAML, to the drive. The YAML is the human-editable source, the .bsf is the on-device artifact.

1. Login to a secured drive via MCT 10.

2. Right-click _USB_ and select _Session Manager for Secure Drives_ .

![](_img/p0229-14.png){width=614px}

3. Enter a role and password and click _Login_ (bulk login on multiple drives is possible).

<span id="page-230"></span>

![](_img/p0230-01.png){width=661px}

4. Browse for the security file and click _Write Security File_ .

![](_img/p0230-03.png){width=661px}

<span id="page-231"></span>

NOTE: It is possible to do a bulk update.

## 12.5 Reference

### 12.5.1 Keyboard Shortcuts

**Table 39: Shortcuts**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Shortcut</strong></th><th><strong>Action</strong></th></tr>
<tr><td>[Ctrl]+[N]</td><td>New file.</td></tr>
<tr><td>[Ctrl]+[O]</td><td>Open file.</td></tr>
<tr><td>[Ctrl]+[S]</td><td>Save</td></tr>
<tr><td>[Ctrl]+[Shift]+[S]</td><td>Save as...</td></tr>
<tr><td>[Ctrl]+[E]</td><td>Open Examples browser.</td></tr>
<tr><td>[Ctrl]+[B]</td><td>Export to binary (BSF).</td></tr>
<tr><td>[Ctrl]+[F]</td><td>Find in editor.</td></tr>
<tr><td>[Ctrl]+[Z]</td><td>Undo</td></tr>
<tr><td>[Ctrl]+[Y]</td><td>Redo</td></tr>
<tr><td>[Ctrl]+[Shift]+[C]</td><td>Copy output panel contents.</td></tr>
<tr><td>[Ctrl]+[X]</td><td>Clear output panel.</td></tr>
<tr><td>[Ctrl]+[+]/[Ctrl]+[-]</td><td>Zoom editor in/out.</td></tr>
<tr><td>[Ctrl]+mouse wheel</td><td>Zoom editor in/out.</td></tr>
<tr><td>[Ctrl]+[0]</td><td>Reset editor zoom.</td></tr>
<tr><td>[F1]</td><td>About dialog.</td></tr>
</table>
</div>

### 12.5.2 Troubleshooting of Security Administration Tool

#### 12.5.2.1 Introduction to Troubleshooting

Every validation error reported by the tool is listed and grouped by category. Each entry shows the exact message produced in the output panel, why it appears, and how to fix it. Placeholders such as <Name> are replaced at runtime by the offending account name or value.

#### 12.5.2.2 Anonymous Account

### Account 'Anonymous' Must Always be the First Account

The mandatory _Anonymous_ account is missing or is not the 1st entry in the _accounts_ list.

Troubleshooting

- Move the _Anonymous_ account to the top of the list and make sure that it is defined exactly once.

### Anonymous ID Must be 1

The _Anonymous_ account uses an id that is different from 1.

Troubleshooting

- Set _id:1_ for the _Anonymous_ account (this is the only id in the file).

<span id="page-232"></span>

### <Name>: Anonymous Accounts Must not have Password

An Anonymous account ( _Anonymous_ , _Anonymous_LCP_ , _Anonymous_RS485_ , _Anonymous_USB_ , _Anonymous_Eth_ ) contains a password block. Troubleshooting

- Remove the password block from the Anonymous account.

#### 12.5.2.3 Account ID

Account '<Name>' ID Must be in the Range of 1 to 15, Inclusive, but it is Currently set to '<N>'

The _id_ value is outside the allowed 1–15 range.

##### Troubleshooting

- Select an id between 1 and 15. 1 is reserved for _Anonymous_ . Ids 2–15 are available for all other accounts.

### <Name>: Each Account ID Must be Unique

Two or more accounts have the same ID.

##### Troubleshooting

- Assign a unique ID to each account.

#### 12.5.2.4 Account Name

<Name>: Account Name Length Exceeds Allowed Length: 16

The account name exceeds 16 characters.

##### Troubleshooting

- Shorten the name to 16 characters or fewer.

<Name>: Account Name Must not Contain Whitespace, Control, or Non-ASCII characters

The name contains a space, tab, control character, or a character outside of plain ASCII.

##### Troubleshooting

- Use only ASCII letters, digits, and underscores, for example, _BackupOperator_ instead of _Backup Operator_ .

### <Name>: Account Name Already Present

Two accounts share the same name.

##### Troubleshooting

- Rename 1 of the duplicate accounts.

#### 12.5.2.5 Password

### <Name>: Non-Anonymous Accounts Should Have Password

A user-defined (authenticated) account has no password block, or its _password.value_ is empty.

##### Troubleshooting

- Add a password block with a value of 6–16 valid characters and an explicit _isChangeable_ flag.

### <Name>: Password Should be at Least 6 Characters Long

The password has fewer than 6 characters.

##### Troubleshooting

- Use a password with at least 6 characters.

<span id="page-233"></span>

### <Name>: Password Length Exceeds 16

The password has more than 16 characters.

##### Troubleshooting

- Trim the password to 16 characters or fewer.

<Name>: Password may Contain only ASCII Letters, Numbers, and Symbols: !#%&=￿<>@$+-

The password contains a disallowed character, for example, a space, or *, ^, ~.

##### Troubleshooting

- Use only ASCII letters A–Z a–z, digits 0–9, and the symbols !#%&=￿<>@$+-.

#### 12.5.2.6 Permissions

### <Name>: Must Define Parameter Default Access Permission

The account declares a permissions block without _paramDefaultAccess_ .

##### Troubleshooting

- Explicitly set _paramDefaultAccess_ to _NA_ , _R_ , or _RW_ . There is no implicit default.

### <Name>: Account that Copies Access Rights from Another Account Must not Define Default Param

### Access

The account uses _VLT.USER.COPY_ACCESSRIGHTS_FROM.<Other>_ and also declares _paramDefaultAccess_ .

##### Troubleshooting

- Remove the permissions block if the account copies its access rights from another account. _paramDefaultAccess_ , _paramRanges_ , and _singleParams_ all come from the source account.

#### 12.5.2.7 Credentials

<Name>: Unsupported Credential Name: '<Credential>'

The listed credential is not a supported credential and is not a valid _VLT.USER.COPY_ACCESSRIGHTS_FROM.<AccountName>_ directive.

##### Troubleshooting

- Check for typing errors (credential names are case-sensitive) and use 1 of the names listed in _Configuration File_ > _Credentials_ .

#### 12.5.2.8 Copy-Access-Rights Directive

<Anonymous…>: Anonymous Account can not Copy Access Rights from Another Account

An Anonymous account tries to copy its permissions from another account.

##### Troubleshooting

- Remove the _VLT.USER.COPY_ACCESSRIGHTS_FROM.*_ directive.

<Name>: Account cannot Copy Access Rights from Multiple Accounts

The account lists more than 1 _VLT.USER.COPY_ACCESSRIGHTS_FROM.*_ directive.

##### Troubleshooting

- Keep at most 1 copy-access-rights directive per account.

<Name>: Account that Copies Access Rights from Another Account Must not Define Permissions

The account uses _VLT.USER.COPY_ACCESSRIGHTS_FROM.*_ but also declares its own permissions block (any of _paramDefaultAccess_ , _paramRanges_ , _singleParams_ ).

<span id="page-234"></span>

##### Troubleshooting

- Delete the permissions block. The permissions of the source account are used as is.

### <Name>: Account Must not Copy Access Rights from Itself

The copy-access-rights directive of the account points at its own name.

##### Troubleshooting

- Point the directive at a different, already-defined account.

### <Name>: Account Cannot Copy Access Rights from Undefined Account '<Other>'

The referenced source account does not exist in the file.

##### Troubleshooting

- Define the source account first, or correct the name in the directive.

### <Name>: Account Cannot Copy Access Rights from '<Other>', Chains not Supported

The source account itself copies rights from a 3rd account, that is, a chain of referrals.

##### Troubleshooting

- Reference a source account that defines its permissions directly, not one that re-uses the permissions of another account.

#### 12.5.2.9 Binary Export (BSF)

### Exported Account Exceeds 1280 Bytes

The BSF format reserves 1280 bytes per account. An account with a very large number of _paramRanges_ or _singleParams_ entries can overflow this budget.

##### Troubleshooting

- Reduce the number of entries, or merge adjacent ranges, for example, _-100...199: R_ and _-200...299: R_ with _-200...299: R_ .

#### 12.5.2.10 YAML Source Problems

### Old File Opens with a Conversion Prompt

The file uses the pre-1.1 flat password format.

##### Troubleshooting

- Accept the prompt to rewrite it to the current nested format ( _password.value_ / _password.isChangeable_ ). The meaning of the file is preserved.

### YAML Parse Errors

Messages that begin with something like _"line 12:…"_ come directly from the YAML parser. Typical causes are:

- Wrong indentation: YAML is indentation-sensitive. Use spaces only.

- A missing ":" after a key.

- A duplicate key inside the same mapping, for example, 2 id entries for the same account.

- Unquoted special characters in values. Wrap the characters in double quotes.

- Troubleshooting

- Jump to the line indicated in the error and correct the YAML structure.

<span id="page-235"></span>
