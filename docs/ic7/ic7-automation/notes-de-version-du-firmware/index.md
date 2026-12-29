# Notes de version du firmware

```{admonition} Document d'origine
:class: note

- **Gamme** : iC7 Automation
- **Type** : Guide / manuel
- **Langue** : Anglais
- **Pages** : 3
- **PDF officiel Danfoss** : <https://assets.danfoss.com/software/latest/619229/ID563730473424-0201.pdf>
```

## Notes de version du firmware

<span id="page-1"></span>

![](_img/p0001-02.png){width=113px}

#iC7-Automation frequency converter Software release 26B

##Software Package Content
Software Release 26B for the iC7-Automation Frequency Converter is now available. This release contains updated versions of the Industry application, Motion application, FC300 Series Converter application, firmware, Control Panel software, and Integrated Safety software.

**The software release 26B requires MyDrive® Insight 2.24.0 or newer if advanced functional safety is used(+BEF2).**Using an older version to configure safety related functions may cause the safety configuration to disappear, leaving the drive in a safe state unable to operate!

##Backup & restore and Software update
You can update to 26B directly from GR2 and newer using MyDrive® Insight. The latest version is available for download at MyDrive® Suite (danfoss.com).
The Selective backup and restore have been extended, with the option to exclude motor and power dependent parameters and Logic, making restoring within different power sizes easier and not overwriting an existing Logic configuration.

##Language Support
The software now supports 8 languages; English (default), German, French, Spanish, Italian, Portuguese, Chinese and Polish. The desired language can be selected individually in Control Panel in “Main menu” under control panel and in MyDrive® Insight by changing the language in “settings”.

##Communication and Interfaces
Depending on configuration and licenses, supported communication interfaces include Modbus TCP, PROFINET RT, EtherCAT and EtherNet/IP. Additionally, OPC UA is supported.

##New features and Improvements

-New parameters in fieldbus control place: 5.5.4.1_Fieldbus Stop Inverse Input_and 5.5.1.2_Fieldbus Reversing Input_.

-Enabling selecting control word bits for “Stop Inverse” and “Reversing”.

-Enables scaling fieldbus speed reference between minimum and maximum by parameter 5.8.4.20_Fieldbus Speed Reference Scale 0%_.

-Improve compatibility integration with old Modbus clients by any Unit ID on Modbus TCP.

-Missing events added to par. 5.1.5_Fault Status Word 1_and par. 5.1._Warning Status Word 1_.

- •Correction to PROFINET S2: Submodules with configurable process data.

-Status word bits 11 to 13 can now be used as user configurable bit in PROFIdrive profile. Limitation: Only applicable for PROFIdrive.

-Default ramp up and ramp down times will depend on power sizes.

![](_img/p0001-22.png){width=107px}

![](_img/p0001-23.png){width=108px}

![](_img/p0001-24.png){width=63px}

![](_img/p0001-25.png){width=75px}

<span id="page-2"></span>

![](_img/p0002-01.png){width=113px}

December 16, 2026

-Improve undervoltage control when DC supplied outside specification.

-Control Panel function [Hold to coast] changed to rising edge triggering.

-Improved performance in VVC+ for induction motor using AC brake functionality.

-Improved Fly-start performance in VVC+ for Synchronous motors with Sine Filter.

-Improved stability for FVC+ Permanent Magnet motors above field weakening with Sine Filter.

-Improved Mechanical Brake Control stop sequence when Brake Closing Speed is set to 0.

-Improved S-ramps with Mechanical Brake Control.

-Logic to support Parameter Double Word (32bit) parameters.

-Improved resolution on following parameters:

   -5.6.3 (previously 5.6.1.1) Magnetization Time

   -5.7.1.1 Stop Zero Speed Time

   -5.8.2.2.5 Kp Adaptation Low Speed

   -5.11.3 Jog Ramp Time

   -5.12.2.4 Priming Ramp

   -5.12.2.8 Brake Hover Time

   -5.12.2.12 Brake Disengaging Ramp

-Correction for "Local Control" as_Alternative Control Place_(5.5.2.9) after power cycle.

-Improvement to Process controller anti wind-up.

-Stability improvement, Analog inputs T33 and T34 filter time default 10mS applied.

-Improved accuracy in basic I/O PCB calibration.

-Par. 4.2.4.1_Back-EMF_upper limit increased to 30.000V supporting muti pole PM motors.

-Improved FVC+ closed loop performance, related to iron loss resistance calculation.

##Motion specific new features and improvements

-When applying Start and Start Synchronizing while par. 5.19.2.5_Superimposed Distance_is 0 there was no reaction when applying Superimposed Start, corrected.

-

   -Parameters missing as PROFINET process data added.

-Parameters 5.15.3.2_Gear Ratio Numerator_and 5.15.3.3_Gear Ratio Denominator_were limited to 16bit (-32768/32767), now setting is possible up to -2147483648/2147483647 (32bit).

-

   -With "Homing only" or "Coast Running or Homing" in par. 5.17.2.14_Reset of Home Done_,

   -“Home Done” is reset after power cycle if position feedback is closed loop with either:

      -5.13.2.1_Position Feedback Source_= "Inherit from motor feedback mode" and closed loop motor feedback.

   -Feedback device selected directly in par.5.13.2.1_Position Feedback Source._

   -Now “Home Done” is retained after power cycle independent of position feedback source.

-In 26A release positioning is not resumed after being interrupted by a fault. Corrected so that positioning is resumed with set target after resetting the fault provided that “Start” and “Enable Reference” is TRUE.

### Limitations:

-Erratic behavior when approaching target while positioning with analog input as speed reference. Recommendation is to avoid using analog speed reference for positioning.

-When stopping in gear mode the drive stops using the superimposed ramp instead of the "normal" speed ramp. Workaround: Stop the master first and afterwards stop the follower.

![](_img/p0002-39.png){width=107px}

![](_img/p0002-40.png){width=108px}

![](_img/p0002-41.png){width=63px}

![](_img/p0002-42.png){width=75px}

<span id="page-3"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Document type</strong></td><td>Release Note</td></tr>
<tr><td><strong>Product</strong></td><td>iC7-Automation Frequency converter</td></tr>
<tr><td><strong>Release</strong></td><td><strong>iC7_Automation-2026.11.10-26B.1.varc</strong></td></tr>
<tr><td><strong>Previous release</strong></td><td>General release 26A.1</td></tr>
<tr><td><strong>Status</strong></td><td>Released in production week 49</td></tr>
</table>
</div>

![](_img/p0003-01.png){width=113px}

December 16, 2026

##FC300 Series converter specific new features and improvements
Enable logic as feedback source for process controller.

### Limitations:
Not able to switch from telegram types of PPO to Standard Telegram 1 Only PROFIdrive profile.

![](_img/p0003-07.png){width=107px}

![](_img/p0003-08.png){width=108px}

![](_img/p0003-09.png){width=63px}

![](_img/p0003-10.png){width=75px}
