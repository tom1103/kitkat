# 8.7.5 Configuration

## 8.7.5.1 Configuration Modes

Configure the safe plug-in in online mode (PC connected to drive) or in offline mode (no PC connected to drive). In both cases, enter the required values in the configuration dialogs to configure the plug-in.

NOTE: Multiple value entry fields in the configuration tabs are accompanied by recommended value settings that appear below the text field. The recommended values are generated dynamically based on the user input of related and dependent configuration options. To apply a recommended value to a field, press the underlined _Apply_ link as it appears below the wanted field.

### Offline configuration

When configuring the VLT® Safety Option MCB 15x Series in an offline project mode, the configuration is stored in the project. After completing the configuration, connect to the PC and write to the drive.

<span id="page-154"></span>

NOTE: The LED status icons are not active in offline mode.

### Online configuration

Changed settings within safe plug-in for MCB 15x are not applied before they are written to the device.

NOTE: If the safe plug-in for the MCB 15x interface is closed before the changes have been written to the drive, the changes are lost.

## 8.7.5.2 Configuring the Safe Plug-in Online

#### Procedure

1. Connect the safe plug-in for MCB 15x to the drive.

2. Click _Write to drive_ to apply changed settings in the safe plug-in. Writing the values to the drive always updates the entire device package and not just the changed value.

## 8.7.5.3 Dependencies

Multiple configurable safety parameters depend on other safety parameter values. The safe plug-in for VLT® Safety Option MCB 15x Series features notification dialogs that inform about the possible consequences. It is then possible to verify the changes and either accept or discard the change.

![](../../_img/p0154-11.png){width=295px}

**Figure 164: Dependencies Confirmation Dialog**

When accepting the dependency dialog, both the change that caused the dependency dialog and all other configuration items listed in the dependency dialog are applied.

## 8.7.5.4 Advanced Configuration Parameters

TIP: Prepare a complete list of all configuration items and their respective values before commissioning.

In the configuration area, the parameters section is a table format value entry for all configuration settings intended for advanced users.

<span id="page-155"></span>

![](../../_img/p0155-01.png){width=616px}

**Figure 165: Parameters Configuration Tab**
