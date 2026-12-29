# 7 Application Examples

## 7.1 Example: Process Data with Standard Telegram 1 and Universal Data Block 1

This example shows how to work with standard telegram 1 and universal data block 1, which consists of control word/status word and reference/main actual value. The universal data block 1 also has 2 other words, which can be programmed to monitor process signals, see <u>Table 36.</u>

**Table 36: Example: Process Data with Standard Telegram 1 and Universal Data Block 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>0</strong></th><th colspan="2"><strong>1</strong></th><th colspan="2"><strong>2</strong></th><th colspan="2"><strong>3</strong></th></tr>
<tr><td></td><td colspan="2"><strong>CTW</strong></td><td colspan="2"><strong>MRV</strong></td><td colspan="2"><strong>PCD [2]</strong></td><td colspan="2"><strong>PCD [3]</strong></td></tr>
<tr><td>From con-troller</td><td>04</td><td>7C</td><td>20</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td></tr>
<tr><td></td><td colspan="2"><strong>STW</strong></td><td colspan="2"><strong>MAV</strong></td><td colspan="2"><strong>PCD [2]</strong></td><td colspan="2"><strong>PCD [3]</strong></td></tr>
<tr><td>From drive</td><td>0F</td><td>07</td><td>20</td><td>00</td><td>3F</td><td>A6</td><td>00</td><td>08</td></tr>
<tr><td>Byte #</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td></tr>
</table>
</div>

The application requires monitoring of the motor torque and digital input, so PCD 2 is set up to read the current motor torque. PCD 3 is set up to monitor the state of an external sensor via the process signal digital input. The sensor is connected to digital input 18.

An external device is also controlled via control word bit 11 and the built-in relay of the drive. Reversing is allowed only when the reversing bit 15 in the control word and digital input 19 are set to high.

For safety reasons, the drive stops the motor if the PROFINET cable is broken, the master has a system failure, or the PLC is in stop mode.

<span id="page-101"></span>

![](_img/p0101-01.png){width=682px}

**Figure 11: Wiring Diagram**

Program the drive as shown in <u>Table 37.</u>

**Table 37: Parameter Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>4-10 Motor Speed Direction</td><td>[2] Both directions</td></tr>
<tr><td>5-10 Terminal 18 Digital Input</td><td>[0] No operations</td></tr>
<tr><td>5-11 Terminal 19 Digital Input</td><td>[10] Reversing</td></tr>
<tr><td>5-40 Functional Relay</td><td>[36] Control word bit 11/[37] Control word bit 12</td></tr>
<tr><td>8-03 Control Word Timeout Time</td><td>1 s</td></tr>
<tr><td>8-04 Control Word Timeout Function</td><td>[2] Stop</td></tr>
<tr><td>8-10 Control Word Profile</td><td>[0] FC Profile</td></tr>
<tr><td>8-50 Coasting Select</td><td>[1] Bus</td></tr>
<tr><td>8-51 Quick Stop Select</td><td>[1] Bus</td></tr>
<tr><td>8-52 DC Brake Select</td><td>[1] Bus</td></tr>
<tr><td>8-53 Start Select</td><td>[1] Bus</td></tr>
<tr><td>8-54 Reversing Select</td><td>[1] Bus</td></tr>
</table>
</div>

<span id="page-102"></span>

**Table 37: Parameter Settings -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>8-55 Set-up Select</td><td>[1] Bus</td></tr>
<tr><td>8-56 Preset Reference Select</td><td>[1] Bus</td></tr>
<tr><td>9-16 PCD Read Configuration</td><td>[2] Sub-index parameter 16-16 Torque [Nm]<br>[3] Subindex parameter 16-60 Digital Input</td></tr>
</table>
</div>

## 7.2 Example: Control Word Telegram Using Standard Telegram 1

This example shows how the control word telegram relates to the controller and the drive using the FC control profile.

The control word telegram is sent from the PLC to the drive. Standard telegram 1 is used in the example to demonstrate the full range of modules. All the values shown are arbitrary and are provided for demonstration purposes only.

**Table 38: PCD, Bits 31–16 (MRV)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td colspan="2">0</td><td colspan="2">1</td><td colspan="2">2</td><td colspan="2">3</td><td rowspan="7" colspan="8"></td></tr>
<tr><td></td><td colspan="2">CTW</td><td colspan="2">MRV</td><td colspan="2">PCD</td><td colspan="2">PCD</td></tr>
<tr><td></td><td>04</td><td>7C</td><td>20</td><td>00</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PQW:</td><td colspan="2">256</td><td colspan="2">258</td><td colspan="2">260</td><td colspan="2">262</td></tr>
<tr><td></td><td colspan="2">CTW</td><td colspan="2">MRV</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Bit num-ber:</td><td>31</td><td>30</td><td>29</td><td>28</td><td>27</td><td>26</td><td>25</td><td>24</td><td>23</td><td>22</td><td>21</td><td>20</td><td>19</td><td>18</td><td>17</td><td>16</td></tr>
<tr><td></td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td></td><td colspan="4">2</td><td colspan="4">0</td><td colspan="4">0</td><td colspan="4">0</td></tr>
</table>
</div>

**Table 39: PCD, Bits 15–0 (CTW)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td colspan="2">0</td><td colspan="2">1</td><td colspan="2">2</td><td colspan="2">3</td><td rowspan="7" colspan="8"></td></tr>
<tr><td></td><td colspan="2">CTW</td><td colspan="2">MRV</td><td colspan="2">PCD</td><td colspan="2">PCD</td></tr>
<tr><td></td><td>04</td><td>7C</td><td>20</td><td>00</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PQW:</td><td colspan="2">256</td><td colspan="2">258</td><td colspan="2">260</td><td colspan="2">262</td></tr>
<tr><td></td><td colspan="2">CTW</td><td colspan="2">MRV</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Bit num-ber:</td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td></td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td></td><td colspan="4">0</td><td colspan="4">4</td><td colspan="4">7</td><td colspan="4">C</td></tr>
</table>
</div>

In this example, Table 38 and Table 39 show the bits contained in the control word, and how they are shown as process data in standard telegram 1, while Table 40 shows the active bit functions and their corresponding bit value.

<span id="page-103"></span>

**Table 40: Control Word Telegram Using Standard Telegram 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit value = 0</strong></th><th><strong>Bit value = 1</strong></th><th><strong>Bit value</strong></th><th></th></tr>
<tr><td>00</td><td>Reference value</td><td>External selection lsb</td><td>0</td><td rowspan="4">C</td></tr>
<tr><td>01</td><td>Reference value</td><td>External selection msb</td><td>0</td></tr>
<tr><td>02</td><td>DC brake</td><td>Ramp</td><td>1</td></tr>
<tr><td>03</td><td>Coasting</td><td>Enable</td><td>1</td></tr>
<tr><td>04</td><td>Quick stop</td><td>Ramp</td><td>1</td><td rowspan="4">7</td></tr>
<tr><td>05</td><td>Freeze output</td><td>Ramp enable</td><td>1</td></tr>
<tr><td>06</td><td>Ramp stop</td><td>Start</td><td>1</td></tr>
<tr><td>07</td><td>No function</td><td>Reset</td><td>0</td></tr>
<tr><td>08</td><td>No function</td><td>Jog</td><td>0</td><td rowspan="4">4</td></tr>
<tr><td>09</td><td>Ramp 1</td><td>Ramp 2</td><td>0</td></tr>
<tr><td>10</td><td>Data not valid</td><td>Valid</td><td>1</td></tr>
<tr><td>11</td><td>No function</td><td>Relay 01 active</td><td>0</td></tr>
<tr><td>12</td><td>No function</td><td>Relay 02 active</td><td>0</td><td rowspan="4">0</td></tr>
<tr><td>13</td><td>Parameter setup</td><td>Selection lsb</td><td>0</td></tr>
<tr><td>14</td><td>Parameter setup</td><td>Selection msb</td><td>0</td></tr>
<tr><td>15</td><td>No function</td><td>Reversing</td><td>0</td></tr>
<tr><td colspan="2">Function active</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td colspan="2">Function inactive</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

## 7.3 Example: Status Word Telegram Using Standard Telegram 1

The status word telegram is sent from the drive to the controller. Standard telegram 1 is used in the example to demonstrate the full range of modules. All the values shown are arbitrary and are provided for demonstration purposes only.

**Table 41: PCD, Bits 31–16 (MAV)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td colspan="2">0</td><td colspan="2">1</td><td colspan="2">2</td><td colspan="2">3</td><td rowspan="7" colspan="8"></td></tr>
<tr><td></td><td colspan="2">STW</td><td colspan="2">MAV</td><td colspan="2">PCD</td><td colspan="2">PCD</td></tr>
<tr><td></td><td>0F</td><td>07</td><td>20</td><td>00</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PIW:</td><td colspan="2">256</td><td colspan="2">258</td><td colspan="2">260</td><td colspan="2">262</td></tr>
<tr><td></td><td colspan="2">STW</td><td colspan="2">MAV</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Bit num-ber:</td><td>31</td><td>30</td><td>29</td><td>28</td><td>27</td><td>26</td><td>25</td><td>24</td><td>23</td><td>22</td><td>21</td><td>20</td><td>19</td><td>18</td><td>17</td><td>16</td></tr>
<tr><td></td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td></td><td colspan="4">2</td><td colspan="4">0</td><td colspan="4">0</td><td colspan="4">0</td></tr>
</table>
</div>

<span id="page-104"></span>

**Table 42: PCD, Bits 15–0 (STW)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td colspan="2">0</td><td colspan="2">1</td><td colspan="2">2</td><td colspan="2">3</td><td rowspan="7" colspan="8"></td></tr>
<tr><td></td><td colspan="2">STW</td><td colspan="2">MAV</td><td colspan="2">PCD</td><td colspan="2">PCD</td></tr>
<tr><td></td><td>0F</td><td>07</td><td>20</td><td>00</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PIW:</td><td colspan="2">256</td><td colspan="2">258</td><td colspan="2">260</td><td colspan="2">262</td></tr>
<tr><td></td><td colspan="2">STW</td><td colspan="2">MAV</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Bit num-ber:</td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td></td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td></td><td colspan="4">0</td><td colspan="4">F</td><td colspan="4">0</td><td colspan="4">7</td></tr>
</table>
</div>

In this example, Table 41 and Table 42 show the bits contained in the status word and how they are shown as process data in the standard telegram, while <u>Table 43 shows the active bit functions and their corresponding bit values.</u>

**Table 43: Status Word Telegram Using Standard Telegram 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit value = 0</strong></th><th><strong>Bit value = 1</strong></th><th><strong>Bit value</strong></th><th></th></tr>
<tr><td>00</td><td>Control not ready</td><td>Control ready</td><td>1</td><td rowspan="4">7</td></tr>
<tr><td>01</td><td>Drive not ready</td><td>Drive ready</td><td>1</td></tr>
<tr><td>02</td><td>Coasting</td><td>Enable</td><td>1</td></tr>
<tr><td>03</td><td>No error</td><td>Trip</td><td>0</td></tr>
<tr><td>04</td><td>No error</td><td>Error (no trip)</td><td>0</td><td rowspan="4">0</td></tr>
<tr><td>05</td><td>Reserved</td><td>–</td><td>0</td></tr>
<tr><td>06</td><td>No error</td><td>Trip lock</td><td>0</td></tr>
<tr><td>07</td><td>No warning</td><td>Warning</td><td>0</td></tr>
<tr><td>08</td><td>Speed reference</td><td>Speed≠reference</td><td>1</td><td rowspan="4">F</td></tr>
<tr><td>09</td><td>Local operation</td><td>Bus control</td><td>1</td></tr>
<tr><td>10</td><td>Outside frequency range</td><td>Within frequency range</td><td>1</td></tr>
<tr><td>11</td><td>No operation</td><td>In operation</td><td>1</td></tr>
<tr><td>12</td><td>Drive OK</td><td>Stopped, auto start</td><td>0</td><td rowspan="4">0</td></tr>
<tr><td>13</td><td>Voltage OK</td><td>Voltage exceeded</td><td>0</td></tr>
<tr><td>14</td><td>Torque OK</td><td>Torque exceeded</td><td>0</td></tr>
<tr><td>15</td><td>Timers OK</td><td>Timers exceeded</td><td>0</td></tr>
<tr><td colspan="2">Function active</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td colspan="2">Function inactive</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

## 7.4 Example: PLC Programming

In this example, standard telegram 1 and universal data block 1 are placed in the following input/output address:

<span id="page-105"></span>

VLT® PROFINET MCA 120 > Programming Guide > Application Examples

![](_img/p0105-01.png){width=682px}

**Figure 12: Standard Telegram 1 and Universal Data Block 1 Placed in the Input/Output Address**

**Table 44: Standard Telegram and Universal Data Block 1 in Input/Output Address**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Input address</strong></th><th><strong>256–257</strong></th><th><strong>258–259</strong></th><th><strong>260–261</strong></th><th><strong>262–263</strong></th><th></th><th><strong>Output address</strong></th><th><strong>256–257</strong></th><th><strong>258–259</strong></th><th><strong>260–261</strong></th><th><strong>262–263</strong></th></tr>
<tr><td>Setup</td><td>Status word</td><td>MAV</td><td>Motor torque</td><td>Digital in-put</td><td></td><td>Setup</td><td>Control word</td><td>Reference</td><td>Not used</td><td>Not used</td></tr>
</table>
</div>

The network sends a start command (047C hex) and a reference (2000 hex) of 50% to the drive.

![](_img/p0105-06.png){width=682px}

*Figure 13: Network Sends Start Command and Reference*

**Figure 14: Network Reads the Motor Torque**

<span id="page-106"></span>

This network reads the status on the digital inputs from the drive. If digital input 18 is ON, it stops the drive.

![](_img/p0106-02.png){width=682px}

**Figure 15: Network Reads the Status on the Digital Inputs**

This network reverses the motor when digital input 19 is ON, because parameter 8-54 Reversing Select is programmed to Logic AND.

![](_img/p0106-05.png){width=682px}

*Figure 16: Network Reverses the Motor*

**Figure 17: Network Activates Relay 02**

<span id="page-107"></span>
