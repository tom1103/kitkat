# Notes de version du logiciel Modules système

```{admonition} Document d'origine
:class: note

- **Gamme** : iC7 Automation
- **Type** : Guide / manuel
- **Langue** : Anglais
- **Pages** : 3
- **PDF officiel Danfoss** : <https://assets.danfoss.com/software/latest/614644/ID578630699011-0101.pdf>
```

## Notes de version du logiciel Modules système

<span id="page-1"></span>

![](_img/p0001-01.png){width=125px}

## iC7-Automation System Modules Software release 26B

## Software Package Content

|**Firmwares**|||
|---|---|---|
|•|Drive firmware|5.36.13|
|•<br>•|Functional Safety<br>Filter firmware|4.8.0<br>3.9.3|
|**Applications**|||
|•|Industry|5.1.6|
|•|Active Front End|5.4.11|
|•|Non-regenerative Front End|1.0.6|
|**Control Panel**||1.18.4|

## Backup & restore and Software update

This software requires a version 2.21.0 or newer of MyDrive® Insight. The latest version is available for download at MyDrive® Suite (danfoss.com). Recommended PUD version for this software release is 2026.9.230806.

The Selective backup and restore have been extended, with the option to exclude motor- and power dependent parameters, making restoring within different power sizes easier.

## Language Support

The software now supports 7 languages; English (default), German, French, Spanish, Italian, Portuguese and Chinese _(only in AFE and NFE)_ . The desired language can be selected individually in Control Panel in “Main menu” and in MyDrive® Insight by changing the language in “settings”.

## Communication and Interfaces

Depending on configuration and licenses, supported communication interfaces include Modbus TCP, Modbus RTU, PROFINET RT, EtherCAT, EtherNet/IP (only in AFE and Industry), and OPC UA only available in Industry application.

<span id="page-2"></span>

![](_img/p0002-01.png){width=125px}

## New features and Improvements

### CyberSecurity

- Improved user authentication and access control, including updated Control Panel support, automatic logout, inactivity timeout handling, and clearer authentication-related texts.

- Strengthened cyber security by replacing legacy programmability licensing and improving permission handling for HMI settings, text access, EtherCAT access, and motor stop commands.

- Ethernet port disable control

- Added cybersecurity-related settings for system use notifications, login cooldown time, and HMI inactivity timeout.

- Added control panel login and logout support, allowing users to sign in directly from the panel using a PIN code.

- Improved operator role permissions for Active Front End so relevant reference and actual value parameters are accessible as intended.

### Communication

- Improved EtherCAT behavior by preventing incorrect error indication during device identification and refining identification LED handling.

- Improved communication robustness by fixing SNMP re-disable handling, Fast UART buffer allocation, and HSBus node dropouts that could cause option communication faults.

### PCC

- Enhanced grid and power control behavior with improved DC voltage control, PQ limitation handling, CMRPWM boost limits, breakaway current boost support, DC resonance protection, grid overvoltage protection, and output voltage limiting.

- **FVC+ over- and undervoltage control default tuning changed. Controller bandwidth lower.**

- **VVC+ overvoltage control default tuning changed. Controller bandwidth lower.**

### Logic

- Fixed permissions for the logic parameter area and improved access control for Active Front End process data.

- Improved logic-based input and output handling to avoid unnecessary warnings when using logic commands for stop or reset.

- Expanded configurable logic capability for Active Front End, increasing available logic blocks and adding user-configurable logic input and output parameters.

### Reliability

- Improved paralleling reliability by handling disabled power units more safely, preventing false temperature warnings, avoiding unnecessary node lost faults during power-down, and improving communication stability when optional nodes disconnect.

- Improved drive commissioning by showing all incompatible nodes correctly and allowing spare part firmware update flows to proceed more reliably.

- Improved safety and fault response by allowing motor stop regardless of user role.

### Control Panel

- Fixed an issue where the Control Panel could remain stuck on the iC7 splash screen after performing a factory restore from an _Access denied_ state.

<span id="page-3"></span>

![](_img/p0003-01.png){width=125px}

- Fixed a menu ordering issue that occurred when the amount of content exceeded the visible area.

## Industry - 5.1.6

No Industry application specific changes in this release.

## Active Front End - 5.4.11

Improved temperature sensor handling so out-of-range measurements, such as wire breaks, trigger the intended warnings without unnecessarily stopping operation.

## Non-regenerative Front End - 1.0.6

New application added to support Non-regenerative Front End. The Non-regenerative Front End module (NFE) is used in system drive products to supply the common DC bus system. It is based on a 6-pulse thyristor configuration.
