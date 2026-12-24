# Step 2: Control Place Settings

Parameter group 5.5 Control Places  is used to define the source from where the drive receives its commands and which types of references are used. The application software supports the following control places:

- Control panel

- Fieldbus control

- I/O control

- Combined control

The control place is selected using parameter group 5.5.2 Control Place Settings. Additional parameters in this group are used for configuring an alternative if, for example, switching between 2 control places is needed, and for defining the reset signal to be independent of the control place. After the control place has been defined, references are then selected for each control place.

**NOTICE**

### CONTROL PLACE SETTINGS

l The control place settings are overwritten when the drive is controlled via the virtual control panel in MyDrive Insight.

<span id="page-49"></span>

![](../../_img/p0049-01.png){width=682px}

**Figure 44: Control Place Overview**

## Control Panel

- The drive gets its control commands from the control panel.

- Separate references can be selected for each operation mode (speed control or process control).

- The default reference source is control panel. Reference sources can be added and removed.

- Additionally, the specific behavior of control panel can be configured. For example, the drive can switch automatically to speed control when controlled by control panel.

![](../../_img/p0049-08.png){width=682px}

**Figure 45: Local Control**

## Fieldbus Control

- The drive gets its control commands via a fieldbus.

- Several reference sources can be defined per operation mode. The sources can be combined by logic.

- Fieldbus reference is enabled by default. Reference sources can be added and removed.

![](../../_img/p0049-14.png){width=682px}

**Figure 46: Fieldbus Control**

## I/O Control

Depending on the hardware configuration of the drive, digital and analog inputs as well as digital, analog, and relay outputs are available. The I/Os can be configured and used to control the application from the drive. If functional extension options are installed in the drive, the relevant parameters and I/O selections are automatically visible in the parameter structure.

- The drive gets its control commands via physical I/Os or virtual I/Os defined by the built-in logic.

- Several reference sources can be defined per operation mode. The sources can be combined by logic.

- Reference 1 input is enabled by default. Reference sources can be added and removed.

<span id="page-50"></span>

![](../../_img/p0050-01.png){width=682px}

**Figure 47: I/O Control**

## Combined Control

- Combined control supports 2 physical or logical inputs per command. A typical use case is when the drive receives its commands from digital I/Os and from the fieldbus, it can be configured to select only 1 source or to combine the 2 command sources using the logic operators AND and OR.

- Several reference sources can be defined per operation mode. The sources can be combined by logic.

- By default, most reference sources are included to achieve highest flexibility. Reference sources can be added and removed.

![](../../_img/p0050-07.png){width=682px}

**Figure 48: Advanced Control**
