# 7 Application Examples

## 7.1 Example 1: Process Data with PPO Type 6

This example shows how to work with PPO type 6, which consists of control word/status word and reference/main actual value. The PPO also has 2 extra words, which can be programmed to monitor process signals:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="8"><strong>PCV</strong></th><th colspan="20"><strong>PCD</strong></th></tr>
<tr><td></td><td colspan="8"></td><td colspan="2"><strong>1</strong></td><td colspan="2"><strong>2</strong></td><td colspan="2"><strong>3</strong></td><td colspan="2"><strong>4</strong></td><td colspan="2"><strong>5</strong></td><td colspan="2"><strong>6</strong></td><td colspan="2"><strong>7</strong></td><td colspan="2"><strong>8</strong></td><td colspan="2"><strong>9</strong></td><td colspan="2"><strong>10</strong></td></tr>
<tr><td></td><td colspan="2"><strong>PCA</strong></td><td colspan="2"><strong>IND</strong></td><td colspan="4"><strong>PVA</strong></td><td colspan="2"><strong>CTW</strong></td><td colspan="2"><strong>MRV</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="2"><strong>STW</strong></td><td colspan="2"><strong>MAV</strong></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Bit number</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td><td>13</td><td>14</td><td>15</td><td>16</td><td>17</td><td>18</td><td>19</td><td>20</td><td>21</td><td>22</td><td>23</td><td>24</td><td>25</td><td>26</td><td>27</td><td>28</td></tr>
<tr><td>Type 6</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

**Table 7.1 Example: Process Data with PPO Type 6**

The application requires monitoring of the motor torque and digital input, so PCD 3 is set up to read the current motor torque. PCD 4 is set up to monitor the state of an external sensor via the process signal digital input. The sensor is connected to digital input 18.

An external device is also controlled via control word bit 11 and the built-in relay of the frequency converter. Reversing is allowed only when the reversing bit 15 in the control word and the digital input 19 are set to high.

For safety reasons, the frequency converter stops the motor if:

- The PROFIBUS cable is broken.

- The master has a system failure.

- The PLC is in stop mode.

![](_img/p0050-14.png){width=307px}

![](_img/p0050-15.png){width=147px}

*Illustration 7.1 Wiring Diagram*

<span id="page-51"></span>

Program the frequency converter as in Table 7.2:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>Parameter 4-10 Motor Speed Direction</td><td>[2] Both directions</td></tr>
<tr><td>Parameter 5-10 Terminal 18 Digital Input</td><td>[0] No operation</td></tr>
<tr><td>Parameter 5-11 Terminal 19 Digital Input</td><td>[10] Reversing</td></tr>
<tr><td>Parameter 5-40 Function Relay</td><td>[36/37] Control word bit 11/12</td></tr>
<tr><td>Parameter 8-03 Control Word Timeout Time</td><td>1 s</td></tr>
<tr><td>Parameter 8-04 Control Word Timeout Function</td><td>[2] Stop</td></tr>
<tr><td>Parameter 8-10 Control Word Proﬁle</td><td>[0] FC Proﬁle</td></tr>
<tr><td>Parameter 8-50 Coasting Select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-51 Quick Stop Select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-52 DC Brake Select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-53 Start Select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-54 Reversing Select</td><td>[2] Logic AND</td></tr>
<tr><td>Parameter 8-55 Set-up Select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-56 Preset Reference Select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 9-16 PCD Read Conﬁguration</td><td>[2] Sub index parameter 16-16 Torque [Nm]<br>[3] Sub index parameter 16-60 Digital Input</td></tr>
<tr><td>Parameter 9-18 Node Address</td><td>Set the address</td></tr>
</table>
</div>

**Table 7.2 Parameter Settings**

## 7.2 Example 2: Control Word Telegram using PPO Type

This example shows how the control word telegram relates to the PLC and the frequency converter, using FC control profile.

The PLC sends the control word telegram to the frequency converter. In the example, PPO Type 3 demonstrates the full range of modules. All the values shown are arbitrary and are provided for demonstration purposes only.

Table 7.3 indicates the bits contained within the control word, and how they are presented as process data in PPO type 3 for this example.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="8"><strong>PCV</strong></th><th colspan="12"><strong>PCD</strong></th></tr>
<tr><td></td><td colspan="8"></td><td colspan="2"><strong>1</strong></td><td colspan="2"><strong>2</strong></td><td colspan="2"><strong>3</strong></td><td colspan="2"><strong>4</strong></td><td colspan="2"><strong>5</strong></td><td colspan="2"><strong>6</strong></td></tr>
<tr><td></td><td colspan="2"><strong>PCA</strong></td><td colspan="2"><strong>IND</strong></td><td colspan="4"><strong>PVA</strong></td><td colspan="2"><strong>CTW</strong></td><td colspan="2"><strong>MRV</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>04</td><td>7C</td><td>20</td><td>00</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PQW</td><td colspan="2">256</td><td colspan="2">258</td><td colspan="2">260</td><td colspan="2">262</td><td colspan="2">264</td><td colspan="2">266</td><td colspan="2">268</td><td colspan="2">270</td><td colspan="2">272</td><td colspan="2">274</td></tr>
<tr><td></td><td></td><td></td><td></td><td colspan="5">master slave</td><td colspan="2">CTW</td><td colspan="2">MRV</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Bit number</td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="4"><strong>0</strong></td><td colspan="4"><strong>4</strong></td><td colspan="4"><strong>7</strong></td><td colspan="4"><strong>C</strong></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

**Table 7.3 Example: Control Word Telegram using PPO Type**

<span id="page-52"></span>

Table 7.4 indicates the bit functions and corresponding bit values which are active for this example.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit value=0</strong></th><th><strong>Bit value=1</strong></th><th><strong>Bit value</strong></th><th></th></tr>
<tr><td>00</td><td>Reference value</td><td>External selection lsb</td><td>0</td><td rowspan="4"><strong>C</strong></td></tr>
<tr><td>01</td><td>Reference value</td><td>External selection msb</td><td>0</td></tr>
<tr><td>02</td><td>DC brake</td><td>Ramp</td><td>1</td></tr>
<tr><td>03</td><td>Coasting</td><td>Enable</td><td>1</td></tr>
<tr><td>04</td><td>Quick stop</td><td>Ramp</td><td>1</td><td rowspan="4"><strong>7</strong></td></tr>
<tr><td>05</td><td>Freeze output</td><td>Ramp enable</td><td>1</td></tr>
<tr><td>06</td><td>Ramp stop</td><td>Start</td><td>1</td></tr>
<tr><td>07</td><td>No function</td><td>Reset</td><td>0</td></tr>
<tr><td>08</td><td>No function</td><td>Jog</td><td>0</td><td rowspan="4"><strong>4</strong></td></tr>
<tr><td>09</td><td>Ramp 1</td><td>Ramp 2</td><td>0</td></tr>
<tr><td>10</td><td>Data not valid</td><td>Valid</td><td>1</td></tr>
<tr><td>11</td><td>No function</td><td>Relay 01 active</td><td>0</td></tr>
<tr><td>12</td><td>No function</td><td>Relay 02 active</td><td>0</td><td rowspan="4"><strong>0</strong></td></tr>
<tr><td>13</td><td>Parameter set-up</td><td>Selection lsb</td><td>0</td></tr>
<tr><td>14</td><td>Parameter set-up</td><td>Selection msb</td><td>0</td></tr>
<tr><td>15</td><td>No function</td><td>Reversing</td><td>0</td></tr>
<tr><td colspan="2">Function active</td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Function inactive</td><td></td><td></td><td></td></tr>
</table>
</div>

**Table 7.4 Active Bit Functions for Control Word Telegram using PPO Type**

## 7.3 Example 3: Status Word Telegram using PPO Type

This example shows how the control word telegram relates to the PLC and the frequency converter, using FC control profile.

The PLC sends the control word telegram to the frequency converter. In the example, PPO type 3 demonstrates the full range of modules. All the values shown are arbitrary and are provided for demonstration purposes only.

Table 7.5 indicates the bits contained within the status word, and how they are presented as process data in PPO type 3 for this example.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="8"><strong>PCV</strong></th><th colspan="12"><strong>PCD</strong></th></tr>
<tr><td></td><td colspan="8"></td><td colspan="2"><strong>1</strong></td><td colspan="2"><strong>2</strong></td><td colspan="2"><strong>3</strong></td><td colspan="2"><strong>4</strong></td><td colspan="2"><strong>5</strong></td><td colspan="2"><strong>6</strong></td></tr>
<tr><td></td><td colspan="2"><strong>PCA</strong></td><td colspan="2"><strong>IND</strong></td><td colspan="4"><strong>PVA</strong></td><td colspan="2"><strong>CTW</strong></td><td colspan="2"><strong>MRV</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td><td colspan="2"><strong>PCD</strong></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>0F</td><td>07</td><td>20</td><td>00</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PIW</td><td colspan="2">256</td><td colspan="2">258</td><td colspan="2">260</td><td colspan="2">262</td><td colspan="2">264</td><td colspan="2">266</td><td colspan="2">268</td><td colspan="2">270</td><td colspan="2">272</td><td colspan="2">274</td></tr>
<tr><td></td><td></td><td></td><td></td><td colspan="5">master slave</td><td colspan="2">STW</td><td colspan="2">MAV</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Bit number</td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="4"><strong>0</strong></td><td colspan="4"><strong>4</strong></td><td colspan="4"><strong>7</strong></td><td colspan="4"><strong>C</strong></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

**Table 7.5 Example: Status Word Telegram using PPO Type**

<span id="page-53"></span>

Table 7.6 indicates the bit functions and the corresponding bit values which are active for this example.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit value=0</strong></th><th><strong>Bit value=1</strong></th><th><strong>Bit value</strong></th><th></th></tr>
<tr><td>00</td><td>Control not ready</td><td>Control ready</td><td>1</td><td rowspan="4"><strong>7</strong></td></tr>
<tr><td>01</td><td>Drive not ready</td><td>Drive ready</td><td>1</td></tr>
<tr><td>02</td><td>Coasting</td><td>Enable</td><td>1</td></tr>
<tr><td>03</td><td>No error</td><td>Trip</td><td>0</td></tr>
<tr><td>04</td><td>No error</td><td>Error (no trip)</td><td>0</td><td rowspan="4"><strong>0</strong></td></tr>
<tr><td>05</td><td>Reserved</td><td>–</td><td>0</td></tr>
<tr><td>06</td><td>No error</td><td>Trip lock</td><td>0</td></tr>
<tr><td>07</td><td>No warning</td><td>Warning</td><td>0</td></tr>
<tr><td>08</td><td>Speed reference</td><td>Speed = reference</td><td>1</td><td rowspan="4"><strong>F</strong></td></tr>
<tr><td>09</td><td>Local operation</td><td>Bus control</td><td>1</td></tr>
<tr><td>10</td><td>Outside frequency range</td><td>Within frequency range</td><td>1</td></tr>
<tr><td>11</td><td>No operation</td><td>In operation</td><td>1</td></tr>
<tr><td>12</td><td>Drive OK</td><td>Stopped, auto start</td><td>0</td><td rowspan="4"><strong>0</strong></td></tr>
<tr><td>13</td><td>Voltage OK</td><td>Voltage exceeded</td><td>0</td></tr>
<tr><td>14</td><td>Torque OK</td><td>Torque exceeded</td><td>0</td></tr>
<tr><td>15</td><td>Timers OK</td><td>Timers exceeded</td><td>0</td></tr>
<tr><td colspan="2">Function active</td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Function inactive</td><td></td><td></td><td></td></tr>
</table>
</div>

**Table 7.6 Active Bit Functions for Status Word Telegram using PPO Type**

## 7.4 Example 4: PLC Programming

In this example, PPO type 6 is placed in the input/output address, see Illustration 7.2 and Table 7.7.

![](_img/p0053-08.png){width=632px}

**Illustration 7.2 FC 302 and PPO Type 6 PCD**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Input address</strong></th><th><strong>256–257</strong></th><th><strong>258–259</strong></th><th><strong>260–261</strong></th><th><strong>262–263</strong></th><th></th><th><strong>Output address</strong></th><th><strong>256–257</strong></th><th><strong>258–259</strong></th><th><strong>260–261</strong></th><th><strong>262–263</strong></th></tr>
<tr><td>Set-up</td><td>Status word</td><td>MAV</td><td>Motor torque</td><td>Digital input</td><td></td><td>Set-up</td><td>Control word</td><td>Reference</td><td>Not used</td><td>Not used</td></tr>
</table>
</div>

**Table 7.7 Input/Output Address Set-up**

<span id="page-54"></span>

This network sends a start command (047C hex) and a reference (2000 hex) of 50% to the frequency converter.

![](_img/p0054-04.png){width=307px}

This network activates relay 02.

130BA110.10 **Illustration 7.7 Network Activates Relay 02**

**Illustration 7.3 Network Sends a Start Command and a Reference of 50% to the Frequency Converter.**

This network reads the motor torque from the frequency converter. A new reference is sent to the frequency converter because the motor torque (86.0%) is higher than the compared value.

![](_img/p0054-09.png){width=307px}

**Illustration 7.4 Network Reads the Motor Torque from the Frequency Converter**

This network reads the status on the digital inputs from the frequency converter. If digital input 18 is On, it stops the frequency converter.

![](_img/p0054-12.png){width=307px}

**Illustration 7.5 Network Reads the Status on the Digital Inputs from the Frequency Converter**

This network reverses the motor when digital input 19 is ON, because parameter 8-54 Reversing Select is programmed to Logic AND.

![](_img/p0054-15.png){width=307px}

**Illustration 7.6 Network Reverses the Motor When Digital Input 19 is ON**

<span id="page-55"></span>
