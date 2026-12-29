# 8.1 Status Messages

## 8.1.1 Warnings and Alarms

A warning or an alarm is signaled by the relevant indicator light on the front of the drive and indicated by a code on the display.

A warning remains active until its cause is no longer present. Under certain circumstances, operation of the motor may still be continued. Warning messages may be critical, but are not necessarily so.

In the event of an alarm, the drive trips. Reset the alarm to resume operation once the cause has been rectified.

3 ways to reset:

- Press [ _Reset_ ].

- Via a digital input with the reset function.

- Via serial communication/optional fieldbus.

NOTE: After a manual reset pressing [ _Reset_ ], press [ _Auto On_ ] to restart the motor.

If an alarm cannot be reset, the reason may be that its cause has not been rectified, or the alarm is trip locked.

Alarms that are trip locked offer extra protection, meaning that the mains supply must be switched off before the alarm can be reset. After being switched back on, the drive is no longer blocked and can be reset once the cause has been rectified.

Alarms that are not trip locked can also be reset using the automatic reset function in parameter 14-20 Reset Mode (Warning: Automatic wake up is possible.)

If a warning or alarm is marked against a code in the alarm/warning code list, this means that either a warning occurs before an alarm, or it is possible to specify whether a warning or an alarm should be shown for a given fault.

This is possible, for instance, in parameter 1-90 Motor Thermal Protection. After an alarm or trip, the motor carries on coasting, and the

alarm and warning flash. Once the problem has been rectified, only the alarm continues flashing until the drive is reset.

NOTE: No missing motor phase detection (numbers 30-32) and no stall detection are active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

## 8.1.2 Warning/Alarm Code List

NOTE: If more selections are marked as default, it indicates that the warning changes to an alarm after a certain time.

- X = Default

- (X) = Possible selection

- – = Not relevant

<span id="page-807"></span>

**Table 93: Alarm/Warning Code List**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>1</td><td>10V low</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-90.0 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>2</td><td>Live zero error</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 6-01 Live<br>Zero Timeout Function, Parameter 6-02 Emergency Mode Live Zero Timeout Function</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>3</td><td>No motor</td><td>(X)</td><td>–</td><td>–</td><td>Parameter 1-80 Function at Stop and parameter 4-58 Missing Motor Phase when set to [5] Motor check.</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>4</td><td>Mains ph. loss</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 14-12 Response to Mains Imbalance</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>X</td></tr>
<tr><td>5</td><td>DC voltage high</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>6</td><td>DC voltage low</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>7</td><td>DC overvolt</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Trip+ Reset</td><td>Trip</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>8</td><td>DC undervolt</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Trip+ Reset</td><td>Trip</td><td>Warning/Trip</td><td>–</td></tr>
</table>
</div>

<span id="page-808"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td rowspan="2">9</td><td rowspan="2">Inverter overld.</td><td>X</td><td>X</td><td>–</td><td>Alternatively, parameter 14-61 Function at Inverter Overload can be set to [0] De-rate</td><td rowspan="2">Ignored</td><td rowspan="2">Ignored</td><td rowspan="2">Warning/Trip</td><td rowspan="2">X</td></tr>
<tr><td>X</td><td>–</td><td>–</td><td>Alternatively, parameter 14-90 Fault Settings can be set to [0] Off</td></tr>
<tr><td>10</td><td>Motor ETR over</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 1-90 Motor Thermal Protection</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>11</td><td>Motor th over</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 1-90 Motor Thermal Protection</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>12</td><td>Torque limit</td><td>X</td><td>X</td><td>–</td><td>Parameter 14-90.6 Fault level and parameter 14-25 Trip Delay at Torque Limit</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>13</td><td>Overcurrent</td><td>X</td><td>X</td><td>X</td><td>–</td><td>Trip+Reset</td><td>Trip</td><td>Trip lock</td><td>–</td></tr>
<tr><td>14</td><td>Ground fault</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90.4 Fault Level</td><td>Trip+Reset</td><td>Trip</td><td>Trip</td><td>–</td></tr>
<tr><td>15</td><td>Incomp. HW</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>16</td><td>Short circuit</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90.8 Fault Level default is Trip Lock</td><td>Trip+Reset</td><td>Trip</td><td>Trip lock</td><td>–</td></tr>
<tr><td>17</td><td>Ctrl. word TO</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 8-04 Control Word Timeout Function, default [0] Off</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
</table>
</div>

<span id="page-809"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>20</td><td>Temp. input error</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>21</td><td>Param error</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>22</td><td>Hoist mech. brake</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter group 2-2* Mechanical Brake</td><td></td><td></td><td></td><td></td></tr>
<tr><td>23</td><td>Internal fans</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-53 Fan Monitor</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>24</td><td>External fans</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-53 Fan Monitor</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>25</td><td>Brake resistor</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td></td><td>–</td></tr>
<tr><td>26</td><td>Brake over-load</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 2-13 Brake Power Monitoring, default [0] Off</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>27</td><td>Brake IGBT</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>28</td><td>Brake check</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 2-15 Brake Check</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip lock)</td><td>–</td></tr>
<tr><td>29</td><td>Power mod-ule temp</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90.9 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td rowspan="2">30</td><td rowspan="2">U phase loss</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Alternatively, parameter 4-58 Missing Motor Phase Function can be set to [0] Disable.</td><td rowspan="2">Ignored</td><td rowspan="2">Ignored</td><td rowspan="2">Trip lock</td><td rowspan="2">–</td></tr>
<tr><td>–</td><td>–</td><td>X</td><td>Parameter 14-90.16 Fault Level</td></tr>
</table>
</div>

<span id="page-810"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td rowspan="2">31</td><td rowspan="2">V phase loss</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Alternatively, parameter 4-58 Missing Motor Phase Function can be set to [0] Disable.</td><td rowspan="2">Ignored</td><td rowspan="2">Ignored</td><td rowspan="2">Trip lock</td><td rowspan="2">–</td></tr>
<tr><td>–</td><td>–</td><td>X</td><td>Parameter 14-90.16 Fault Level</td></tr>
<tr><td rowspan="2">32</td><td rowspan="2">W phase loss</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Alternatively, parameter 4-58 Missing Motor Phase Function can be set to [0] Disable.</td><td rowspan="2">Ignored</td><td rowspan="2">Ignored</td><td rowspan="2">Trip lock</td><td rowspan="2">–</td></tr>
<tr><td>–</td><td>–</td><td>X</td><td>Parameter 14-90.16 Fault Level</td></tr>
<tr><td>33</td><td>Inrush fault</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>34</td><td>Fieldbus fault</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-90.27 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>35</td><td>Option fault</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>36</td><td>Mains failure</td><td>X</td><td>X</td><td>–</td><td>Parameter 14-10 Mains Failure, default [0] Off</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>37</td><td>Phase imbal-ance</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>38</td><td>Internal fault</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>X</td></tr>
<tr><td>39</td><td>Heat sink sen-sor</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>40</td><td>Overload T27</td><td>(X)</td><td>–</td><td>–</td><td>Parameter 5-00 Digital I/O Mode, parameter 5-01 Terminal 27 Mode</td><td>Ignored</td><td>Ignored</td><td>(Warning)</td><td>–</td></tr>
</table>
</div>

<span id="page-811"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>41</td><td>Overload T29</td><td>(X)</td><td>–</td><td>–</td><td>Parameter 5-00 Digital I/O Mode, parameter 5-02 Terminal 29 Mode</td><td>Ignored</td><td>Ignored</td><td>(Warning)</td><td>–</td></tr>
<tr><td>42</td><td>Ovrld X30/6-7</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>43</td><td>Ext. supply (option)</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>45</td><td>Ground fault 2</td><td>–</td><td>X<sup>(1)(1)</sup></td><td>X</td><td>Parameter 14-90.5 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>46</td><td>Pwr. card sup-ply</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>47</td><td>24 V supply low</td><td>X</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Set-tings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>48</td><td>1.2 V supply low</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>49</td><td>Speed limit</td><td>–</td><td>X</td><td>–</td><td>Parameter 1-86 Trip Low Speed [RPM]</td><td>Ignored</td><td>Ignored</td><td>Warning/(Trip)</td><td>–</td></tr>
<tr><td>50</td><td>AMA calibra-tion</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>51</td><td>AMA Unom,Inom</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>52</td><td>AMA low Inom</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>53</td><td>AMA big mo-tor</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>54</td><td>AMA small mot</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>55</td><td>AMA par. range</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>56</td><td>AMA interrupt</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>57</td><td>AMA timeout</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>58</td><td>AMA internal</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
</table>
</div>

<span id="page-812"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>59</td><td>Current limit</td><td>X</td><td>X</td><td>–</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>60</td><td>External inter-lock</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>61</td><td>Feedback er-ror</td><td>(X)</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>––</td></tr>
<tr><td>62</td><td>Output freq. lim.</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>63</td><td>Mech. brake low</td><td>–</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>64</td><td>Voltage limit</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>65</td><td>Ctrl. card temp</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90.11 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>66</td><td>Low temp.</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>67</td><td>Option change</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>68</td><td>Safe stop</td><td>(X)</td><td>(X)<sup>(1)</sup></td><td>–</td><td>Parameter 5-19 Terminal 37 Safe Stop</td><td>Trip</td><td>Trip</td><td>Trip</td><td>–</td></tr>
<tr><td>69</td><td>Pwr. card temp</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>70</td><td>Illegal FC con-fig</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>71</td><td>PTC 1 safe stop</td><td>X</td><td>X<sup>(1)</sup></td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>72</td><td>Dangerous failure</td><td>–</td><td>–</td><td>X<sup>(1)</sup></td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>73</td><td>Safe stop auto restart</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 5-19 Terminal 37 Safe Stop</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>74</td><td>PTC thermis-tor</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-813"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>75</td><td>Illegal profile sel.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>76</td><td>Power unit setup</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>77</td><td>Reduced power mode</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-59 Actual Number of Inverter Units</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>78</td><td>Tracking error</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 4-34 Tracking Error Function</td><td></td><td></td><td></td><td></td></tr>
<tr><td>79</td><td>Illegal PS con-fig</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>80</td><td>Drive initial-ized</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>81</td><td>CSIV corrupt</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>82</td><td>CSIV parame-ter error</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>83</td><td>Illegal option combi.</td><td>–</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>84</td><td>Safety opt. re-placed</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>85</td><td>Dang fail PB</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>86</td><td>Dang fail DI</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>88</td><td>Option detec-tion</td><td>–</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>89</td><td>Mechanical brake sliding</td><td>X</td><td>–</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>90</td><td>Feedback mon.</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 17-61 Feedback Signal Monitoring</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>91</td><td>AI54 set wrong</td><td>–</td><td>–</td><td>X</td><td>S202</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>98</td><td>Clock fault</td><td>(X)</td><td>(X)</td><td>(X)</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>99</td><td>Locked rotor</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
</table>
</div>

<span id="page-814"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>101</td><td>Speed moni-tor</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>–</td><td></td></tr>
<tr><td>102</td><td>Too many CAN objects</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>103</td><td>Illegal axis num.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>104</td><td>Mixing fans</td><td>X</td><td>X</td><td>–</td><td>Parameter 14-53 Fan Monitor</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>105</td><td>Error not reset</td><td></td><td></td><td></td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>106</td><td>HOME not done</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>107</td><td>Home vel zero</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>108</td><td>Position error</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>109</td><td>Index not found</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>110</td><td>Unknown cmd.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>111</td><td>SW end limit</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>112</td><td>Unknown par.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>113</td><td>FC not en-abled</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>114</td><td>Too many loops</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>115</td><td>Par. save failed</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>116</td><td>Par. memory</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>117</td><td>Progr. mem-ory</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>118</td><td>Reset by CPU</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>119</td><td>User aborg</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>121</td><td>No more SDO channels</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>122</td><td>Mot. rotat. un-exp.</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>123</td><td>Check motor model</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-815"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>124</td><td>User alert</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter group 13-9* User Defined Alerts</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>125</td><td>HW end limit</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>128</td><td>Enc. inc/abs res.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>129</td><td>I2C comm. failure</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>144</td><td>Inrush supply</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>145</td><td>Ext. SCR dis-able</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>146</td><td>Mains voltage</td><td>X</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>147</td><td>Mains fre-quency</td><td>X</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>148</td><td>System temp</td><td>X</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>149</td><td>Too many in-ter.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>150</td><td>No ext. 24V</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>151</td><td>GOSUB&gt;limit</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>152</td><td>Return @ limit</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>154</td><td>D.out over-load</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>155</td><td>LINK failed</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>156</td><td>Illegal double arg.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>157</td><td>Power limit mot.</td><td>–</td><td>X</td><td>–</td><td>Parameter 4-80 Power Limit Func. Motor Mode, parameter 4-82 Power Limit Motor Mode</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-816"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>158</td><td>Power limit gen.</td><td>–</td><td>X</td><td>–</td><td>Parameter 4-81 Power Limit Func. Generator Mode, parameter 4-83 Power Limit Generator Mode</td><td></td><td></td><td></td><td></td></tr>
<tr><td>160</td><td>Internal Intr. error</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>161</td><td>Feedback not ready</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>162</td><td>Memory error</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>163</td><td>ATEX ETR cur.lim.warnin g</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>164</td><td>ATEX ETR cur.lim.alarm</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>165</td><td>ATEX ETR freq.lim.warni ng</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>166</td><td>ATEX ETR freq.lim.alarm</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>170</td><td>Array size (DIM)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>171</td><td>Array too small</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>175</td><td>Out of array mem.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>176</td><td>Wrong array size</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>179</td><td>WAITNDX TO.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>180</td><td>API error</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>181</td><td>OEM error</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>182</td><td>WD error [No]</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>184</td><td>ONTIME &gt; limit</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

![](../_img/p0816-03.png){width=701px}

<span id="page-817"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>187</td><td>Out of mem-ory</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>188</td><td>CAN guarding error</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>189</td><td>CAN send-re-ceive error</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>190</td><td>Memory locked</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>191</td><td>Ill. cam array</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>192</td><td>Encoder error</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>193</td><td>Stack over-flow</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>194</td><td>Out of dyn. mem</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>195</td><td>Too many test indices</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>196</td><td>Code too old</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>198</td><td>Limit sw. vio-lation</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>199</td><td>MCO app. er-ror</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>200</td><td>Emergency mode</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>201</td><td>Emerg. m was active</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>202</td><td>Emerg. m lim-its exceeded</td><td>X</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>209</td><td>Standby en-coder failed</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>210</td><td>Position track-ing</td><td>X</td><td>X</td><td>–</td><td>Parameter 4-70 Position Error Function, parameter 4-71 Maximum Position Error, parameter 4-72 Position Error Timeout</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-818"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>211</td><td>Position limit</td><td>X</td><td>X</td><td>–</td><td>Parameter 3-06 Minimum Position, parameter 3-07 Maximum Position, parameter 4-73 Position Limit Function</td><td></td><td></td><td></td><td></td></tr>
<tr><td>212</td><td>Homing not done</td><td>–</td><td>X</td><td>–</td><td>Parameter 17-80 Homing Function</td><td></td><td></td><td></td><td></td></tr>
<tr><td>213</td><td>Homing time-out</td><td>–</td><td>X</td><td>–</td><td>Parameter 17-85 Homing Timeout</td><td></td><td></td><td></td><td></td></tr>
<tr><td>214</td><td>No sensor in-put</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>215</td><td>Start fwd/rev</td><td>X</td><td>X</td><td>–</td><td>Parameter 4-74 Start Fwd/Rev Function</td><td></td><td></td><td></td><td></td></tr>
<tr><td>216</td><td>Touch time-out</td><td>–</td><td>X</td><td>–</td><td>Parameter 4-75 Touch Timeout</td><td></td><td></td><td></td><td></td></tr>
<tr><td>217</td><td>Protection mode</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>218</td><td>Stall limit</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>220</td><td>Overload trip</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>221</td><td>Bypass inter-lock</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>222</td><td>M2 open failed</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>223</td><td>M2 close failed</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>224</td><td>M3 open failed</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>225</td><td>Overload X59/3-6</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>226</td><td>M3 close failed</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

![](../_img/p0818-03.png){width=701px}

<span id="page-819"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>227</td><td>Bypass com error</td><td></td><td></td><td></td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>228</td><td>APU low volt-age</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>229</td><td>Motor dis-conn.</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>230</td><td>Read failed</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>231</td><td>Read com-plete</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>232</td><td>Reading...</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>239</td><td>SAS file in-valid</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>240</td><td>Write failed</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>241</td><td>Write com-plete</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>242</td><td>Writeing...</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>243</td><td>Brake IGBT</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 2-13 Brake Power Monitoring, default [0] Off</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>244</td><td>Heat sink temp</td><td>–</td><td>–</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>245</td><td>Heat sink sen-sor</td><td>–</td><td>–</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>246</td><td>Pwr. card sup-ply</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>247</td><td>Pwr. card temp</td><td>–</td><td>–</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>248</td><td>Illegal PS con-fig</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>249</td><td>Rect. low temp.</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>––</td></tr>
<tr><td>250</td><td>New spare part</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
</table>
</div>

![](../_img/p0819-03.png){width=720px}

<span id="page-820"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>251</td><td>New type code</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>252</td><td>Safe option failure</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>253</td><td>X49/9 over-load</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>254</td><td>X49/11 over-load</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>255</td><td>X49/7 over-load</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>260</td><td>AMA com-plete</td><td>–</td><td>X</td><td>–</td><td>Parameter 1-29 AMA config-ured via field-bus and started via fieldbus control word.</td><td>Ignored</td><td>Ignored</td><td>–</td><td>–</td></tr>
<tr><td>273</td><td>BTM error</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>280</td><td>Emcy m ser-vice warning</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>281</td><td>Emcy OPR un-expected</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>290</td><td>Connection to one master is lost</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>300</td><td>Mains cont. fault</td><td>–</td><td>–</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>301</td><td>SC cont. fault</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>329</td><td>Torque threshold</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>421</td><td>FPC temp</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>423</td><td>FPC updating</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>424</td><td>FPC update success</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>425</td><td>FPC update failure</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>426</td><td>FPC config</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>427</td><td>FPC supply</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-821"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>432</td><td>Inrush mode error</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>500<sup>(2), (3)</sup></td><td>Stator S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.0 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>501</td><td>Load S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.1 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>502</td><td>Sensor 1 S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.2 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>503</td><td>Sensor 2 S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.3 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>504</td><td>Sensor 3 S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.4 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>505</td><td>Sensor 4 S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.5 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>506</td><td>Load low S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.1 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>507</td><td>Cavitation</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 45-00.6 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>510</td><td>Stator</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.0 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>511</td><td>Load</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.1 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>512</td><td>Sensor 1</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.2 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>513</td><td>Sensor 2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.3 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
</table>
</div>

<span id="page-822"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>514</td><td>Sensor 3</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.4 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>515</td><td>Sensor 4</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.5 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>516</td><td>Load low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.1 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>517</td><td>Cavitation</td><td>–</td><td>X</td><td>–</td><td>Parame-<br>ter 45-00.6 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>520</td><td>Stator thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>521</td><td>Load thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>522</td><td>Sensor 1 thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>523</td><td>Sensor 2 thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>524</td><td>Sensor 3 thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>525</td><td>Sensor 4 thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>527</td><td>Cavitation thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 45-00.6 Function</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>531</td><td>SineWave-Filter S2</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 49-00 Autonomous Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>541</td><td>SineWave-Filter</td><td>–</td><td>(X)</td><td>–</td><td>Parame-<br>ter 49-00 Autonomous Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>549</td><td>SWF out-ofrange mea-surement</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 49-00 Autonomous Function</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-823"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>#</strong></th><th rowspan="2"><strong>Description</strong></th><th rowspan="2"><strong>Warning</strong></th><th rowspan="2"><strong>Alarm/trip</strong></th><th rowspan="2"><strong>Alarm/trip lock</strong></th><th rowspan="2"><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm han-</strong><br><strong>dling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th rowspan="2"><strong>Warranty-affecting alarms in emergency mode</strong></th></tr>
<tr><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>550</td><td>Sensor 1 low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.2 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>551</td><td>Sensor 2 low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.3 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>552</td><td>Sensor 3 low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.4 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>553</td><td>Sensor 4 low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.5 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>600</td><td>Thread timing</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

_1) Cannot be auto reset via parameter_ 14-20 Reset Mode _._

_2) All warnings and alarms from 500–525 require a CBM license._

_3) All CBM warnings and alarms have warning and alarm/trip, where warning is default if the CBM license is installed and monitoring is enabled._

A trip is the action following an alarm. The trip coasts the motor and is reset by pressing [ _Reset_ ] or by a digital input (parameter group 5-1* Digital Inputs). The original event that caused an alarm cannot damage the drive or cause dangerous conditions.

A trip lock is an action when an alarm occurs, which could damage the drive or connected parts. A trip lock situation can only be reset by cycling power.

## 8.1.3 Indicator Light

**Table 94: Indicator Light**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Warning</td><td>Yellow</td></tr>
<tr><td>Alarm</td><td>Flashing red</td></tr>
<tr><td>Trip locked</td><td>Yellow and red</td></tr>
</table>
</div>

## 8.1.4 Alarm Word, Warning Word, and Extended Status Word

**Table 95: Description of Alarm Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Dec</strong></th><th><strong>Alarm word</strong></th><th><strong>Alarm word 2</strong></th><th><strong>Alarm word 3</strong></th></tr>
<tr><td><strong>Parameter</strong> 16-90 Alarm Word</td><td><strong>Parameter</strong> 16-91 Alarm Word 2</td><td><strong>Parameter</strong> 16-97 Alarm Word 3</td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Brake check (A28)</td><td>Servicetrip, read/ write</td><td>Temp. input error</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>Pwr.card temp (A69)</td><td>Servicetrip, (reserved)</td><td>Memory module fault</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Ground fault (A14)</td><td>Servicetrip, typecode/spare part</td><td>Internal fan error</td></tr>
</table>
</div>

![](../_img/p0823-14.png){width=720px}

<span id="page-824"></span>

**Table 95: Description of Alarm Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Dec</strong></th><th><strong>Alarm word</strong></th><th><strong>Alarm word 2</strong></th><th><strong>Alarm word 3</strong></th></tr>
<tr><td><strong>Parameter</strong> 16-90 Alarm Word</td><td><strong>Parameter</strong> 16-91 Alarm Word 2</td><td><strong>Parameter</strong> 16-97 Alarm Word 3</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Ctrl.card temp (A65)</td><td>Servicetrip, (reserved)</td><td>Sync. fault</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Ctrl. word TO (A17)</td><td>Servicetrip, (reserved)</td><td>OPM fault</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Overcurrent (A13)</td><td>Reserved</td><td>–</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Torque limit (A12)</td><td>Reserved</td><td>Profibus converter in-valid</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Motor th over (A11)</td><td>Reserved</td><td>–</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Motor ETR over (A10)</td><td>Reserved</td><td>–</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Inverter overld. (A9)</td><td>Discharge high</td><td>–</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>DC undervolt (A8)</td><td>Start failed</td><td>–</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>DC overvolt (A7)</td><td>Speed limit</td><td>–</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Short circuit (A16)</td><td>External interlock</td><td>–</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Inrush fault (A33)</td><td>Illegal option combi.</td><td>–</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Mains ph. loss (A4)</td><td>No safety option</td><td>–</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>AMA not OK</td><td>Reserved</td><td>–</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Live zero error (A2)</td><td>Reserved</td><td>–</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Internal fault (A38)</td><td>KTY error</td><td>–</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Brake overload (A26)</td><td>Fans error</td><td>–</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>U phase loss (A30)</td><td>ECB error</td><td>–</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>V phase loss (A31)</td><td>Hoist mechanical brake (A22)</td><td>–</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>W phase loss (A32)</td><td>Reserved</td><td>–</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Fieldbus fault (A34)</td><td>Reserved</td><td>–</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>24 V supply low (A47)</td><td>Reserved</td><td>–</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Mains failure (A36)</td><td>Reserved</td><td>–</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>1.8 V supply low (A48)</td><td>Current limit (A59)</td><td>Emergency mode</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Brake resistor (A25)</td><td>Motor rotating unex-pectedly (A122)</td><td>Sensor 4</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Brake IGBT (A27)</td><td>Reserved</td><td>Sensor 3</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Option change (A67)</td><td>Reserved</td><td>Sensor 2</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Drive initialized (A80)</td><td>Encoder loss (A90)</td><td>Sensor 1</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Safe stop (A68)</td><td>PTC thermistor (A74)</td><td>Load</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Mech. brake low (A63)</td><td>Dangerous failure (A72)</td><td>Stator</td></tr>
</table>
</div>

<span id="page-825"></span>

**Table 96: Description of Warning Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Dec</strong></th><th><strong>Warning word</strong></th><th><strong>Warning word 2</strong></th><th><strong>Warning word 3</strong></th></tr>
<tr><td><strong>Parameter</strong> 16-92 Warning Word</td><td><strong>Parameter</strong> 16-93 Warning Word 2</td><td><strong>Parameter</strong> 16-98 Warning Word 3</td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Brake check (W28)</td><td>Start delayed</td><td>Temp. input error</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>Pwr.card temp (A69)</td><td>Stop delayed</td><td>–</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Earth fault (W14)</td><td>Reserved</td><td>Internal fan warning</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Ctrl.card temp (W65)</td><td>Reserved</td><td>–</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Ctrl. word TO (W17)</td><td>–</td><td>–</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Overcurrent (W13)</td><td>Reserved</td><td>Test MOC function</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Torque limit (W12)</td><td>Reserved</td><td>Profibus converter time warning</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Motor th over (W11)</td><td>Reserved</td><td>EmcymodeActive</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Motor ETR over (W10)</td><td>Reserved</td><td>EmcymodeHasBeenAc-tive</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Inverter Overld (W9)</td><td>Discharge high</td><td>EmcymodeLimits active</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>DC under volt (W8)</td><td>Multi-motor underload</td><td>EmcymodeSer-viceRequest due to limits</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>DC over volt (W7)</td><td>Multi-motor overload</td><td>EmcymodeNotRedyTo-Operate</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>DC voltage low (W6)</td><td>Compressor interlock</td><td>CBM Reserved</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>DC voltage high (W5)</td><td>Mechanical brake sliding</td><td>CBM Reserved</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Mains ph. loss (W4)</td><td>Safe option warning</td><td>CBM Reserved</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>No motor (W3)</td><td>Auto DC braking</td><td>CBM Reserved</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Live zero error (W2)</td><td>–</td><td>CBM Reserved</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>10 V low (W1)</td><td>KTY warn</td><td>CBM Reserved</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Brake overload (W26)</td><td>Fans warn</td><td>Load low S2</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>Brake resistor (W25)</td><td>ECB warn</td><td>Load low</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>Brake IGBT (W27)</td><td>Hoist mechanical brake (W22)</td><td>Sensor 4 S2</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>Speed limit (W49)</td><td>Reserved</td><td>Sensor 4</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Fieldbus fault (W34)</td><td>Reserved</td><td>Sensor 3 S2</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>24 V supply low (W47)</td><td>Reserved</td><td>Sensor 3</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Mains failure (W36)</td><td>Reserved</td><td>Sensor 2 S2</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Current limit (W59)</td><td>Power Limit Motor</td><td>Sensor 2</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Low temp (W66)</td><td>Power Limit Generator</td><td>Sensor 1 S2</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Voltage limit (W64)</td><td>Reserved</td><td>Sensor 1</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Encoder loss (W90)</td><td>Reserved</td><td>Load S2</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Output freq. lim. (W62)</td><td>BackEMF too high</td><td>Load</td></tr>
</table>
</div>

![](../_img/p0825-03.png){width=720px}

<span id="page-826"></span>

**Table 96: Description of Warning Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Dec</strong></th><th><strong>Warning word</strong></th><th><strong>Warning word 2</strong></th><th><strong>Warning word 3</strong></th></tr>
<tr><td><strong>Parameter</strong> 16-92 Warning Word</td><td><strong>Parameter</strong> 16-93 Warning Word 2</td><td><strong>Parameter</strong> 16-98 Warning Word 3</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Safe stop (W68)</td><td>PTC thermistor (W74)</td><td>Stator S2</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Extended status word</td><td>–</td><td>Stator</td></tr>
</table>
</div>

**Table 97: Description of Extended Status Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Dec</strong></th><th><strong>Ext. status word</strong></th><th><strong>Ext. status word 2</strong></th><th><strong>Ext. status word 3</strong></th></tr>
<tr><td><strong>Parameter</strong> 16-94 Ext. Status Word</td><td><strong>Parameter</strong> 16-95 Ext. Status Word 2</td><td><strong>Parameter</strong> 16-99 Ext. Status Word 3</td></tr>
<tr><td colspan="6"><strong>Extended Status Word</strong></td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Ramping</td><td>Off</td><td>High pressure stop</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>AMA running</td><td>Hand/auto</td><td>Low pressure stop</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Start CW/CCW start_possible is active, when the DI selections [12] OR [13] are active and the requested direc-tion matches the refer-ence sign</td><td>PROFIBUS OFF1 active</td><td>Defrost</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Slow down<br>slow down command ac-tive, for example via CTW bit 11 or DI</td><td>PROFIBUS OFF2 active</td><td>Pre/post lube</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Catch up<br>catch up command ac-tive, for example via CTW bit 12 or DI</td><td>PROFIBUS OFF3 active</td><td>User-defined alerts</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Feedback high<br>feedback &gt;parameter 4-57 Warning Feedback High</td><td>Relay 123 active</td><td>–</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Feedback<br>low feedback &lt;para-meter 4-56 Warning Feedback Low</td><td>Start prevented</td><td>–</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Output current high current &gt;parameter 4-51 Warning Current High</td><td>Control ready</td><td>–</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Output current low current &lt;parameter 4-50 Warning Current Low</td><td>Drive ready</td><td>–</td></tr>
</table>
</div>

<span id="page-827"></span>

**Table 97: Description of Extended Status Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Dec</strong></th><th><strong>Ext. status word</strong></th><th><strong>Ext. status word 2</strong></th><th><strong>Ext. status word 3</strong></th></tr>
<tr><td><strong>Parameter</strong> 16-94 Ext. Status Word</td><td><strong>Parameter</strong> 16-95 Ext. Status Word 2</td><td><strong>Parameter</strong> 16-99 Ext. Status Word 3</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Output freq high<br>speed &gt;parameter 4-53 Warning Speed High</td><td>Quick stop</td><td>–</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>Output freq low<br>speed &lt;parameter 4-52 Warning Speed Low</td><td>DC brake</td><td>–</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>Brake check OK<br>Brake test NOT OK</td><td>Stop</td><td>–</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Braking max. BrakePower &gt; parameter 2-12 Brake Power Limit [kW]</td><td>Standby</td><td>–</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Braking</td><td>Freeze output request</td><td>–</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Out of speed range</td><td>Freeze output</td><td>–</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>OVC active</td><td>Jog request</td><td>–</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>AC brake</td><td>Jog</td><td>–</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Password timelock number of allowed pass-word trials exceeded -timelock active</td><td>Start request</td><td>–</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Password protection 0-61 = ALL_NO_ACCESS OR<br>BUS_NO_ACCESS OR BUS_READONLY</td><td>Start</td><td>–</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>Reference high reference &gt;parameter 4-55 Warning Reference High</td><td>Start applied</td><td>–</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>Reference low<br>Reference &lt;parameter 4-54 Warning Reference Low</td><td>Start delay</td><td>–</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>Local reference Reference site = REMOTE -&gt; auto on pressed &amp; ac-tive</td><td>Sleep</td><td>–</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Protection mode</td><td>Sleep boost</td><td>–</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>Unused</td><td>Running/pipe filling</td><td>–</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Unused</td><td>Drive bypass</td><td>–</td></tr>
</table>
</div>

<span id="page-828"></span>

**Table 97: Description of Extended Status Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Dec</strong></th><th><strong>Ext. status word</strong></th><th><strong>Ext. status word 2</strong></th><th><strong>Ext. status word 3</strong></th></tr>
<tr><td><strong>Parameter</strong> 16-94 Ext. Status Word</td><td><strong>Parameter</strong> 16-95 Ext. Status Word 2</td><td><strong>Parameter</strong> 16-99 Ext. Status Word 3</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Unused</td><td>Emergency mode</td><td>–</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Unused</td><td>Extended interlock</td><td>–</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Unused</td><td>Emergency m limit ex-ceeded</td><td>–</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Unused</td><td>FlyStart active</td><td>–</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Unused</td><td>–</td><td>–</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Unused</td><td>–</td><td>–</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Protection mode</td><td>No function</td><td>–</td></tr>
</table>
</div>

The alarm words, warning words and extended status words can be read out via a serial bus or optional fieldbus for diagnostics. See also parameter 16-94 Ext. Status Word.
