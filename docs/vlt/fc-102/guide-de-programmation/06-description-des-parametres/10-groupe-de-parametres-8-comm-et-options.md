# 6.10 Groupe de paramètres 8- Comm. et options

## 6.10.1 8-0* Réglages généraux

#### 8-01 Type contrôle

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Le réglage de ce paramètre annule les réglages effectués dans les paramètres 8 -50 Sélect.roue libre à 8-56 Sélect. réf. par défaut.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Digital. et mot ctrl.|Utiliser l’entrée digitale et le mot de contrôle.|
|[1]|Seulement digital|Utiliser uniquement les entrées digitales.|
|[2]|Mot Contr. seulement|Utiliser le mot de contrôle uniquement.|

#### 8-02 Source contrôle

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Sélectionner la source du mot de contrôle : l’une des deux interfaces série ou des quatre options installées. Lors de la mise sous tension initiale, le variateur règle automatiquement ce paramètre sur [3] Option A s’il détecte une option de bus de terrain valide installée à l’emplacement A. Lorsque l’option est supprimée, le variateur détecte un changement de configuration, règle le paramètre 8-02 Source contrôle sur le réglage par défaut [1] FC RS485et s’arrête. Si une option est installée après la mise sous tension initiale, le réglage du paramètre 8-02 Source contrôle ne change pas, mais le variateur s’arrête et affiche : _Alarme 67, Modif. option_ . Lors de la mise à niveau d’une option de bus dans un variateur qui n’avait pas d’option bus installée au départ, basculer le contrôle sur le bus. Ceci est nécessaire pour des raisons de sécurité afin d’éviter un changement accidentel.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]|Port FC||
|[2]|Port USB||
|[3]|Option A||
|[4]|Option B||
|[5]|Option C0||
|[6]|Option C1||
|[30]|Can externe||

<span id="page-225"></span>

#### 8-03 Ctrl.Action dépas.tps

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,5 à 18000 s|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-1|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le temps maximal théorique séparant la réception de 2 télégrammes consécutifs. Si ce délai est dépassé, cela indique que la communication série s’est arrêtée. La fonction sélectionnée au paramètre 8-04 Contrôle Fonct.dépas.tps est ensuite exécutée. Un mot de contrôle valide déclenche le compteur de temporisation.

8-04 Contrôle Fonct.dépas.tps

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la fonction de temporisation. Celle-ci s’active lorsque le mot de contrôle et la référence ne sont pas mis à jour dans le laps de temps spécifié au paramètre 8-03 Ctrl.Action dépas.tps.

**REMARQUE**

Pour modifier le process après une temporisation, procéder comme suit :

l Régler le paramètre 0-10 Process actuel sur [9] Multi process. l Sélectionner le lien correspondant au paramètre 0-12 Ce réglage lié à.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Reprend le contrôle via le bus de terrain (bus de terrain ou<br>standard) en utilisant le mot de contrôle le plus récent.|
|[1]|Gel sortie|Gèle la fréquence de sortie jusqu’à la reprise de la communication.|
|[2]|Arrêt|S’arrête avec un redémarrage automatique lorsque la<br>communication reprend.|
|[3]|Jogging|Fait tourner le moteur à la fréquence de jogging jusqu’à ce que la<br>communication reprenne.|
|[4]|Vitesse max.|Fait tourner le moteur à la fréquence maximum jusqu’à la reprise<br>de la communication.|
|[5]|Arrêt et alarme|Arrête le moteur, puis réinitialise le variateur afin de redémarrer :<br>l<br>par le bus de terrain ;<br>l<br>par [Reset] ;|
|||l<br>via une entrée digitale.|
|[7]|Sélectionner process 1|Change le process après une temporisation du mot de contrôle. Si<br>la communication reprend après une temporisation, leparamètre<br>8-05 Fonction fin dépass.tpsreprend le process utilisé avant la<br>temporisation ou maintient le process avalisé par la fonction de<br>temporisation.|
|[8]|Sélectionner process 2|Voir[7] Sélectionner process 1.|

![](../_img/p0225-11.png){width=720px}

<span id="page-226"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[9]|Sélectionner process 3|Voir[7] Sélectionner process 1.|
|[10]|Sélectionner process 4|Voir[7] Sélectionner process 1.|
|[20]|Déclench. dépass.N2||
|[27]|Forced stop and trip||
|[30]|Warning only||

#### 8-05 Fonction fin dépass.tps

|Valeur par défaut :|[1] Reprise proc.|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’action après réception d’un mot de contrôle valide suite à une temporisation. Ce paramètre est uniquement actif lorsque le paramètre 8-04 Contrôle Fonct.dépas.tps est réglé sur :

- _[7] Setup 1_

- _[8] Setup 2_

- _[9] Setup 3_

- _[10] Setup 4_

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Maintien proc.|Conserve le process sélectionné auparamètre 8-04 Contrôle<br>Fonct.dépas.tpset affiche un avertissement jusqu’à ce que le<br>paramètre 8-06 Reset dépas. tempsbascule. Le variateur reprend<br>ensuite son process initial.|
|[1]*|Reprise proc.|Revient au process actif avant la temporisation.|
|-06 Reset dépas. te<br>Valeur par défaut :|mps<br>[0] Pas de reset|Type de paramètre :<br>Option|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|

#### 8-06 Reset dépas. temps

Ce paramètre est uniquement actif lorsque [0] Maintien proc. a été sélectionné au paramètre 8-05 Fonction fin dépass.tps.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de reset|Conserve le process spécifié auparamètre 8-04 Contrôle<br>Fonct.dépas.tpsaprès une temporisation du mot de contrôle.|
|[1]|Reset|Restaure le process initial du variateur suite à une temporisation<br>du mot de contrôle. Le variateur effectue le reset et revient<br>immédiatement sur le réglage[0] Pas de reset.|

<span id="page-227"></span>

#### 8-07 Activation diagnostic

|Valeur par défaut :|[0] Désactiver|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre est sans objet pour DeviceNet.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactiver||
|[1]|Décl./Alarm.||
|[2]|Déclen.avert.&alarm||

#### 8-08 Filtrage affichage

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [1]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser cette fonction si les affichages de valeur du signal de retour vitesse sur le bus de terrain sont fluctuants. Sélectionner [1] Données mot. filt. LP si la fonction est nécessaire. Un cycle de puissance est requis pour que les modifications soient prises en compte.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Données mot. filt. std|Affichages normaux du bus de terrain.|
|[1]|Données mot. filt. LP|Affichages filtrés du bus de terrain des paramètres suivants :<br>l<br>Paramètre 16-10 Puissance moteur [kW]<br>l<br>Paramètre 16-11 Puissance moteur[CV]<br>l<br>Paramètre 16-12 Tension moteur<br>l<br>Paramètre 16-14 Courant moteur<br>l<br>Paramètre 16-16 Couple [Nm]<br>l<br>Paramètre 16-17 Vitesse moteur [tr/min]<br>l<br>Paramètre 16-22 Couple [%]<br>l<br>Paramètre 16-25 Torque [Nm] High|

#### 8-09 Jeu caractères commun.

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le jeu de caractères de communication à prendre en charge.

<span id="page-228"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|ISO 8859-1||
|[1]|ANSI X3.4||
|[2]|UTF-8||

## 6.10.2 8-1* Régl. contrôle

#### 8-10 Profil de ctrl

|Valeur par défaut :|[0] Profil FC|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner l’interprétation des mots de contrôle et d’état correspondant au bus de terrain installé. Seules les sélections valables pour le bus de terrain installé à l’emplacement A sont visibles sur l’affichage LCP. Pour en savoir plus sur la sélection de [0] Profil FC et [1] Profil PROFIdrive, se reporter au manuel de configuration du produit. Pour en savoir plus sur la sélection de [1] Profil PROFIdrive, se reporter au guide d’installation du bus de terrain installé.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Profil FC||
|[1]|Profil PROFIdrive||
|[5]|ODVA|Disponible uniquement avec VLT® DeviceNet MCA 104 et VLT®|
|||EtherNet/IP MCA 121.|
|[7]|CANopen DSP 402||
|[22]|PROFIdrive v4_2 profile||

#### 8-13 Mot état configurable

|Valeur par défaut :|[1] Profil par défaut|Type de paramètre :|Option, tableau [16]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner l’interprétation des mots de contrôle et d’état correspondant au bus de terrain installé. Seules les sélections valables pour le bus de terrain installé à l’emplacement A sont visibles sur l’affichage LCP. Pour en savoir plus sur la sélection de [1] Profil PROFIdrive, se reporter au guide d’installation du bus de terrain installé.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Pas de fonction|L’entrée est toujours basse.|
|[1]*|Profil par défaut|Dépend du profil défini auparamètre 8-10 Profil de ctrl.|
|[2]|Alarme 68 seule|L’entrée devient haute chaque fois que l’alarme 68, Arrêt sécurité<br>est active et devient basse chaque fois que l’alarme 68, Arrêt<br>sécuritén’est pas active.|
|[3]|Déclen. sf alarme 68|Défini en cas d’arrêt, à moins que l’alarme 68, Safe Torque Off, ne<br>soit programmée pour exécuter l’arrêt.|

![](../_img/p0228-11.png){width=701px}

<span id="page-229"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[9]|Vir. master on ref.||
|[10]|État IN18|Le bit indique l’état de la borne 18. 0 indique que la borne est<br>basse. 1 indique que la borne est élevée.|
|[11]|État IN19|Le bit indique l’état de la borne 19. 0 indique que la borne est<br>basse. 1 indique que la borne est élevée.|
|[12]|État IN27|Le bit indique l’état de la borne 27. 0 indique que la borne est<br>basse. 1 indique que la borne est élevée.|
|[13]|État IN29|Le bit indique l’état de la borne 29. 0 indique que la borne est<br>basse. 1 indique que la borne est élevée.|
|[14]|État IN32|Le bit indique l’état de la borne 32. 0 indique que la borne est<br>basse. 1 indique que la borne est élevée.|
|[15]|État IN33|Le bit indique l’état de la borne 33. 0 indique que la borne est<br>basse. 1 indique que la borne est élevée.|
|[16]|État IN37|L’entrée augmente dès que la borne 37 est à 0 V et diminue dès<br>que la borne 37 est à 24 V.|
|[17]|X30/2 DI status||
|[18]|X30/3 DI status||
|[19]|X30/4 DI status||
|[21]|Avertis.thermiq.|L’avertissement thermique s’active lorsque la limite de<br>température est dépassée dans le moteur, le variateur, la<br>résistance de freinage ou la thermistance.|
|[30]|Défaut frein. (IGBT)|La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT<br>de freinage. Cette fonction sert à protéger le variateur en cas de<br>défaut des modules de freinage. Utiliser la sortie/le relais pour<br>couper la tension réseau sur le variateur.|
|[40]|Hors plage réf.||
|[49]|Derate active||
|[54]|Fonctionne||
|[59]|Sur référence||
|[60]|Comparateur 0|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>0 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[61]|Comparateur 1|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>1 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[62]|Comparateur 2|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>2 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[63]|Comparateur 3|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>3 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|

<span id="page-230"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[64]|Comparateur 4|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>4 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[65]|Comparateur 5|Voir le_groupe de paramètres 13-1* Comparateurs_. Si Comparateur<br>5 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[66]|Comparator 6|Voir le_groupe de paramètres 13-1* Comparateurs_. Si le comparateur<br>6 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[67]|Comparator 7|Voir le_groupe de paramètres 13-1* Comparateurs_. Si le comparateur<br>7 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[68]|Comparator 8|Voir le_groupe de paramètres 13-1* Comparateurs_. Si le comparateur<br>8 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[69]|Comparator 9|Voir le_groupe de paramètres 13-1* Comparateurs_. Si le comparateur<br>9 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[70]|Règle logique 0|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 0 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|
|[71]|Règle logique 1|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 1 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|
|[72]|Règle logique 2|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 2 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|
|[73]|Règle logique 3|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 3 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|
|[74]|Règle logique 4|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 4 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|
|[75]|Règle logique 5|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 5 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|
|[76]|Logic Rule 6|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 6 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|
|[77]|Logic Rule 7|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 7 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|
|[78]|Logic Rule 8|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 8 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|

![](../_img/p0230-02.png){width=701px}

<span id="page-231"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[79]|Logic Rule 9|Voir le_groupe de paramètres 13-4* Règles de Logique_. Si la règle<br>logique 8 est évaluée comme étant vraie, la sortie augmente.<br>Sinon, elle est basse.|
|[80]|Sortie digitale A|Voir le_paramètre 13-52 Action contr. logique avancé_. La sortie<br>augmente dès que l’action logique avancée_[38] Déf. sort. dig._<br>_A haut_est exécutée. La sortie diminue dès que l’action logique<br>avancée_[32] Déf. sort. dig. A bas_est exécutée.|
|[81]|Sortie digitale B|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>augmente dès que l’action logique avancée[39] Déf. sort. dig.<br>B hautest exécutée. La sortie diminue dès que l’action logique<br>avancée[33] Déf. sort. dig. B basest exécutée.|
|[82]|Sortie digitale C|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>augmente dès que l’action logique avancée[40] Déf. sort. dig.<br>C hautest exécutée. La sortie diminue dès que l’action logique<br>avancée[34] Déf. sort. dig. C basest exécutée.|
|[83]|Sortie digitale D|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>augmente dès que l’action logique avancée[41] Déf. sort. dig.<br>D hautest exécutée. La sortie diminue dès que l’action logique<br>avancée[35] Déf. sort. dig. D basest exécutée.|
|[84]|Sortie digitale E|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>augmente dès que l’action logique avancée[42] Déf. sort. dig.<br>E hautest exécutée. La sortie diminue dès que l’action logique<br>avancée[36] Déf. sort. dig. E basest exécutée.|
|[85]|Sortie digitale F|Voir leparamètre 13-52 Action contr. logique avancé. La sortie<br>augmente dès que l’action logique avancée[43] Déf. sort. dig.<br>F hautest exécutée. La sortie diminue dès que l’action logique<br>avancée[37] Déf. sort. dig. F basest exécutée.|
|[86]|ATEX ETR cur. alarm||
|[87]|ATEX ETR freq. alarm||
|[88]|ATEX ETR cur. warning||
|[89]|ATEX ETR freq. warning||
|[181]|Maintenance prév.||
|[190]|Abs. de débit||
|[191]|Pompe à sec||
|[192]|Fin de courbe||
|[193]|Mode veille||
|[194]|Courroie cassée||
|[196]|Mode incendie||
|[197]|M incend. a été actif||
|[198]|Limites du mode incendie||
|[200]|User defined alerts||

<span id="page-232"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[234]|Fire M. OPR unexpected|||
|[254]|Test du mode incendie|||
|-14 Mot contrôle c<br>Valeur par défaut :|onfigurable<br>[1] Profil par défaut|Type de paramètre :|Option, tableau [16]|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

#### 8-14 Mot contrôle configurable

Il s’agit d’un paramètre de tableau pourvu de 16 éléments, 1 élément pour chaque bit dans la plage 0 à 15. Chacun des bits peut être réglé sur l’une des options suivantes.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun|Le variateur ignore les informations fournies par ce bit.|
|[1]*|Profil par défaut|Selon le profil défini auparamètre 8-10 Profil de ctrl.|
|[2]|CTW valide, actif à l’état bas|S’il est réglé sur 1, le variateur ignore les autres bits du mot de<br>contrôle.|
|[7]|Verrouillage ext.||
|[10]|Bit 10 = 0 > CTW timeout||
|[15]|Relais 1|Contrôler le relais 1.|
|[16]|Relais 2|Contrôler le relais 1.|
|[22]|Digital out 27||
|[23]|Digital out 29||
|[24]|Digital out X30/6||
|[25]|Digital out X30/7||
|[33]|Bit 10 = 0 > CTW TO always||
|[66]|Mode veille||
|[78]|Reset preventive maintenance word||
|[189]|Mode incendie||
|[190]|Fire mode ref bit 0|Permet de choisir l’une des huit références prédéfinies.|
|[191]|Fire mode ref bit 1|Permet de choisir l’une des huit références prédéfinies.|
|[192]|Fire mode ref bit 2|Permet de choisir l’une des huit références prédéfinies.|
|[193]|Fire mode setup bit 0||
|[194]|Fire mode setup bit 1||
|[195]|Test fire mode|Le mode incendie est activé dans un mode de test spécial où le<br>variateur s’arrête à toutes les alarmes.|
|[235]|Setup bit 0||
|[236]|Setup bit 1||

<span id="page-233"></span>

#### 8-19 Product Code

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 2147483647, tableau<br>[2]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner 0 pour afficher le code produit du bus de terrain réel en fonction de l’option de bus de terrain installée. Sélectionner 1 pour afficher l’identifiant réel du fabricant.

## 6.10.3 8-2* Counters

8-20 Invalid Memory Write Counter

|Valeur par défaut :|0 N/A|Type de paramètre :|Plage, (0 à 65535)|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Le compteur d’erreurs est incrémenté chaque fois que les options de bus de terrain Ethernet écrivent dans une mémoire non valide.

## 6.10.4 8-3* Réglage Port FC

#### 8-30 Protocole

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le protocole à utiliser. Le changement de protocole est uniquement effectif après une mise hors tension du variateur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|FC|Communication conforme au protocole FC, tel que décrit dans le<br>Manuel de configuration du VLT® HVAC Drive FC 102, Installation<br>et configuration du RS485.|
|[1]|FC MC|Identique à [0] FC, mais à utiliser lors du téléchargement du<br>logiciel sur le variateur ou d’un fichier DLL (contenant des<br>informations relatives aux paramètres disponibles dans le<br>variateur, ainsi que leurs interdépendances) sur le logiciel de<br>programmation MCT 10.|
|[2]|Modbus RTU|Communication conforme au protocole Modbus RTU, tel que<br>décrit dans le Manuel de configuration du VLT® HVAC Drive FC<br>102, Installation et configuration du RS485.|
|[3]|Metasys N2|Protocole de communication. Le protocole logiciel N2 est de<br>nature générale afin de s’adapter aux propriétés uniques de<br>chaque dispositif. Voir le manuel d’utilisation du VLT® HVAC Drive<br>Metasys.|

![](../_img/p0233-13.png){width=720px}

<span id="page-234"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[4]|FLN|Communication conforme au protocole Apogee FLN P1.|
|[5]|BACnet|Communication selon un protocole ouvert de communication de<br>données (Building Automation and Control Network), American<br>National Standard (ANSI/ASHRAE 135-1995).|
|[9]|Option FC|À utiliser lorsqu’une passerelle est connectée au port RS485<br>intégré, p. ex. la passerelle BACnet. Les changements suivants se<br>produisent :<br>l<br>L’adresse du port FC est réglée sur 1 et leparamètre 8-31<br>Adresseest désormais utilisé pour définir l’adresse de<br>la passerelle sur le réseau, p. ex. BACnet. Voir le Manuel<br>d’utilisation du VLT® HVAC Drive BACnet.<br>l<br>La vitesse de transmission du port FC est réglée à une valeur<br>fixe (115 200 bauds) et leparamètre 8-32 Vit. transmissionest<br>désormais utilisé pour régler la vitesse de transmission du port<br>du réseau (p. ex. BACnet) sur la passerelle.|

|[20]|LEN|||
|---|---|---|---|
|8-31 Adresse||||
|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1 à 255|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Saisir l’adresse du port variateur (standard). Plage, valide : Dépend du protocole sélectionné.

#### 8-32 Vit. Trans. port FC

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]|2400 bauds|Sélection de la vitesse de tra|nsmission du port FC (standard).|
|[1]|4800 bauds|||
|[2]|9600 bauds|||
|[3]|19200 bauds|||
|[4]|38400 bauds|||
|[5]|57600 bauds|||
|[6]|76800 bauds|||
|[7]|115200 bauds|||

<span id="page-235"></span>

#### 8-33 Parité/bits arrêt

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]|Parité paire, 1 bit d’arrêt|||
|[1]|Parité impaire, 1 bit d’arrêt|||
|[2]|Pas de parité, 1 bit d’arrêt|||
|[3]|Pas de parité, 2 bits d’arrêt|||

#### 8-35 Retard réponse min.

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 5 à 10000 ms|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Spécifier un retard minimum entre la réception d’une demande et la transmission d’une réponse. Cela permet de surmonter les délais d’exécution du modem.

#### 8-36 Retard réponse max

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 11 à 10001 ms|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Spécifier le retard maximal autorisé entre la transmission d’une demande et la réception de la réponse. Si la réponse du variateur intervient au-delà du temps défini, elle est rejetée.

#### 8-37 Retard inter-char max

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,00 à 35,00 ms|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-5|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Spécifier le temps maximum autorisé entre chaque réception de deux octets. Ce paramètre active la temporisation si la transmission est interrompue. Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [1] FC MC protocol.

#### 8-39 Protocol/Profile Firmware Version

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 10, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-236"></span>

|Type de données :<br>VisStr [10]|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Ce paramètre indique la révision du micrologiciel comme suit :

- Indice [0] = FC

- Indice [1] = Modbus

- Indice [2] = Metasys N2

- Indice [3] = FLN

- Indice [4] = BACnet

- Indice [5] = Future native protocol

- Indice [6] = PROFIdrive profile

- Indice [7] = DS402 profile

## 6.10.5 8-4* Déf. protocol FCMC

#### 8-40 Sélection Télégramme

|Valeur par défaut :|[1] Télégr. standard 1|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[1]*|Télégr. standard 1|Permet l’utilisation de télégr<br>télégrammes standard pour|ammes librement configurables ou de<br>le port FC.|
|[100]|Aucun|||
|[101]|PPO 1|||
|[102]|PPO 2|||
|[103]|PPO 3|||
|[104]|PPO 4|||
|[105]|PPO 5|||
|[106]|PPO 6|||
|[107]|PPO 7|||
|[108]|PPO 8|||
|[109]|PPO 9|||
|[200]|Télégr. perso 1|Permet l’utilisation de télégr<br>télégrammes standard pour|ammes librement configurables ou de<br>le port FC.|

#### 8-42 Config. écriture PCD

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 9999, tableau [64]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|

<span id="page-237"></span>

|Type de données :<br>Uint16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Sélectionner les paramètres à attribuer aux télégrammes du PCD. Le nombre de PCD disponibles dépend du type de télégramme. Les valeurs contenues dans les PCD sont ensuite écrites dans les paramètres sélectionnés sous forme de valeurs de données.

#### 8-43 Config. lecture PCD

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 9999, tableau [64]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner les paramètres à attribuer aux PCD des télégrammes. Le nombre de PCD disponibles dépend du type de télégramme. Les PCD contiennent les valeurs de données réelles des paramètres sélectionnés.

#### 8-45 Commande transaction BTM

|Valeur par défaut.|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Write to active setup||
|[2]|Lancer transaction|Valider tous les paramètres envoyés en mode BTM.|
|[3]|Effacer erreur|Lorsque leparamètre 8-46 État transaction BTMaffiche une erreur<br>(3 à 8), le paramètre doit être effacé en définissant cette valeur.|
|[4]|Write to setup 1||
|[5]|Write to setup 2||
|[6]|Write to setup 3||
|[7]|Write to setup 4||
|[8]|Cancel BTM transaction|Annuler toute activité BTM. Les paramètres ne sont pas validés.|

#### 8-46 État transaction BTM

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-238"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Transaction lancée||
|[2]|Transaction en cours||
|[3]|Transact. trop longue||
|[4]|Err: param. inconnu||
|[5]|Err: Param. hors gamme||
|[6]|Transaction failed||

#### 8-47 Temps maxi BTM

|Valeur par défaut :|60 s|Type de paramètre :|Plage, 1 à 360 s|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Sélectionner la temporisation BTM après qu’une transaction BTM a commencé. La temporisation se situe entre chaque écriture acyclique des paramètres.

#### 8-48 BTM Maximum Errors

|Valeur par défaut :|21|Type de paramètre :|Plage, 0 à 21|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le nombre maximal autorisé d’erreurs de mode de transfert en masse (BTM) avant d’annuler l’opération. S’il est réglé au maximum, il n’y a aucune annulation.

#### 8-49 BTM Error Log

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,000 à 9999,255, tableau<br>[22]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-3|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Liste des paramètres qui ont échoué pendant le mode de transfert en masse. La valeur après la séparation décimale correspond au code de défaut (255 signifie aucune erreur).

## 6.10.6 8-5* Digital/Bus

Paramètres de configuration de la fusion du mot de contrôle.

**REMARQUE**

Ces paramètres sont uniquement actifs lorsque le paramètre 8-01 Type contrôle est réglé sur [0] Digital. et mot ctrl.

<span id="page-239"></span>

#### 8-50 Sélect.roue libre

|Valeur par défaut :|[3] Digital ou bus|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner un déclencheur pour la fonction de roue libre.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Entrée dig.|Une entrée digitale déclenche la fonction de roue libre.|
|[1]|Bus|Un port de communication série ou le bus de terrain déclenche la<br>fonction de roue libre.|
|[2]|Digital et bus|Le bus de terrain/port de communication série et une entrée<br>digitale déclenchent la fonction de roue libre.|
|[3]*|Digital ou bus|Le bus de terrain/port de communication série ou une entrée<br>digitale déclenche la fonction de roue libre.|

#### 8-52 Sélect.freinage CC

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la commande du frein CC à l’aide des bornes (entrées digitales) et/ou du bus de terrain.

|||**REMARQUE**|
|---|---|---|
|Si leparamè|tre 1-10 Construction moteurest r|églé sur[1] PM, SPM non saillant, seule l’option[0] Entrée dig.est disponible.|
|**Option**|**Nom**|**Description**|
|[0]|Entrée dig.|Activer une commande de démarrage via une entrée digitale.|
|[1]|Bus|Activer une commande de démarrage via un port de<br>communication série ou une option bus de terrain.|
|[2]|Digital et bus|Activer une commande de démarrage via le bus de terrain/port de<br>communication série et via l’une des entrées digitales.|
|[3]|Digital ou bus|Activer une commande de démarrage via le bus de terrain/port de<br>communication série ou via l’une des entrées digitales.|

#### 8-53 Sélect.dém.

|Valeur par défaut :|[3] Digital ou bus|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner ce qui déclenche la fonction au démarrage.

<span id="page-240"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Entrée dig.|Une entrée digitale déclenche la fonction au démarrage.|
|[1]|Bus|Un port de communication série ou le bus de terrain déclenche la<br>fonction au démarrage.|
|[2]|Digital et bus|Le bus de terrain/port de communication série et une entrée<br>digitale déclenchent la fonction au démarrage.|
|[3]*|Digital ou bus|Le bus de terrain/port de communication série ou une entrée<br>digitale déclenchent la fonction au démarrage.|
|8-54 Sélect.Invers.|||

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

##### Sélectionner le déclencheur pour la fonction d’inversion.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Entrée dig.|Une entrée digitale déclenche la fonction d’inversion.|
|[1]|Bus|Un port de communication série ou le bus de terrain déclenche la<br>fonction d’inversion.|
|[2]|Digital et bus|Le bus de terrain/port de communication série et une entrée<br>digitale déclenchent la fonction d’inversion.|
|[3]|Digital ou bus|Le bus de terrain/port de communication série ou une entrée<br>digitale déclenche la fonction d’inversion.|
|8-55 Sélect.proc.|||

|Valeur par défaut :|[3] Digital ou bus|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner ce qui déclenche la sélection de process.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Entrée dig.|Une entrée digitale déclenche la sélection de process.|
|[1]|Bus|Un port de communication série ou le bus de terrain déclenche la<br>sélection de process.|
|[2]|Digital et bus|Le bus de terrain/port de communication série et une entrée<br>digitale déclenchent la sélection de process.|
|[3]*|Digital ou bus|Le bus de terrain/port de communication série ou une entrée<br>digitale déclenche la sélection de process.|

<span id="page-241"></span>

#### 8-56 Sélect. réf. par défaut

|Valeur par défaut :|[3] Digital ou bus|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner le déclencheur de la sélection de référence prédéfinie.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Entrée dig.|Une entrée digitale déclenche la sélection de référence prédéfinie.|
|[1]|Bus|Un port de communication série ou le bus de terrain déclenche la<br>sélection de référence prédéfinie.|
|[2]|Digital et bus|Le bus de terrain/port de communication série et une entrée<br>digitale déclenchent la sélection de référence prédéfinie.|
|[3]*|Digital ou bus|Le bus de terrain/port de communication série ou une entrée|
|||digitale déclenche la sélection de référence prédéfinie.|

## 6.10.7 8-7* BACnet

#### 8-70 Instance dispositif BACnet

|Valeur par défaut :|1|Type de paramètre :|Plage, 0 à 4194302|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Saisir un numéro d’ID unique pour le dispositif BACnet.

#### 8-72 Maîtres max MS/TP

|Valeur par défaut :|127|Type de paramètre :|Plage, 1 à 127|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Définir l’adresse du maître qui détient l’adresse la plus haute sur ce réseau. Faire baisser cette valeur pour optimiser l’invitation à émettre pour le jeton.

#### 8-73 Cadres info max MS/TP

|Valeur par défaut :<br>1<br>Type de paramètre :|Plage, 1 à 65534|
|---|---|

<span id="page-242"></span>

|Process :|1 process|Indice de conversion :|0|
|---|---|---|---|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Définir le nombre de trames d’info./de données que le dispositif est autorisé à envoyer lorsqu’il détient le jeton.

#### 8-74 "Startup I am"

|Valeur par défaut :|[0] Vers mise ss tens°|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Choisir si le dispositif doit envoyer le message de service « I-Am » uniquement à la mise sous tension ou en continu avec un intervalle d’environ 1 minute.

|**Option**|**Nom**|**Description**|
|---|---|---|
|*[0]|Vers mise ss tens°||
|[1]|En continu||

#### 8-75 Initialis. mot de passe

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1 à 20|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr [20]|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Saisir le mot de passe nécessaire à l’exécution de la réinitialisation du variateur depuis BACnet.

#### 8-76 VFD Fault Code Mapping New

|Valeur par défaut.|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

<span id="page-243"></span>

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Si cette option est activée, une nouvelle méthode de cartographie des codes de défaut p-VFD selon la norme ASHRAE BACnet est utilisée.

|**Option**|**Nom**|**Description**|
|---|---|---|
|*[0]|Inactif||
|[1]|Actif||

## 6.10.8 8-8* Diagnostics port FC

Ces paramètres permettent de surveiller la communication par bus via le port RD 485 du variateur, bornes 68-69.

#### 8-80 Compt.message bus

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique le nombre de télégrammes valides détectés sur le bus.

#### 8-81 Compt.erreur bus

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0, tableau [6]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique le nombre de télégrammes avec erreurs (p. ex. erreur CRC) détectés sur le bus.

#### 8-82 Compt.message esclave

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique le nombre de télégrammes valides envoyés à l’esclave par le variateur.

#### 8-83 Compt.erreur esclave

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique le nombre de télégrammes d’erreur, qui ne sont pas exécutés par le variateur.

<span id="page-244"></span>

#### Paramètre 8-84 Mess. esclaves envoyés

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique le nb de messages envoyés par ce variateur.

#### 8-85 Erreurs tempo esclave

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique le nb de messages supprimés suite à temporisation.

#### 8-89 Compt. diagnostics

|Valeur par défaut :|0|Type de paramètre :|Plage, 2147483648 à<br>2147483647, tableau [10]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique le nombre de messages détectés sur le bus.

## 6.10.9 8-9* Bus jog.

8-90 Vitesse Bus Jog 1

|Valeur par défaut :|100 tr/min|Type de paramètre :|Plage, 0 à par. 4-13 [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la vitesse de jogging. Vitesse de jogging fixe activée via le port série ou l’option bus de terrain.

#### 8-91 Vitesse Bus Jog 2

|Valeur par défaut :|200 tr/min|Type de paramètre :|Plage, 0 à par. 4-13 [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la vitesse de jogging. Vitesse de jogging fixe activée via le port série ou l’option bus de terrain.

#### 8-95 Retour bus 2

|Valeur par défaut :<br>0|Type de paramètre :|Plage, -200 à 200|
|---|---|---|

<span id="page-245"></span>

|Process :|1 process|Indice de conversion :|0|
|---|---|---|---|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre permet de régler une valeur de retour du bus via le port de communication série ou les options. La valeur de retour fait partie de l’utilisation du retour. Le retour du bus peut être sélectionné comme source du retour.

#### 8-96 Retour bus 3

|Valeur par défaut :|0|Type de paramètre :|Plage, -200 à 200|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre permet de régler une valeur de retour du bus via le port de communication série ou les options. La valeur de retour fait partie de l’utilisation du retour. Le retour du bus peut être sélectionné comme source du retour.
