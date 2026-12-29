# 4.6 Paramètres : 5- E/S Digitale

![](../_img/p0058-04.png){width=321px}

## 4.6.1 5-1* Entrées digitales

Les entrées digitales permettent de sélectionner diverses fonctions du variateur de fréquence.

## 5-10 à 5-15 Entrées digitales

![](../_img/p0058-08.png){width=321px}

![](../_img/p0058-09.png){width=321px}

<span id="page-59"></span>

## Guide de programmation

||réglage du param<br>décélération 3-x1/|ètre de rampe<br>3-x2.|d'accélération/|
|---|---|---|---|
|||**Arrêt**|**Rattrapage**|
|Vitesse stable||0|0|
|Réduire de (en|%)|1|0|
|Augmenter de|(en %)|0|1|
|Réduire de (en|%)|1|1|

|[16]|Réf<br>prédéfinie<br>bit 0|Les bits   i<br>permet<br>référenc i<br>Tableau|de référence prédéfinie 0, 1 et 2<br>tent de choisir l'une des huit<br>es prédéfinies, conformément au<br>4.1.|
|---|---|---|---|
|[17]|Réf<br>prédéfinie<br>bit 1|Identique à[16] Réf prédéfinie bit 0.||
|[18]|Réf<br>prédéfinie<br>bit 2|Identique à[16] Réf prédéfinie bit 0.||
|**Bit d  i**|**e réf. prédéfi**|**inie**|**2**<br>**1**<br>**0**|
|Réf.pi|rédéfinie 0||0<br>0<br>0|
|Réf.pi|rédéfinie 1||0<br>0<br>1|
|Réf.pi|rédéfinie 2||0<br>1<br>0|
|Réf.pi|rédéfinie 3||0<br>1<br>1|
|Réf pi|rédéfinie 4||1<br>0<br>0|
|Réf pi|rédéfinie 5||1<br>0<br>1|
|Réf pi|rédéfinie 6||1<br>1<br>0|
|Réf pi|rédéfinie 7||1<br>1<br>1|

**Tableau 4.2 Arrêt/rattrapage**

![](../_img/p0059-06.png){width=658px}

*Tableau 4.1 Bit de réf. prédéfinie préc.*

<span id="page-60"></span>

|**Bit ra i**<br>|**mpe prédéfini**<br>|**1**<br>**0**<br><br>|||[6] Bobin. enroul. surfaceou[7] Boucl.ouv. vit.<br>|
|---|---|---|---|---|---|
|Ramp<br>Rampe 1<br>e 2||0<br>0<br>0<br>1|[74]|Activ. PID|PID ét.<br>Cette option active le régulateur PID de|
|Rampe 3||1<br>0|||process étendu. Équivalent au|
|Rampe 4||1<br>1|||paramétre 7-50 PID proc./PID étendu.<br>|
||||||Disponible uniquement si le|
|**Table    i**|**au 4.3 Bits ram i**|**pe prédéfinis**|||paramétre 1-00 Mode Config.est réglé sur|
||||||[7] Boucl.ouv. vit. PID ét.|
|[40]|Dém. précis|Un démarrage précis avec impulsion ne|[150]|Go To Home|Le variateur de fréquence se déplace vers|
||impuls.|nécessite qu'une impulsion de 3 ms sur les|||sa position d'origine.|
|||bornes 18 ou 19 lorsque le|[151]|Home Ref.|Indique l'état du capteur placé au point|
|||paramétre 1-83 Precise Stop Functionest<br>réglé sur[1] Stopcpteur(reset)ou[2]||Switch|d'origine.Onsignifie que la position<br>d'origine est atteinte,Offqu'elle n'est pas|
|||Stopcpteur ss reset.Lorsque la référence est|||f <br>atteinte.|
|||atteinte, le variateur de fréquence active de<br>manière interne le signal de stop précis.<br>Cela signifie que le variateur de fréquence|[155]|HW Limit<br>Positive|La limite de position positive du matériel<br>est définie. Cette option est active à la fin<br>du signal.|
|||effectue le stop précis lorsque la valeur du|[156]|HW Limit|La limite de position négative du matériel|
|||compteur duparamétre 1-84 Precise Stop<br>Counter Valueest atteinte.||Negative|<br>est définie. Cette option est active à la fin<br>du signal.|
|[41]|Arrêt précis<br>NF imp.|Envoie un signal d'impulsion d'arrêt lorsque<br>la fonction de stop précis est activée au<br>paramétre 1-83 Precise Stop Function. La<br>fonction d'impulsions d'arrêt précis NF est<br>disponible pour les bornes 18 ou 19.|[157]|Pos. Quick<br>Stop Inv|<br>Arrête le variateur de fréquence pendant le<br>positionnement selon le temps de rampe<br>défini auparamétre 32-81 Motion Ctrl Quick<br>Stop Ramp. Cette option n'est effective que<br>lorsque leparamétre 37-00 Application Mode|
|[51]|Verrouillage|Cette fonction permet d'attribuer une|||<br>|
||||||est réglé sur[2] Position Control.|
||ext.|défaillance externe au variateur de<br>fréquence. Cette défaillance est traitée<br>comme une alarme générée en interne.|[160]|Go To Target<br>Pos.|Le variateur de fréquence se déplace vers la<br>position cible. Cette option n'est effective<br>que lorsque leparamétre 37-00 Application|
|[58]|Pot.dig.<br>||||<br>Modeest réglé sur[2] Position Control.|
||levage||[162]|Pos. Idx Bit0|Index de position Bit 0. Cette option n'est|
|[60]|Compteur A|(Borne 29 ou 33 uniquement) entrée<br>servant à l'incrémentation du compteur<br>SLC.|||effective que lorsque le<br>paramétre 37-00 Application Modeest réglé<br>sur[2] Position Control.|
|[61]|Compteur A|(Borne 29 ou 33 uniquement) entrée<br>servant à la décrémentation du compteur<br>SLC.|[163]|Pos. Idx Bit1|Index de position Bit 1. Cette option n'est<br>effective que lorsque le<br>paramétre 37-00 Application Modeest réglé|
|[62]|Reset|Entrée servant à la réinitialisation du|||<br>sur[2] Position Control.|
||compteur A|compteur A.|[164]|Pos. Idx Bit2|Index de position Bit 2. Cette option n'est|
|[63]|Compteur B|(Borne 29 ou 33 uniquement) entrée<br>servant à l'incrémentation du compteur<br>SLC|||effective que lorsque le<br>paramétre 37-00 Application Modeest réglé<br>|
|||.|||sur[2] Position Control.|
|[64]|Compteur B|(Borne 29 ou 33 uniquement) entrée<br>servant à la décrémentation du compteur<br>SLC.|[171] <br>[172]|Limit switch<br>cw inverse<br>Limit switch||
|[65]|Reset|Entrée servant à la réinitialisation du||<br>ccw inverse||
||compteur B|compteur B.||||
|[72]|Inversion|Inverse l'erreur résultant du régulateur PID|**5-10**|**E.digit.born.**|**18**|
||erreur PID|<br>de process. Disponible uniquement si le|**Option:<br>Fonction:**|||
|||paramétre 1-00 Mode Config.est réglé sur<br>[6] Bobin enroul surfaceou[7] Bouclouv vit|[8]*|Démarrage Le<br>|s fonctions sont décrites dans le groupe de<br> *|
|||. ... .||paramètres 5-1 Entrées digitales.||
|||PID ét.||||
|[73]|Reset facteur|Réinitialiser le facteur I du régulateur PID|**5-11**|**E.digit.born.**|**19**|
||I PID|de process. Équivalent au|**Option:<br>Fonction:**|||
|||paramétre 7-40 PID proc./Reset facteur I.<br>Disponible uniquement si le<br>paramétre 1-00 Mode Config.est réglé sur|[10]*|Inversion Les<br>par|fonctions sont décrites dans le groupe de<br>amètres 5-1* Entrées digitales.|

<span id="page-61"></span>

## Description des paramètres

## Guide de programmation

![](../_img/p0061-03.png){width=321px}

|**Option:**||**Fonction:**|
|---|---|---|
|[1]*|Safe Torque Off<br>Alarm|Met le variateur de fréquence en roue<br>libre lorsque la fonction Safe Torque Off<br>est activée. Reset manuel depuis le LCP,<br>les entrées digitales ou le bus de terrain.<br>Cette alarme ne peut plus être remise à<br>zéro par le mode reset automatique du<br>paramétre 14-20 Reset Modedans les<br>versions 1.2 et supérieures du logiciel.|
|[3]|Safe Torque Off<br>Warning|Met le variateur de fréquence en roue<br>libre lorsque la fonction Safe Torque Off<br>est activée (bornes 37 et 38 inactives).<br>Lorsque le circuit de Safe Torque Off est<br>rétabli, le variateur continue sans reset<br>manuel.|

## 4.6.2 5-3* Sorties digitales

Les 2 sorties digitales à semi-conducteurs sont communes à la borne 27. Régler la fonction E/S de la borne 27 au paramétre 5-01 Mode born.27.

La borne 42 peut aussi être configurée comme sortie digitale.

**AVIS!**

**Ces paramètres ne peuvent pas être réglés lorsque le moteur est en marche.**

## 5-30 Sorties digitales

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>[0] *</td><td>Inactif</td><td>Valeur par défaut de l'ensemble des sorties digitales.</td></tr>
<tr><td>[1]</td><td>Commande prête</td><td>La carte de commande est prête.</td></tr>
<tr><td>[2]</td><td>Variateur prêt</td><td>Le variateur de fréquence est prêt à fonctionner et applique un signal d'alimentation sur la carte de commande.</td></tr>
<tr><td>[3]</td><td>Var.prêt en ctrl.dist.</td><td>Le variateur de fréquence est prêt à fonctionner et est en mode Auto On.</td></tr>
<tr><td>[4]</td><td>Prêt, pas d'avertis.</td><td>Appareil prêt à l'exploitation. Aucun ordre de démarrage ou d'arrêt n'a été donné (démarrage/désactivé). Aucun avertissement n'est actif.</td></tr>
<tr><td>[5]</td><td>Fonctionne</td><td>Le moteur fonctionne et le couple de l'arbre est présent.</td></tr>
<tr><td>[6]</td><td>Fonction./pas d’avert.</td><td>La fréquence de sortie est supérieure à la vitesse réglée au paramétre 1-81 Vit. min. pour fonct. à l'arrêt [tr/min]. Le moteur fonctionne et il n'y a pas d'aver-tissements.</td></tr>
<tr><td>[7]</td><td>F.dans gam/pas avert</td><td>Le moteur fonctionne dans les plages de courant et de vitesse programmées aux paramétre 4-50 Avertis. courant bas à paramétre 4-51 Warning Current High. Il n'y a pas d'avertissements.</td></tr>
<tr><td>[8]</td><td>F.sur réf/pas avert.</td><td>Le moteur fonctionne à la vitesse de référence. Pas d'avertissement.</td></tr>
<tr><td>[9]</td><td>Alarme</td><td>Une alarme active la sortie. Il n'y a pas d'avertissements.</td></tr>
<tr><td>[10]</td><td>Alarme ou avertis.</td><td>La sortie est activée par une alarme ou un avertissement.</td></tr>
<tr><td>[11]</td><td>À la limite du couple</td><td>La limite du couple déﬁnie au paramétre 4-16 Mode moteur limite couple ou au paramétre 4-17 Mode générateur limite couple est dépassée.</td></tr>
<tr><td>[12]</td><td>Hors gamme courant</td><td>Le courant du moteur est hors de la plage déﬁnie au paramétre 4-18 Limite courant.</td></tr>
<tr><td>[13]</td><td>Courant inf. bas</td><td>Le courant du moteur est inférieur à la valeur déﬁnie au paramétre 4-50 Avertis. courant bas.</td></tr>
<tr><td>[14]</td><td>Courant sup. haut</td><td>Le courant du moteur est supérieur à la valeur déﬁnie au paramétre 4-51 Avertis. courant haut.</td></tr>
<tr><td>[15]</td><td>Hors de la plage de fréquence</td><td>La fréquence de sortie est en dehors de la plage de fréquence.</td></tr>
</table>
</div>

<span id="page-62"></span>

![](../_img/p0062-03.png){width=658px}

<span id="page-63"></span>

## Guide de programmation

![](../_img/p0063-03.png){width=658px}

<span id="page-64"></span>

|**5-34  On Delay, Digital Output**|||**5-40  Fonction relais**|||
|---|---|---|---|---|---|
|**Range:**||**Fonction:**|**Option:**||**Fonction:**|
|0.01 s *|[0 - 600 s]||[14]|Courant sup.<br>haut|Le courant du moteur est supérieur à la<br>valeur déﬁnie au paramétre 4-51 Warning|
|**5-35  Oﬀ Delay, Digital Output**|||||Current High .|
|**Range:**||**Fonction:**|[15]|Hors de la plage|La fréquence/vitesse de sortie dépasse la|
|0.01 s *|[0 - 600 s]|||de fréquence|limite déﬁnie au paramétre 4-40 Warning<br>Freq. Low et au paramétre 4-41 Warning<br>Freq. High .|

## 4.6.3 5-4* Relais

|[16]|Vitesse inf. basse|La fréquence de sortie est inférieure à la<br>valeur déﬁnie au paramétre 4-40 Warning|
|---|---|---|

Paramètres de configuration des fonctions de temporisation et de sortie du relais.

|[17]|Vitesse sup.<br>haute|Freq. Low .<br>La fréquence est supérieure à la valeur<br>déﬁnie au paramétre 4-41 Warning Freq.|
|---|---|---|

Le paramètre affiche 1 relais.

||||||High .|
|---|---|---|---|---|---|
|**5-40  Fonction relais**|||[18]|Hors gamme|Le signal de retour est hors de la|
|**Option:**||**Fonction:**||retour|gamme déﬁnie aux|
|[0]|Inactif|Valeur par défaut de l'ensemble des<br>sorties digitales.|||paramétre 4-56 Warning Feedback Low et<br>paramétre 4-57 Warning Feedback High .|
|[1] *|Comm. prête|La carte de commande est prête.|[19]|Retour inf. bas|Le retour est au-dessous de la limite|
|[2]|Variateur prêt|Le variateur de fréquence est prêt à<br>fonctionner. Les alimentations secteur et<br>commande sont correctes.|[20]|Retour sup. haut|programmée au paramétre 4-56 Warning<br>Feedback Low .<br>Le signal de retour est au-dessus de la|
|[3]|Var.prêt en<br>ctrl.dist.|Le variateur de fréquence est prêt à<br>fonctionner et est en mode Auto On.|||limite programmée au<br>paramétre 4-57 Warning Feedback High .|
|[4]|Prêt, pas<br>d'avertis.|Appareil prêt à l'exploitation. Aucun<br>ordre de démarrage ou d'arrêt n'a été<br>appliqué. Aucun avertissement n'est<br>actif.|[21]|Avertis.thermiq.|L'avertissement thermique s'allume<br>lorsque la limite de température est<br>dépassée dans le moteur, le variateur de<br>fréquence, la résistance de freinage ou|
|[5]|Fonctionne|Le moteur fonctionne et le couple de<br>l'arbre est présent.|[22]|Prêt,ss|la thermistance raccordée.<br>Le variateur de fréquence est prêt à|
|[6]|Fonction./pas<br>d’avert.|La fréquence de sortie est supérieure à<br>la vitesse réglée au paramétre 1-82 Min<br>Speed for Function at Stop [Hz] . Le<br>moteur fonctionne et il n'y a pas d'aver-<br>tissement.|[23]|avert.therm<br>Dist.Prêt,Pas<br>Therm.|fonctionner et il n’y a pas d’avertis-<br>sement de surtempérature.<br>Le variateur de fréquence est prêt à<br>fonctionner et est en mode Auto On. Il<br>n'y a pas d'avertissement de surtempé-|
|[7]|F.dans gam/pas<br>avert|Le moteur fonctionne dans les plages de<br>courant programmées au<br>paramétre 4-50 Warning Current Low .|[24]|Prt, tension OK|rature.<br>Le variateur de fréquence est prêt à<br>fonctionner et la tension secteur se situe|
|[8]|F.sur réf/pas<br>avert.|Le moteur fonctionne à la vitesse de<br>référence. Pas d'avertissement.|[25]|Inverse|dans la plage spéciﬁée.<br>Le moteur fonctionne (ou est prêt à|
|[9]|Alarme|Une alarme active la sortie. Pas d'avertis-<br>sement.|||fonctionner) dans le sens horaire lorsque<br>le niveau logique est 0 et dans le sens|
|[10]|Alarme ou<br>avertis.|La sortie est activée par une alarme ou<br>un avertissement.|||antihoraire lorsque le niveau logique est<br>1. La sortie change lorsque le signal<br>d'inversion est appliqué.|
|[11]|À la limite du<br>couple|La limite du couple déﬁnie au<br>paramétre 4-16 Torque Limit Motor Mode<br>ou au paramétre 4-17 Torque Limit<br>Generator Mode est dépassée.|[26]|Bus OK|Active un échange de données au<br>niveau du port de communication série<br>(absence de temporisation).|
|[12]|Hors gamme<br>courant|Le courant du moteur est hors de la<br>plage déﬁnie au paramétre 4-18 Current<br>Limit .|[27]|Limite couple &<br>arrêt|Utiliser lors d'un arrêt en roue libre et<br>lorsque le variateur de fréquence est en<br>condition de limite de couple. Le signal<br>a le niveau logique 0 si le variateur de|
|[13]|Courant inf. bas|Le courant du moteur est inférieur à la<br>valeur déﬁnie au paramétre 4-50 Warning<br>Current Low .|||fréquence, en limite de couple, a reçu<br>un signal d'arrêt.|

<span id="page-65"></span>

|**5-40**|**Fonction relais**||**5-40**|**Fonction relais**||
|---|---|---|---|---|---|
|**Option:**||**Fonction:**|**Option:**||**Fonction:**|
|[28]|Frein ss avertis.|Le frein est actif et il n'y a pas d'avertis-<br>sements.|||Control. L'état de la sortie est conservé<br>en cas de temporisation du bus.|
|[29]|Frein prêt sans<br>déf.|Le frein est prêt à l'exploitation et il n'y<br>a pas de panne.|[46]|Ctrl bus, 1 si<br>tempo.|Contrôle la sortie via le bus. L'état de la<br>sortie est défini au|
|[30]|Défaut frein.|La sortie est de niveau logique 1 en cas|||paramétre 5-90 Digital & Relay Bus|
||(IGBT)|de court-circuit de l'IGBT du frein. Cette<br>fonction sert à protéger le variateur de<br>fréquence en cas de panne des modules|||Control. En cas de temporisation du bus,<br>l'état de la sortie est réglé sur haut<br>(Actif).|
|||de freinage. Utiliser la sortie digitale/le<br>relais pour couper la tension secteur du<br>variateur de fréquence.|[47]|Ctrl bus, 0 si<br>tempo.|Contrôle la sortie via le bus. L'état de la<br>sortie est défini au<br>paramétre 5-90 Digital & Relay Bus|
|[31]|Relais 123|La sortie digitale/le relais est activé<br>lorsque[0] Digital. et mot ctrl.a été<br>sélectionné dans le groupe de|||Control. En cas de temporisation du<br>temps du bus, l'état de la sortie est<br>réglé sur bas (Inactif).|
|||paramètres8-** Comm. et options.|[56]|Heat sink||
|[32]|Ctrl frein|Sélection de la commande de frein||cleaning||
||mécanique|mécanique. Lorsque les paramètres||warning, high||
|||sélectionnés dans le groupe de<br>paramètres2-2* Frein mécaniquesont<br>actifs, renforcer la sortie afin de<br>conduire le courant pour la bobine du|[60]|Comparateur 0|Voir le groupe de paramètres13-1*<br>Comparateurs.Si Comparateur 0 dans le<br>SLC est TRUE (VRAI), la sortie augmente.<br>Sinon, elle est basse.|
|||frein. Ce problème est résolu en<br>|[61]|Comparateur 1|Voir le groupe de paramètres13-1*<br>|
|||raccordant un relais externe à la sortie|||Comparateurs.Si Comparateur 1 dans le|
|||digitale sélectionnée.|||SLC est TRUE (VRAI), la sortie augmente.|
|[36]|Mot contrôle bit|Active le relais 1 par mot de contrôle|||Sinon, elle est basse.|
||11|depuis le bus de terrain. Aucune autre<br>influence fonctionnelle sur le variateur<br>de fréquence. Application typique :|[62]|Comparateur 2|Voir le groupe de paramètres13-1*<br>Comparateurs.Si Comparateur 2 dans le<br>SLC est TRUE (VRAI), la sortie augmente.|
|||contrôle d'un dispositif auxiliaire à partir|||Sinon, elle est basse.|
|||du bus de terrain. La fonction est valide|[63]|Comparateur 3|Voir le groupe de paramètres13-1*|
|||lorsque[0] Profil FCest sélectionné au|||Comparateurs.Si Comparateur 3 dans le|
|||paramétre 8-10 Control Word Profile.|||SLC est TRUE (VRAI), la sortie augmente.|
|[37]|Mot contrôle bit|Active le relais 2 par mot de contrôle|||Sinon, elle est basse.|
||12|depuis le bus de terrain. Aucune autre<br>influence fonctionnelle sur le variateur<br>de fréquence. Application typique :<br>contrôle d'un dispositif auxiliaire à partir|[64]|Comparateur 4|Voir le groupe de paramètres13-1*<br>Comparateurs.Si Comparateur 4 dans le<br>SLC est TRUE (VRAI), la sortie augmente.<br>Sinon, elle est basse.|
|||du bus de terrain. La fonction est valide|[65]|Comparateur 5|Voir le groupe de paramètres13-1*|
|||lorsque[0] Profil FCest sélectionné au|||Comparateurs.Si Comparateur 5 dans le|
|||paramétre 8-10 Control Word Profile.|||SLC est TRUE (VRAI), la sortie augmente.|
|[40]|Hors plage réf.|Actif lorsque la vitesse effective est hors|||Sinon, elle est basse.|
|||des réglages choisis aux<br>paramétre 4-55 Warning Reference High|[70]|Règle logique 0|Voir le groupe de paramètres13-4*<br>Règles de Logique.Si Règle logique 0|
|||etparamétre 4-56 Warning Feedback Low.|||dans le SLC est TRUE (VRAI), la sortie|
|[41]|Inf. réf., bas|Actif lorsque la vitesse effective est|||augmente. Sinon, elle est basse.|
|||inférieure au réglage de référence de la|[71]|Rèle loiue 1|Voir le roue de aramètres13-4*|
|||<br>vitesse.||g gq|gp  p<br>Règles de Logique.Si Règle logique 1|
|[42]|Sup. réf., haut|Actif lorsque la vitesse effective est|||<br>dans le SLC est TRUE (VRAI), la sortie|
|||supérieure au réglage de référence de la|||augmente. Sinon, elle est basse.|
|||vitesse.|[72]|Règle logique 2|Voir le groupe de paramètres13-4*|
|[45]|Ctrl bus|Contrôle la sortie digitale/le relais via le<br>bus. L'état de la sortie est défini au<br>paramétre 5-90 Digital & Relay Bus|||Règles de Logique.Si Règle logique 2<br>dans le SLC est TRUE (VRAI), la sortie<br>augmente. Sinon, elle est basse.|

<span id="page-66"></span>

![](../_img/p0066-03.png){width=658px}

<span id="page-67"></span>

![](../_img/p0067-03.png){width=307px}

**Illustration 4.10 Relais, retard ON**

![](../_img/p0067-05.png){width=321px}

![](../_img/p0067-06.png){width=307px}

**Illustration 4.11 Relais, retard OFF**

Si la condition Événement sélectionné est modifiée avant l'expiration du retard ON ou OFF, la sortie relais n'est pas affectée.

## 4.6.4 5-5* Entrée impulsions

Par. d'entrées d'impulsions servant à définir une fenêtre adaptée à la zone de réf. des impulsions (config. mise à l'échelle et filtre pour entrées d'impulsions). Les bornes d'entrée 29 ou 33 agissent comme des entrées de réf. de fréq. Régler la borne 29 (paramétre 5-13 E.digit.born.29) ou la borne 33 (paramétre 5-15 E.digit.born.33) sur [32] Entrée impulsions. Si la borne 29 est utilisée comme entrée, régler le paramétre 5-01 Mode born.27 sur [0] Entrée.

![](../_img/p0067-11.png){width=296px}

*Illustration 4.12 Entrée impulsions*

![](../_img/p0067-12.png){width=321px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>5-53 Term. 29 High Ref./Feedb. Value</strong></th></tr>
<tr><td><strong>Range:</strong></td><td></td><td><strong>Fonction:</strong></td></tr>
<tr><td>Size related*</td><td>[-4999 -4999 ]</td><td>Saisir la valeur de référence haute [Hz] pour la vitesse de l'arbre moteur et la valeur de signal de retour haute. Voir aussi le paramétre 5-58 Term. 33 High Ref./Feedb. Value. Sélectionner la borne 29 comme entrée digitale (paramétre 5-02 Mode born. 29 = [0] Entrée (valeur par défaut) et paramétre 5-13 E.digit.born.29 = valeur applicable).</td></tr>
</table>
</div>

<span id="page-68"></span>

## Description des paramètres

![](../_img/p0068-03.png){width=658px}

*Tableau 4.4 Fonctions de bit*

<span id="page-69"></span>
