# 9.5 Event Groups

The event group numbers are based on the standardized codes as stated in IEC 61800-7-201 with some additions. The groups cover the following categories:

**Table 111: Event Groups**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group number</strong></th><th><strong>Category</strong></th></tr>
<tr><td>20FFh</td><td>Short-term current injection</td></tr>
<tr><td>2110h</td><td>Short circuit/earth leakage</td></tr>
<tr><td>2212h</td><td>Short circuit</td></tr>
<tr><td>2221h, 2222h</td><td>Overcurrent (mains side)</td></tr>
<tr><td>2310h, 2311h</td><td>Overcurrent (motor side)</td></tr>
<tr><td>2330h</td><td>Earth leakage (motor side)</td></tr>
<tr><td>2340h</td><td>Short circuit (motor side)</td></tr>
<tr><td>23FEh</td><td>Current imbalance between units</td></tr>
<tr><td>23FFh</td><td>Motor disconnected</td></tr>
<tr><td>3110h</td><td>Mains undervoltage</td></tr>
<tr><td>3120h</td><td>Mains overvoltage</td></tr>
<tr><td>3130h</td><td>Mains phase missing</td></tr>
<tr><td>3140h</td><td>Mains frequency</td></tr>
<tr><td>3211h, 3212h</td><td>DC-link undervoltage</td></tr>
<tr><td>32FFh</td><td>DC-link imbalance</td></tr>
<tr><td>4110h</td><td>Temperature - Ambient high</td></tr>
<tr><td>4210h, 4220h</td><td>Temperature - Brake chopper</td></tr>
<tr><td>4280h, 4281h, 42FFh</td><td>Temperature - External component</td></tr>
</table>
</div>

<span id="page-426"></span>

**Table 111: Event Groups -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group number</strong></th><th><strong>Category</strong></th></tr>
<tr><td>4310h</td><td>Temperature - Unit - High</td></tr>
<tr><td>4320h</td><td>Temperature - Unit - Low</td></tr>
<tr><td>4380h</td><td>Temperature - Cooling module</td></tr>
<tr><td>43FEh</td><td>Temperature - Control board</td></tr>
<tr><td>43FFh</td><td>Temperature - Imbalance</td></tr>
<tr><td>4480h</td><td>Temperature - External filter</td></tr>
<tr><td>5100h</td><td>External 24 V supply</td></tr>
<tr><td>5112h, 5114h, 5118h</td><td>Supply voltage - Low</td></tr>
<tr><td>51FEh, 51FFh</td><td>Gate driver fault</td></tr>
<tr><td>5210h</td><td>Measurement circuit</td></tr>
<tr><td>5400h</td><td>Power section</td></tr>
<tr><td>5480h</td><td>AFE fault</td></tr>
<tr><td>54FEh</td><td>STO activated or fault</td></tr>
<tr><td>54FFh</td><td>DC link fault</td></tr>
<tr><td>5530h</td><td>Hardware memory - EEPROM</td></tr>
<tr><td>6100h</td><td>Internal software</td></tr>
<tr><td>6180h</td><td>Event simulation</td></tr>
<tr><td>6181h</td><td>Unknown I/O selection</td></tr>
<tr><td>61F7h</td><td>Low storage space</td></tr>
<tr><td>61FBh</td><td>Internal communication error</td></tr>
<tr><td>61FCh</td><td>High-speed bus fault</td></tr>
<tr><td>61FFh</td><td>Functional safety fault</td></tr>
<tr><td>6320h</td><td>Parameter error</td></tr>
<tr><td>7012h</td><td>Motor feedback</td></tr>
<tr><td>7080h</td><td>Mechanical brake</td></tr>
<tr><td>70FFh</td><td>Fan fault</td></tr>
<tr><td>7110h</td><td>Brake chopper</td></tr>
<tr><td>7113h</td><td>Brake chopper - Protection</td></tr>
<tr><td>7120h</td><td>Motor</td></tr>
<tr><td>7122h</td><td>Motor - Fault</td></tr>
<tr><td>72FFh</td><td>Feedback option fault</td></tr>
<tr><td>7310h</td><td>Sensor - Speed</td></tr>
<tr><td>7500h</td><td>Communication</td></tr>
<tr><td>7580h</td><td>Lost connection</td></tr>
<tr><td>8100h</td><td>Fieldbus communication</td></tr>
<tr><td>81FDh</td><td>Missing fieldbus connection</td></tr>
</table>
</div>

<span id="page-427"></span>

**Table 111: Event Groups -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group number</strong></th><th><strong>Category</strong></th></tr>
<tr><td>81FEh</td><td>Fieldbus connection lost</td></tr>
<tr><td>81FFh</td><td>Fieldbus process data timeout</td></tr>
<tr><td>8331h</td><td>Torque fault</td></tr>
<tr><td>8400h</td><td>Speed controller</td></tr>
<tr><td>8611h</td><td>Positioning controller - Following error</td></tr>
<tr><td>8612h</td><td>Positioning controller - Reference limit</td></tr>
<tr><td>9080h</td><td>Lost load</td></tr>
<tr><td>F004h</td><td>Inertia estimation</td></tr>
<tr><td>FF01h</td><td>External exception</td></tr>
<tr><td>FF02h</td><td>Preventive maintenance</td></tr>
<tr><td>FF06h</td><td>Logic</td></tr>
</table>
</div>

Multiple fault codes can be assigned in each group. The fault codes are identified with a unique number. More details on each event are found in the events summary table.
