# 4.7 Paramètres : 6- E/S ana.

![](../_img/p0069-04.png){width=658px}

*Illustration 4.13 Fonction de temporisation [13] Enable start reverse*

<span id="page-70"></span>

![](../_img/p0070-03.png){width=658px}

<span id="page-71"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>6-91 Terminal 42 Analog Output Option:</strong></th><th><strong>Fonction:</strong></th></tr>
<tr><td>[0] *</td><td>No operation</td><td></td></tr>
<tr><td>[100]</td><td>Output frequency</td><td></td></tr>
<tr><td>[101]</td><td>Reference</td><td></td></tr>
<tr><td>[102]</td><td>Process Feedback</td><td></td></tr>
<tr><td>[103]</td><td>Motor Current</td><td></td></tr>
<tr><td>[104]</td><td>Torque rel to limit</td><td></td></tr>
<tr><td>[105]</td><td>Torq relate to rated</td><td></td></tr>
<tr><td>[106]</td><td>Power</td><td></td></tr>
<tr><td>[107]</td><td>Speed</td><td></td></tr>
<tr><td>[111]</td><td>Speed Feedback</td><td></td></tr>
<tr><td>[113]</td><td>Ext. Closed Loop 1</td><td></td></tr>
<tr><td>[139]</td><td>Bus Control</td><td></td></tr>
<tr><td>[143]</td><td>Ext. CL 1</td><td></td></tr>
<tr><td>[254]</td><td>DC Link Voltage</td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>6-92 Terminal 42 Digital Output</strong></th></tr>
<tr><td colspan="2"><strong>Option:</strong></td><td><strong>Fonction:</strong></td></tr>
<tr><td>[36]</td><td>Control word bit 11</td><td></td></tr>
<tr><td>[37]</td><td>Control word bit 12</td><td></td></tr>
<tr><td>[40]</td><td>Out of ref range</td><td></td></tr>
<tr><td>[41]</td><td>Below reference, low</td><td></td></tr>
<tr><td>[42]</td><td>Above ref, high</td><td></td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td></td></tr>
<tr><td>[46]</td><td>Bus control, timeout: On</td><td></td></tr>
<tr><td>[47]</td><td>Bus control, timeout: Oﬀ</td><td></td></tr>
<tr><td>[56]</td><td>Heat sink cleaning warning, high</td><td></td></tr>
<tr><td>[60]</td><td>Comparator 0</td><td></td></tr>
<tr><td>[61]</td><td>Comparator 1</td><td></td></tr>
<tr><td>[62]</td><td>Comparator 2</td><td></td></tr>
<tr><td>[63]</td><td>Comparator 3</td><td></td></tr>
<tr><td>[64]</td><td>Comparator 4</td><td></td></tr>
<tr><td>[65]</td><td>Comparator 5</td><td></td></tr>
<tr><td>[70]</td><td>Logic rule 0</td><td></td></tr>
<tr><td>[71]</td><td>Logic rule 1</td><td></td></tr>
<tr><td>[72]</td><td>Logic rule 2</td><td></td></tr>
<tr><td>[73]</td><td>Logic rule 3</td><td></td></tr>
<tr><td>[74]</td><td>Logic rule 4</td><td></td></tr>
<tr><td>[75]</td><td>Logic rule 5</td><td></td></tr>
<tr><td>[80]</td><td>SL digital output A</td><td></td></tr>
<tr><td>[81]</td><td>SL digital output B</td><td></td></tr>
<tr><td>[82]</td><td>SL digital output C</td><td></td></tr>
<tr><td>[83]</td><td>SL digital output D</td><td></td></tr>
<tr><td>[160]</td><td>No alarm</td><td></td></tr>
<tr><td>[161]</td><td>Running reverse</td><td></td></tr>
<tr><td>[165]</td><td>Local ref active</td><td></td></tr>
<tr><td>[166]</td><td>Remote ref active</td><td></td></tr>
<tr><td>[167]</td><td>Start command activ</td><td></td></tr>
<tr><td>[168]</td><td>Drive in hand mode</td><td></td></tr>
<tr><td>[169]</td><td>Drive in auto mode</td><td></td></tr>
<tr><td>[170]</td><td>Homing Completed</td><td>La recherche d'origine est terminée. Cette option n'est eﬀective que lorsque le paramétre 37-00 Application Mode est réglé sur [2] Position Control.</td></tr>
<tr><td>[171]</td><td>Target Position Reached</td><td>La position cible est atteinte. Cette option n'est eﬀective que lorsque le<br>paramétre 37-00 Application Mode est réglé sur [2] Position Control.</td></tr>
<tr><td>[172]</td><td>Position Control Fault</td><td>Une erreur s'est produite pendant le positionnement. Se reporter au paramétre 37-18 Pos. Ctrl Fault Reason pour plus de détails sur l'erreur. Cette option n'est eﬀective que lorsque le paramétre 37-00 Application</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>6-92 Terminal 42 Digital Output</strong></th></tr>
<tr><td colspan="2"><strong>Option:</strong></td><td><strong>Fonction:</strong></td></tr>
<tr><td>[0] *</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Control Ready</td><td></td></tr>
<tr><td>[2]</td><td>Drive ready</td><td></td></tr>
<tr><td>[3]</td><td>Drive rdy/rem ctrl</td><td></td></tr>
<tr><td>[4]</td><td>Stand-by / no warning</td><td></td></tr>
<tr><td>[5]</td><td>Running</td><td></td></tr>
<tr><td>[6]</td><td>Running / no warning</td><td></td></tr>
<tr><td>[7]</td><td>Run in range/no warn</td><td></td></tr>
<tr><td>[8]</td><td>Run on ref/no warn</td><td></td></tr>
<tr><td>[9]</td><td>Alarm</td><td></td></tr>
<tr><td>[10]</td><td>Alarm or warning</td><td></td></tr>
<tr><td>[11]</td><td>At torque limit</td><td></td></tr>
<tr><td>[12]</td><td>Out of current range</td><td></td></tr>
<tr><td>[13]</td><td>Below current, low</td><td></td></tr>
<tr><td>[14]</td><td>Above current, high</td><td></td></tr>
<tr><td>[15]</td><td>Out of frequency range</td><td></td></tr>
<tr><td>[16]</td><td>Below frequency, low</td><td></td></tr>
<tr><td>[17]</td><td>Above frequency, high</td><td></td></tr>
<tr><td>[18]</td><td>Out of feedb. range</td><td></td></tr>
<tr><td>[19]</td><td>Below feedback, low</td><td></td></tr>
<tr><td>[20]</td><td>Above feedback, high</td><td></td></tr>
<tr><td>[21]</td><td>Thermal warning</td><td></td></tr>
<tr><td>[22]</td><td>Ready, no thermal warning</td><td></td></tr>
<tr><td>[23]</td><td>Remote,ready,no TW</td><td></td></tr>
<tr><td>[24]</td><td>Ready, no over-/ under voltage</td><td></td></tr>
<tr><td>[25]</td><td>Reverse</td><td></td></tr>
<tr><td>[26]</td><td>Bus OK</td><td></td></tr>
<tr><td>[27]</td><td>Torque limit &amp; stop</td><td></td></tr>
<tr><td>[28]</td><td>Brake, no brake warning</td><td></td></tr>
<tr><td>[29]</td><td>Brake ready, no fault</td><td></td></tr>
<tr><td>[30]</td><td>Brake fault (IGBT)</td><td></td></tr>
<tr><td>[31]</td><td>Relay 123</td><td></td></tr>
<tr><td>[32]</td><td>Mech brake ctrl</td><td></td></tr>
</table>
</div>

<span id="page-72"></span>

![](../_img/p0072-03.png){width=658px}

*Illustration 4.14 Échelle de sortie en fonction*

<span id="page-73"></span>
