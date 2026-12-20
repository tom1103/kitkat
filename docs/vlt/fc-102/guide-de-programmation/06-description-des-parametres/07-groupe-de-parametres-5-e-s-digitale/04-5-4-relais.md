# 6.7.4 5-4* Relais

Paramètres de configuration des fonctions de temporisation et de sortie des relais.

### 5-40 Fonction relais

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option, tableau [9]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner des options pour définir la fonction des relais. Standard : Relais 1 [0], Relais 2 [1]. Lorsque le VLT® Extended Relay Card MCB 113 est installé : Relais 3 [2], Relais 4 [3], Relais 5 [4], Relais 6 [5]. Lorsque le VLT® Relay Card MCB 105 est installé : Relais 7 [6], Relais 8 [7], Relais 9 [8].

<span id="page-179"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif|Toutes les sorties digitales et relais sont réglées par défaut sur<br>Inactif.|
|[1]|Comm.prete|La carte de commande est prête.|
|[2]|Variateur prêt|Le variateur est prêt à fonctionner. Les alimentations réseau et<br>commande sont correctes.|
|[3]|Var.prêt en ctrl.dist.|Le variateur est prêt à fonctionner et est en mode Auto on.|
|[4]|Attente/pas d’avert.|Le variateur est prêt à fonctionner. Aucune commande de<br>démarrage ou d’arrêt n’a été donnée (démarrage/désactivé). Il n’y<br>a pas d’avertissements.|
|[5]|Fonctionne|Le moteur fonctionne et le couple de l’arbre est présent.|
|[6]|Fonction./pas d’avert.|La fréquence de sortie est supérieure à celle définie auparamètre<br>1-81 Vit. min. pour fonct. à l’arrêt [tr/min]. Le moteur fonctionne et<br>il n’y a pas d’avertissements.|
|[8]|F.sur réf/pas avert.|Le moteur fonctionne à la vitesse de référence. Pas<br>d’avertissements.|
|[9]|Alarme|Une alarme active la sortie. Pas d’avertissements.|
|[10]|Alarme ou avertis.|La sortie est activée par une alarme ou un avertissement.|
|[11]|À la limite du couple|La limite de couple définie auparamètre 4-16 Mode moteur limite<br>coupleouparamètre 4-17 Mode générateur limite couplea été<br>dépassée.|
|[12]|Hors gamme courant|Le courant du moteur n’est pas dans la plage définie dans le<br>paramètre 4-18 Limite courant.|
|[13]|Courant inf. bas|Le courant du moteur est inférieur à celui défini auparamètre 4-50<br>Avertis. courant bas.|
|[14]|Courant sup. haut|Le courant du moteur est supérieur à celui défini auparamètre<br>4-51 Avertis. courant haut.|
|[15]|Hors plage de vitesse|La vitesse/fréquence de sortie n’est pas dans la plage de<br>fréquences définie dans leparamètre 4-52 Avertis. vitesse basseet<br>dans leparamètre 4-53 Avertis. vitesse haute.|
|[16]|Vitesse inf. basse|La fréquence de sortie est inférieure à la valeur définie au<br>paramètre 4-52 Avertis. vitesse basse.|
|[17]|Vitesse sup. haute|La fréquence de sortie est supérieure à la valeur définie au<br>paramètre 4-53 Avertis. vitesse haute.|
|[18]|Hors gamme retour|Le signal de retour n’est pas dans la plage de fréquences définie<br>dans le paramètre4-56 Avertis.retour baset dans leparamètre<br>4-57 Avertis.retour haut.|
|[19]|Inf.retour bas|Le signal de retour est en dessous de la limite définie au<br>paramètre 4-56 Avertis.retour bas.|
|[20]|Sup.retour haut|Le signal de retour est au-dessus de la limite définie auparamètre<br>4-57 Avertis.retour haut.|
|[21]|Avertis.thermiq.|L’avertissement thermique apparait lorsque la limite de<br>température est dépassée dans le moteur, le variateur, la<br>résistance de freinage ou la thermistance raccordée.|

![](../../_img/p0179-02.png){width=720px}

<span id="page-180"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[25]|Inverse|Le moteur fonctionne (ou est prêt à fonctionner) dans le sens<br>horaire lorsque le niveau logique est 0 et dans le sens antihoraire<br>lorsque le niveau logique est 1. La sortie change dès que le signal<br>d’inversion est appliqué.|
|[26]|Bus OK|Active un échange de données au niveau du port de<br>communication série (absence de temporisation).|
|[27]|Limite couple & arrêt|À utiliser lors d’un arrêt en roue libre en condition de limite de<br>couple. Si le variateur se trouve en limite de couple alors qu’il a<br>reçu un signal d’arrêt, le signal a le niveau logique 0.|
|[28]|Frein ss avertis.|Le frein est actif et il n’y a pas d’avertissements.|
|[29]|Frein prêt sans déf.|Le frein est prêt à fonctionner et il n’y a pas d’erreurs.|
|[30]|Défaut frein. (IGBT)|La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT<br>de freinage. Cette fonction sert à protéger le variateur en cas de<br>défaut du module de freinage. Utiliser la sortie digitale/le relais<br>pour couper la tension réseau du variateur.|
|[31]|Relais 123|La sortie digitale/le relais est activé lorsque[0] Digital. et mot<br>ctrl.a été sélectionné dans le_groupe de paramètres 8-** Comm. et_<br>_options_.|
|[33]|Arrêt sécurité actif|Indique que la fonction Safe Torque Off de la borne 37 a été<br>activée.|
|[35]|Verrouillage ext.|La fonction de verrouillage externe a été activée via l’une des<br>entrées digitales.|
|[36]|Mot contrôle bit 11|Active le relais 1 par mot de contrôle depuis le bus de terrain. Pas<br>d’autre impact fonctionnel sur le variateur. Application typique :<br>contrôle d’un dispositif auxiliaire à partir du bus de terrain.<br>La fonction est valide lorsque[0] Profil FCest sélectionné au<br>paramètre 8-10 Profil mot contrôle.|
|[37]|Mot contrôle bit 12|Active le relais 2 par mot de contrôle depuis le bus de terrain. Pas<br>d’autre impact fonctionnel sur le variateur. Application typique :<br>contrôle d’un dispositif auxiliaire à partir du bus de terrain.<br>La fonction est valide lorsque[0] Profil FCest sélectionné au<br>paramètre 8-10 Profil mot contrôle.|
|[40]|Hors plage réf.|Actif lorsque la vitesse réelle est hors des réglages définis dans les<br>paramètres 4-54 Avertis. vitesse basseà4-55 Avertis. référence<br>haute.|
|[41]|Inf. réf., bas|Actif lorsque la vitesse réelle est inférieure au réglage de référence<br>de vitesse.|
|[42]|Sup. réf., haut|Actif lorsque la vitesse réelle est supérieure au réglage de<br>référence de vitesse.|
|[45]|Ctrl bus|Contrôle la sortie digitale/le relais via le bus. L’état de la sortie est<br>défini auparamètre 5-90 Ctrl bus sortie dig.&relais. L’état de la<br>sortie est conservé en cas de temporisation du bus.|
|[46]|Ctrl bus, 1 si tempo.|Contrôle la sortie via le bus. L’état de la sortie est défini au<br>paramètre 5-90 Ctrl bus sortie dig.&relais. En cas de temporisation<br>du bus, l’état de la sortie est réglé sur haut (Actif).|

![](../../_img/p0180-02.png){width=701px}

<span id="page-181"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[47]|Ctrl bus, 0 si tempo.|Contrôle la sortie via le bus. L’état de la sortie est défini au<br>paramètre 5-90 Ctrl bus sortie dig.&relais. En cas de temporisation<br>du bus, l’état de la sortie est réglé sur bas (Inactif).|
|[51]|Contrôle par MCO||
|[59]|Remote, enable, no TW||
|[60]|Comparateur 0|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur 0<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[61]|Comparateur 1|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur 1<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[62]|Comparateur 2|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur 2<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[63]|Comparateur 3|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur 3<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[64]|Comparateur 4|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur 4<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[65]|Comparateur 5|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur 5<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[66]|Comparator 6|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparator 6<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[67]|Comparator 7|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparator 7<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[68]|Comparator 8|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparator 8<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[69]|Comparator 9|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparator 9<br>dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[70]|Règle logique 0|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Règle<br>logique 0 dans le SLC est vraie, la sortie augmente. Sinon, elle est<br>basse.|
|[71]|Règle logique 1|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Règle<br>logique 1 dans le SLC est vraie, la sortie augmente. Sinon, elle est<br>basse.|
|[72]|Règle logique 2|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Règle<br>logique 2 dans le SLC est vraie, la sortie augmente. Sinon, elle est<br>basse.|
|[73]|Règle logique 3|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Règle<br>logique 3 dans le SLC est vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[74]|Règle logique 4|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Règle<br>logique 4 dans le SLC est vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[75]|Règle logique 5|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Règle<br>logique 5 dans le SLC est vrai, la sortie augmente. Sinon, elle est<br>basse.|

![](../../_img/p0181-02.png){width=720px}

<span id="page-182"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[76]|Logic Rule 6|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Logic Rule<br>6 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[77]|Logic Rule 7|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Logic Rule<br>7 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[78]|Logic Rule 8|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Logic Rule<br>8 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[79]|Logic Rule 9|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si Logic Rule<br>9 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.|
|[80]|Sortie digitale A|Voir leparamètre 13-52 Action contr. logique avancé. La sortie A<br>est basse sur l’action logique avancée[32] Déf. sort. dig. A bas. La<br>sortie A est haute sur l’action logique avancée[38] Déf. sort. dig. A<br>haut.|
|[81]|Sortie digitale B|Voir leparamètre 13-52 Action contr. logique avancé. La sortie B<br>est basse sur l’action logique avancée[33] Déf. sort. dig. B bas. La<br>sortie B est haute sur l’action logique avancée[39] Déf. sort. dig. B<br>haut.|
|[82]|Sortie digitale contr. logique avancé C|Voir leparamètre 13-52 Action contr. logique avancé. La sortie C<br>est basse sur l’action logique avancée[34] Déf. sort. dig. C bas. La<br>sortie C est haute sur l’action logique avancée[40] Déf. sort. dig. C<br>haut.|
|[83]|Sortie digitale contr. logique avancé D|Voir leparamètre 13-52 Action contr. logique avancé. La sortie D<br>est basse sur l’action logique avancée[35] Déf. sort. dig. D bas. La<br>sortie D est haute sur l’action logique avancée[41] Déf. sort. dig. D<br>haut.|
|[84]|Sortie digitale contr. logique avancé E|Voir leparamètre 13-52 Action contr. logique avancé. La sortie E<br>est basse sur l’action logique avancée[36] Déf. sort. dig. E bas. La<br>sortie E est haute sur l’action logique avancée[42] Déf. sort. dig. E<br>haut.|
|[85]|Sortie digitale contr. logique avancé F|Voir leparamètre 13-52 Action contr. logique avancé. La sortie F<br>est basse sur l’action logique avancée[37] Déf. sort. dig. F bas. La<br>sortie F est haute sur l’action logique avancée[43] Déf. sort. dig. F<br>haut.|
|[150]|CBM warning||
|[151]|ATEX ETR cur. alarm|Sélectionnable si leparamètre 1-90 Protect. thermique mot.est<br>réglé sur[20] ATEX ETRou[21] Advanced ETR. Si l’ alarme 164<br>ATEX ETR cur.lim.alarm est active, la sortie est 1.|
|[152]|ATEX ETR freq. alarm|Sélectionnable si leparamètre 1-90 Protect. thermique mot.est<br>réglé sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 166,<br>ATEX ETR freq.lim.alarmest active, la sortie est 1.|
|[153]|ATEX ETR cur. warning|Sélectionnable si leparamètre 1-90 Protect. thermique mot.est<br>réglé sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 163,<br>ATEX ETR cur.lim.warningest active, la sortie est 1.|
|[154]|ATEX ETR freq. warning|Sélectionnable si leparamètre 1-90 Protect. thermique mot.est<br>réglé sur[20] ATEX ETRou[21] Advanced ETR. Si l’avertissement<br>165 ATEX ETR freq.lim.warningest actif, la sortie est 1.|

![](../../_img/p0182-02.png){width=701px}

<span id="page-183"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[160]|Pas d’alarme|La sortie est haute en l’absence d’alarmes.|
|[161]|Fonct. inversé|La sortie est haute dès lors que le variateur fonctionne dans le<br>sens antihoraire (produit logique des bits d’état Fonctionne ET<br>Inverse).|
|[163]|Capteur de pression||
|[165]|Référence locale act.|La sortie est haute lorsque leparamètre 3-13 Type référenceest<br>réglé sur[2] Localou lorsque leparamètre 3-13 Type référenceest<br>réglé sur[0] Mode hand/autoalors que le LCP est en mode Hand<br>on.|
|[166]|Réf.dist.active|La sortie est haute lorsque leparamètre 3-13 Type référenceest<br>réglé sur[1] A distanceou[0] Mode hand/autoalors que le LCP est<br>en mode Auto on.|
|[167]|Ordre dém. actif|La sortie est haute dès lors qu’il existe une commande de<br>démarrage active (via l’entrée digitale, le raccordement du bus,<br>[Hand On] ou [Auto On]) et qu’aucune commande d’arrêt n’est<br>active.|
|[168]|Hand/Off|La sortie est haute dès lors que le variateur est en mode Hand on<br>(comme indiqué par le voyant LED au-dessus de [Hand On]).|
|[169]|Mode automatique|La sortie est haute dès lors que le variateur est en mode Auto on<br>(comme indiqué par le voyant LED au-dessus de [Auto On]).|
|[173]|10Wh counter pulse||
|[178]|RS Flipflop 8||
|[179]|RS Flipflop 9||
|[180]|Déf. horloge|La fonction d’horloge a été réinitialisée à la valeur par défaut<br>(01-01-2000) suite à une panne d’alimentation.|
|[181]|Maintenance prév.|Au moins un événement de maintenance préventive programmé<br>auparamètre 23-10 Élément entretenua dépassé le délai prévu|
|||pour l’action spécifiée auparamètre 23-22 Maintenance Action.|
|[188]|Connex° condens. AHF||
|[189]|Commde ventil. ext.|La logique interne de la commande du ventilateur interne est<br>transférée à cette sortie pour permettre la commande d’un<br>ventilateur externe (utile pour le refroidissement par gaine HP).|
|[190]|Abs. de débit||
|[191]|Pompe à sec||
|[192]|Fin de courbe||
|[193]|Mode veille|Le variateur/système est passé en mode veille. Voir le_groupe de_<br>_paramètres 22-4* Mode veille_.|
|[194]|Courroie cassée|Une condition de courroie cassée a été détectée. Activer cette<br>fonction dans leparamètre 22-60 Fonct.courroi.cassée.|
|[195]|Bipasse vanne contrôle||
|[196]|Mode incendie|Le variateur fonctionne en mode incendie. Voir le_groupe de_<br>_paramètres 24-0* Mode incendie_.|

![](../../_img/p0183-02.png){width=720px}

<span id="page-184"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[197]|Fire mode was act.|Le variateur a fonctionné en mode incendie. Dans la version<br>logicielle 7.2X, cette sortie est active une minute uniquement<br>après l’arrêt du mode incendie. Voir le_groupe de paramètres 24-0*_<br>_Mode incendie_.|
|[198]|Bipasse variateur|À utiliser comme signal pour activer un bipasse électromécanique<br>externe qui commute le moteur sur le réseau. Voir le_groupe de_<br>_paramètres 24-1* Bipasse variateur_.<br>**REMARQUE**|
|||PERTE DE LA CERTIFICATION<br>En cas d’activation de la fonction bipasse variateur, le<br>variateur n’est plus certifié pour l’utilisation de la fonction<br>Safe Torque Off dans les versions qui la comportent.|
|[211]|Pompe cascade 1||
|[212]|Pompe cascade 2||
|[213]|Pompe cascade 3||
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
|[249]|Fire m OPR unexpected|L’entrée du mode incendie ou l’arrêt de sécurité ne fonctionne<br>pas comme prévu, par exemple, la surveillance zéro signal sur une<br>entrée analogique est activée.|
|[250]|Limites du mode incendie|Pendant le fonctionnement en mode incendie, une des alarmes<br>critiques a été activée et supprimée par le mode incendie. Cela<br>peut entraîner une réduction des performances du variateur et de<br>la durée de vie prévue avant qu’un entretien ne soit nécessaire.|
|[254]|Test du mode incendie|Le mode incendie est activé dans un mode de test spécial où le<br>variateur s’arrête à toutes les alarmes.|

### 5-41 Relais, retard ON

|Valeur par défaut :|0.01 s|Type de paramètre :|Plage, 0,01 à 600 s, tableau [9]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|

<span id="page-185"></span>

|Type de données :<br>Uint16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Saisir la temporisation de la durée d'enclenchement du relais. Choisir un des deux relais mécaniques internes dans une fonction de tableau. Voir le paramètre 5-40 Fonction relais pour plus de détails.

![](../../_img/p0185-03.png){width=682px}

**Illustration 49: Relais, retard ON**

### 5-42 Relais, retard OFF

|Valeur par défaut :|0.01 s|Type de paramètre :|Plage, 0,01 à 600 s, tableau [9]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le délai de désactivation des relais. Choisir un des deux relais mécaniques internes dans une fonction de tableau. Voir le paramètre 5-40 Fonction relais pour plus de détails. Si la condition Événement sélectionné est modifiée avant l’expiration d’une temporisation, la sortie relais n’est pas affectée.

![](../../_img/p0185-08.png){width=682px}

**Illustration 50: Relais, retard OFF**
