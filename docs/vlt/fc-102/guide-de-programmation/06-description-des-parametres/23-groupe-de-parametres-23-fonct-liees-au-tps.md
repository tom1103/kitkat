# 6.23 Groupe de paramètres 23- Fonct. liées au tps

## 6.23.1 23-0* Actions tempo

Utiliser les actions temporisées pour des actions exécutées chaque jour ou une fois par semaine. Par exemple, différentes références pour horaires de travail/hors horaires de travail. Il est possible de programmer jusqu’à 10 actions temporisées dans le variateur. Sélectionner le numéro de l’action temporisée dans la liste lors de l’accès au _groupe de paramètres 23-** Fonct. liées au tps_ à partir du LCP. Le paramètre 23-00 Heure activ. et le paramètre 23-04 Tx de fréq. se réfèrent ensuite au numéro de l’action temporisée sélectionnée. Chaque action temporisée est divisée en une période d’activité et une période d’inactivité, au cours desquelles 2 actions différentes peuvent être effectuées.

Les lignes d’affichage 2 et 3 du LCP indiquent l’état du mode d’actions temporisées (paramètre 0-23 Affich. ligne 2 grand et paramètre 0-24 Affich. ligne 3 grand, réglage [1643] État actions tempo).

<span id="page-519"></span>

**REMARQUE**

Un changement de mode via les entrées digitales peut avoir lieu uniquement si le paramètre 23-08 Mode actions tempo est réglé sur [0] Actions tempo auto. Si des ordres sont appliqués simultanément aux entrées digitales pour les actions toujours désactivées et toujours activées, le mode d’actions temporisées passe sur auto et les deux ordres seront ignorés. Si le paramètre 0-70 Régler date&heure n’est pas réglé ou si le variateur est réglé sur le mode Hand on ou Off (p. ex. via le LCP), le mode d’actions temporisées passe sur [0] Désactivé. Les actions temporisées ont une priorité supérieure à celle des mêmes actions/ordres activés via les entrées digitales ou le contrôleur logique avancé.

Les actions programmées dans les actions temporisées sont fusionnées avec les actions correspondantes des entrées digitales, du mot de contrôle via le bus et du contrôleur logique avancé, selon les règles de fusion définies au _groupe de paramètres 8-5* Digital/Bus_ .

**REMARQUE**

Programmer l’horloge ( _groupe de paramètres 0-7* Régl. horloge_ ) correctement pour que les actions temporisées fonctionnent.

**REMARQUE**

Lors du montage du VLT® Analog I/O Option MCB 109, une batterie de secours pour la date et l’heure est incluse.

**REMARQUE**

L’outil de configuration pour PC VLT® Motion Control Tool MCT 10 comporte un guide spécial pour programmer facilement les actions temporisées.

#### 23-00 Heure activ.

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|TimeOfDayWoDate|Changement pendant|Vrai|
|||l’exploitation :||

Règle la période d’activation de l’action souhaitée.

**REMARQUE**

Le variateur ne comporte pas de sauvegarde de la fonction horloge. Le réglage de la date et de l’heure est réinitialisé à la valeur par défaut (01-01-2000 00:00) après une mise hors tension, sauf si un module d’horloge temps réel avec sauvegarde est installé. Le paramètre 0-79 Déf.horloge permet de programmer un avertissement si l’horloge n’a pas été correctement réglée, par exemple après une mise hors tension.

#### 23-01 Action activ.

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Pour les options [32] Déf. sort. dig. A bas– [43] Déf. sort. dig. F haut , voir aussi le _groupe de paramètres 5-3* Sorties digitales_ et le _groupe de paramètres 5-4* Relais_ .

<span id="page-520"></span>

Définir l’action pendant le temps d’activation. Voir le paramètre 13-52 Action contr. logique avancé pour obtenir une description des options.

|**Option**|**Nom**<br>**Description**|
|---|---|
|[0]*|Désactivé|
|[1]|Aucune action|
|[2]|Sélect.proc.1|
|[3]|Sélect.proc.2|
|[4]|Sélect.proc.3|
|[5]|Sélect.proc.4|
|[10]|Réf. prédéf. 0|
|[11]|Réf. prédéf. 1|
|[12]|Réf. prédéf. 2|
|[13]|Réf. prédéf. 3|
|[14]|Réf. prédéf. 4|
|[15]|Réf. prédéf. 5|
|[16]|Réf. prédéf. 6|
|[17]|Réf. prédéf. 7|
|[18]|Sélect. Rampe 1|
|[19]|Sélect. Rampe 2|
|[22]|Fonctionne|
|[23]|Fonction sens antihor|
|[24]|Arrêt|
|[26]|Dcstop|
|[27]|Roue libre|
|[28]|Gel sortie|
|[29]|Tempo début 0|
|[30]|Tempo début 1|
|[31]|Tempo début 2|
|[32]|Déf. sort. dig. A bas|
|[33]|Déf. sort. dig. B bas|
|[34]|Déf. sort. dig. C bas|
|[35]|Déf. sort. dig. D bas|
|[36]|Déf. sort. dig. E bas|
|[37]|Déf. sort. dig. F bas|
|[38]|Déf. sort. dig. A haut|
|[39]|Déf. sort. dig. B haut|
|[40]|Déf. sort. dig. C haut|
|[41]|Déf. sort. dig. D haut|

![](../_img/p0520-03.png){width=701px}

<span id="page-521"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[42]|Déf. sort. dig. E haut||
|[43]|Déf. sort. dig. F haut||
|[60]|Reset compteur A||
|[61]|Reset compteur B||
|[62]|Compteur A (augm.)||
|[63]|Compteur A (dimin.)||
|[64]|Compteur B (augm.)||
|[65]|Compteur B (dimin.)||
|[70]|Dém. Tempo.3||
|[71]|Dém. Tempo.4||
|[72]|Dém. Tempo.5||
|[73]|Dém. Tempo.6||
|[74]|Dém. Tempo.7||
|[75]|Start timer 8||
|[76]|Start timer 9||
|[80]|Mode veille||
|[90]|Mode bipa.ECB réglé||
|[91]|Mode var.ECB réglé||
|[100]|Réinit. alarmes||

#### 23-02 Heure arrêt

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|TimeOfDayWoDate|Changement pendant|Vrai|
|||l’exploitation :||

Règle la période de désactivation de l’action souhaitée.

**REMARQUE**

Le variateur ne comporte pas de sauvegarde de la fonction horloge. Le réglage de la date et de l’heure est réinitialisé à la valeur par défaut (01-01-2000 00:00) après une mise hors tension, sauf si un module d’horloge temps réel avec sauvegarde est installé. Le paramètre 0-79 Déf.horloge permet de programmer un avertissement si l’horloge n’a pas été correctement réglée, par exemple après une mise hors tension.

#### 23-03 Action arrêt

|Valeur par défaut :|[1] Aucune action|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

![](../_img/p0521-09.png){width=720px}

<span id="page-522"></span>

Sélectionner l’action au cours de la période d’inactivité. Voir le paramètre 13-52 Action contr. logique avancé pour obtenir une description des options.

|**Option**|**Nom**<br>**Description**|
|---|---|
|[1]*|Aucune action|
|[2]|Sélect.proc.1|
|[3]|Sélect.proc.2|
|[4]|Sélect.proc.3|
|[5]|Sélect.proc.4|
|[10]|Réf. prédéf. 0|
|[11]|Réf. prédéf. 1|
|[12]|Réf. prédéf. 2|
|[13]|Réf. prédéf. 3|
|[14]|Réf. prédéf. 4|
|[15]|Réf. prédéf. 5|
|[16]|Réf. prédéf. 6|
|[17]|Réf. prédéf. 7|
|[18]|Sélect. Rampe 1|
|[19]|Sélect. Rampe 2|
|[22]|Fonctionne|
|[23]|Fonction sens antihor|
|[24]|Arrêt|
|[26]|Freinage CC|
|[27]|Roue libre|
|[28]|Gel sortie|
|[29]|Tempo début 0|
|[30]|Tempo début 1|
|[31]|Tempo début 2|
|[32]|Déf. sort. dig. A bas|
|[33]|Déf. sort. dig. B bas|
|[34]|Déf. sort. dig. C bas|
|[35]|Déf. sort. dig. D bas|
|[36]|Déf. sort. dig. E bas|
|[37]|Déf. sort. dig. F bas|
|[38]|Déf. sort. dig. A haut|
|[39]|Déf. sort. dig. B haut|
|[40]|Déf. sort. dig. C haut|
|[41]|Déf. sort. dig. D haut|
|[42]|Déf. sort. dig. E haut|

![](../_img/p0522-03.png){width=701px}

<span id="page-523"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[43]|Déf. sort. dig. F haut||
|[60]|Reset compteur A||
|[61]|Reset compteur B||
|[62]|Compteur A (augm.)||
|[63]|Compteur A (dimin.)||
|[64]|Compteur B (augm.)||
|[65]|Compteur B (dimin.)||
|[70]|Dém. Tempo.3||
|[71]|Dém. Tempo.4||
|[72]|Dém. Tempo.5||
|[73]|Dém. Tempo.6||
|[74]|Dém. Tempo.7||
|[75]|Start timer 8||
|[76]|Start timer 9||
|[80]|Mode veille||
|[90]|Mode bipa.ECB réglé||
|[91]|Mode var.ECB réglé||
|[100]|Réinit. alarmes||

#### 23-04 Tx de fréq.

|Valeur par défaut :|[0] Tous les jours|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner les jours auxquels s’applique l’action temporisée. Spécifier les jours ouvrables/chômés aux :

- Paramètre 0-81 Jours de fct.

- Paramètre 0-82 Jours de fct supp.

- Paramètre 0-83 Jours d’arrêt supp _._

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Tous les jours||
|[1]|Jours de fct||
|[2]|Jours sans fct||
|[3]|Lundi||
|[4]|Mardi||
|[5]|Mercredi||
|[6]|Jeudi||

![](../_img/p0523-09.png){width=720px}

<span id="page-524"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[7]|Vendredi||
|[8]|Samedi||
|[9]|Dimanche||
|[10]|Day 1 of month||
|[11]|Day 2 of month||
|[12]|Day 3 of month||
|[13]|Day 4 of month||
|[14]|Day 5 of month||
|[15]|Day 6 of month||
|[16]|Day 7 of month||
|[17]|Day 8 of month||
|[18]|Day 9 of month||
|[19]|Day 10 of month||
|[20]|Day 11 of month||
|[21]|Day 12 of month||
|[22]|Day 13 of month||
|[23]|Day 14 of month||
|[24]|Day 15 of month||
|[25]|Day 16 of month||
|[26]|Day 17 of month||
|[27]|Day 18 of month||
|[28]|Day 19 of month||
|[29]|Day 20 of month||
|[30]|Day 21 of month||
|[31]|Day 22 of month||
|[32]|Day 23 of month||
|[33]|Day 24 of month||
|[34]|Day 25 of month||
|[35]|Day 26 of month||
|[36]|Day 27 of month||
|[37]|Day 28 of month||
|[38]|Day 29 of month||
|[39]|Day 30 of month||
|[40]|Day 31 of month||

23-08 Mode actions tempo

|Valeur par défaut :|[0] Actions tempo auto|Type de paramètre :<br>Option|
|---|---|---|

<span id="page-525"></span>

|Process :|2 process|Indice de conversion :|–|
|---|---|---|---|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Activer et désactiver les actions temporisées automatiques.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Actions tempo auto|Activer les actions temporisées.|
|[1]|Act° tempo désact.|Désactiver les actions temporisées, fonctionnement normal selon<br>les ordres de commande.|
|[2]|Actions tjs activées|Désactiver les actions temporisées. Les actions sont toujours<br>activées.|
|[3]|Actions tjs désact.|Désactiver les actions temporisées. Les actions sont toujours<br>désactivées.|

#### 23-09 Réactivation actions tempo

|Valeur par défaut :|[1] Activé|Type de paramètre :<br>Option|
|---|---|---|
|Process :|2 process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]|Désactivé|Après une mise à jour de :<br>l<br>cycle de puissance<br>l<br>réglage date<br>l<br>heure<br>l<br>bascule entre heure d’été et heure d’hiver<br>l<br>bascule entre mode Hand et mode Auto<br>l<br>bascule entre Actions tjs activées et Actions tjs désact.<br>l<br>changement de process où toutes les actions activées sont<br>passées obligatoirement en actions désactivées jusqu’à la<br>prochaine action activée. Toutes les actions désactivées<br>restent inchangées.|
|[1]*|Activé|Après une mise à jour de la durée/condition, les actions activées et<br>désactivées sont immédiatement réglées sur la programmation en<br>temps réel des actions activées et désactivées.|

<span id="page-526"></span>

![](../_img/p0526-01.png){width=682px}

**Illustration 94: Exemple de test de réactivation**

## 6.23.2 23-1* Maintenance

L’usure nécessite d’inspecter et d’entretenir régulièrement les éléments de l’application, tels que les paliers du moteur, les capteurs de signal de retour, les joints et les filtres. La maintenance préventive permet de programmer les intervalles d’entretien dans le variateur. Le variateur délivre un message lorsqu’une intervention de maintenance est nécessaire. Il est possible de programmer 20 événements de maintenance préventive dans le variateur.

Préciser les points suivants pour chaque événement :

- élément de maintenance (paliers moteur, par exemple) ;

- action de maintenance (remplacement, par exemple) ;

- base temporelle de maintenance (heures de fonctionnement ou date et heure spécifiques, par exemple) ;

- intervalle de maintenance ou date et heure de la prochaine maintenance.

**REMARQUE**

Pour désactiver un événement de maintenance préventive, régler le paramètre 23-12 Base tps maintenance associé sur [0] Désactivé.

La maintenance préventive peut être programmée depuis le LCP, mais l’utilisation du VLT® Motion Control Tool MCT 10 sur PC est recommandée.

<span id="page-527"></span>

![](../_img/p0527-01.png){width=682px}

**Illustration 95: Menu Maintenance, MCT 10**

Le LCP indique (avec une icône en forme de clé et une lettre M) le moment d’appliquer une action de maintenance préventive, et peut être programmé pour effectuer un signalement sur une sortie digitale dans le _groupe de paramètres 5-3* Sorties digitales_ . L’état de la maintenance préventive est indiqué au paramètre 16-96 Mot maintenance. Une indication de maintenance préventive peut être réinitialisée par une entrée digitale, le bus FC ou manuellement à partir du PLC via le paramètre 23-15 Reset mot de maintenance.

**REMARQUE**

Les événements de maintenance préventive sont définis dans un tableau de 20 éléments. Par conséquent, chaque événement de maintenance préventive doit utiliser le même indice d’élément de tableau dans le paramètre 23-10 Élément entretenu jusqu’au paramètre 23-14 Date et heure maintenance.

#### 23-10 Élément entretenu

|Valeur par défaut :|[1] Paliers moteur|Type de paramètre :|Option, tableau [20]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Tableau comportant 20 éléments, affichés sous le numéro de paramètre de l’affichage. Appuyer sur [OK] et passer d’un élément à un autre à l’aide des touches [◄], [►], [▲] et [▼]. Sélectionner l’élément à associer à l’événement de maintenance préventive.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1]*|Paliers moteur||
|[2]|Paliers ventilateur||
|[3]|Paliers pompe||
|[4]|Vanne||

<span id="page-528"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[5]|Transmetteur de pression||
|[6]|Transmetteur débit||
|[7]|Transmetteur température||
|[8]|Joints pompe||
|[9]|Courroie ventilateur||
|[10]|Filtre||
|[11]|Ventilateur refroidiss. variat||
|[12]|Ctrl santé système||
|[13]|Garantie||
|[20]|Texte maintenance 0||
|[21]|Texte maintenance 1||
|[22]|Texte maintenance 2||
|[23]|Texte maintenance 3||
|[24]|Texte maintenance 4||
|[25]|Texte maintenance 5||
|[26]|Service log full||

#### 23-11 Action de mainten.

|Valeur par défaut :|[1] Lubrifier|Type de paramètre :|Option, tableau [20]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

##### Sélectionner l’action à associer à l’événement de maintenance préventive.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1]*|Lubrifier||
|[2]|Nettoyer||
|[3]|Remplacer||
|[4]|Inspecter/contrôler||
|[5]|Réviser||
|[6]|Renouveler||
|[7]|Contrôler||
|[20]|Texte maintenance 0||
|[21]|Texte maintenance 1||
|[22]|Texte maintenance 2||
|[23]|Texte maintenance 3||
|[24]|Texte maintenance 4||

![](../_img/p0528-06.png){width=701px}

<span id="page-529"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[25]|Texte maintenance 5||
|[28]|Clear logs||

#### 23-12 Base tps maintenance

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option, tableau [20]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Choisir la base de temps à associer à l’événement de maintenance préventive.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé|Désactive l’événement de maintenance préventive.|
|[1]|Heures fonction.|Indique le nombre d’heures de fonctionnement du moteur. Ces<br>heures ne sont pas réinitialisées à la mise sous tension. Spécifier<br>l’intervalle de temps de maintenance auparamètre 23-13 Temps<br>entre 2 entretiens.|
|[2]|Heures mises ss tension|Le nombre d’heures de fonctionnement du variateur. Ces<br>heures ne sont pas réinitialisées à la mise sous tension. Spécifier<br>l’intervalle de temps de maintenance auparamètre 23-13 Temps<br>entre 2 entretiens.|
|[3]|Date & heure|Utilise l’horloge interne. Spécifier la date et l’heure de la prochaine<br>maintenance dans leparamètre 23-14 Date et heure maintenance.|

#### 23-13 Temps entre 2 entretiens

|Valeur par défaut :|1|Type de paramètre :|Plage, 1 à 2147483647, tableau<br>[20]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Régler l’intervalle associé à l’événement actuel de maintenance préventive. Ce paramètre est utilisé uniquement si [1] Heures fonction. ou [2] Heures mises ss tension est sélectionné dans le paramètre 23-12 Base tps maintenance. La temporisation est réinitialisée dans le paramètre 23-15 Reset mot de maintenance.

#### 23-14 Date et heure maintenance

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [20]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant|Vrai|
|||l’exploitation :||

Régler la date et l’heure de la prochaine maintenance si l’événement de maintenance préventive est basé sur ces éléments. Les formats de la date et de l’heure dépendent respectivement des réglages effectués dans le paramètre 0-71 Format date et paramètre 0-72 Format heure.

<span id="page-530"></span>

**REMARQUE**

Le variateur ne comporte pas de sauvegarde de la fonction horloge. Le réglage de la date et de l’heure est réinitialisé à la valeur par défaut (01-01-2000 00:00) après une mise hors tension. Le paramètre 0-79 Déf.horloge permet de programmer un avertissement si l’horloge n’a pas été correctement réglée, par exemple après une mise hors tension. Régler l’heure avec au moins une heure de décalage par rapport à l’heure réelle.

**REMARQUE**

Lors du montage d’une carte option VLT® Analog I/O option MCB 109, une alimentation de secours pour la date et l’heure est incluse.

#### 23-15 Reset mot de maintenance

|Valeur par défaut :|[0] Pas de reset|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Lorsque les messages sont réinitialisés, l’élément, l’action et la date et l’heure de maintenance ne sont pas annulés. Le paramètre 23-12 Base tps maintenance est réglé sur [0] Désactivé.

Régler ce paramètre sur [1] Reset pour réinitialiser le mot de maintenance dans le paramètre 16-96 Mot maintenance et réinitialiser le message affiché sur le LCP. Ce paramètre revient à [0] Pas de reset lorsque la touche [OK] est actionnée.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de reset||
|[1]|Reset||

#### 23-16 Texte maintenance

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20, tableau [6]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant|Vrai|
|||l’exploitation :||

Six textes individuels (Texte maintenance 0 ... Texte maintenance 5) peuvent être écrits pour être utilisés au paramètre 23-10 Élément entretenu ou au paramètre 23-11 Action de mainten. Le texte est écrit conformément aux consignes du paramètre 0-37 Affich. texte 1.

## 6.23.3 23-5* Journ.énerg

Le variateur cumule en permanence la consommation du moteur contrôlé, en fonction de la puissance réelle produite par le variateur.

Ces données peuvent être exploitées à des fins de journalisation énergétique permettant de comparer et de structurer les informations sur la consommation d’énergie par rapport au temps.

Il existe 2 fonctions :

- Les données liées à une période préprogrammée définie par une date et une heure de démarrage.

- Les données liées à une période prédéfinie antérieure, telles que les sept derniers jours au sein de la période préprogrammée.

<span id="page-531"></span>

Pour chacune de ces deux fonctions, les données sont stockées dans plusieurs compteurs permettant de sélectionner une plage temporelle et une division en heures, jours ou semaines.

La période/division (résolution) peut être réglée au paramètre 23-50 Résolution enregistreur d’énergie.

Les données reposent sur la valeur enregistrée par le compteur kWh du variateur. Cette valeur de compteur peut être consultée au paramètre 15-02 Compteur kWh qui contient la valeur cumulée depuis la première mise sous tension ou la dernière réinitialisation du compteur (paramètre 15-06 Reset comp. kWh).

Toutes les données du journal énergétique sont stockées dans des compteurs et peuvent être consultées au paramètre 23-53 Journ.énerg.

![](../_img/p0531-05.png){width=682px}

**Illustration 96: Graphique du journal énergétique**

Le compteur 00 contient toujours les données les plus anciennes. Un compteur couvre une période comprise entre XX:00 et XX:59 en heures ou entre 00:00 et 23:59 en jours. Si l’enregistrement porte sur les dernières heures ou les derniers jours, les compteurs interviennent sur le contenu à XX:00 toutes les heures ou à 00:00 chaque jour. Le compteur présentant l’indice le plus élevé fait toujours l’objet d’une mise à jour (données de l’heure réelle depuis XX:00 ou du jour réel depuis 00:00).

Le contenu des compteurs peut être affiché sous forme de barres sur le LCP. Sélectionner _Menu rapide_ , _Enregistrements_ , _Journ.énerg : Bin. cont. tendance/Bin. tempo. tendance/Comparaison tendance_ .

#### 23-50 Résolution enregistreur d’énergie

|Valeur par défaut :|[5] Dernières 24h|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Le variateur ne comporte pas de sauvegarde de la fonction horloge. Le réglage de la date et de l’heure est réinitialisé à la valeur par défaut (01-01-2000 00:00) après une mise hors tension, sauf si un module d’horloge temps réel avec sauvegarde est installé. Par conséquent, l’enregistrement est arrêté jusqu’au nouveau réglage de la date et de l’heure au paramètre 0-70 Régler date&heure. Le paramètre 0-79 Déf.horloge permet de programmer un avertissement si l’horloge n’a pas été correctement réglée, par exemple après une mise hors tension.

Sélectionner le type de période pour l’enregistrement de la consommation : [0] Heure du jour , [1] Jour semaine ou [2] Jour du mois. Les compteurs contiennent les données d’enregistrement à compter de la date/heure de début programmées ( _paramètre 23-51 Démar. période_ ) et le nombre d’heures/jours de programmation défini au paramètre 23-50 Résolution enregistreur d’énergie. L’enregistrement démarre à la date programmée au paramètre 23-51 Démar. période, et se poursuit jusqu’à la fin de la journée/de la semaine/du mois.

<span id="page-532"></span>

Les compteurs comprennent les données d’une journée, d’une semaine ou des cinq semaines précédentes jusqu’au moment présent. L’enregistrement commence à la date programmée au paramètre 23-51 Démar. période. Dans tous les cas, la division de la période fait référence aux heures de mise sous tension (durée pendant laquelle le variateur est mis sous tension).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Heure du jour||
|[1]|Jour de la semaine||
|[2]|Jour du mois||
|[5]*|Dernières 24h||
|[6]|7 dern. jours||
|[7]|5 dern.semaines||

#### 23-51 Démar. période

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Lors du montage du VLT® Analog I/O Option MCB 109, une batterie de secours pour la date et l’heure est incluse.

Régler la date et l’heure de mise à jour des compteurs par le journal énergétique. L’enregistrement démarre à la date et à l’heure programmées dans ce paramètre et stocke les données dans le compteur [00]. Le format de la date dépend du réglage défini au paramètre 0-71 Format date, alors que le format de l’heure dépend du réglage du paramètre 0-72 Format heure.

#### 23-53 Journ.énerg

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295, tableau<br>[31]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Tous les compteurs sont automatiquement réinitialisés lors d’une modification du réglage du paramètre 23-50 Résolution enregistreur d’énergie. En cas de dépassement, la mise à jour des compteurs s’arrête à la valeur maximum.

**REMARQUE**

Lors du montage du VLT® Analog I/O Option MCB 109, une batterie de secours pour la date et l’heure est incluse.

Tableau avec un certain nombre d’éléments correspondant au nombre de compteurs ([00]-[xx] sous les numéros de paramètre de l’affichage). Appuyer sur [OK] et passer d’un élément à un autre à l’aide des touches [▲] et [▼]. Éléments du tableau :

<span id="page-533"></span>

![](../_img/p0533-01.png){width=682px}

**Illustration 97: Journ.énerg**

Les données de la dernière période sont stockées dans le compteur présentant l’indice le plus élevé. À la mise hors tension, toutes les valeurs de compteur sont mémorisées et reprises à la prochaine mise sous tension.

#### 23-54 Reset journ.énerg

|Valeur par défaut :|[0] Pas de reset|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner [1] Reset pour réinitialiser toutes les valeurs des compteurs associés au journal énergétique mentionnées au paramètre 23-53 Journ.énerg. Après activation de la touche [OK], le réglage de la valeur du paramètre passe automatiquement à [0] Pas de reset.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de reset||
|[1]|Reset||

## 6.23.4 23-6* Tendance

L’analyse des tendances permet de surveiller une variable de process au fil du temps et d’enregistrer la fréquence de classement des données dans chacune des dix plages de données définies par l’utilisateur. Cet outil se révèle pratique pour obtenir un aperçu rapide et accéder à des indications d’amélioration du fonctionnement.

Il est possible de créer deux ensembles de données pour l’analyse des tendances afin de comparer les valeurs actuelles d’une variable d’exploitation sélectionnée avec les données d’une certaine période de référence pour cette même variable. Cette période de référence peut être préprogrammée (paramètre 23-63 Démarr.périod.tempo et paramètre 23-64 Arrêt périod.tempo). Les deux ensembles de données peuvent être consultés au paramètre 23-61 Données bin. continues (actuelles) et au paramètre 23-62 Données bin. tempo. (référence).

Il est possible de créer une analyse des tendances pour les variables d’exploitation suivantes :

- Puissance

- VLT

- Fréquence de sortie

- Vitesse du moteur

<span id="page-534"></span>

La fonction d’analyse des tendances inclut dix compteurs (formant un système de stockage) pour chaque ensemble de données contenant les numéros d’enregistrement reflétant la fréquence de répartition de la variable d’exploitation au sein des dix intervalles prédéfinis. Le tri s’effectue selon une valeur relative de la variable.

La valeur relative de la variable d’exploitation est déterminée comme suit :

- réelle/nominale x 100 % – pour la puissance et le courant ;

- réelle/max. x 100 % – pour la fréquence de sortie et la vitesse du moteur.

Chaque intervalle peut être réglé individuellement, mais représentera par défaut 10 % de chacun d’entre eux. La puissance et le courant peuvent dépasser la valeur nominale, mais ces enregistrements sont inclus dans le compteur 90 %-100 % (MAX).

![](../_img/p0534-06.png){width=682px}

**Illustration 98: Heure et valeurs relatives**

La valeur de la variable d’exploitation sélectionnée est enregistrée toutes les secondes. Si une valeur a été enregistrée comme étant égale à 13 %, le compteur 10 % à < 20 % est mis à jour avec la valeur 1. Si la valeur reste à 13 % pendant 10 s, 10 est ajouté à la valeur du compteur.

Le contenu des compteurs peut être affiché sous forme de barres sur le LCP. Sélectionner _Menu rapide_ ⇒ _Enregistrements : Bin. cont. tendance/Bin. tempo. tendance/Comparaison tendance_ .

**REMARQUE**

Les compteurs se mettent en route chaque fois que le variateur est mis sous tension. Un cycle de puissance peu après un reset remet les compteurs à zéro. Les données EEPROM sont mises à jour toutes les heures.

#### 23-60 Variabl.tend.

|Valeur par défaut :|[2] Fréquence [Hz]|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner la variable d’exploitation à surveiller pour l’analyse des tendances.

<span id="page-535"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Puissance moteur [kW]|Puissance fournie au moteur. La référence de la valeur relative<br>correspond à la puissance nominale du moteur programmée au<br>paramètre 1-20 Puissance moteur [kW]ou auparamètre 1-21<br>Puissance moteur [CV]. La valeur réelle peut être consultée au<br>paramètre 16-10 Puissance moteur [kW]ou auparamètre 16-11<br>Puissance moteur[CV].|
|[1]|Courant [A]|Courant de sortie vers le moteur. La référence de la valeur relative<br>correspond au courant nominal du moteur duparamètre 1-24<br>Courant moteur. La valeur réelle peut être consultée auparamètre<br>16-14 Courant moteur.|
|[2]*|Fréquence [Hz]|Fréquence de sortie appliquée au moteur. La référence de la<br>valeur relative correspond à la fréquence de sortie maximale<br>programmée dans leparamètre 4-14 Vitesse moteur limite haute<br>[Hz]. La valeur réelle peut être consultée auparamètre 16-13<br>Fréquence moteur.|
|[3]|Vit. mot. [tr/m]|La référence de la valeur relative correspond à la vitesse maximale<br>du moteur programmée auparamètre 4-13 Vit.mot., limite supér.<br>[tr/min].|
|23-61 Données bin|. continues||
|Valeur par défaut :|0|Type de paramètre :<br>Plage, 0 à 4294967295, tableau<br>[10]|
|Process :|Tous les process|Indice de conversion :<br>0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :<br>Vrai|

Tableau de 10 éléments ([0]-[9] sous le numéro de paramètre de l’affichage). Appuyer sur [OK] et passer d’un élément à l’autre à l’aide des touches [▲] et [▼]. 10 compteurs indiquant la fréquence d’occurrence de la variable d’exploitation surveillée, triés selon les intervalles suivants :

- Compteur [0] : 0 %...<10 %

- Compteur [1] : 10 %...<20 %

- Compteur [2] : 20 %...<30 %

- Compteur [3] : 30 %...<40 %

- Compteur [4] : 40 %...<50 %

- Compteur [5] : 50 %...<60 %

- Compteur [6] : 60 %...<70 %

- Compteur [7] : 70 %...<80 %

- Compteur [8] : 80 %...<90 %

- Compteur [9] : 90 %...100 % ou maximum

Les limites minimum susmentionnées pour les intervalles sont des limites par défaut. Elles peuvent être modifiées au paramètre 23-65 Valeur bin. min. Démarre le décompte à la première mise sous tension du variateur. Tous les compteurs peuvent être remis à 0 au paramètre 23-66 Reset données bin. continues.

<span id="page-536"></span>

#### 23-62 Données bin. tempo.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295, tableau<br>[10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Tableau de 10 éléments ([0]-[9] sous le numéro de paramètre de l’affichage). Appuyer sur [OK] et passer d’un élément à l’autre à l’aide des touches [▲] et [▼]. 10 compteurs indiquant la fréquence d’occurrence de la variable d’exploitation surveillée, triés selon les intervalles suivants :

- Compteur [0] : 0-<10 %

- Compteur [1] : 10-<20 %

- Compteur [2] : 20-<30 %

- Compteur [3] : 30-<40 %

- Compteur [4] : 40-<50 %

- Compteur [5] : 50-<60 %

- Compteur [6] : 60-<70 %

- Compteur [7] : 70-<80 %

- Compteur [8] : 80-<90 %

- Compteur [9] : 90-< 100 % ou maximum

Commence à compter à la date/heure programmées au paramètre 23-63 Démarr.périod.tempo., et s’arrête à la date/heure programmées au paramètre 23-64 Arrêt périod.tempo. Tous les compteurs peuvent être réinitialisés à 0 dans le paramètre 23-67 Reset données bin. tempo.

23-63 Démarr.périod.tempo

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Le variateur ne comporte pas de sauvegarde de la fonction horloge. Le réglage de la date et de l’heure est réinitialisé à la valeur par défaut (01-01-2000 00:00) après une mise hors tension, sauf si un module d’horloge temps réel avec sauvegarde est installé. Par conséquent, l’enregistrement est arrêté jusqu’au nouveau réglage de la date et de l’heure au paramètre 0-70 Régler date&heure. Le paramètre 0-79 Déf.horloge permet de programmer un avertissement si l’horloge n’a pas été correctement réglée, par exemple après une mise hors tension.

**REMARQUE**

Lors du montage du VLT® Analog I/O Option MCB 109, une batterie de secours pour la date et l’heure est incluse.

Régler la date et l’heure auxquelles l’analyse de tendances démarre la mise à jour des compteurs de données temporisées. Le format de la date dépend du réglage défini au paramètre 0-71 Format date, alors que le format de l’heure dépend du réglage du paramètre 0-72 Format heure.

<span id="page-537"></span>

#### 23-64 Arrêt périod.tempo

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Lors du montage du VLT® Analog I/O Option MCB 109, une batterie de secours pour la date et l’heure est incluse.

Régler la date et l’heure auxquelles l’analyse de tendances doit arrêter la mise à jour des compteurs de données temporisées. Le format de la date dépend du réglage défini au paramètre 0-71 Format date, alors que le format de l’heure dépend du réglage du paramètre 0-72 Format heure.

#### 23-65 Valeur bin. min.

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 100 %, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Tableau de 10 éléments ([0]-[9] sous le numéro de paramètre de l’affichage). Appuyer sur [OK] et passer d’un élément à un autre à l’aide des touches [▲] et [▼]. Régler la limite minimum de chaque intervalle au paramètre 23-61 Données bin. continues et au paramètre 23-62 Données bin. tempo. Exemple : Si [1] counter est sélectionné et que le réglage est modifié de 10 % à 12 %, [0] counter est basé sur l’intervalle 0 à <12 % et [1] counter sur l’intervalle 12 % à <20 %.

#### 23-66 Reset données bin. continues

|Valeur par défaut :|[0] Pas de reset|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uin8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner [1] Reset pour réinitialiser toutes les valeurs des compteurs associés au journal énergétique mentionnées au paramètre 23-61 Données bin. continues. Après activation de la touche [OK], le réglage de la valeur du paramètre passe automatiquement à [0] Pas de reset.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de reset||
|[1]|Reset||

23-67 Reset données bin. tempo.

|Valeur par défaut :|[0] Pas de reset|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-538"></span>

Sélectionner [1] Reset pour réinitialiser toutes les valeurs des compteurs associés au journal énergétique mentionnées au paramètre 23-62 Données bin. tempo. Après activation de la touche [OK], le réglage de la valeur du paramètre passe automatiquement à [0] Pas de reset.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de reset||
|[1]|Reset||

## 6.23.5 23-8* Compt. récup.

Le variateur inclut une caractéristique capable de fournir une estimation approximative du recouvrement dans les cas où le variateur a été monté dans une installation existante afin d’assurer des économies d’énergie. La référence relative aux économies consiste en une valeur définie représentant la puissance moyenne produite avant la mise à niveau à la commande de vitesse variable.

|P<br>Puissance nominale pour<br>la taille de moteur utilisée<br>(P 1-20/21)|259.12|
|---|---|
|Puissance réelle<br>fournie avec commande<br>de vitesse variable<br>(lire P 16-10/11)<br>Puissance de référence<br>(à vitesse fixe)<br>(P 23-80)|e30ba|

**Illustration 99: Comparaison entre la puissance de référence et la puissance réelle**

La différence entre la puissance de référence à vitesse fixe et la puissance réelle produite avec la commande de vitesse représente l’économie réelle.

En tant que valeur dans le cas de la vitesse fixe, la puissance nominale du moteur (kW) est multipliée par un facteur (en %) représentant la puissance produite à vitesse fixe. La différence entre cette puissance de référence et la puissance réelle est cumulée et mémorisée. La différence énergétique peut être consultée dans le paramètre 23-83 Éco. d’énergie. La valeur cumulée de la différence de puissance consommée est multipliée par les frais énergétiques en devise locale et l’investissement est soustrait du résultat. Il est également possible de consulter le calcul relatif aux économies dans le paramètre 23-84 Éco. d’échelle. Le seuil de rentabilité (récupération) est obtenu lorsque la valeur négative lue au paramètre devient positive.

![](../_img/p0538-09.png){width=509px}

Il est impossible de réinitialiser le compteur d’économies d’énergie, mais il peut être arrêté à tout moment en réglant le paramètre 23-80 Facteur réf. de puiss. sur 0.

**Tableau 51: Vue d’ensemble des paramètres**

|**Paramètres de définition des ré**|**glages**|**Paramètres d’affichage**||
|---|---|---|---|
|Puissance nominale du moteur|Paramètre 1-20 Puissance<br>moteur [kW]/1-21 Puissance<br>moteur [CV]|Économies d’énergie|Paramètre 23-83 Éco. d’énergie|
|Facteur de puissance de réfé-<br>rence en %|Paramètre 23-80 Facteur réf. de<br>puiss.|Puissance réelle|Paramètre 16-10 Puissance<br>moteur [kW]/paramètre 16-11<br>Puissance moteur [CV]|
|Frais énergétiques par kWh|Paramètre 23-81 Coût de<br>l’énergie|Économies|Paramètre 23-84 Éco. d’échelle|
|Investissement|Paramètre 23-82 Investissement|–|–|

<span id="page-539"></span>

#### 23-80 Facteur réf. de puiss.

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Régler le pourcentage de la puissance nominale du moteur (réglée au paramètre 1-20 Puissance moteur [kW] ou au paramètre 1-21 Puissance moteur [CV]) qui représente la puissance moyenne produite lors du fonctionnement à vitesse fixe (avant la mise à niveau à la commande de vitesse variable). Choisir une valeur différente de zéro pour amorcer le compteur.

#### 23-81 Coût de l’énergie

|Valeur par défaut :|1|Type de paramètre :|Plage, 0 à 999999,99|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Définir le coût réel d’un kWh en devise locale. Si les frais énergétiques sont modifiés ultérieurement, cela aura un impact sur le calcul de toute la période.

#### 23-82 Investissement

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 999999999|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Définir la valeur de l’investissement consacré à la mise à niveau de l’installation avec la commande de vitesse. Utiliser la même devise que celle du paramètre 23-81 Coût de l’énergie.

23-83 Éco. d’énergie

|Valeur par défaut :|0 kWh|Type de paramètre :|Plage, 0 à 0 kWh|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|75|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre permet d’afficher la différence cumulée entre la puissance de référence et la puissance de sortie réelle. Si la puissance du moteur est réglée en CV (paramètre 1-21 Puissance moteur [CV]), la valeur correspondante en kW est utilisée pour les économies d’énergie.

#### 23-84 Éco. d’échelle

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 2147483647|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre permet d’afficher le calcul établi selon la formule susmentionnée (en devise locale).

<span id="page-540"></span>

#### 23-85 CO2 Conversion Factor

|Valeur par défaut :|500 g|Type de paramètre :|Plage, 0 à 1000 g|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir les émissions de CO2 en grammes pour 1 kWh d’énergie électrique produite. Les valeurs normales d’émission de gaz à effet de serre pour l’ensemble du cycle de vie de différentes sources d’énergie sont les suivantes :

- Renouvelables : 25 g.

- Nucléaire : 70 g.

- Gaz naturel : 350 g.

- Pétrole : 800 g.

- Charbon : 1 000 g.

Pour des valeurs d’émission plus précises dans certaines région, contacter l’agence régionale de l’environnement.

#### 23-86 CO2 Reduction

|Valeur par défaut :|0 kg|Type de paramètre :|Plage, 0 à 0 kg|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Indique l’épuisement du CO2 en kg en fonction du facteur de conversion du CO2 (paramètre 23-85 CO2 Conversion Factor) et de l’énergie économisée (paramètre 23-83 Éco. d’énergie).
