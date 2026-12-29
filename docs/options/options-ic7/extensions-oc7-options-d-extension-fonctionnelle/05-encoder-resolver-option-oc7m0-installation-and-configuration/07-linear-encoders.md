# 5.7 Linear Encoders

## 5.7.1 Overview

Both incremental and absolute linear encoders are supported with the same signals and protocols as rotary encoders. Resolver and incremental encoders (TTL, HTL, and SinCos) with zero pulse are not supported as linear.

<span id="page-54"></span>

The encoder type is selected as rotary (default) or linear for device 1 and/or device 2 in parameters 9.4.5 Encoder Type for Device 1 and 9.4.8 Encoder Type for Device 2. Encoder wiring is determined by the selected interface configuration for device 1 and device 2. The same wiring configuration examples apply to both encoder types, but are configured with parameters in different parameter groups. Linear encoders are configured with the parameters in parameter group 9.8 Linear Encoder Settings. The parameter groups used for configuring rotary encoders, for example, 9.5 Incremental Settings and 9.6 Absolute Settings are inactive.

A linear encoder can be connected as device 1 or device 2, where device 1 can be incremental or absolute, whereas device 2 can only be incremental.

## 5.7.2 Incremental Encoder as Device 1

**Table 42: Parameters for Incremental Linear Encoder as Device 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.5 Encoder Type for Device 1</td><td>Select [1] Linear.</td></tr>
<tr><td>9.8.1 Distance per Motor Revolution for Device 1</td><td>Set the distance of movement per motor revolution in mm. This is needed for the calcula-tion of the correct speed based on the position feedback.</td></tr>
<tr><td>9.8.4 Incremental Encoder Range for Device 1</td><td>Set the measuring length for the encoder in meters.</td></tr>
<tr><td>9.8.5 Incremental Pulse Width for Device 1</td><td>Set the distance of movement in mm per encoder pulse/signal period.</td></tr>
</table>
</div>

NOTE: The incremental encoder range is limited to 2<sup>30</sup> encoder pulses according to the formula

## 5.7.3 Absolute Encoder as Device 1

**Table 43: Parameters for Absolute Linear Encoder as Device 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.5 Encoder Type for Device 1</td><td>Select [1] Linear.</td></tr>
<tr><td>9.8.1 Distance per Motor Revolution for Device 1</td><td>Set the distance of movement per motor revolution in mm. This is needed for the calcula-tion of the correct speed based on the position feedback.</td></tr>
<tr><td>9.8.2 Absolute Encoder Data Length</td><td>Set the number of data bits representing the absolute position.</td></tr>
<tr><td>9.8.3 Absolute Encoder Resolution</td><td>Set the distance per position step.</td></tr>
</table>
</div>

NOTE: If the data length exceeds 32 bits, only the 32 most significant bits are used resulting in reduced resolution.

## 5.7.4 Absolute Encoder with Incremental Channel as Device 1

**Table 44: Parameters for Absolute Linear Encoder with Incremental Channel as Device 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.5 Encoder Type for Device 1</td><td>Select [1] Linear.</td></tr>
<tr><td>9.8.1 Distance per Motor Revolution for Device 1</td><td>Set the distance of movement per motor revolution in mm. This is needed for the calcula-tion of the correct speed based on the position feedback.</td></tr>
<tr><td>9.8.2 Absolute Encoder Data Length</td><td>Set the number of data bits representing the absolute position.</td></tr>
<tr><td>9.8.3 Absolute Encoder Resolution</td><td>Set the distance per position step.</td></tr>
<tr><td>9.8.5 Incremental Pulse Width for Device 1</td><td>Set the distance of movement in mm per incremental pulse/signal period.</td></tr>
</table>
</div>

<span id="page-55"></span>

NOTE: If data length exceeds 32 bits, only the 32 most significant bits are used resulting in reduced resolution. The incremental encoder range is limited to 2<sup>30</sup> encoder pulses according to the formula.

## 5.7.5 Incremental Encoder as Device 2

In this example, the incremental linear encoder as device 2 is connected to track A and B, or track Z and D. The signal type for track A and B can be TTL, HTL, or SinCos. The signal type for track Z and D must be TTL.

**Table 45: Parameters for Incremental Linear Encoder as Device 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.8 Encoder Type for Device 2</td><td>Select [1] Linear.</td></tr>
<tr><td>9.8.6 Distance per Motor Revolution for Device 2</td><td>Set the distance of movement per motor revolution in mm. This is needed for the calcula-tion of the correct speed based on the position feedback.</td></tr>
<tr><td>9.8.7 Incremental Encoder Range for Device 2</td><td>Set the measuring length for the encoder in meters.</td></tr>
<tr><td>9.8.8 Incremental Pulse Width for Device 2</td><td>Set the distance of movement in mm per encoder pulse/signal period.</td></tr>
</table>
</div>

NOTE: The incremental encoder range is limited to 2<sup>30</sup> encoder pulses according to the formula.
