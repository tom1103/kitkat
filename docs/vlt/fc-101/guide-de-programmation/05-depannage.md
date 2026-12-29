# 5 Dépannage

## 5.1 Messages d’avertissement et d’alarme

Les voyants à l’avant du variateur et un code sur l’affichage signalent un avertissement ou une alarme.

Un avertissement indique une condition qui peut demander une attention particulière ou une tendance qui peut éventuellement exiger une intervention. Un avertissement reste actif jusqu’à ce que la cause en soit éliminée. Dans certaines circonstances, le fonctionnement du moteur peut continuer.

Si une alarme est émise, le variateur s’est arrêté. L’arrêt coupe l’alimentation du moteur. Il peut être réinitialisé une fois la condition éliminée en appuyant sur la touche [ _Reset_ ] ou via une entrée digitale (groupe de paramètres 5-1* Digital Inputs). L’événement à l’origine d’une alarme ne peut pas endommager le variateur ni provoquer de conditions dangereuses. Pour reprendre l’exploitation, les alarmes doivent être remises à zéro une fois leur cause éliminée.

Le reset peut se faire de quatre façons :

- en appuyant sur [ _Reset_ ].

- via une entrée digitale avec le mode de reset.

- via la communication série.

- par un reset automatique à l’aide du mode de reset automatique, voir le paramètre 14-20 Reset Mode.

**REMARQUE**

Après un reset manuel en appuyant sur [ _Reset_ ], appuyer sur [ _Auto On_ ] ou [ _Hand On_ ] pour redémarrer le moteur.

S’il est impossible de réinitialiser une alarme, il se peut que la cause n’ait pas été éliminée ou que l’alarme soit verrouillée.

Les alarmes de type verrouillé offrent une protection supplémentaire : l’alimentation réseau doit être déconnectée avant de pouvoir réinitialiser l’alarme. Une fois remis sous tension, le variateur n’est plus verrouillé et peut être réinitialisé comme indiqué ci-dessus une fois la cause éliminée. Les alarmes qui ne sont pas de type verrouillé peuvent également être remises à zéro à l’aide du mode de reset automatique dans le paramètre 14-20 Reset Mode. Si, dans le <u>Tableau 23, un avertissement et une alarme sont indiqués à côté d’un code,</u> cela signifie soit qu’un avertissement est généré avant une alarme, soit que l’on peut décider si un avertissement ou une alarme doit s’afficher pour un défaut donné. À titre d’exemple, c’est possible au paramètre 1-90 Motor Thermal Protection. Après une alarme ou un arrêt, le moteur se met en roue libre et l’alarme et l’avertissement clignotent sur le variateur. Une fois que le problème a été résolu, l’alarme continue de clignoter jusqu’à la réinitialisation du variateur.

Le Tableau 23 définit si un avertissement précède une alarme et si le variateur suspend le fonctionnement (s’arrête). Un X marqué dans le <u>Tableau 23 signifie que l’action se produit. Un avertissement précède une alarme.</u>

<span id="page-205"></span>

**Tableau 23: Liste des codes d’alarme/avertissement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° défaut</strong></th><th><strong>Numéro</strong><br><strong>de bit d’avertisse ment/alarme</strong></th><th><strong>Texte de défaut</strong></th><th><strong>Avertisse ment</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouil lée</strong></th><th><strong>Cause du problème</strong></th></tr>
<tr><td>2</td><td>16</td><td>Live Zero Error</td><td>X</td><td>X</td><td>–</td><td>Le signal sur la borne 53 ou 54 est deux fois moins important que la valeur définie au paramètre 6-10 Terminal 53 Low Voltage, au paramètre 6-12 Terminal 53 Low Current, au paramètre 6-20 Terminal 54 Low Voltage, ou au paramètre 6-22 Terminal 54 Low Current. Voir aussi le groupe de paramètres 6-0* Analog I/O Mode.</td></tr>
<tr><td>3</td><td>15/72</td><td>No Motor</td><td>X</td><td>X</td><td>–</td><td>Aucun moteur n’est connecté à la sortie du variateur.</td></tr>
<tr><td>4</td><td>14</td><td>Mains Ph. Loss</td><td>X</td><td>X</td><td>X</td><td>Absence de l’une des phases réseau ou fluctuations trop importantes de la tension. Vérifier la tension d’alimentation. Voir le paramètre 14-12 Fonct.sur désiqui.réseau.</td></tr>
<tr><td>7</td><td>11</td><td>DC overvolt</td><td>X</td><td>X</td><td>–</td><td>La tension du bus CC dépasse la limite.</td></tr>
<tr><td>8</td><td>10</td><td>DC undervolt</td><td>X</td><td>X</td><td>–</td><td>La tension du bus CC chute en dessous de la limite d’avertissement de tension basse.</td></tr>
<tr><td>9</td><td>9</td><td>Inverter Overld.</td><td>X</td><td>X</td><td>–</td><td>Durée trop longue de charge supérieure à 100 %.</td></tr>
<tr><td>10</td><td>8</td><td>Motor ETR Overld.</td><td>X</td><td>X</td><td>–</td><td>le moteur est trop chaud en raison d’une charge de plus de 100 % trop longue. Voir le paramètre 1-90 Motor Thermal Protection.</td></tr>
<tr><td>11</td><td>7</td><td>Motor Th. Overld.</td><td>X</td><td>X</td><td>–</td><td>La thermistance ou la liaison de la thermistance est interrompue. Voir le paramètre 1-90 Motor Thermal Protection.</td></tr>
<tr><td>13</td><td>5</td><td>Over Current</td><td>X</td><td>X</td><td>X</td><td>La limite de courant de pointe de l’onduleur est dé-passée.</td></tr>
<tr><td>14</td><td>2</td><td>Earth Fault</td><td>X</td><td>X</td><td>X</td><td>Présence de fuite à la terre d’une phase de sortie.</td></tr>
<tr><td>16</td><td>12</td><td>Short Circuit</td><td>–</td><td>X</td><td>X</td><td>Court-circuit dans le moteur ou aux bornes du mo-teur.</td></tr>
<tr><td>17</td><td>4</td><td>Ctrl. Word TO</td><td>X</td><td>X</td><td>–</td><td>Aucune communication avec le variateur. Voir le groupe de paramètres 8-0* General Settings.</td></tr>
<tr><td>18</td><td>42</td><td>Start Failed</td><td>–</td><td>X</td><td>–</td><td>Vitesse de fonctionnement non atteinte dans un temps spécifié. Cause possible : rotor bloqué. Régler le paramètre 1-78 Compressor Start Max Speed [Hz] et le paramètre 1-79 Compressor Start Max Time to Trip pour ajuster la vitesse et le temps attendus.</td></tr>
<tr><td>24</td><td>50</td><td>Fan Fault</td><td>X</td><td>X</td><td>–</td><td>Le ventilateur de refroidissement du radiateur ne fonctionne pas.</td></tr>
<tr><td>30</td><td>19</td><td>U phase loss</td><td>–</td><td>X</td><td>X</td><td>Phase moteur U absente. Vérifier la phase. Voir le paramètre 4-58 Missing Motor Phase Function.</td></tr>
<tr><td>31</td><td>20</td><td>V phase loss</td><td>–</td><td>X</td><td>X</td><td>Phase moteur V absente. Vérifier la phase. Voir le paramètre 4-58 Missing Motor Phase Function.</td></tr>
</table>
</div>

<span id="page-206"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° défaut</strong></th><th><strong>Numéro</strong><br><strong>de bit d’avertisse ment/alarme</strong></th><th><strong>Texte de défaut</strong></th><th><strong>Avertisse ment</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouil lée</strong></th><th><strong>Cause du problème</strong></th></tr>
<tr><td>32</td><td>21</td><td>W phase loss</td><td>–</td><td>X</td><td>X</td><td>Phase moteur W absente. Vérifier la phase. Voir le paramètre 4-58 Missing Motor Phase Function.</td></tr>
<tr><td>36</td><td>24</td><td>Mains Failure</td><td>X</td><td>X</td><td>–</td><td>Cet avertissement/alarme n’est actif que si la ten-sion d’alimentation du variateur est perdue et si le paramètre 14-10 Mains Failure n’est pas réglé sur [0] No Function.</td></tr>
<tr><td>38</td><td>17</td><td>Internal Fault</td><td>–</td><td>X</td><td>X</td><td>Contacter le fournisseur local.</td></tr>
<tr><td>44</td><td>48</td><td>Earth Fault DESAT</td><td>–</td><td>X</td><td>X</td><td>Présence fuite à la masse d’une phase de sor-<br>tie, à l’aide de la valeur du paramètre 15-31 InternalFaultReason si possible.</td></tr>
<tr><td>46</td><td>33</td><td>Gate drive Voltage Fault</td><td>–</td><td>X</td><td>X</td><td>Tension de commande basse. Contacter le fournis-seur local.</td></tr>
<tr><td>47</td><td>23</td><td>24 V Supply Low</td><td>X</td><td>X</td><td>X</td><td>L’alimentation 24 V CC est peut-être en surcharge.</td></tr>
<tr><td>50</td><td>–</td><td>AMA calibration</td><td>–</td><td>X</td><td>–</td><td>Contacter le fournisseur local.</td></tr>
<tr><td>51</td><td>15</td><td>AMA Unom/Inom</td><td>–</td><td>X</td><td>–</td><td>La configuration de la tension, du courant et de la puissance du moteur est fausse. Vérifier les réglages.</td></tr>
<tr><td>52</td><td>–</td><td>AMA low Inom</td><td>–</td><td>X</td><td>–</td><td>Le courant du moteur est trop bas. Vérifier les ré-glages.</td></tr>
<tr><td>53</td><td>–</td><td>AMA big motor</td><td>–</td><td>X</td><td>–</td><td>Le moteur est trop gros pour réaliser l’AMA.</td></tr>
<tr><td>54</td><td>–</td><td>AMA small mot</td><td>–</td><td>X</td><td>–</td><td>Le moteur utilisé est trop petit pour réaliser l’AMA.</td></tr>
<tr><td>55</td><td>–</td><td>AMA par. range</td><td>–</td><td>X</td><td>–</td><td>Les valeurs des paramètres détectés pour le moteur sont hors de la plage admissible.</td></tr>
<tr><td>56</td><td>–</td><td>AMA interrupt</td><td>–</td><td>X</td><td>–</td><td>L’AMA a été interrompue par l’utilisateur.</td></tr>
<tr><td>57</td><td>–</td><td>AMA timeout</td><td>–</td><td>X</td><td>–</td><td>Essayer de recommencer plusieurs fois l’AMA jusqu’à ce qu’elle s’exécute.</td></tr>
<tr><td>58</td><td>–</td><td>AMA internal</td><td>–</td><td>X</td><td>–</td><td>Contacter le fournisseur local.</td></tr>
<tr><td>59</td><td>25/57</td><td>Current Limit</td><td>X</td><td>X</td><td>–</td><td>Le courant est supérieur à la valeur du paramètre 4-18 Current Limit.</td></tr>
<tr><td>60</td><td>44</td><td>External Interlock</td><td>–</td><td>X</td><td>–</td><td>Fonction de verrouillage externe activée. Pour re-prendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage ex-terne et réinitialiser le variateur (via la communi-cation série, les E/S digitales ou en appuyant sur la touche [Reset] du LCP).</td></tr>
<tr><td>69</td><td>1</td><td>Pwr. Card Temp</td><td>X</td><td>X</td><td>X</td><td>Le capteur de température de la carte de puissance dépasse la limite inférieure ou supérieure.</td></tr>
<tr><td>70</td><td>36</td><td>Illegal FC config</td><td>–</td><td>X</td><td>X</td><td>La carte de commande et la carte de puissance sont incompatibles.</td></tr>
<tr><td>79</td><td>–</td><td>Illegal PS config</td><td>X</td><td>X</td><td>–</td><td>Défaut interne. Contacter le fournisseur local.</td></tr>
</table>
</div>

<span id="page-207"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° défaut</strong></th><th><strong>Numéro</strong><br><strong>de bit d’avertisse ment/alarme</strong></th><th><strong>Texte de défaut</strong></th><th><strong>Avertisse ment</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouil lée</strong></th><th><strong>Cause du problème</strong></th></tr>
<tr><td>80</td><td>29</td><td>Drive Initialized</td><td>–</td><td>X</td><td>–</td><td>Tous les réglages des paramètres sont initialisés aux réglages par défaut.</td></tr>
<tr><td>87</td><td>47</td><td>Auto DC Braking</td><td>X</td><td>–</td><td>–</td><td>Le variateur freine par injection de CC.</td></tr>
<tr><td>92</td><td>37</td><td>No Flow</td><td>X</td><td>X</td><td>–</td><td>Un état d’absence de débit a été détecté dans le sys-tème. Le paramètre 22-23 No-Flow Function est réglé sur alarme.</td></tr>
<tr><td>93</td><td>38</td><td>Dry Pump</td><td>X</td><td>X</td><td>–</td><td>Un état de pompe à sec a été détecté dans le sys-tème. Le paramètre 22-26 Dry Pump Function est ré-glé sur alarme.</td></tr>
<tr><td>94</td><td>39</td><td>End of Curve</td><td>X</td><td>X</td><td>–</td><td>Une condition de fin de courbe a été détectée dans le système. Le paramètre 22-50 End of Curve Function est réglé sur alarme.</td></tr>
<tr><td>95</td><td>40</td><td>Broken Belt</td><td>X</td><td>X</td><td>–</td><td>Le couple est inférieur au niveau de couple défini pour une absence de charge indiquant une courroie cassée. Voir le groupe de paramètres 22-6* Broken Belt Detection.</td></tr>
<tr><td>99</td><td>54</td><td>Locked Rotor</td><td>–</td><td>X</td><td>–</td><td>Le rotor est verrouillé.</td></tr>
<tr><td>101</td><td>47</td><td>Flow/Pressure info missing</td><td>–</td><td>X</td><td>–</td><td>Tableau de pompe sans capteur absent ou erroné. Té-lécharger de nouveau le tableau de pompe sans cap-teur.</td></tr>
<tr><td>126</td><td>–</td><td>Motor Rotating</td><td>–</td><td>X</td><td>–</td><td>Haute tension FCEM. Arrêter le rotor du moteur PM.</td></tr>
<tr><td>127</td><td>61</td><td>Back EMF too High</td><td>X</td><td>–</td><td>–</td><td>Cet avertissement s’applique uniquement aux mo-teurs PM. Lorsque la FCEM est supérieure à 90 % x Uinvmax (seuil de surtension) et ne revient pas à un ni-veau normal au bout de 5 s, cet avertissement appa-raît. L’avertissement reste jusqu’à ce que la FCEM re-vienne à un niveau normal.</td></tr>
<tr><td>159</td><td>36</td><td>Check Valve Fai-lure</td><td>X</td><td>–</td><td>–</td><td>Lorsque le variateur n’est pas en marche, un clapet anti-retour cassé entraîne le fonctionnement du mo-teur en sens inverse. Le paramètre 22-04 Check Valve Monitor est réglé sur avertissement.</td></tr>
<tr><td>200</td><td>–</td><td>Fire Mode</td><td>X</td><td>–</td><td>–</td><td>Le mode incendie a été activé.</td></tr>
<tr><td>202</td><td>–</td><td>Fire Mode Limits Exceeded</td><td>X</td><td>–</td><td>–</td><td>Le mode incendie a supprimé une ou plusieurs alarmes annulant la garantie.</td></tr>
<tr><td>203</td><td>42</td><td>Multi Motor Un-derload</td><td>X</td><td>–</td><td>–</td><td>Moteur manquant dans un système multi-moteurs, voir le groupe de paramètres 24-9* Multi-Motor Funct.</td></tr>
<tr><td>204</td><td>43</td><td>Multi Motor Over-load</td><td>X</td><td>–</td><td>–</td><td>Rotor bloqué dans un système multi-moteurs, voir le groupe de paramètres 24-9* Multi-Motor Funct.</td></tr>
</table>
</div>

<span id="page-208"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° défaut</strong></th><th><strong>Numéro</strong><br><strong>de bit d’avertisse ment/alarme</strong></th><th><strong>Texte de défaut</strong></th><th><strong>Avertisse ment</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouil lée</strong></th><th><strong>Cause du problème</strong></th></tr>
<tr><td>250</td><td>35</td><td>New Spare part</td><td>–</td><td>X</td><td>X</td><td>Échange de l’alimentation ou du mode de commuta-tion. Contacter le fournisseur local.</td></tr>
<tr><td>251</td><td>34</td><td>New Type code</td><td>–</td><td>X</td><td>X</td><td>Le variateur a un nouveau code de type. Contacter le fournisseur local.</td></tr>
</table>
</div>

Un arrêt est l’action qui se produit lorsqu’une alarme apparaît. Il met le moteur en roue libre et peut être réinitialisé en appuyant sur [ _Reset_ ] ou via une entrée digitale (groupe de paramètres 5-1* Digital Inputs [1]). L’événement à l’origine d’une alarme ne peut pas endommager le variateur ni provoquer de conditions dangereuses. Une alarme verrouillée est une action qui se produit en cas d’alarme ; elle peut endommager le variateur ou les éléments raccordés. Une situation d’alarme verrouillée ne peut être réinitialisée que par un cycle de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Avertissement</td><td>Jaune</td></tr>
<tr><td>Alarme</td><td>Rouge clignotant</td></tr>
</table>
</div>

Les mots d’alarme, d’avertissement et d’état élargi peuvent être lus à des fins diagnostiques par l’intermédiaire du bus de terrain ou du bus de terrain optionnel. Voir également le paramètre 16-90 Alarm Word, le paramètre 16-92 Warning Word, et le paramètre 16-94 Ext. Status Word.

## 5.2 Mots d’alarme

**Tableau 24: Description du mot d’alarme**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Déc</strong></th><th><strong>Mot d’alarme</strong></th><th><strong>Mot d’alarme 2</strong></th><th><strong>Mot d’alarme 3</strong></th></tr>
<tr><td>Paramètre 16-90 Alarm Word</td><td>Paramètre 16-91 Alarm Word 2</td><td>Paramètre 16-97 Alarm Word 3</td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>Pwr. Card Temp</td><td>Gate drive Voltage Fault</td><td>0</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Earth Fault</td><td>New Typecode</td><td>0</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>0</td><td>New Sparepart</td><td>0</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Ctrl.Word TO</td><td>Illegal FC config</td><td>0</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Over Current</td><td>No Flow</td><td>0</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>0</td><td>Dry Pump</td><td>0</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Motor Th. Overld.</td><td>End of Curve</td><td>0</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Motor ETR Overld.</td><td>Broken Belt</td><td>No Motor</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Inverter Overld.</td><td>0</td><td>0</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>DC undervolt</td><td>Start Failed</td><td>0</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>DC overvolt</td><td>0</td><td>0</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Short Circuit</td><td>External Interlock</td><td>0</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>0</td><td>0</td><td>0</td></tr>
</table>
</div>

![](_img/p0208-09.png){width=706px}

<span id="page-209"></span>

**Tableau 24: Description du mot d’alarme - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Déc</strong></th><th><strong>Mot d’alarme</strong></th><th><strong>Mot d’alarme 2</strong></th><th><strong>Mot d’alarme 3</strong></th></tr>
<tr><td>Paramètre 16-90 Alarm Word</td><td>Paramètre 16-91 Alarm Word 2</td><td>Paramètre 16-97 Alarm Word 3</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Mains Ph. Loss</td><td>0</td><td>0</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>AMA Unom/Inom</td><td>Flow/Pressure info missing</td><td>0</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Live Zero Error</td><td>Earth Fault DESAT</td><td>0</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Internal Fault</td><td>0</td><td>0</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>0</td><td>Fan Fault</td><td>0</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>U phase loss</td><td>0</td><td>0</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>V phase loss</td><td>0</td><td>0</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>W phase loss</td><td>0</td><td>0</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>0</td><td>Locked Rotor</td><td>0</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>24 V Supply Low</td><td>0</td><td>0</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Mains Failure</td><td>0</td><td>0</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>0</td><td>Current Limit</td><td>0</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Drive Initialized</td><td>0</td><td>0</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>0</td><td>0</td><td>0</td></tr>
</table>
</div>

Noter que 0 dans le tableau indique que ce mot d’état n’est pas pris en charge.

## 5.3 Mots d’avertissement

**Tableau 25: Description du mot d’avertissement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Déc</strong></th><th><strong>Mot d’avertissement</strong></th><th><strong>Mot d’avertissement 2</strong></th><th><strong>Mot d’avertissement 3</strong></th></tr>
<tr><td>Paramètre 16-92 Warning Word</td><td>Paramètre 16-93 Warning Word 2</td><td>Paramètre 16-98 Warning Word 3</td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>Pwr. Card Temp</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Earth Fault</td><td>0</td><td>0</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Ctrl.Word TO</td><td>Check Valve Failure</td><td>0</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Over Current</td><td>No Flow</td><td>0</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>0</td><td>Dry Pump</td><td>0</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Motor Th. Overld.</td><td>End of Curve</td><td>0</td></tr>
</table>
</div>

![](_img/p0209-07.png){width=703px}

<span id="page-210"></span>

**Tableau 25: Description du mot d’avertissement - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Déc</strong></th><th><strong>Mot d’avertissement</strong></th><th><strong>Mot d’avertissement 2</strong></th><th><strong>Mot d’avertissement 3</strong></th></tr>
<tr><td>Paramètre 16-92 Warning Word</td><td>Paramètre 16-93 Warning Word 2</td><td>Paramètre 16-98 Warning Word 3</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Motor ETR Overld.</td><td>Broken Belt</td><td>0</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Inverter Overld.</td><td>0</td><td>0</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>DC undervolt</td><td>Multi Motor Under-load</td><td>0</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>DC overvolt</td><td>Multi Motor Overload</td><td>0</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Mains Ph. Loss</td><td>0</td><td>0</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>No Motor</td><td>Auto DC Braking</td><td>0</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Live Zero Error</td><td>0</td><td>0</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>0</td><td>Fan Fault</td><td>0</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>24 V Supply Low</td><td>0</td><td>0</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Mains Failure</td><td>0</td><td>0</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Current Limit</td><td>0</td><td>0</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>0</td><td>Back EMF too High</td><td>0</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>0</td><td>0</td><td>0</td></tr>
</table>
</div>

Noter que 0 dans le tableau indique que ce mot d’état n’est pas pris en charge.

## 5.4 Mots d’état élargi

**Tableau 26: Mots d’état élargi**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Bit</strong></td><td><strong>Hex</strong></td><td><strong>Déc</strong></td><td>Paramètre 16-94 Ext. Status Word</td><td>Paramètre 16-95 Ext. Status Word 2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>Ramping</td><td>Off</td></tr>
<tr><td>1</td><td>2</td><td>2</td><td>AMA running</td><td>Hand/Auto</td></tr>
<tr><td>2</td><td>4</td><td>4</td><td>Start CW/CCW</td><td>0</td></tr>
<tr><td>3</td><td>8</td><td>8</td><td>0</td><td>0</td></tr>
</table>
</div>

![](_img/p0210-07.png){width=703px}

<span id="page-211"></span>

**Tableau 26: Mots d’état élargi - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Bit</strong></td><td><strong>Hex</strong></td><td><strong>Déc</strong></td><td>Paramètre 16-94 Ext. Status Word</td><td>Paramètre 16-95 Ext. Status Word 2</td></tr>
<tr><td>4</td><td>10</td><td>16</td><td>0</td><td>0</td></tr>
<tr><td>5</td><td>20</td><td>32</td><td>Feedback high</td><td>0</td></tr>
<tr><td>6</td><td>40</td><td>64</td><td>Feedback low</td><td>0</td></tr>
<tr><td>7</td><td>80</td><td>128</td><td>Output current high</td><td>Control Ready</td></tr>
<tr><td>8</td><td>100</td><td>256</td><td>Output current low</td><td>Drive Ready</td></tr>
<tr><td>9</td><td>200</td><td>512</td><td>Output freq. high</td><td>Quick Stop</td></tr>
<tr><td>10</td><td>400</td><td>1024</td><td>Output freq. low</td><td>DC Brake</td></tr>
<tr><td>11</td><td>800</td><td>2048</td><td>0</td><td>Stop</td></tr>
<tr><td>12</td><td>1000</td><td>4096</td><td>0</td><td>0</td></tr>
<tr><td>13</td><td>2000</td><td>8192</td><td>Braking</td><td>Freeze Output Request</td></tr>
<tr><td>14</td><td>4000</td><td>16384</td><td>0</td><td>Freeze Output</td></tr>
<tr><td>15</td><td>8000</td><td>32768</td><td>OVC active</td><td>Jog Request</td></tr>
<tr><td>16</td><td>10000</td><td>65536</td><td>AC brake</td><td>Jog</td></tr>
<tr><td>17</td><td>20000</td><td>131072</td><td>0</td><td>Start Request</td></tr>
<tr><td>18</td><td>40000</td><td>262144</td><td>0</td><td>Start</td></tr>
<tr><td>19</td><td>80000</td><td>524288</td><td>Reference high</td><td>0</td></tr>
<tr><td>20</td><td>100000</td><td>1048576</td><td>Reference low</td><td>Start Delay</td></tr>
<tr><td>21</td><td>200000</td><td>2097152</td><td>0</td><td>Sleep</td></tr>
<tr><td>22</td><td>400000</td><td>4194304</td><td>0</td><td>Sleep Boost</td></tr>
<tr><td>23</td><td>800000</td><td>8388608</td><td>0</td><td>Running</td></tr>
<tr><td>24</td><td>1000000</td><td>16777216</td><td>0</td><td>Bypass</td></tr>
<tr><td>25</td><td>2000000</td><td>33554432</td><td>0</td><td>Fire Mode</td></tr>
<tr><td>26</td><td>4000000</td><td>67108864</td><td>0</td><td>External Interlock</td></tr>
<tr><td>27</td><td>8000000</td><td>134217728</td><td>0</td><td>Firemodelimitexceed</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>0</td><td>FlyStart Active</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>0</td><td>0</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>0</td><td>0</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>DatabaseBusy</td><td>0</td></tr>
</table>
</div>

Noter que 0 dans le tableau indique que ce mot d’état n’est pas pris en charge.

## 5.5 Descriptions des avertissements et des alarmes

### AVERTISSEMENT/ALARME 2, Live Zero Error

##### Cause

Cet avertissement ou cette alarme apparaît uniquement s’il/si elle est programmé(e) au paramètre 6-01 Live Zero Timeout Function. Le signal sur l’une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d’un câblage rompu ou d’un dispositif défectueux qui envoie le signal.

<span id="page-212"></span>

##### Dépannage

- Vérifier les connexions de toutes les bornes d’entrées analogiques. Bornes de la carte de commande 53 et 54 pour les signaux, borne 55 commune.

- Vérifier que la programmation du variateur correspond au type de signal analogique.

### AVERTISSEMENT/ALARME 3, 0 moteur conn.

##### Cause

Aucun moteur n’est connecté à la sortie du variateur.

##### Dépannage

- Vérifier la connexion des câbles entre le variateur et le moteur.

### AVERTISSEMENT/ALARME 4, Mains Phase Loss

##### Cause

Il manque une phase du côté de l’alimentation ou le déséquilibre de la tension réseau est trop élevé. Ce message apparaît aussi en cas de défaut dans le redresseur d’entrée. Les options sont programmées au paramètre 14-12 Function at Mains Imbalance.

##### Dépannage

- Contrôler la tension et les courants d’alimentation vers le variateur.

### AVERTISSEMENT/ALARME 7, DC Overvoltage

##### Cause

Si la tension du bus CC dépasse la limite, le variateur s’arrête au bout d’un moment.

##### Dépannage

- Prolonger le temps de rampe.

- Activer les fonctions au paramètre 2-10 Brake Function.

- Activer le contrôle de surtension au paramètre 2-17 Over-voltage Control.

### AVERTISSEMENT/ALARME 8, DC Under Voltage

##### Cause

Si la tension (CC) du bus CC chute en dessous de la limite de sous-tension, le variateur s’arrête après un retard défini. Le retard est fonction de la taille de l’unité.

##### Dépannage

- Vérifier que la tension d’alimentation correspond à la tension du variateur.

- Effectuer un test de la tension d’entrée.

### AVERTISSEMENT/ALARME 9, Inverter Overload

##### Cause

Le variateur est sur le point de s’arrêter en raison d’une surcharge (courant trop élevé pendant trop longtemps). Le compteur de la protection thermique électronique de l’onduleur émet un avertissement à 90 % et s’arrête à 100 % avec une alarme. Le variateur ne peut être réinitialisé tant que le compteur n’est pas inférieur à 90 %.

Le défaut survient lorsque le variateur présente une surcharge de plus de 100 % pendant trop longtemps.

<span id="page-213"></span>

##### Dépannage

- Comparer le courant de sortie indiqué sur le LCP avec le courant nominal du variateur.

- Comparer le courant de sortie indiqué sur le LCP avec le courant du moteur mesuré.

- Afficher la charge thermique du variateur sur le LCP et contrôler la valeur. Si la valeur dépasse le courant continu nominal du variateur, le compteur augmente. Si la valeur est inférieure au courant continu nominal du variateur, le compteur diminue.

### AVERTISSEMENT/ALARME 10, Motor Overload Temperature

##### Cause

La protection thermique électronique (ETR) signale que le moteur est trop chaud. Sélectionner, au paramètre 1-90 Motor Thermal Protection, si le variateur émet un avertissement ou une alarme lorsque le compteur a atteint 100 %. Le défaut survient lors d’une surcharge de moteur à plus de 100 % pendant trop longtemps.

**REMARQUE**

Pour 18–30 kW : Cette protection est toujours activée en tant qu’alarme. Si la protection se déclenche plus de 10 fois, le reset automatique nécessite une opération manuelle pour supprimer l’alarme.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que le courant du moteur défini au paramètre 1-24 Motor Current est correct.

- Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

- Exécuter l’AMA dans le paramètre 1-29 Automatic Motor Adaption (AMA).

### AVERTISSEMENT/ALARME 11, Motor Thermistor Overtemp

##### Cause

Vérifier que la thermistance n’est pas déconnectée. Sélectionner si le variateur émet un avertissement ou une alarme au paramètre 1-90 Motor Thermal Protection.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que la thermistance est correctement raccordée.

- En cas d’utilisation d’un commutateur thermique ou d’une thermistance, s’assurer que la programmation du paramètre 1-93 Thermistor Source correspond au câblage du capteur.

### AVERTISSEMENT/ALARME 13, Overcurrent

##### Cause

La limite de courant de pointe de l’onduleur est dépassée. L’avertissement dure environ 1,5 s, après quoi le variateur s’arrête et émet une alarme.

##### Dépannage

- Cette panne peut résulter d’une charge dynamique ou d’une accélération rapide avec des charges à forte inertie.

- Mettre le variateur hors tension. Vérifier si l’arbre moteur peut tourner.

- Vérifier que la taille du moteur correspond au variateur.

<span id="page-214"></span>

- Vérifier que les données du moteur sont correctes aux paramètres 1-20 à 1-25.

### ALARME 14, Earth (Ground) Fault

##### Cause

Il y a une décharge des phases en sortie vers la terre, dans le câble entre le variateur et le moteur ou dans le moteur lui-même.

##### Dépannage

- Mettre le variateur hors tension et éliminer le défaut de terre.

- Rechercher les défauts de terre dans le moteur en mesurant la résistance à la terre des câbles moteur et du moteur à l’aide d’un mégohmmètre.

### ALARME 16, Short Circuit

##### Cause

Il y a un court-circuit dans le moteur ou le câblage du moteur.

##### Dépannage

![](_img/p0214-12.png){width=122px}

**AVERTISSEMENT**

##### TENSION DANGEREUSE

Les variateurs de fréquence contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

l L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

- Débrancher le courant avant d’intervenir.

- Mettre le variateur hors tension et réparer le court-circuit.

### AVERTISSEMENT/ALARME 17, Control Word Timeout

##### Cause

Pas de communication avec le variateur. L’avertissement est actif uniquement lorsque le paramètre 8-04 Control Word Timeout Function n’est PAS réglé sur [0] Off.

Si le paramètre 8-04 Control Word Timeout Function est réglé sur [5] Stop and Trip, un avertissement apparaît. Le variateur décélère alors jusqu’à l’arrêt, en émettant une alarme. Le paramètre 8-03 Control Timeout Time pourrait être augmenté.

##### Dépannage

- Vérifier les connexions sur le câble de communication série.

- Augmenter le paramètre 8-03 Control Word Timeout Time.

- Vérifier le fonctionnement de l’équipement de communication.

- Vérifier si l’installation est conforme aux exigences CEM.

### ALARME 18, Start Failed

##### Cause

La vitesse ne peut pas dépasser la valeur définie au paramètre 1-78 Compressor Start Max Speed [Hz] pendant le démarrage dans le temps autorisé défini au paramètre 1-79 Compressor Start Max Time to Trip. L’alarme peut être causée par un moteur bloqué.

<span id="page-215"></span>

##### Dépannage

- Vérifier si le moteur est bloqué.

- Vérifier si la vitesse maximum de démarrage est réglée sur une valeur supérieure à la vitesse de travail après la rampe d’accélération.

- Vérifier si le temps maximum de démarrage avant arrêt est réglé sur une valeur inférieure au temps de rampe d’accélération normal.

### AVERTISSEMENT/ALARME 24, Fan Fault

##### Cause

La fonction d’avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L’avertissement du ventilateur peut être désactivé au paramètre 14-53 Fan Monitor ([0] Disabled).

##### Dépannage

- Contrôler la résistance des ventilateurs.

### ALARME 30, Motor Phase U Missing

##### Cause

La phase moteur U entre le variateur et le moteur est absente.

##### Dépannage

- Mettre le variateur hors tension et vérifier la phase U moteur.

### ALARME 31, Motor Phase V Missing

##### Cause

La phase moteur V entre le variateur et le moteur est absente.

##### Dépannage

- Arrêter le variateur et contrôler la phase V moteur.

### ALARME 32, Motor Phase W Missing

##### Cause

La phase moteur W entre le variateur et le moteur est absente.

##### Dépannage

- Arrêter le variateur et contrôler la phase W moteur.

### AVERTISSEMENT/ALARME 36, Panne secteur

##### Cause

Cet avertissement/alarme est uniquement actif si la tension d’alimentation du variateur est perdue et si le paramètre 14-10 Panne secteur n’est pas réglé sur [0] Pas de fonction.

##### Dépannage

- Vérifier les fusibles correspondant au variateur et l’alimentation réseau sur l’unité.

### ALARME 38, Internal Fault

##### Cause

Un défaut interne se produit.

<span id="page-216"></span>

##### Dépannage

- Contacter le fournisseur Danfoss.

### ALARME 44, Earth Fault II

##### Cause

Il y a une décharge des phases en sortie vers la terre, dans le câble entre le variateur et le moteur ou dans le moteur lui-même.

##### Dépannage

- Mettre le variateur hors tension et éliminer le défaut de terre.

- Mesurer la résistance à la terre des câbles du moteur et du moteur à l’aide d’un mégohmmètre pour vérifier la présence d’un défaut de mise à la terre dans le moteur.

### ALARME 46, Gate Drive Voltage Low

##### Cause

Alimentation de la carte de puissance hors plage. Il existe 3 alimentations générées par l’alimentation du mode de commutation (SMPS) de la carte de puissance : 24 V, 5 V et ±18 V.

##### Dépannage

- Vérifier la carte de puissance.

### ALARME 47, Alim.24 V bas

##### Cause

La tension 24 V CC est mesurée sur la carte de commande. Cela se produit lorsque la tension détectée à la borne 12 est inférieure à 18 V.

##### Dépannage

- Vérifier la carte de commande et la charge connectée.

### ALARME 50, Étalonnage AMA

##### Cause

Une erreur d’étalonnage s’est produite.

##### Dépannage

- Contacter un fournisseur Danfoss ou le service technique Danfoss.

### ALARME 51, AMA Check Unom and Inom

##### Cause

Les réglages de la tension, du courant et de la puissance du moteur sont erronés.

##### Dépannage

- Vérifier les réglages des paramètres 1-20 à 1-25.

### ALARME 52, AMA Low Inom

##### Cause

Le courant du moteur est trop bas.

<span id="page-217"></span>

##### Dépannage

- Vérifier les réglages du paramètre 1-24 Motor Current.

### ALARME 53, AMA Moteur trop gros

##### Cause

Le moteur est trop gros pour réaliser l’AMA.

##### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Données moteur.

### ALARME 54, AMA Moteur trop petit

##### Cause

Le moteur utilisé est trop petit pour réaliser l’AMA.

##### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Données moteur.

### ALARME 55, AMA hors gam.

##### Cause

L’AMA ne peut pas fonctionner, car les valeurs des paramètres du moteur ne sont pas dans la plage admissible.

##### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Données moteur.

### ALARME 56, Interrup. AMA

##### Cause

L’AMA est interrompue manuellement.

##### Dépannage

- Redémarrer l’étalonnage AMA.

### ALARME 57, AMA dépas.tps

##### Cause

Temporisation de l’AMA.

##### Dépannage

- Essayer de relancer l’AMA. Des tentatives successives peuvent surchauffer le moteur.

### ALARME 58, AMA Internal Fault

##### Cause

Défaut interne.

##### Dépannage

- Contacter le fournisseur Danfoss.

<span id="page-218"></span>

### AVERTISSEMENT 59, Limite courant

##### Cause

Le courant est supérieur à la valeur du paramètre 4-18 Limite courant.

##### Dépannage

- Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

- Augmenter la limite de courant si nécessaire. S’assurer que le système peut fonctionner de manière sûre à une limite supérieure.

### ALARME 60, External Interlock

##### Cause

Fonction de verrouillage externe activée.

##### Dépannage

- Pour reprendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage externe et réinitialiser le variateur (via la communication série, les E/S digitales ou en appuyant sur [ _Reset_ ]).

### ALARME 69, T° carte puis.

##### Cause

La température interne a dépassé les limites de fonctionnement autorisées.

##### Dépannage

- Vérifier que la température ambiante de fonctionnement respecte bien les limites définies.

- Rechercher d’éventuels filtres bouchés.

- Vérifier le fonctionnement du ventilateur.

- Vérifier la carte de puissance.

### ALARME 70, Illegal FC Configuration

##### Cause

La carte de commande et la carte de puissance sont incompatibles.

##### Dépannage

- Contacter le fournisseur Danfoss avec le code de type indiqué sur la plaque signalétique de l’unité et les références des cartes pour vérifier la compatibilité.

### ALARME 79, Illegal Power Section Configuration

##### Cause

Défaut interne.

##### Dépannage

- Contacter le fournisseur local.

### ALARME 80, Drive Initialized to Default Value

##### Cause

Les réglages des paramètres sont initialisés aux réglages par défaut après un reset manuel.

<span id="page-219"></span>

##### Dépannage

- Réinitialiser l’unité pour supprimer l’alarme.

### AVERTISSEMENT 87, Auto DC Brake

##### Cause

Se produit sur le réseau IT lorsque le variateur est en roue libre et que la tension CC est supérieure à 830 V. Le moteur consomme de l’énergie sur le bus CC. Cette fonction peut être activée/désactivée au paramètre 0-07 Auto DC Braking.

### AVERTISSEMENT/ALARME 92, Abs. de débit

##### Cause

Un état d’absence de débit a été détecté dans le système. Le paramètre 22-23 Fonct. abs débit est réglé sur alarme.

##### Dépannage

- Dépanner le système et réinitialiser le variateur une fois le défaut corrigé.

### AVERTISSEMENT/ALARME 93, Pompe à sec

##### Cause

Une condition d’absence de débit dans le système alors que le variateur fonctionne à grande vitesse peut indiquer une pompe à sec. Le paramètre 22-26 Fonct.pompe à sec est réglé sur avertissement ou alarme.

##### Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

### AVERTISSEMENT/ALARME 94, Fin de courbe

##### Cause

Le retour est inférieur à la consigne. Cela peut indiquer une fuite dans le système. Le paramètre 22-50 Fonction fin de courbe est réglé sur avertissement ou alarme.

##### Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

### AVERTISSEMENT/ALARME 95, Broken Belt

##### Cause

Le couple est inférieur au niveau de couple défini pour une absence de charge indiquant une courroie cassée. Voir le groupe de paramètres 22-6* Broken Belt Detection.

##### Dépannage

- Réparer le système.

- Réinitialiser le variateur une fois le défaut corrigé.

### ALARME 99, Locked Rotor

##### Cause

Le rotor est verrouillé.

<span id="page-220"></span>

Pour 18–30 kW : Si la protection se déclenche plus de 10 fois, le reset automatique nécessite une opération manuelle pour supprimer l’alarme.

##### Dépannage

- S’assurer que le rotor peut fonctionner librement.

- Vérifier les réglages du groupe de paramètres 1-1* Motor Selection.

- Vérifier les réglages du groupe de paramètres 1-2* Motor Data.

### ALARME 101, Flow/pressure Info Missing

##### Cause

Tableau de pompe sans capteur absent ou erroné.

##### Dépannage

- Télécharger de nouveau le tableau de pompe sans capteur.

### ALARME 126, Motor Rotating

##### Cause

Haute tension FCEM.

##### Dépannage

- Arrêter le rotor du moteur PM.

### AVERTISSEMENT 127, Back EMF Too High

##### Cause

Cet avertissement s’applique uniquement aux moteurs PM. Lorsque la FCEM est supérieure à 90 % x Uinvmax (seuil de surtension) et ne revient pas à un niveau normal au bout de 5 s, cet avertissement apparaît. L’avertissement reste jusqu’à ce que la FCEM revienne à un niveau normal.

##### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Motor Data.

### AVERTISSEMENT 159, Check Valve Failure

Lorsque le variateur n’est pas en marche, un clapet anti-retour cassé entraîne le fonctionnement du moteur en sens inverse.

##### Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

### AVERTISSEMENT 200, Fire Mode

##### Cause

Le mode incendie a été activé.

##### Dépannage

- L’avertissement s’efface lorsque le mode incendie est supprimé.

- Voir les données du mode incendie dans le journal des alarmes.

<span id="page-221"></span>

### AVERTISSEMENT 202, Hors lim.incendi

##### Cause

Le mode incendie a supprimé une ou plusieurs alarmes annulant la garantie.

##### Dépannage

- Effectuer un cycle de puissance sur l’unité pour supprimer l’avertissement.

- Voir les données du mode incendie dans le journal des alarmes.

### AVERTISSEMENT 203, Multi Motor Underload

##### Cause

Une condition de moteur manquant (courant < seuil de courant) est détectée.

**REMARQUE**

Cet avertissement apparaît uniquement lorsque la fonction de moteur manquant est activée via le paramètre 24-90 Missing Motor Function.

##### Dépannage

- Vérifier si un ou plusieurs moteurs sont manquants ou déconnectés.

- Vérifier si un ou plusieurs ventilateurs sont desserrés.

### AVERTISSEMENT 204, Multi Motor Overload

##### Cause

Une condition de rotor bloqué (courant > seuil de courant) est détectée.

**REMARQUE**

Cet avertissement n’apparaît que lorsque la fonction de rotor bloqué est activée via le paramètre 24-95 Locked Rotor Function.

##### Dépannage

- Vérifier si le rotor est bloqué.

- Vérifier si le ventilateur touche la protection.

### ALARME 250, New Spare Part

##### Cause

Échange de l’alimentation ou du mode de commutation.

##### Dépannage

- Contacter le fournisseur Danfoss local.

### ALARME 251, New Type Code

##### Cause

Le variateur a un nouveau code de type.

##### Dépannage

- Contacter le fournisseur Danfoss local.

<span id="page-222"></span>

## 5.6 Messages d’erreur du LCP

Les erreurs LCP ne sont ni des avertissements ni des alarmes. Ils n’affectent pas le fonctionnement du variateur. Un exemple d’erreur du LCP sur le LCP est présenté à l’Illustration 21.

0-**: Operation  /  Dis 1-**: Load and Motor Button disabled

**Illustration 21: Exemple d’erreur LCP**

**Tableau 27: Liste des erreurs LCP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code d’erreur LCP</strong></th><th><strong>Message d’erreur</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Err 84</td><td>LCP comm. lost</td><td>La communication entre le LCP et le variateur est perdue.</td></tr>
<tr><td>Err 85</td><td>Key disabled</td><td>La touche du LCP est désactivée. L’une des touches du LCP a été désactivée dans le groupe de paramètres 0-4* LCP Keypad.</td></tr>
<tr><td>Err 86</td><td>LCP copy failed</td><td>Échec de copie des données. Cette erreur se produit lorsque des données sont copiées du variateur vers le LCP ou du LCP vers le variateur ( paramètre 0-50 LCP Copy ).</td></tr>
<tr><td>Err 88</td><td>Data not compatible</td><td>Données LCP incompatibles. Cette erreur se produit lorsque des données sont en cours de copie du LCP vers le variateur (paramètre 0-50 LCP Copy). Cela provient généralement du déplacement des données entre un variateur et un LCP présen-tant de grandes différences au niveau du logiciel.</td></tr>
<tr><td>Err 89</td><td>Read only</td><td>Paramètre en lecture seule. Une action est émise via le LCP pour écrire une valeur dans un paramètre en lecture seule.</td></tr>
<tr><td>Err 90</td><td>Database busy</td><td>La base de données des paramètres du variateur est occupée.</td></tr>
<tr><td>Err 91</td><td>Parameter invalid</td><td>La valeur du paramètre saisie via le LCP n’est pas valide.</td></tr>
<tr><td>Err 92</td><td>Exceeds limits</td><td>La valeur du paramètre saisie via le LCP dépasse les limites.</td></tr>
<tr><td>Err 93</td><td>Motor is running</td><td>La copie LCP ne peut pas être réalisée lorsque le variateur est en fonctionnement.</td></tr>
<tr><td>Err 95</td><td>Not while running</td><td>Le paramètre ne peut pas être modifié tant que le variateur est en marche.</td></tr>
<tr><td>Err 96</td><td>Password rejected</td><td>Le mot de passe saisi via le LCP est incorrect.</td></tr>
</table>
</div>

<span id="page-223"></span>
