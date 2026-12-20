# 4.13 Paramètres : 13- Logique avancée

|**13-00  SL**|**Controller Mode**|
|---|---|
|**Option:**|**Fonction:**|
|[0]*<br>Off|Désactive le contrôleur logique avancé.|
|[1]<br>On|Active le contrôleur logique avancé.|

|**13-01  Sta**|**rt Event**|
|---|---|
|Sélectionner<br>logique ava<br>**Option:**|la condition (VRAI ou FAUX) qui active le contrôleur<br>ncé.<br>**Fonction:**|
|[0]|False|
|[1]|True|
|[2]|Running|
|[3]|In range|
|[4]|On reference|
|[7]|Out of current range|
|[8]|Below I low|
|[9]|Above I high|
|[16]|Thermal warning|
|[17]|Mains out of range|
|[18]|Reversing|
|[19]|Warning|
|[20]|Alarm (trip)|
|[21]|Alarm (trip lock)|
|[22]|Comparator 0|
|[23]|Comparator 1|
|[24]|Comparator 2|
|[25]|Comparator 3|
|[26]|Logic rule 0|
|[27]|Logic rule 1|
|[28]|Logic rule 2|
|[29]|Logic rule 3|

|**13-01  Star**|**t Event**|
|---|---|
|Sélectionner|la condition (VRAI ou FAUX) qui active le contrôleur|
|<br>logique avan|<br>cé.|
|**Option:**|**Fonction:**|
|[33]|Digital input DI18|
|[34]|Digital input DI19|
|[35]|Digital input DI27|
|[36]|Digital input DI29|
|[39]*|Start command|
|[40]|Drive stopped|
|[42]|Auto Reset Trip|
|[50]|Comparator 4|
|[51]|Comparator 5|
|[60]|Logic rule 4|
|[61]|Logic rule 5|
|[83]|Broken Belt|
|**13-02  Stop**|**Event**|
|Sélectionner|la condition (vrai ou faux) qui désactive le|
|contrôleur lo|gique avancé.|
|**Option:**|**Fonction:**|
|[0]|False|
|[1]|True|
|[2]|Running|
|[3]|In range|
|[4]|On reference|
|[7]|Out of current range|
|[8]|Below I low|
|[9]|Above I high|
|[16]|Thermal warning|
|[17]|Mains out of range|
|[18]|Reversing|
|[19]|Warning|
|[20]|Alarm (trip)|
|[21]|Alarm (trip lock)|
|[22]|Comparator 0|
|[23]|Comparator 1|
|[24]|Comparator 2|
|[25]|Comparator 3|
|[26]|Logic rule 0|
|[27]|Logic rule 1|
|[28]|Logic rule 2|
|[29]|Logic rule 3|
|[30]|SL Time-out 0|
|[31]|SL Time-out 1|
|[32]|SL Time-out 2|
|[33]|Digital input DI18|
|[34]|Digital input DI19|
|[35]|Digital input DI27|
|[36]|Digital input DI29|
|[39]|Start command|
|[40]*|Drive stopped|
|[42]|Auto Reset Trip|
|[50]|<br>Comparator 4|

<span id="page-84"></span>

![](../_img/p0084-03.png){width=658px}

<span id="page-85"></span>

![](../_img/p0085-03.png){width=658px}

<span id="page-86"></span>

![](../_img/p0086-03.png){width=658px}

<span id="page-87"></span>

|**13-**|**51  SL Contro**|**ller Eve**|**nt**|**13-5**|**2  SL Contro**|**ller Action**|
|---|---|---|---|---|---|---|
|**Op**|**tion:**||**Fonction:**|**Opt**|**ion:**|**Fonction:**|
|[20]|Alarm (trip)|||||provenant des entrées digitales ou d'un bus|
|[21]|Alarm (trip lo|ck)||||de terrain.|
|[22]|Comparator 0|||[5]|Select set-up|Passe le process actif (paramétre 0-10 Active|
|[23]<br>|Comparator 1<br>||||4|Set-up) sur 4. Si l'on modifie le process, il<br>|
|[24]|Comparator 2|||||fusionne avec d'autres ordres de process|
|[25]|Comparator 3|||||provenant des entrées digitales ou d'un bus|
|[26]|Logic rule 0|||||de terrain.|
|[27]<br>|Logic rule 1<br>|||[10]|Select preset|Sélectionner la référence prédéfinie 0. Si l'on|
|[28]|Logic rule 2||||ref 0|modifie la référence prédéfinie active elle|
|[29]|Logic rule 3|||||i   i ,<br>fusionne avec d'autres ordres de référence|
|[30]|SL Time-out 0|||||prédéfinie provenant des entrées digitales ou|
|[31]|SL Time-out 1|||||d'un bus de terrain.|
|[32]<br>|SL Time-out 2<br>|<br>||[11]|Select preset|Sélectionne la référence prédéfinie 1. Si l'on|
|[33]|Digital input<br>|DI18<br>|||ref 1|modifie la référence prédéfinie active, elle|
|[34]<br>|Digital input<br>|DI19<br>||||fusionne avec d'autres ordres de référence|
|[35]|Digital input|DI27||||prédéfinie provenant des entrées digitales ou|
|[36]|Digital input|DI29||||i<br>d'un bus de terrain.|
|[39]|Start comman|d||[12]|Select reset|Sélectionne la référence rédéfinie 2 Si l'on|
|[40]|Drive stopped||||p|pi .|
|[42]|<br>Auto Reset Tri|<br>p|||ref 2|modifie la référence prédéfinie active, elle<br>fusionne avec d'autres ordres de référence|
|[50]|Comparator 4|||||prédéfinie provenant des entrées digitales ou|
|[51]<br>|Comparator 5<br>|||||d'un bus de terrain.|
|[60]<br>[61]|Logic rule 4<br>Li l 5|||[13]|Select preset|Sélectionne la référence prédéfinie 3. Si l'on|
||ogc rue||||f 3|difi l éfé édéfii ti ll|
|[70]|SL Time-out 3||||re|moie a rrence prine acve, ee|
|[71]|<br>SL Time-out 4|<br>||||fusionne avec d'autres ordres de référence<br>i|
|[72]|SL Time-out 5|||||prédéfinie provenant des entrées digitales ou<br>'|
|[73]|SL Time-out 6|||||dun bus de terrain.|
|[74]|SL Time-out 7|||[14]|Select preset<br>|Sélectionne la référence prédéfinie 4. Si l'on<br>i   i|
||||||ref 4|modifie la référence prédéfinie active, elle|
|[83]|Broken Belt|||||i   i<br>fusionne avec d'autres ordres de référence|
|**13-**|**52  SL Contro**|**ller Act**|**ion**|||prédéfinie provenant des entrées digitales ou|
|**Op**|**tion:**|**Fonct**|**ion:**|||d'un bus de terrain.|
|[0]*|Disabled|Sélectio|nner l'action correspondant à|[15]|Select preset|Sélectionne la référence prédéfinie 5. Si l'on|
|||l'événe<br>lorsque   i<br>paramé<br>évalué|ment SLC. Les actions sont exécutées<br>l'événement correspondant (défini au<br>tre 13-51 SL Controller Event) est<br>comme étant vrai.||ref 5|modifie la référence prédéfinie active, elle<br>fusionne avec d'autres ordres de référence<br>prédéfinie provenant des entrées digitales ou<br>d'un bus de terrain.|
|[1]|No action|||[16]|Select preset|Sélectionne la référence prédéfinie 6. Si l'on|
|[2]|Select set-up|Passe le|process actif (paramétre 0-10 Active||ref 6|modifie la référence prédéfinie active, elle|
||1|Set-up)     i|sur 1. Si l'on modifie le process, il|||fusionne avec d'autres ordres de référence|
|||fusionn|e avec d'autres ordres de process|||prédéfinie provenant des entrées digitales ou|
|||<br>proven|<br>ant des entrées digitales ou d'un bus|||d'un bus de terrain.|
|||de terra|in.|[17]|Select preset|Sélectionne la référence prédéfinie 7. Si l'on|
|[3]|Select set-up<br>2|Passe le<br>Set-up)     i<br>fusionn<br>proven|process actif (paramétre 0-10 Active<br>sur 2. Si l'on modifie le process, il<br>e avec d'autres ordres de process<br>ant des entrées digitales ou d'un bus||<br>ref 7|i<br>modifie la référence prédéfinie active, elle<br>fusionne avec d'autres ordres de référence<br>prédéfinie provenant des entrées digitales ou<br>d'un bus de terrain.|
|||de terra|in.|[18]|Select ramp|Sélectionne la rampe 1.|
|[4]|Select set-up|Passe le|process actif (paramétre 0-10 Active||1||
||3|Set-up)     i<br>fusionn|sur 3. Si l'on modifie le process, il<br>e avec d'autres ordres de process|[19]|Select ramp<br>2|Sélectionne la rampe 2.|

<span id="page-88"></span>

|**13-**|**52  SL Contro**|**ller Action**|**13-52  SL Co**|**ntroller Action**|
|---|---|---|---|---|
|**Opt**|**ion:**|**Fonction:**|**Option:**|**Fonction:**|
|[22]|Run|Émet un ordre de démarrage à destination<br>du variateur de fréquence.|[74]<br>Start Time|r 7<br>Voir leparamétre 13-20 SL Controller Timer<br>pour une description plus complète.|
|[23]|Run reverse|Émet un ordre de démarrage inversé à<br>destination du variateur de fréquence.|||
|[24]|Stop|Émet un ordre d'arrêt à destination du<br>variateur de fréquence.|||
|[25]|Qstop|Émet un ordre d'arrêt rapide à destination du<br>variateur de fréquence.|||
|[26]|DC Brake|Émet un ordre de freinage CC à destination<br>du variateur de fréquence.|||
|[27]|Coast|Le variateur de fréquence passe en roue libre<br>immédiatement. Tous les ordres d'arrêt, y<br>compris celui de roue libre, arrêtent le SLC.|||
|[28]|Freeze<br>output|Gèle la sortie du variateur de fréquence.|||
|[29]|Start timer 0|Voir leparamétre 13-20 SL Controller Timer<br>pour une description plus complète.|||
|[30]|Start timer 1|Voir leparamétre 13-20 SL Controller Timer<br>pour une description plus complète.|||
|[31]|Start timer 2|Voir leparamétre 13-20 SL Controller Timer<br>pour une description plus complète.|||
|[32]|Set digital<br>out A low|Toute sortie avec sortie SL A est basse.|||
|[33]|Set digital<br>out B low|Toute sortie avec sortie SL B est basse.|||
|[34]|Set digital<br>out C low|Toute sortie avec sortie SL C est basse.|||
|[35]|Set digital<br>out D low|Toute sortie avec sortie SL D est basse.|||
|[38]|Set digital<br>out A high|Toute sortie avec sortie SL A est haute.|||
|[39]|Set digital<br>out B high|Toute sortie avec sortie SL B est haute.|||
|[40]|Set digital<br>out C high|Toute sortie avec sortie SL C est haute.|||
|[41]|Set digital<br>out D high|Toute sortie avec sortie SL D est haute.|||
|[60]|Reset<br>Counter A|Réinitialise le compteur A sur 0.|||
|[61]|Reset<br>Counter B|Réinitialise le compteur B sur 0.|||
|[70]|Start Timer 3|Voir leparamétre 13-20 SL Controller Timer<br>pour une description plus complète.|||
|[71]|Start Timer 4|Voir leparamétre 13-20 SL Controller Timer<br>pour une description plus complète.|||
|[72]|Start Timer 5|Voir leparamétre 13-20 SL Controller Timer<br>pour une description plus complète.|||
|[73]|Start Timer 6|Voir leparamétre 13-20 SL Controller Timer<br>pour une description plus complète.|||

<span id="page-89"></span>
