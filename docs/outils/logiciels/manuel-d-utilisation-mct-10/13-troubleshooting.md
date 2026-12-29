# 13 Troubleshooting

## 13.1 Save Error Dialog

When an error dialog appears on the screen, VLT® Motion Control Tool MCT 10 can save the error to a text file to record the error message for later reference, for example to obtain help from support. Within the error dialog window, select _Save As_ to record the error message as a text file with free choice of file name and location.

For example, when scanning the network for drives, an error dialog appears, showing the drives which are not detected.

![](_img/p0235-05.png){width=585px}

**Figure 293: Drives not Detected**

To store the error log, select _Save As_ .

<span id="page-236"></span>

![](_img/p0236-01.png){width=682px}

**Figure 294: Store Error Log**

## 13.2 Common Problems and Solutions

### 13.2.1 Changes are not Saved to PC

Check that changes made in the Network folder have been copied to the Project folder and then saved to a hard disk. Changes made in the Network folder are implemented in the field device only and are not automatically saved to a PC.

### 13.2.2 Error Message While Installing VLT® Motion Control Tool MCT 10

A message such as MCT 10 SET-UP SOFTWARE ERROR OPENING FC DRIVER may occur, if there is another PC program installed using the same COM port of the PC. Such a program could be a PLC programming tool, palm pilot driver, or cellular phone driver. Investigate whether other programs use the same COM port. If so, ensure that the other PC tool does not lock or reserve the COM port.

### 13.2.3 Error Message Communication Failed

##### Sporadic communication errors

This type of communication error typically occurs when cables are inadequately shielded, in which case EMC noise can affect the communication. Check that the cables are installed according to the guidelines in the _operating guide_ for the drive.

##### The communication error is permanent

This type of communication error is typically due to an error in network configuration. Check that the network configuration is in accordance with the drive operating guide.

<span id="page-237"></span>

##### Communication failed

The _Communication failed_ error message appears in the status bar.

![](_img/p0237-03.png){width=682px}

**Figure 295: Error Message: Communication Failed**

### 13.2.4 Communication Errors

If an erroneous/illegal action has been attempted, an error highlight appears in the status bar at the bottom of the VLT® Motion Control Tool MCT 10 window.

When a communication error occurs, the status bar at the bottom of the MCT 10 window is highlighted and shows a _Communication failed_ error message.

<span id="page-238"></span>

![](_img/p0238-01.png){width=682px}

**Figure 296: Error Message: Communication Failed**

When no communication error has occurred, the same window appears as:

![](_img/p0238-04.png){width=682px}

**Figure 297: Communication OK**

Communication errors typically occur due to inadequate shielding of cables, meaning that the cable is not installed in accordance with the installation instructions.

<span id="page-239"></span>

### 13.2.5 Help

Select _Help_ ⇒ _Help_ in the main menu. A help file opens and shows the VLT® Motion Control Tool MCT 10 guide in .pdf format. Acrobat Reader software is required to open the guide. It can be downloaded free of charge at www.adobe.com.

## 13.3 Safe Plug-in Troubleshooting

### 13.3.1 Troubleshooting Communication Errors

During commission, the communication between VLT® Motion Control Tool MCT 10 and the drive can fail. Failed communication issues an error message.

Confirm the status of the communication devices and the drive and the status of the drive to guarantee proper communication.

### 13.3.2 Troubleshooting CRC Errors

CRC errors can occur during the write-to-drive procedure. If a CRC error occurs, try to write to the drive again.

If the CRC errors persist, verify the integrity of the devices and communication.

### 13.3.3 Warnings and Alarms

NOTE: The errors are listed numerically.

<span id="page-240"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>1</td><td>Diagnostic in progress</td><td></td><td></td><td rowspan="2" colspan="2">Status of LED 1 and LED2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Green constant</td></tr>
<tr><td>67</td><td>Int Fail tolerance error exceeded: Reaction STO</td><td>• Check that data for feedback (PPR, type<br>of feedback, and gear ratio) is entered correctly.<br>• Direction of feedback is wrong.<br>• Due to use of feedback filter the dynamic of the system does not match with dynamic of feedback filter (parameter 42-15 Feedback Filter). System is ramping too fast.<br>• Feedback signals are not received at all.<br>• No proper shielding<br>of feedback cables.</td><td>• Make a recustomizati on with correct data if needed.<br>• Set parameter 42-12 Encoder Direction to the opposite value.<br>• Decrease the ramping time on the drive.<br>• Try to run the system at, for example, 60 RPM. If error 99, Int Fail Feedback error occurs, this is the reason.<br>• Improve shielding<br>of feedback cables and motor cables.</td><td>Red constant</td></tr>
</table>
</div>

<span id="page-241"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>68</td><td>Int fail Speed limit SS1a Ramp: Reaction STO</td><td>• The value<br>of Delta V<br>is too small. For closed-loop system, it must often be larger than the recommende d value.<br>• Due to use of feedback filter the dynamic of the system does not match with dynamic of feedback filter (parameter 42-15 Feedback Filter).<br>• Load change takes place during ramping.</td><td>• If running in closed loop, try to adjust PID setting and if needed increase SS1 ramping time.<br>• Try to increase parameter 42-15 Feedback Filter, but this might cause error 67, Int Fail tolerance error exceeded: Reaction STO to occur.<br>• Otherwise increase parameter 42-45 Delta V.</td><td rowspan="2" colspan="2">Status of LED 1 and LED2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Red constant</td></tr>
<tr><td>69</td><td>Int fail Speed limit SS1b Ramp: Reaction STO</td><td>See 68.</td><td>See 68.</td><td>Red constant</td></tr>
</table>
</div>

<span id="page-242"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>70</td><td>Int fail speed limit SLSa: Reac-tion STO</td><td>Happens during ramping to SLS limit, see 68. Happens during speed below SLS limit:<br>• If speed is above cut-off speed at activation point and parameter 42-53 Start Ramp is set to [0] No, this error occurs.<br>• Noise on the feedback signal (incl. quantization noise) is larger than expected.<br>• Load change takes place, do as in above point.</td><td>• Change parameter 42-53 Start Rampto [1] Yes and set parameter 42-54 Ramp Down<br>Time accordi ngly.<br>• Increase parameter 42-50 Cut Off Speed<br>or decrease parameter 42-51 Speed Limit to<br>get a larger tolerance.</td><td>Status of LED 1 and LED 2 de-pends on safety sub-function state assigned to DI1 and DI2.</td><td></td><td>Red constant</td></tr>
<tr><td>71</td><td>Int fail speed limit SLSb: Reac-tion STO</td><td>See 70.</td><td>See 70.</td><td></td><td></td><td>Red constant</td></tr>
</table>
</div>

<span id="page-243"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>72</td><td>Internal failure MCB 150/151</td><td></td><td>• First, power cycle the drive or restart the safety option via parameter 42-90 Restart Safe Option. Second, try to make<br>a general reset of the safety option with the Administratio n button (safety option goes back to blank initial state).<br>• If the problem persists, contact Danfoss.</td><td></td><td></td><td>Red constant</td></tr>
<tr><td>73</td><td>Internal failure MCB 150/151</td><td></td><td>• First, power cycle the drive or restart the safety option via parameter 42-90 Restart Safe Option.<br>• If the problem persists, contact Danfoss.</td><td></td><td></td><td>Red constant</td></tr>
</table>
</div>

<span id="page-244"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>74</td><td>Internal failure MCB 150/151</td><td></td><td>• First, power cycle the drive or restart the safety option via parameter 42-90 Restart Safe Option.<br>• If the problem persists, contact Danfoss.</td><td rowspan="2" colspan="2">Status of LED 1 and LED 2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Red constant</td></tr>
<tr><td>75</td><td>Int Fail DI2 in PUST: Reaction STO</td><td>• Safety input connected to DI2 has illegal signal level.<br>• Sensor is broken.</td><td>• Check<br>that the configuration of DI2 parameter 42-21 Type is set correctly or that the connected sensor is installed according to specification.<br>• Extend discrepancy time on the safe input tab in the MCT 10 Safe Plug-in via parameter 14-22 Operation Mode.</td><td>Red constant</td></tr>
</table>
</div>

<span id="page-245"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>76</td><td>Int Fail DI1 in PUST: Reaction STO</td><td>• Safety input connected to DI1 has illegal signal level.<br>• Sensor is broken.</td><td>• Check<br>that the configuration of DI1 parameter 42-21 Type, sub-index [0], is set correctly<br>or that the connected sensor is installed according to specification.<br>• Extend discrepancy time on the safe input tab in the MCT 10 Safe Plug-in via parameter 14-22 Operation Mode.</td><td rowspan="2" colspan="2">Status of LED 1 and LED 2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Red constant</td></tr>
<tr><td>77</td><td>Int Fail failsafe data CRC mis-match: Reaction STO</td><td>The CRC of the safety option does not match the stored CRC value on the drive.</td><td>Configure the safety option with MCT 10 Safe Plug-in or by CRC select/LCP copy.</td><td>Red constant</td></tr>
</table>
</div>

<span id="page-246"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>78</td><td>Internal failure safety option</td><td></td><td>• First, power cycle the drive or restart the safety option via parameter 42-90 Restart Safe Option.<br>• If the problem persists, contact Danfoss.</td><td rowspan="6" colspan="2">Status of LED 1 and LED 2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Red constant</td></tr>
<tr><td>79</td><td>Internal failure safety option</td><td></td><td>Contact Danfoss.</td><td>Red constant</td></tr>
<tr><td>80</td><td>Internal failure safety option</td><td></td><td>Contact Danfoss.</td><td>Red constant</td></tr>
<tr><td>81</td><td>Internal failure safety option</td><td></td><td>• First, power cycle the drive.<br>• If the problem persists, contact Danfoss.</td><td>Red constant</td></tr>
<tr><td>82</td><td>Internal failure safety option</td><td></td><td>• First, power cycle the drive.<br>• If the problem persists, contact Danfoss.</td><td>Red constant</td></tr>
<tr><td>83</td><td>Internal failure safety option</td><td></td><td>• First, power cycle the drive.<br>• If the problem persists, contact Danfoss.</td><td>Red constant</td></tr>
</table>
</div>

<span id="page-247"></span>

|**Error number**|**Description**|**LED indicators**||||
|---|---|---|---|---|---|
|||||**LED1**<br>**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**|||
|84|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.|Status of LED 1 and LED 2 depends<br>on safety sub-function state as-<br>signed to DI1 and DI2.|Red constant|
|85|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|86|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|87|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|88|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|

<span id="page-248"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>89</td><td>Internal failure safety option</td><td></td><td>• Perform<br>a general reset of the safety option with the Administratio nbutton.<br>• If the problem persists, contact Danfoss.</td><td rowspan="4" colspan="2">Status of LED 1 and LED 2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Red constant</td></tr>
<tr><td>90</td><td>Internal failure safety option</td><td></td><td>• Perform<br>a general reset of the safety option with the Administratio nbutton.<br>• If the problem persists, contact Danfoss.</td><td>Red constant</td></tr>
<tr><td>91</td><td>Internal failure safety option</td><td></td><td>• Perform<br>a general reset of the safety option with the Administratio nbutton.<br>• If the problem persists, contact Danfoss.</td><td>Red constant</td></tr>
<tr><td>92</td><td>Internal failure safety option</td><td></td><td>• First, power cycle the drive.<br>• If the problem persists, contact Danfoss.</td><td>Red constant</td></tr>
</table>
</div>

<span id="page-249"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>93</td><td>Internal failure safety option</td><td></td><td>• First, power cycle the drive.<br>• If the problem persists, contact Danfoss.</td><td rowspan="5" colspan="2">Status of LED 1 and LED 2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Red constant</td></tr>
<tr><td>94</td><td>Internal failure safety option</td><td></td><td>• First, power cycle the drive.<br>• If the problem persists, contact Danfoss.</td><td>Red constant</td></tr>
<tr><td>95</td><td>Internal failure safety option</td><td></td><td>• First, power cycle the drive.<br>• If the problem persists, contact Danfoss.</td><td>Red constant</td></tr>
<tr><td>96</td><td>Internal failure safety option</td><td></td><td>• First, power cycle the drive.<br>• If the problem persists, contact Danfoss.</td><td>Red constant</td></tr>
<tr><td>97</td><td>Internal failure safety option</td><td></td><td>Contact Danfoss.</td><td>Red constant</td></tr>
</table>
</div>

<span id="page-250"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>98</td><td>Int fail invalid customer file ver-sion</td><td>Version of cus-tomization file of safety option stored in EEP-ROM does not match the cus-tomization file supported by the SW version of safety option.</td><td>Do a new config-uration with VLT® Motion Control ToolMCT 10 Safe Plug-in, which supports the SW version of safety option.</td><td rowspan="3" colspan="2">Status of LED 1 and LED 2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td></td></tr>
<tr><td>99</td><td>Int Fail Feedback error</td><td>The connected feedback source does not give any signal.</td><td>Check that the connection is done according to the specifi-cation or if the feedback source is broken.</td><td>Red</td></tr>
<tr><td>102</td><td>Int Fail Speed Limit SMS: Reac-tion STO</td><td>• Speed is above cut-off speed.<br>• Noise on the feedback signal (incl. quantization noise) is larger than expected.</td><td>Check the value of parameter 42-71 Cut Off Speed.</td><td>Red constant</td></tr>
<tr><td>113</td><td>Ext Fail DI1: Reac-tion STO</td><td>• Safety input connected to DI1 has illegal signal level.<br>• Sensor is broken.</td><td>• Check that configuration of DI1 parameter 42-21 Type is set correctly or the connected sensor is installed according<br>to the specification.</td><td>Red constant</td><td>Status depends on safety sub-function state as-signed to DI2.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
</table>
</div>

<span id="page-251"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>114</td><td>Ext Fail DI2: Reac-tion STO</td><td>• Safety input connected to DI2 has illegal signal level.<br>• Sensor is broken.</td><td>• Check that configuration of DI2 parameter 42-21 Type is set correctly or the connected sensor is installed according<br>to the specification.<br>• Extend discrepancy time on safe input tab<br>in MCT 10 Safe Plug-in parameter 14-22 Operation Mode.</td><td>Status depends on safety sub-function state as-signed to DI1.</td><td>Red constant.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
<tr><td>115</td><td>Ext Fail Prec Thresh Timer Elapsed: Reaction STO</td><td>The drive has been running be-low 120 RPM for more than the time entered in parameter 42-18 Zero Speed Timer with safe func-tion SLS active.</td><td>Increase speed to above 120 RPM.</td><td rowspan="2" colspan="2">Status of LED 1 and LED 2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
<tr><td>116</td><td>Ext Fail SF activa-tion Speed Sus-pension: Reac-tion STO</td><td>The drive has been running below 120 RPM for more that 1 year and a safety sub-function that needs speed feedback is acti-vated.</td><td>Increase speed to above 120 RPM.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
</table>
</div>

<span id="page-252"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>134</td><td>Int fail speed limit SLSa: Reac-tion SS1a</td><td>See 70.</td><td>See 70.</td><td rowspan="2" colspan="2">Status of LED 1 and LED 2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Red constant</td></tr>
<tr><td>135</td><td>Int fail speed limit SLSb: Reac-tion SS1a</td><td>See 70.</td><td>See 70.</td><td>Red constant</td></tr>
<tr><td>177</td><td>Ext Fail DI1: Reac-tion SS1a</td><td>See 113.</td><td>See 113.</td><td>Red constant.</td><td>Status depends on safety sub-function state as-signed to DI2.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
<tr><td>178</td><td>Ext Fail DI2: Reac-tion SS1a</td><td>See 114.</td><td>See 114.</td><td>Status depends on safety sub-function state as-signed to DI1.</td><td>Red constant.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
<tr><td>179</td><td>Ext Fail Prec Thresh Timer Elapsed: Reaction SS1a</td><td>See 115.</td><td>See 115.</td><td rowspan="4" colspan="2">Status of LED 1 and LED 2 depends on safety sub-function state as-signed to DI1 and DI2.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
<tr><td>180</td><td>Ext Fail SF activa-tion Speed Sus-pension: Reac-tion SS1a</td><td>See 116.</td><td>See 116.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
<tr><td>198</td><td>Int fail speed limit SLSa: Reac-tion SS1b</td><td>See 70.</td><td>See 70.</td><td>Red constant</td></tr>
<tr><td>199</td><td>Int fail speed limit SLSb: Reac-tion SS1b</td><td>See 70.</td><td>See 70.</td><td>Red constant</td></tr>
<tr><td>241</td><td>Ext Fail DI1: Reac-tion SS1b</td><td>See 113.</td><td>See 113.</td><td>Red constant.</td><td>Status depends on safety sub-function state as-signed to DI2.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
<tr><td>242</td><td>Ext Fail DI2: Reac-tion SS1b</td><td>See 114.</td><td>See 114.</td><td>Status depends on safety sub-function state as-signed to DI1.</td><td>Red constant.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
</table>
</div>

<span id="page-253"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Error number</strong></th><th><strong>Description</strong></th><th colspan="5"><strong>LED indicators</strong></th></tr>
<tr><td rowspan="2"></td><td></td><td></td><td></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED4</strong></td></tr>
<tr><td><strong>Internal failure</strong></td><td><strong>Reason</strong></td><td><strong>Action</strong></td><td colspan="2"></td><td></td></tr>
<tr><td>243</td><td>Ext Fail Prec Thresh Timer Elapsed: Reaction SS1b</td><td>See 115.</td><td>See 115.</td><td rowspan="3" colspan="2"></td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
<tr><td>244</td><td>Ext Fail SF activa-tion Speed Sus-pension: Reac-tion SS1b</td><td>See 116.</td><td>See 116.</td><td>Red flashing, cy-cle (on 500 ms, off 500 ms)</td></tr>
<tr><td>252</td><td>Internal failure safety option</td><td></td><td>Power cycle the drive. If the prob-lem persists, con-tact Danfoss.</td><td></td></tr>
</table>
</div>

### 13.3.4 Safety Option Warning

A warning message notifies that an issue exists on the safety option. It is not handled as an internal or external failure. These messages are defined to indicate that a manual user action is required.

NOTE: At any possible failure or warning indicated from the safety option, the LCP shows _warning, !Safe Option Failure [W252]_ at the least.

### 13.3.5 Safety Option Reset Message

For some messages, the safety option requires an acknowledgment of an ongoing action or failure on the safety option. The safety option uses _Safe Option RESET_ as a _Restart and Failure Acknowledgement_ .

**Table 54: LCP Reset Messages**

![](_img/p0253-09.png){width=698px}

<span id="page-254"></span>

## Table 54: LCP Reset Messages - (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LCP message</strong></th><th><strong>Description</strong></th></tr>
<tr><td>S0 tRa PtuMs SNFo pneen d i n g0.00 ! 1 K(1W) e30bd128.11<br>!Safe S top [W68]</td><td>A safety subfunction is pending at the start-up, if the drive was powered down while a safety function was active. It is also pend-ing when the drive was powered down while the safety option had detected a failure during an active safety subfunction.</td></tr>
<tr><td>S0t RaPtuMs SafeONpto. nineitialise0d.00!1K(W1) e30bd129.11<br>!Safe Stop [W68]<br>Off Remote SO Req.REST</td><td>The safety option requests a Restart and Failure Acknowledge sig-nal. This signal is always required after a PUST, and when a safety subfunction gets released and is configured to be confirmed that the motor is able to run.</td></tr>
<tr><td>S0t RaPtuMs SO GeNnoernael Reset0.00!1K(W1) e30bd130.11<br>!Safe Stop [W68]<br>Off Remote SO Req.REST</td><td>Occurs only if a general reset is performed from MCT 10. It is an in-dication to the user. The safety option is set to blank initial state and safe parameters are set to default.</td></tr>
<tr><td>S0t RaPtuMsSO SuspNeonnde-Spee0d.0M0!o1Kn(W1) e30bd131.11<br>!Safe Stop [W68]<br>Off Remote SO Req.REST</td><td>The zero speed timer contains the remaining time until the fail prec thresh timer elapsed after the monitoring time expires. The safety option signals Warning.</td></tr>
<tr><td>S0t RaPtuMsSO WarNnoinnge PUST0.00!1K(W1) e30bd132.11<br>!Safe Stop [W68]<br>Off Remote SO Req.REST</td><td>PUST warning has occurred. Warning cause: Expiry of PUST timer. Memory test required, perform power cycle.</td></tr>
<tr><td>S0t RaPtuMsSO WarNnoinnge DI1 0.00!1K(W1) e30bd133.11<br>!Safe Stop [W68]<br>Off Remote SO Req.REST</td><td>DI1 offline warning has occurred. Warning cause: Expiry of offline timer for DI1.</td></tr>
<tr><td>S0t RaPtuMsSO WarNnoinnge DI2 0.00!1K(W1) e30bd134.11<br>!Safe Stop [W68]<br>Off Remote SO Req.REST</td><td>DI2 offline warning has occurred. Warning cause: Expiry of offline timer for DI2.</td></tr>
<tr><td>S0t RaPtuMsSO SuspNeonnde-Spee0d.0M0!o1Kn(W1) e30bd131.11<br>!Safe Stop [W68]<br>Off Remote SO Req.REST</td><td>A speed monitoring suspension warning has occurred. Warning cause: Suspension of speed monitoring for a certain duration.</td></tr>
</table>
</div>

<span id="page-255"></span>

<span id="page-256"></span>

![](_img/p0256-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
