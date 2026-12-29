# 6.1 Status Messages

## 6.1.1 Warnings and Alarms

A warning or an alarm is signaled by the relevant indicator light on the front of the drive and indicated by a code on the display.

A warning remains active until its cause is no longer present. Under certain circumstances, operation of the motor may still be continued. Warning messages may be critical, but are not necessarily so.

In the event of an alarm, the drive trips. Reset the alarm to resume operation once the cause has been rectified.

3 ways to reset:

- Press [ _Reset_ ].

- Via a digital input with the reset function.

- Via serial communication/optional fieldbus.

**NOTE:** After a manual reset pressing [ _Reset_ ], press [ _Auto On_ ] to restart the motor.

If an alarm cannot be reset, the reason may be that its cause has not been rectified, or the alarm is trip locked.

Alarms that are trip locked offer extra protection, meaning that the mains supply must be switched off before the alarm can be reset. After being switched back on, the drive is no longer blocked and can be reset once the cause has been rectified.

Alarms that are not trip locked can also be reset using the automatic reset function in parameter 14-20 Reset Mode (Warning: Automatic wake up is possible.)

If a warning or alarm is marked against a code in the alarm/warning code list, this means that either a warning occurs before an alarm, or it is possible to specify whether a warning or an alarm should be shown for a given fault.

This is possible, for instance, in parameter 1-90 Motor Thermal Protection. After an alarm or trip, the motor carries on coasting, and the alarm and warning flash. Once the problem has been rectified, only the alarm continues flashing until the drive is reset.

**NOTE:** No missing motor phase detection (numbers 30-32) and no stall detection are active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

## 6.1.2 Alarm/Warning Code List

**NOTE:** If more selections are marked as default, it indicates that the warning changes to an alarm after a certain time.

- X = Default

- (X) = Possible selection

- – = Not relevant

<span id="page-709"></span>

**Table 86: Alarm/Warning Code List**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>1</td><td>10 volts low</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-90.0 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>2</td><td>Live zero error</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 6-01 Live<br>Zero Timeout Function, Parameter 6-02 Fire Mode Live Zero Timeout Function</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>3</td><td>No motor</td><td>(X)</td><td>–</td><td>–</td><td>Parameter 1-80 Function at Stop</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>4</td><td>Mains ph. loss</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 14-12 Response to Mains Imbalance</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>X</td></tr>
<tr><td>5</td><td>DC voltage high</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>6</td><td>DC voltage low</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>7</td><td>DC overvolt</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Trip+Reset</td><td>Trip</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>8</td><td>DC undervolt</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Trip+Reset</td><td>Trip</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td rowspan="2">9</td><td rowspan="2">Inverter overld.</td><td>X</td><td>X</td><td>–</td><td>Alternatively, parameter 14-61 Function at Inverter Overload can be set to [0] De-rate</td><td rowspan="2">Ignored</td><td rowspan="2">Ignored</td><td rowspan="2">Warning/Trip</td><td rowspan="2">X</td></tr>
<tr><td>X</td><td>–</td><td>–</td><td>Alternatively, parameter 14-90 Fault Settings can be set to [0] Off</td></tr>
</table>
</div>

<span id="page-710"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>10</td><td>Motor ETR over</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 1-90 Motor Thermal Protection</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>11</td><td>Motor th over</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 1-90 Motor Thermal Protection</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>12</td><td>Torque limit</td><td>X</td><td>X</td><td>–</td><td>Parameter 14-90.6 Fault leveland parameter 14-25 Trip Delay at Torque Limit</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>13</td><td>Overcurrent</td><td>X</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Trip+Reset</td><td>Trip</td><td>Trip lock</td><td>–</td></tr>
<tr><td>14</td><td>Ground fault</td><td>X</td><td>X</td><td>X</td><td>Parameter 14-90.4 Fault Level</td><td>Trip+Reset</td><td>Trip</td><td>Trip</td><td>–</td></tr>
<tr><td>15</td><td>Incomp. HW</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>16</td><td>Short circuit</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90.8 Fault Leveldefault is Trip Lock</td><td>Trip+Reset</td><td>Trip</td><td>Trip lock</td><td>–</td></tr>
<tr><td>17</td><td>Ctrl. word TO</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 8-04 Control Word Timeout Function, default [0] Off</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>18</td><td>Start failed</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>20</td><td>Temp. input error</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>21</td><td>Param error</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>23</td><td>Internal fans</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-53 Fan Monitor</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
</table>
</div>

<span id="page-711"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>24</td><td>External fans</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-53 Fan Monitor</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>25</td><td>Brake resistor</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td></td><td>–</td></tr>
<tr><td>26</td><td>Brake over-load</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 2-13 Brake Power Monitoring, default [0] Off</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>27</td><td>Brake IGBT</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>28</td><td>Brake check</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 2-15 Brake Check</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip lock)</td><td>–</td></tr>
<tr><td>29</td><td>Power mod-ule temp</td><td>–</td><td>–</td><td>X</td><td>Parameter 14-90.9 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td rowspan="2">30</td><td rowspan="2">U phase loss</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Alternatively, parameter 4-58 Missing Motor Phase Function can be set to [0] Disable.</td><td rowspan="2">Ignored</td><td rowspan="2">Ignored</td><td rowspan="2">Trip lock</td><td rowspan="2">–</td></tr>
<tr><td>–</td><td>–</td><td>X</td><td>Parameter 14-90.16 Fault Level</td></tr>
<tr><td rowspan="2">31</td><td rowspan="2">V phase loss</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Alternatively, parameter 4-58 Missing Motor Phase Function can be set to [0] Disable.</td><td rowspan="2">Ignored</td><td rowspan="2">Ignored</td><td rowspan="2">Trip lock</td><td rowspan="2">–</td></tr>
<tr><td>–</td><td>–</td><td>X</td><td>Parameter 14-90.16 Fault Level</td></tr>
</table>
</div>

<span id="page-712"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td rowspan="2">32</td><td rowspan="2">W phase loss</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Alternatively, parameter 4-58 Missing Motor Phase Function can be set to [0] Disable.</td><td rowspan="2">Ignored</td><td rowspan="2">Ignored</td><td rowspan="2">Trip lock</td><td rowspan="2">–</td></tr>
<tr><td>–</td><td>–</td><td>X</td><td>Parameter 14-90.16 Fault Level</td></tr>
<tr><td>33</td><td>Inrush fault</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>34</td><td>Fieldbus fault</td><td>X</td><td>X</td><td>–</td><td>Parameter 14-90.27 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>35</td><td>Option fault</td><td>–</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>36</td><td>Mains failure</td><td>X</td><td>X</td><td>–</td><td>Parameter 14-10 Mains Failure, default [0] Off</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>37</td><td>Phase imbal-ance</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>38</td><td>Internal fault</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>X</td></tr>
<tr><td>39</td><td>Heat sink sen-sor</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>40</td><td>Overload T27</td><td>(X)</td><td>–</td><td>–</td><td>Parameter 5-00 Digital I/O Mode, parameter 5-01 Terminal 27 Mode</td><td>Ignored</td><td>Ignored</td><td>(Warning)</td><td>–</td></tr>
<tr><td>41</td><td>Overload T29</td><td>(X)</td><td>–</td><td>–</td><td>Parameter 5-00 Digital I/O Mode, parameter 5-02 Terminal 29 Mode</td><td>Ignored</td><td>Ignored</td><td>(Warning)</td><td>–</td></tr>
<tr><td>42</td><td>Ovrld X30/6-7</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

![](../_img/p0712-03.png){width=703px}

<span id="page-713"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>43</td><td>Ext. supply (option)</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>45</td><td>Ground fault 2</td><td>X</td><td>X<sup>(1)(1)</sup></td><td>X</td><td>Parameter 14-90.5 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>46</td><td>Pwr. card sup-ply</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>47</td><td>24 V supply low</td><td>X</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>48</td><td>1.2 V supply low</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>49</td><td>Speed limit</td><td>–</td><td>X</td><td>–</td><td>Parameter 1-86 Trip Low Speed [RPM]</td><td>Ignored</td><td>Ignored</td><td>Warning/( Trip)</td><td>–</td></tr>
<tr><td>50</td><td>AMA calibra-tion</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>51</td><td>AMA Unom,Inom</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>52</td><td>AMA low Inom</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>53</td><td>AMA big mo-tor</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>54</td><td>AMA small mot</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>55</td><td>AMA par. range</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>56</td><td>AMA interrupt</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>57</td><td>AMA timeout</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>58</td><td>AMA internal</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>59</td><td>Current limit</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>60</td><td>External inter-lock</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>61</td><td>Tracking error</td><td>(X)</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>––</td></tr>
</table>
</div>

<span id="page-714"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>62</td><td>Output freq. lim.</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>63</td><td>Mech. brake low</td><td>–</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>64</td><td>Voltage limit</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>65</td><td>Ctrl. card temp</td><td>X</td><td>X</td><td>X</td><td>Parameter 14-90.11 Fault Level</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>66</td><td>Low temp.</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>67</td><td>Option change</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
<tr><td>68</td><td>Safe stop</td><td>(X)</td><td>(X)<sup>(1)</sup></td><td>–</td><td>Parameter 5-19 Terminal 37 Safe Stop</td><td>Trip</td><td>Trip</td><td>Trip</td><td>–</td></tr>
<tr><td>69</td><td>Pwr. card temp</td><td>–</td><td>X</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>70</td><td>Illegal FC con-fig</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>71</td><td>PTC 1 safe stop</td><td>X</td><td>X<sup>(1)</sup></td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>72</td><td>Dangerous failure</td><td>–</td><td>–</td><td>X<sup>(1)</sup></td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>73</td><td>Safe stop auto restart</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 5-19 Terminal 37 Safe Stop</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>76</td><td>Power unit setup</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>77</td><td>Reduced power mode</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-59 Actual Number of Inverter Units</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>79</td><td>Illegal PS con-fig</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>80</td><td>Drive initial-ized</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip</td><td>–</td></tr>
</table>
</div>

<span id="page-715"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>81</td><td>CSIV corrupt</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>82</td><td>CSIV parame-ter error</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>90</td><td>Feedback mon.</td><td>(X)</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>91</td><td>AI54 set wrong</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>92</td><td>No-flow</td><td>(X)</td><td>(X)</td><td>–</td><td>Parameter 22-23 No-flow Function</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>93</td><td>Dry pump</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 22-26 Dry Pump Function</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>94</td><td>End of curve</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 22-50 End of Curve Function</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>95</td><td>Broken belt</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 22-60 Broken Belt Function</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>96</td><td>Start delayed</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>97</td><td>Stop delayed</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>98</td><td>Clock fault</td><td>(X)</td><td>(X)</td><td>(X)</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>99</td><td>Locked rotor</td><td>–</td><td>(X)</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>100</td><td>Derag limit fault</td><td>–</td><td>–</td><td>–</td><td></td><td>Ignored</td><td>Ignored</td><td>–</td><td></td></tr>
<tr><td>104</td><td>Mixing fans</td><td>X</td><td>X</td><td>–</td><td>Parameter 14-53 Fan Monitor</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>124</td><td>User alert</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter group 13-9* User Defined Alerts</td><td>Ignored</td><td>Ignored</td><td>(Warning/Trip)</td><td>–</td></tr>
<tr><td>129</td><td>I2C comm. failure</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>144</td><td>Inrush supply</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-716"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>145</td><td>Ext. SCR dis-able</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>146</td><td>Mains voltage</td><td>X</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>147</td><td>Mains fre-quency</td><td>X</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>148</td><td>System temp</td><td>X</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>161</td><td>Feedback not ready</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>162</td><td>Memory error</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>163</td><td>ATEX ETR cur.lim.warnin g</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>164</td><td>ATEX ETR cur.lim.alarm</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>165</td><td>ATEX ETR freq.lim.warni ng</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>166</td><td>ATEX ETR freq.lim.alarm</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>200</td><td>Emergency mode</td><td>–</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>201</td><td>Emerg. m was active</td><td>–</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>202</td><td>Emerg. m lim-its exceeded</td><td>X</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>217</td><td>Protection mode</td><td>X</td><td>–</td><td>–</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>219</td><td>Pump inter-lock</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Warning</td><td>–</td></tr>
<tr><td>220</td><td>Overload trip</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>221</td><td>Bypass inter-lock</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>222</td><td>M2 open failed</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>223</td><td>M2 close failed</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-717"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>224</td><td>M3 open failed</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>225</td><td>Overload X59/3-6</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>226</td><td>M3 close failed</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>227</td><td>Bypass com error</td><td></td><td></td><td></td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>228</td><td>APU low volt-age</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>229</td><td>Motor dis-conn.</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>230</td><td>Read failed</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>231</td><td>Read com-plete</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>232</td><td>Read in progress</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>239</td><td>SAS file in-valid</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>240</td><td>Write failed</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>241</td><td>Write com-plete</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>242</td><td>Write in progress</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>243</td><td>Brake IGBT</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Parameter 2-13 Brake Power Monitoring, default [0] Off</td><td>Ignored</td><td>Ignored</td><td>Warning/Trip</td><td>–</td></tr>
<tr><td>244</td><td>Heat sink temp</td><td>–</td><td>–</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>245</td><td>Heat sink sen-sor</td><td>–</td><td>–</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>246</td><td>Pwr. card sup-ply</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
</table>
</div>

<span id="page-718"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>247</td><td>Pwr. card temp</td><td>–</td><td>–</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>X</td></tr>
<tr><td>248</td><td>Illegal PS con-fig</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>249</td><td>Rect. low temp.</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>––</td></tr>
<tr><td>250</td><td>New spare part</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>251</td><td>New type code</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignored</td><td>Ignored</td><td>Trip/Trip lock</td><td>–</td></tr>
<tr><td>252</td><td>X49/7 over-load</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>253</td><td>X49/9 over-load</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>254</td><td>X49/11 over-load</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>258</td><td>Missing motor</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>259</td><td>Pump failed</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>260</td><td>AMA com-plete</td><td>–</td><td>X</td><td>–</td><td>Parameter 1-29 AMA config-ured via field-bus and started via fieldbus control word.</td><td>Ignored</td><td>Ignored</td><td>–</td><td>–</td></tr>
<tr><td>273</td><td>BTM error</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>274</td><td>Flow not con-firmed</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>275</td><td>Flow switch failure</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>276</td><td>Totalized vol. overflow</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>277</td><td>Actual vol. overflow</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>280</td><td>Emcy m ser-vice warning</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-719"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>281</td><td>Emcy OPR un-expected</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>290</td><td>Connection to one master is lost</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>300</td><td>Mains cont. fault</td><td>–</td><td>–</td><td>X</td><td>Parameter 14-90 Fault Settings</td><td>Ignored</td><td>Ignored</td><td>Trip lock</td><td>–</td></tr>
<tr><td>301</td><td>SC cont. fault</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>421</td><td>FPC temp</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>423</td><td>FPC updating</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>424</td><td>FPC update success</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>425</td><td>FPC update failure</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>426</td><td>FPC config</td><td>–</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>427</td><td>FPC supply</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>432</td><td>Inrush mode error</td><td>–</td><td>X</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>500<sup>(2), (3)</sup></td><td>Stator S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.0 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>501</td><td>Load S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.1 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>502</td><td>Sensor 1 S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.2 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>503</td><td>Sensor 2 S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.3 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>504</td><td>Sensor 3 S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.4 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>505</td><td>Sensor 4 S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.5 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
</table>
</div>

![](../_img/p0719-03.png){width=702px}

<span id="page-720"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>506</td><td>Load low S2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.1 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>507</td><td>Cavitation S2</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 45-00.6 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>510</td><td>Stator</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.0 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>511</td><td>Load</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.1 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>512</td><td>Sensor 1</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.2 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>513</td><td>Sensor 2</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.3 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>514</td><td>Sensor 3</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.4 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>515</td><td>Sensor 4</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.5 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>516</td><td>Load low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.1 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>517</td><td>Cavitation</td><td>–</td><td>X</td><td>–</td><td>Parame-<br>ter 45-00.6 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>517</td><td>Cavitation S1</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 45-00.6 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>520</td><td>Stator thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>521</td><td>Load thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>522</td><td>Sensor 1 thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-721"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Description</strong></th><th><strong>Warning</strong></th><th><strong>Alarm/trip</strong></th><th><strong>Alarm/trip lock</strong></th><th><strong>Parameter ref-erence</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in</strong> parameter 24-09 Emer-gency Mode Alarm Handling<strong>. Critical alarms cause a trip</strong></th><th><strong>War-ranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Trip + Reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>523</td><td>Sensor 2 thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>524</td><td>Sensor 3 thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>525</td><td>Sensor 4 thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>527</td><td>Cavitation thld at max/min</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 45-00.6 Function</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>531</td><td>SineWave-Filter S2</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 49-00 Autonomous Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>541</td><td>SineWave-Filter</td><td>–</td><td>(X)</td><td>–</td><td>Parame-<br>ter 49-00 Autonomous Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>541</td><td>Sine-wave fil-ter warning 1</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 49-00 Autonomous Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>549</td><td>SWF Out-OfRange mea-surement</td><td>(X)</td><td>–</td><td>–</td><td>Parame-<br>ter 49-00 Autonomous Function</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>550</td><td>Sensor 1 low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.2 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>551</td><td>Sensor 2 low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.3 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>552</td><td>Sensor 3 low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.4 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>553</td><td>Sensor 4 low</td><td>(X)</td><td>(X)</td><td>–</td><td>Parame-<br>ter 45-00.5 Function</td><td>Ignored</td><td>Ignored</td><td>Ignored</td><td>–</td></tr>
<tr><td>600</td><td>Thread timing</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

_1) Cannot be auto reset via_ parameter 14-20 Reset Mode _._

<span id="page-722"></span>

_2) All warnings and alarms from 500–525 require a CBM license._

_3) All CBM warnings and alarms have warning and alarm/trip, where warning is default if the CBM license is installed and monitoring is enabled._

A trip is the action following an alarm. The trip coasts the motor and is reset by pressing [ _Reset_ ] or by a digital input (parameter group 5-1* Digital Inputs). The original event that caused an alarm cannot damage the drive or cause dangerous conditions.

A trip lock is an action when an alarm occurs, which could damage the drive or connected parts. A trip lock situation can only be reset by cycling power.

## 6.1.3 Indicator Light

**Table 87: Indicator Light**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Warning</td><td>Yellow</td></tr>
<tr><td>Alarm</td><td>Flashing red</td></tr>
<tr><td>Trip locked</td><td>Yellow and red</td></tr>
</table>
</div>

## 6.1.4 Alarm Word, Warning Word, and Extended Status Word

**Table 88: Description of Alarm Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Dec</strong></th><th><strong>Alarm word</strong></th><th><strong>Alarm word 2</strong></th><th><strong>Alarm word 3</strong></th></tr>
<tr><td><strong>Parameter</strong> 16-90 Alarm Word</td><td><strong>Parameter</strong> 16-91 Alarm Word 2</td><td><strong>Parameter</strong> 16-97 Alarm Word 3</td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Brake check (A28)</td><td>Servicetrip, read/write</td><td>Temp. input error</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>Pwr.card temp (A69)</td><td>Servicetrip, (re-served)</td><td>Memory module fault</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Ground fault (A14)</td><td>Servicetrip, typecode/spare part</td><td>Internal fan error</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Ctrl.card temp (A65)</td><td>Servicetrip, (re-served)</td><td>Sync. fault</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Ctrl. word TO (A17)</td><td>Servicetrip, (re-served)</td><td>OPM fault</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Overcurrent (A13)</td><td>Reserved</td><td>–</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Torque limit (A12)</td><td>Reserved</td><td>Profibus converter invalid</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Motor th over (A11)</td><td>Reserved</td><td>–</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Motor ETR over (A10)</td><td>Reserved</td><td>–</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Inverter overld. (A9)</td><td>Reserved</td><td>–</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>DC undervolt (A8)</td><td>Reserved</td><td>–</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>DC overvolt (A7)</td><td>Reserved</td><td>–</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Short circuit (A16)</td><td>Reserved</td><td>–</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Inrush fault (A33)</td><td>Reserved</td><td>–</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Mains ph. loss (A4)</td><td>Reserved</td><td>–</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>AMA not OK</td><td>Reserved</td><td>–</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Live zero error (A2)</td><td>Reserved</td><td>–</td></tr>
</table>
</div>

![](../_img/p0722-11.png){width=703px}

<span id="page-723"></span>

**Table 88: Description of Alarm Word - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Dec</strong></th><th><strong>Alarm word</strong></th><th><strong>Alarm word 2</strong></th><th><strong>Alarm word 3</strong></th></tr>
<tr><td><strong>Parameter</strong> 16-90 Alarm Word</td><td><strong>Parameter</strong> 16-91 Alarm Word 2</td><td><strong>Parameter</strong> 16-97 Alarm Word 3</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Internal fault (A38)</td><td>KTY error</td><td>–</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Brake overload (A26)</td><td>Fans error</td><td>–</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>U phase loss (A30)</td><td>ECB error</td><td>–</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>V phase loss (A31)</td><td>Reserved</td><td>–</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>W phase loss (A32)</td><td>Reserved</td><td>–</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Fieldbus fault (A34)</td><td>Reserved</td><td>–</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>24 V supply low (A47)</td><td>Reserved</td><td>–</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Mains failure (A36)</td><td>Reserved</td><td>–</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>1.8 V supply low (A48)</td><td>Reserved</td><td>Emergency mode</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Brake resistor (A25)</td><td>Reserved</td><td>Sensor 4</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Brake IGBT (A27)</td><td>Reserved</td><td>Sensor 3</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Option change (A67)</td><td>Reserved</td><td>Sensor 2</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Drive initialized (A80)</td><td>Feedback fault (A61, A90)</td><td>Sensor 1</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Safe stop (A68)</td><td>PTC 1 Safe Stop (A71)</td><td>Load</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Mech. brake low (A63</td><td>Dangerous failure (A72)</td><td>Stator</td></tr>
</table>
</div>

**Table 89: Description of Warning Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Dec</strong></th><th><strong>Warning word</strong></th><th><strong>Warning word 2</strong></th><th><strong>Warning word 3</strong></th></tr>
<tr><td></td><td></td><td></td><td><strong>Parameter</strong> 16-92 Warning Word</td><td><strong>Parameter</strong> 16-93 Warning Word 2</td><td><strong>Parameter</strong> 16-98 Warning Word 3</td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Brake check (W28)</td><td>Start delayed</td><td>Temp. input error</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>Pwr.card temp (A69)</td><td>Stop delayed</td><td>–</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Earth fault (W14)</td><td>Reserved</td><td>Internal fan warning</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Ctrl.card temp (W65)</td><td>Reserved</td><td>–</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Ctrl. word TO (W17)</td><td>–</td><td>–</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Overcurrent (W13)</td><td>Reserved</td><td>Test MOC function</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Torque limit (W12)</td><td>Reserved</td><td>Profibus converter time warning</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Motor th over (W11)</td><td>Reserved</td><td>EmcymodeActive</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Motor ETR over (W10)</td><td>Reserved</td><td>EmcymodeHasBeen-Active</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Inverter Overld (W9)</td><td>Discharge high</td><td>EmcymodeLimits ac-tive</td></tr>
</table>
</div>

<span id="page-724"></span>

**Table 89: Description of Warning Word - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Dec</strong></th><th><strong>Warning word</strong></th><th><strong>Warning word 2</strong></th><th><strong>Warning word 3</strong></th></tr>
<tr><td></td><td></td><td></td><td><strong>Parameter</strong> 16-92 Warning Word</td><td><strong>Parameter</strong> 16-93 Warning Word 2</td><td><strong>Parameter</strong> 16-98 Warning Word 3</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>DC under volt (W8)</td><td>Multi-motor under-load</td><td>EmcymodeSer-viceRequest due to limits</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>DC over volt (W7)</td><td>Multi-motor over-load</td><td>EmcymodeNotRedy-ToOperate</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>DC voltage low (W6)</td><td>Compressor inter-lock</td><td>CBM Reserved</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>DC voltage high (W5)</td><td>Mechanical brake sliding</td><td>CBM Reserved</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Mains ph. loss (W4)</td><td>Safe option warning</td><td>CBM Reserved</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>No motor (W3)</td><td>Auto DC braking</td><td>CBM Reserved</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Live zero error (W2)</td><td></td><td>CBM Reserved</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>10 V low (W1)</td><td>KTY warn</td><td>CBM Reserved</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Brake overload (W26)</td><td>Fans warn</td><td>Load low S2</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>Brake resistor (W25)</td><td>ECB warn</td><td>Load low</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>Brake IGBT (W27)</td><td>Hoist mechanical brake (W22)</td><td>Sensor 4 S2</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>Speed limit (W49)</td><td>Reserved</td><td>Sensor 4</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Fieldbus fault (W34)</td><td>Reserved</td><td>Sensor 3 S2</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>24 V supply low (W47)</td><td>Reserved</td><td>Sensor 3</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Mains failure (W36)</td><td>Reserved</td><td>Sensor 2 S2</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Current limit (W59)</td><td>Power Limit Motor</td><td>Sensor 2</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Low temp (W66)</td><td>Power Limit Genera-tor</td><td>Sensor 1 S2</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Voltage limit (W64)</td><td>Reserved</td><td>Sensor 1</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Encoder loss (W90)</td><td>Reserved</td><td>Load S2</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Output freq. lim. (W62)</td><td>BackEMF too high</td><td>Load</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Safe stop (W68)</td><td>PTC thermistor (W74)</td><td>Stator S2</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Extended status word</td><td>–</td><td>Stator</td></tr>
</table>
</div>

<span id="page-725"></span>

**Table 90: Description of Extended Status Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Dec</strong></th><th><strong>Ext. status word</strong></th><th><strong>Ext. status word 2</strong></th><th><strong>Ext. status word 3</strong></th></tr>
<tr><td></td><td></td><td></td><td><strong>Parameter</strong> 16-94 Ext. Status Word</td><td><strong>Parameter</strong> 16-95 Ext. Status Word 2</td><td><strong>Parameter</strong> 16-99 Ext. Status Word 3</td></tr>
<tr><td colspan="6"><strong>Extended Status Word</strong></td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Ramping</td><td>Off</td><td>High pressure stop</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>AMA running</td><td>Hand/auto</td><td>Low pressure stop</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Start CW/CCW start_possible is ac-tive, when the DI se-lections [12] OR [13] are active and the requested direction matches the refer-ence sign</td><td>–</td><td>Defrost</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Slow down<br>slow down com-mand active, for ex-ample via CTW bit 11 or DI</td><td>–</td><td>Pre/post lube</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Catch up<br>catch up command active, for example via CTW bit 12 or DI</td><td>–</td><td>User-defined alerts</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Feedback high feedback &gt;parame-ter 4-57 Warning Feedback High</td><td>Relay 123 active</td><td>–</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Feedback<br>low feedback &lt;para-meter 4-56 Warning Feedback Low</td><td>Start prevented</td><td>–</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Output current high current &gt;parame-ter 4-51 Warning Current High</td><td>Control ready</td><td>–</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Output current low current &lt;parame-ter 4-50 Warning Current Low</td><td>Drive ready</td><td>–</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Output freq high speed &gt;parameter 4-53 Warning Speed High</td><td>Quick stop</td><td>–</td></tr>
</table>
</div>

<span id="page-726"></span>

**Table 90: Description of Extended Status Word - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Dec</strong></th><th><strong>Ext. status word</strong></th><th><strong>Ext. status word 2</strong></th><th><strong>Ext. status word 3</strong></th></tr>
<tr><td></td><td></td><td></td><td><strong>Parameter</strong> 16-94 Ext. Status Word</td><td><strong>Parameter</strong> 16-95 Ext. Status Word 2</td><td><strong>Parameter</strong> 16-99 Ext. Status Word 3</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>Output freq low speed &lt;parameter 4-52 Warning Speed Low</td><td>DC brake</td><td>–</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>Brake check OK Brake test NOT OK</td><td>Stop</td><td>–</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Braking max. BrakePower &gt; pa-rameter 2-12 Brake Power Limit [kW]</td><td>Standby</td><td>–</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Braking</td><td>Freeze output re-quest</td><td>–</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Out of speed range</td><td>Freeze output</td><td>–</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>OVC active</td><td>Jog request</td><td>–</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>AC brake</td><td>Jog</td><td>–</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Password timelock number of allowed password trials ex-ceeded - timelock active</td><td>Start request</td><td>–</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Password protection 0-61 = ALL_NO_ACCESS OR BUS_NO_ACCESS OR<br>BUS_READONLY</td><td>Start</td><td>–</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>Reference high reference &gt;parame-ter 4-55 Warning Reference High</td><td>Start applied</td><td>–</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>Reference low Reference &lt;para-meter 4-54 Warning Reference Low</td><td>Start delay</td><td>–</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>Local reference Reference site = RE-MOTE -&gt; auto on pressed &amp; active</td><td>Sleep</td><td>–</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Protection mode</td><td>Sleep boost</td><td>–</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>Unused</td><td>Running/pipe filling</td><td>–</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Unused</td><td>Drive bypass</td><td>–</td></tr>
</table>
</div>

<span id="page-727"></span>

**Table 90: Description of Extended Status Word - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Dec</strong></th><th><strong>Ext. status word</strong></th><th><strong>Ext. status word 2</strong></th><th><strong>Ext. status word 3</strong></th></tr>
<tr><td></td><td></td><td></td><td><strong>Parameter</strong> 16-94 Ext. Status Word</td><td><strong>Parameter</strong> 16-95 Ext. Status Word 2</td><td><strong>Parameter</strong> 16-99 Ext. Status Word 3</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Unused</td><td>Emergency mode</td><td>–</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Unused</td><td>Reserved</td><td>–</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Unused</td><td>Reserved</td><td>–</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Unused</td><td>Reserved</td><td>–</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Unused</td><td>Reserved</td><td>–</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Unused</td><td>Reserved</td><td>–</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Unused</td><td>Reserved</td><td>–</td></tr>
</table>
</div>

The alarm words, warning words and extended status words can be read out via a serial bus or optional fieldbus for diagnostics. See also parameter 16-94 Ext. Status Word.

## 6.1.5 Alarm and Warning Words - CBM SWF

The bit for each alarm and warning number is configured in parameter 18-55 Active Alarm Number, parameter 18-56 Active Warning Number, parameter 18-67 Alarm Word 4, and parameter 18-68 Warning Word 4. The alarm and warning numbers are shown in the LCP.

**Table 91: Bits for Configuring Alarm and Warning Numbers**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Alarm or warning overview</strong></th><th><strong>Alarm number</strong></th><th><strong>Warning number</strong></th><th><strong>Alarm word 4 Parameter 18-67</strong></th><th><strong>Warning word 4 Parameter 18-68</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Alarm</td><td>541</td><td>–</td><td>0x1</td><td>0xC0</td><td>Sine-wave Filter Alarm</td></tr>
<tr><td>Warning S2</td><td>–</td><td>531</td><td>–</td><td>0xC0</td><td>Sine-wave Filter Warning S2</td></tr>
<tr><td>Warning S1</td><td>–</td><td>541</td><td>–</td><td>0x40</td><td>Sine-wave Filer Warning S1</td></tr>
<tr><td>Warning</td><td>–</td><td>549</td><td>–</td><td>–</td><td>SWF Out of Range Measurement</td></tr>
</table>
</div>

<u>Table 92</u> shows the alarm and warning conversion. The conversion for bit, hexadecimal, and decimal are listed for parameter 18-67 Alarm Word 4 and parameter 18-68 Warning Word 4.

**Table 92: Alarm and Warning Conversion Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hexadecimal</strong></th><th><strong>Decimal</strong></th><th><strong>Alarm word 4 Parameter 18-67</strong></th><th><strong>Warning word 4 Parameter 18-68</strong></th></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0x1</td><td>0xC0</td></tr>
<tr><td>7</td><td>40</td><td>64</td><td>–</td><td>0x40</td></tr>
<tr><td>8</td><td>80</td><td>128</td><td>–</td><td>0x80</td></tr>
</table>
</div>

## 6.1.6 Alarm and Warning Words - CBM Cavitation

The bit for each alarm and warning number is configured in parameter 18-55 Active Alarm Number, parameter 18-56 Active Warning Number, parameter 18-67 Alarm Word 4, and parameter 18-68 Warning Word 4. The alarm and warning numbers are shown in the LCP and saved in the drive logs.

<span id="page-728"></span>

**Table 93: Alarm and Warnings Register**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Alarm or warning overview</strong></th><th><strong>Alarm number Parameter 18-55</strong></th><th><strong>Warning number Parameter 18-56</strong></th><th><strong>Alarm word 4 Parameter 18-67</strong></th><th><strong>Warning word 4 Parameter 18-68</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Alarm</td><td>517</td><td>–</td><td>0x2</td><td>–</td><td>Cavitation Alarm</td></tr>
<tr><td>Warning S2</td><td>–</td><td>507</td><td>–</td><td>0x200</td><td>Cavitation Warning S2</td></tr>
<tr><td>Warning S1</td><td>–</td><td>517</td><td>–</td><td>0x100</td><td>Cavitation Warning S1</td></tr>
<tr><td>Cavitation Thld at Max/Min</td><td>–</td><td>527</td><td>–</td><td>–</td><td>Cavitation thresh-olds at maxi-mum/minimum</td></tr>
</table>
</div>

<u>Table 94 shows the alarm and warning conversion. The conversion for bit, hexadecimal, and decimal are listed for parameter 18-67 Alarm</u> Word 4 and parameter 18-68 Warning Word 4.

**Table 94: Alarm and Warning Conversion Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hexadecimal</strong></th><th><strong>Decimal</strong></th><th><strong>Alarm word 4 Parameter 18-67</strong></th><th><strong>Warning word 4 Parameter 18-68</strong></th></tr>
<tr><td>2</td><td>0x2</td><td>2</td><td>0x2</td><td>–</td></tr>
<tr><td>9</td><td>0x100</td><td>256</td><td>–</td><td>0x100</td></tr>
<tr><td>10</td><td>0x2020</td><td>512</td><td>–</td><td>0x200</td></tr>
<tr><td>9,10</td><td>0x300</td><td>768</td><td>–</td><td>0x300</td></tr>
</table>
</div>
