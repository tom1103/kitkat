# 5 Application Examples

## 5.1 Setting up the Option for Standard Use

The standard use of the ATEX Temperature Monitor OC7T1 is typically the direct wiring to the STO connectors as described in 3.7 <u>Sensor Circuit Wire Requirements, 3.8 Connecting Sensor Circuit Wires, and 3.10 Wiring of STO.</u>

Based on the installation setup, it is required to set the STO function to automatic restart by setting the value of parameter 7.3.1 Safe Torque Off Response from the default value Fault (manual reset) to value Warning (automatic reset). Automatic reset means that STO is terminated and normal operation is resumed when the 24 V DC is applied to STO inputs. No reset signal is required.

![](_img/p0026-05.png){width=682px}

**Figure 10: Standard use of ATEX Temperature Monitor OC7T1 with the iC7 Drive**

## 5.2 Combination with Other Components using STO

It is possible to use the safe terminals 42 and 43 on the control board for additional safety devices while the ATEX Temperature Monitor option is used as well.

<span id="page-27"></span>

To find out the root cause if the STO was activated, it is recommended to use Pin 3 (Logic out) of the ATEX Temperature Monitor for external equipment. Also, the STO event message states whether or not STO was activated by the ATEX Temperature Monitor. Based on the installation setup, it is required to set the STO function to automatic restart. Set the value of parameter 7.3.1 Safe Torque Off Response from the default value Fault (manual reset) to value Warning (automatic reset). Automatic reset means that STO is terminated and normal operation is resumed, when the 24 V DC is applied to STO inputs. No reset signal is required.

![](_img/p0027-02.png){width=682px}

**Figure 11: More Safety Devices in Combination with STO and ATEX Temperature Monitor OC7T1**

<span id="page-28"></span>
