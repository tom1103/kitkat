# 6.7.3 5-3* Sorties digitales

Les deux sorties digitales statiques sont communes aux bornes 27 et 29. Régler la fonction E/S de la borne 27 dans le paramètre 5-01 Mode born.27 et la fonction E/S de la borne 29 dans le paramètre 5-02 Mode born.29.

**REMARQUE**

Les paramètres de ce groupe ne peuvent pas être réglés lorsque le moteur est en marche.

<span id="page-168"></span>

**Tableau 30: Sorties digitales, descriptions des fonctions**

|**Option**||**Fonction**|
|---|---|---|
|[0]|Inactif|Valeur par défaut pour toutes les sorties digitales et sorties relais.|
|[1]|Comm.prete|La carte de commande est prête.|
|[2]|Variateur prêt|Le variateur est prêt à fonctionner et applique un signal<br>d’alimentation à la carte de commande.|
|[3]|Var.prêt en ctrl.dist.|Le variateur est prêt à fonctionner et est en mode Auto on.|
|[4]|Attente/pas d’avert.|Le variateur est prêt à fonctionner. Aucune commande de démar-<br>rage ou d’arrêt n’a été donnée (démarrage/désactivé). Il n’y a pas<br>d’avertissements.|
|[5]|Fonctionne|Le moteur fonctionne, et le couple de l’arbre est présent.|
|[6]|Fonction./pas d’avert.|Le moteur fonctionne à la vitesse de référence. Il n’y a pas<br>d’avertissements.|
|[8]|F.sur réf/pas avert.|Le moteur fonctionne à la vitesse de référence. Il n’y a pas<br>d’avertissement.|
|[9]|Alarme|Une alarme active la sortie. Il n’y a pas d’avertissement.|
|[10]|Alarme ou avertis.|La sortie est activée par une alarme ou un avertissement.|
|[11]|À la limite du couple|La limite de couple définie dans leparamètre 4-16 Mode moteur<br>limite coupleou leparamètre 4-17 Mode générateur limite couple<br>a été dépassée.|
|[12]|Hors gamme courant|Le courant du moteur n’est pas dans la plage définie dans le<br>paramètre 4-18 Limite courant.|
|[13]|Courant inf. bas|Le courant du moteur est inférieur à celui défini auparamètre 4-50<br>Avertis. courant bas.|
|[14]|Courant sup. haut|Le courant du moteur est supérieur à celui défini auparamètre<br>4-51 Avertis. courant haut.|
|[15]|Hors plage de vitesse|La fréquence de sortie est inférieure au réglage défini au<br>paramètre 4-52 Avertis. vitesse basseet auparamètre 4-53 Avertis.<br>vitesse haute.|
|[16]|Vitesse inf. basse|La fréquence de sortie est inférieure au réglage défini au<br>paramètre 4-52 Avertis. vitesse basse.|
|[17]|Vitesse sup. haute|La fréquence de sortie est supérieure à la valeur définie au<br>paramètre 4-53 Avertis. vitesse haute.|
|[18]|Hors gamme retour|Le signal de retour est en dessous de la limite définie au<br>paramètre 4-56 Avertis.retour baset auparamètre 4-57<br>Avertis.retour haut.|
|[19]|Inf.retour bas|Le signal de retour est en dessous de la limite définie au<br>paramètre 4-56 Avertis.retour bas.|
|[20]|Sup.retour haut|Le signal de retour est au-dessus de la limite définie auparamètre<br>4-57 Avertis.retour haut.|
|[21]|Avertis.thermiq.|L’avertissement thermique s’allume lorsque la limite de tempéra-<br>ture est dépassée dans le moteur, le variateur, la résistance de frei-<br>nage ou la thermistance.|

<span id="page-169"></span>

|Description des paramètres < VLT® HVAC Drive FC 102 < Guide de programmation|
|---|

|**Tableau 30: Sorties digitales, descriptions des fonctions -**(suite)|
|---|

|**Option**||**Fonction**|
|---|---|---|
|[25]|Inverse|Le moteur fonctionne (ou est prêt à fonctionner) dans le sens ho-<br>raire lorsque le niveau logique est 0 et fonctionne dans le sens an-<br>tihoraire lorsque le niveau logique est 1. La sortie change lorsque<br>le signal d’inversion est appliqué.|
|[26]|Bus OK|Active un échange de données au niveau du port de communica-<br>tion série (absence de temporisation).|
|[27]|Limite couple & arrêt|Utilisé pour l’arrêt en roue libre et dans des conditions de limite de<br>couple. Le signal a le niveau logique 0 si le variateur, en limite de<br>couple, a reçu un signal d’arrêt.|
|[28]|Frein ss avertis.|Le frein est actif et il n’y a pas d’avertissements.|
|[29]|Frein prêt sans déf.|Le frein est prêt à fonctionner et il n’y a pas de défauts.|
|[30]|Défaut frein. (IGBT)|La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT<br>de freinage. Cette fonction sert à protéger le variateur en cas de<br>défaut des modules de freinage. Utiliser la sortie/le relais pour<br>couper la tension réseau depuis le variateur.|
|[31]|Relais 123|Le relais est activé lorsque[0] Digital. et mot ctrl.est sélectionné<br>dans le_groupe de paramètres 8-** Comm. et options_.|
|[33]|Arrêt sécurité actif|Indique que la fonction Safe Torque Off (STO) de la borne 37 est<br>activée.|
|[35]|Verrouillage ext.||
|[40]|Hors plage réf.|Actif lorsque la vitesse réelle est hors des réglages définis du<br>paramètre 4-54 Avertis. référence basseet duparamètre Avertis.<br>référence haute.|
|[41]|Inf. réf., bas|Actif lorsque la vitesse réelle est inférieure au réglage de référence<br>de vitesse.|
|[42]|Sup. réf., haut|Actif lorsque la vitesse réelle est supérieure au réglage de réfé-<br>rence de vitesse.|
|[45]|Ctrl bus|Contrôle la sortie via le bus. L’état de la sortie est défini au<br>paramètre 5-90 Ctrl bus sortie dig.&relais. En cas de dépassement<br>de temporisation de perte du bus, l’état de la sortie est conservé.|
|[46]|Ctrl bus, 1 si tempo.|Contrôle la sortie via le bus. L’état de la sortie est défini au<br>paramètre 5-90 Ctrl bus sortie dig.&relais. En cas de temporisation<br>du bus, l’état de la sortie est réglé sur haut (Actif).|
|[47]|Ctrl bus, 0 si tempo.|Contrôle la sortie via le bus. L’état de la sortie est défini au<br>paramètre 5-90 Ctrl bus sortie dig.&relais. En cas de temporisation<br>du bus, l’état de la sortie est réglé sur bas (Inactif).|
|[51]|Contrôle par MCO|Actif lorsqu’un VLT<sup>®</sup>Advanced Cascade Controller MCO 102 or VLT<sup>®</sup><br>Motion Control MCO 305 est connecté. La sortie est contrôlée à<br>partir de l’option.|
|[55]|Sortie impulsions||
|[59]|Remote, enable, no TW||

|AU430028034214fr-000201 > 130R0310 >**169**|
|---|

<span id="page-170"></span>

|**Option**||**Fonction**|
|---|---|---|
|[60]|Comparateur 0|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>0 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[61]|Comparateur 1|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>1 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[62]|Comparateur 2|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>2 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[63]|Comparateur 3|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>3 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[64]|Comparateur 4|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>4 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[65]|Comparateur 5|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>5 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[66]|Comparator 6|Voir le_groupe de paramètres 13-1* Comparateurs_. Si le comparateur<br>6 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[67]|Comparator 7|Voir le_groupe de paramètres 13-1* Comparateurs_. Si le comparateur<br>7 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[68]|Comparator 8|Voir le_groupe de paramètres 13-1* Comparateurs_. Si le comparateur<br>8 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[69]|Comparator 9|Voir le_groupe de paramètres 13-1* Comparateurs_. Si le comparateur<br>9 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[70]|Règle logique 0|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 0 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|
|[71]|Règle logique 1|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 1 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|
|[72]|Règle logique 2|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 2 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|
|[73]|Règle logique 3|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 3 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|

<span id="page-171"></span>

|**Option**||**Fonction**|
|---|---|---|
|[74]|Règle logique 4|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 4 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|
|[75]|Règle logique 5|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 5 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|
|[76]|Logic Rule 6|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 6 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|
|[77]|Logic Rule 7|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 7 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|
|[78]|Logic Rule 8|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 8 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|
|[79]|Logic Rule 9|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle lo-<br>gique 9 est évaluée comme étant vraie, la sortie augmente. Sinon,<br>elle est basse.|
|[80]|Sortie digitale A|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>s’active dès lors que l’action logique avancée[38] Déf. sort. dig. A<br>hautest exécutée. La sortie se désactive dès lors que l’action lo-<br>gique avancée[32] Déf. sort. dig. A basest exécutée.|
|[81]|Sortie digitale B|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>s’active dès lors que l’action logique avancée[39] Déf. sort. dig. B<br>hautest exécutée. La sortie se désactive dès lors que l’action lo-<br>gique avancée[33] Déf. sort. dig. B basest exécutée.|
|[82]|Sortie digitale contr. logique avancé C|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>s’active dès lors que l’action logique avancée[40] Déf. sort. dig. C<br>hautest exécutée. La sortie se désactive dès lors que l’action lo-<br>gique avancée[34] Déf. sort. dig. C basest exécutée.|
|[83]|Sortie digitale contr. logique avancé D|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>s’active dès lors que l’action logique avancée[41] Déf. sort. dig. D<br>hautest exécutée. La sortie se désactive dès lors que l’action lo-<br>gique avancée[35] Déf. sort. dig. D basest exécutée.|
|[84]|Sortie digitale contr. logique avancé E|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>s’active dès lors que l’action logique avancée[42] Déf. sort. dig. E<br>hautest exécutée. La sortie se désactive dès lors que l’action lo-<br>gique avancée[36] Déf. sort. dig. E basest exécutée.|
|[85]|Sortie digitale contr. logique avancé F|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>s’active dès lors que l’action logique avancée[43] Déf. sort. dig. F<br>hautest exécutée. La sortie se désactive dès lors que l’action lo-<br>gique avancée[37] Déf. sort. dig. F basest exécutée.|
|[90]|Impuls. compteur kWh|Envoie une impulsion (largeur d’impulsion de 200 ms) à la borne<br>de sortie lorsque le compteur kWh change (paramètre 15-02<br>Compteur kWh).|

<span id="page-172"></span>

|**Option**||**Fonction**|
|---|---|---|
|[150]|CBM warning||
|[151]|ATEX ETR cur. alarm|Sélectionnable si leparamètre 1-90 Protect. thermique mot.est ré-<br>glé sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 164, ATEX<br>ETR cur.lim.alarmest active, la sortie est 1.|
|[152]|ATEX ETR freq.alarm|Sélectionnable si leparamètre 1-90 Protect. thermique mot.est ré-<br>glé sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 166, ATEX<br>ETR freq.lim.alarmest active, la sortie est 1.|
|[153]|ATEX ETR cur.warning|Sélectionnable si leparamètre 1-90 Protect. thermique mot.est ré-<br>glé sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 163, ATEX<br>ETR cur.lim.warningest active, la sortie est 1.|
|[154]|ATEX ETR freq.warning|Sélectionnable si leparamètre 1-90 Protect. thermique mot.est ré-<br>glé sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 165, ATEX<br>ETR freq.lim.warningest active, la sortie est 1.|
|[160]|Pas d’alarme|La sortie est haute en l’absence d’alarmes.|
|[161]|Fonct. inversé|La sortie est haute dès lors que le variateur fonctionne dans le<br>sens antihoraire (produit logique des bits d’état Fonctionne ET In-<br>verse).|
|[163]|Capteur de pression||
|[165]|Référence locale act.|La sortie est haute lorsque leparamètre 3-13 Type référenceest ré-<br>glé sur[2] Localou lorsque leparamètre 3-13 Type référenceest<br>réglé sur[0] Mode hand/autoalors que le LCP est en mode Hand<br>on.|
|[166]|Réf.dist.active|La sortie est haute si leparamètre 3-13 Type référenceest réglé sur<br>[1] A distanceou[0] Mode hand/autoalors que le LCP est en mode<br>Auto on.|
|[167]|Ordre dém. actif|La sortie est haute dès lors qu’il existe une commande de démar-<br>rage active (via l’entrée digitale, le raccordement du bus, [Hand<br>On] ou [Auto On]) et qu’aucune commande d’arrêt n’est active.|
|[168]|Hand/Off|La sortie est haute dès lors que le variateur est en mode Hand on<br>(comme indiqué par le voyant LED au-dessus de [Hand On]).|
|[169]|Mode automatique|La sortie est haute dès lors que le variateur est en mode Auto on<br>(comme indiqué par le voyant LED au-dessus de [Auto On]).|
|[173]|10Wh counter pulse||
|[178]|RS Flipflop 8||
|[179]|RS Flipflop 9||
|[180]|Déf. horloge|La fonction d’horloge a été réinitialisée à la valeur par défaut<br>(01-01-2000) suite à une panne d’alimentation.|
|[181]|Maintenance prév.|Des événements de maintenance préventive programmés dans<br>leparamètre 23-10 Élément entretenuont dépassé le délai prévu<br>pour l’action spécifiée dans leparamètre 23-11 Action de mainten.|

<span id="page-173"></span>

|**Option**||**Fonction**|
|---|---|---|
|[188]|Connex° condens. AHF|Les condensateurs s’activent à 20 % (une hystérésis de 50 %<br>donne un intervalle de 10 à 30 %). Les condensateurs se décon-<br>nectent en dessous de 10 %. La temporisation de coupure est de<br>10 s et redémarre si la puissance nominale dépasse 10 % pendant<br>ce temps. Leparamètre 5-80 Temporisation reconnex° condens.<br>AHFsert à garantir une période d’inactivité minimale pour les<br>condensateurs.|
|[189]|Commde ventil. ext.|La logique interne de la commande du ventilateur interne est<br>transférée à cette sortie pour permettre la commande d’un venti-<br>lateur externe (utile pour le refroidissement par gaine HP).|
|[190]|Abs. de débit||
|[191]|Pompe à sec||
|[192]|Fin de courbe||
|[193]|Mode veille|Le variateur/système est passé en mode veille. Voir le_groupe de_<br>_paramètres 22-4* Mode veille_.|
|[194]|Courroie cassée|Une condition de courroie cassée a été détectée. Cette fonction<br>doit être activée auparamètre 22-60 Fonct.courroi.cassée.|
|[195]|Bipasse vanne contrôle||
|[196]|Mode incendie|Le variateur fonctionne en mode incendie. Voir le_groupe de para-_<br>_mètres 24-0* Mode incendie_.|
|[197]|Fire mode was act.|Le variateur a fonctionné en mode incendie. Dans la version logi-<br>cielle 7.3x, cette sortie est uniquement active une minute après<br>l’arrêt du mode incendie. Voir le_groupe de paramètres 24-0* Mode_<br>_incendie_.|
|[198]|Bipasse variateur|À utiliser comme signal pour activer un bipasse électromécanique<br>externe qui commute le moteur sur le réseau. Voir le_groupe de pa-_<br>_ramètres 24-1* Bipasse variateur_.|
|||**REMARQUE**|
|||En cas d’activation de la fonction bipasse variateur, le<br>variateur n’est plus certifié pour l’utilisation de la fonction<br>Safe Torque Off dans les versions qui la comportent.|
|[200]|Pleine capacité|Toutes les pompes à pleine vitesse|
|[201]|Pompe 1 en fct|Au moins une des pompes commandées par le contrôle en cas-<br>cade est en cours de fonctionnement. La fonction dépend égale-<br>ment duparamètre 25-06 Nb de pompes. Si elle est définie sur[0]<br>Non, alors la pompe 1 fait référence à la pompe contrôlée par le<br>relais 1, etc. Si elle est définie sur[1] Oui, la pompe 1 fait référence<br>à la pompe contrôlée par le variateur uniquement (sans implica-<br>tion des relais intégrés) et la pompe 2 fait référence à la pompe<br>contrôlée par le relais 1.|
|[202]|Pompe 2 en fct|Voir[201] Pompe 1 en fct.|
|[203]|Pompe 3 en fct|Voir[201] Pompe 1 en fct.|

<span id="page-174"></span>

|**Option**||**Fonction**|
|---|---|---|
|[234]|PE power off||
|[236]|Ext. CL 1 on ref||
|[237]|Ext. CL 2 on ref||
|[238]|Ext. CL 3 on ref||
|[240]|RS Flipflop 0|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[241]|RS Flipflop 1|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[242]|RS Flipflop 2|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[243]|RS Flipflop 3|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[244]|RS Flipflop 4|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[245]|RS Flipflop 5|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[246]|RS Flipflop 6|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[247]|RS Flipflop 7|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[249]|Fire M. OPR. unextected|L’entrée du mode incendie ou l’arrêt de sécurité ne fonctionne pas<br>comme prévu, par exemple, la surveillance zéro signal sur une en-<br>trée analogique est activée.|
|[250]|Limites du mode incendie|Pendant le fonctionnement en mode incendie, une des alarmes<br>critiques a été activée et supprimée par le mode incendie. Cela<br>peut entraîner une réduction des performances du variateur et de<br>la durée de vie prévue avant qu’un entretien ne soit nécessaire.|
|[254]|Test du mode incendie|Le mode incendie est activé dans un mode de test spécial où le va-<br>riateur s’arrête à toutes les alarmes.|

**Tableau 31: Réglages de pompe**

|**Réglage dans le**_groupe de paramètres 5-3*_|**Réglage dans le**paramètre 25-0|6 Nb de pompes|
|---|---|---|
|_Digital Outputs_|||
||[0] Non|[1]**oui**|
|[200] Pompe 1 en fct|Contrôlé par relais 1.|Contrôlé par variateur.|
|[201] Pompe 2 en fct|Contrôlé par relais 2.|Contrôlé par relais 1.|
|[202] Pompe 3 en fct|Contrôlé par relais 3.|Contrôlé par relais 2.|

### 5-30 S.digit.born.27

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la fonction dans la plage de sorties digitales disponibles. Toutes les fonctions sont décrites dans le <u>Tableau 30.</u>

<span id="page-175"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif||
|[1]|Comm.prete||
|[2]|Variateur prêt||
|[3]|Roue libre NF||
|[4]|Attente/pas d’avert.||
|[5]|Fonctionne||
|[6]|Fonction./pas d’avert.||
|[8]|F.sur réf/pas avert.||
|[9]|Alarme||
|[10]|Alarme ou avertis.||
|[11]|À la limite du couple||
|[12]|Hors gamme courant||
|[13]|Courant inf. bas||
|[14]|Courant sup. haut||
|[15]|Hors plage de vitesse||
|[16]|Vitesse inf. basse||
|[17]|Vitesse sup. haute||
|[18]|Hors gamme retour||
|[19]|Inf.retour bas||
|[20]|Sup.retour haut||
|[21]|Avertis.thermiq.||
|[25]|Inverse||
|[26]|Bus OK||
|[27]|Limite couple & arrêt||
|[28]|Frein ss avertis.||
|[29]|Frein prêt sans déf.||
|[30]|Défaut frein. (IGBT)||
|[31]|Relais 123||
|[33]|Arrêt sécurité actif||
|[35]|Verrouillage ext.||
|[40]|Hors plage réf.||
|[41]|Inf. réf., bas||
|[42]|Sup. réf., haut||
|[45]|Ctrl bus||
|[46]|Ctrl bus, 1 si tempo.||
|[47]|Ctrl bus, 0 si tempo.||
|[51]|Contrôle par MCO||

<span id="page-176"></span>

|**Option**|**Nom**<br>**Description**|
|---|---|
|[55]|Sortie impulsions|
|[59]|Remote,enable,no TW|
|[60]|Comparateur 0|
|[61]|Comparateur 1|
|[62]|Comparateur 2|
|[63]|Comparateur 3|
|[64]|Comparateur 4|
|[65]|Comparateur 5|
|[66]|Comparator 6|
|[67]|Comparator 7|
|[68]|Comparator 8|
|[69]|Comparator 9|
|[70]|Règle logique 0|
|[71]|Règle logique 1|
|[72]|Règle logique 2|
|[73]|Règle logique 3|
|[74]|Règle logique 4|
|[75]|Règle logique 5|
|[76]|Logic Rule 6|
|[77]|Logic Rule 7|
|[78]|Logic Rule 8|
|[79]|Logic Rule 9|
|[80]|Sortie digitale A|
|[81]|Sortie digitale B|
|[82]|Sortie digitale contr. logique avancé C|
|[83]|Sortie digitale contr. logique avancé D|
|[84]|Sortie digitale contr. logique avancé E|
|[85]|Sortie digitale contr. logique avancé F|
|[90]|Impuls. compteur kWh|
|[151]|ATEX ETR cur. alarm|
|[152]|ATEX ETR freq. alarm|
|[153]|ATEX ETR cur. warning|
|[154]|ATEX ETR freq. warning|
|[160]|Pas d’alarme|
|[161]|Fonct. inversé|
|[163]|Capteur de pression|
|[165]|Référence locale act.|

<span id="page-177"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[166]|Réf.dist.active||
|[167]|Ordre dém. actif||
|[168]|Hand/Off||
|[169]|Mode automatique||
|[173]|10Wh counter pulse||
|[178]|RS Flipflops 8||
|[179]|RS flipflops 9||
|[180]|Déf. horloge||
|[181]|Maintenance prév.||
|[188]|Connex condens. AHF||
|[189]|Commde ventil. ext.||
|[190]|Abs. de débit||
|[191]|Pompe à sec||
|[192]|Fin de courbe||
|[193]|Mode veille||
|[194]|Courroie cassée||
|[195]|Bipasse vanne contrôle||
|[196]|Mode incendie||
|[197]|Fire mode was act.||
|[198]|Bipasse variateur||
|[200]|Pleine capacité||
|[201]|Pompe 1 en fct||
|[202]|Pompe 2 en fct||
|[203]|Pompe 3 en fct||
|[234]|PE power off||
|[236]|Ext. CL 1 on ref||
|[237]|Ext. CL 2 on ref||
|[238]|Ext. CL 3 on ref||
|[240]|RS Flipflop 0||
|[241]|RS Flipflop 1||
|[242]|RS Flipflop 2||
|[243]|RS Flipflop 3||
|[244]|RS Flipflop 4||
|[245]|RS Flipflop 5||
|[246]|RS Flipflop 6||
|[247]|RS Flipflop 7||
|[249]|Fire m. OPR unexpected||

<span id="page-178"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[250]|Limites du mode incendie||
|[254]|Test du mode incendie||

#### 5-31 S.digit.born.29

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les options de ce paramètre sont les mêmes que celles du paramètre 5-30 S.digit.born.27.

#### 5-32 S.digit.born. X30/6 (MCB 101)

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre est actif lorsque le module d’option VLT® General Purpose I/O MCB 101 est installé sur le variateur. Les options de ce paramètre sont les mêmes que celles du paramètre 5-30 S.digit.born.27.

#### 5-33 S.digit.born. X30/7 (MCB 101)

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre est actif lorsque le module d’option VLT® General Purpose I/O MCB 101 est installé sur le variateur. Les options de ce paramètre sont les mêmes que celles du paramètre 5-30 S.digit.born.27.
