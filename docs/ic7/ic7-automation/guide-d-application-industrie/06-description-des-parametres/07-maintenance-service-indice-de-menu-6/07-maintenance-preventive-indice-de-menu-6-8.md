# 6.7.7 Maintenance préventive (indice de menu 6.8)

## 6.7.7.1 Configuration de la maintenance préventive

Lors de la configuration des paramètres à l’aide du panneau de commande ou de MyDrive Insight, les paramètres sont regroupés en écrans comme indiqué sur l’image suivante.

<span id="page-279"></span>

#### Description des paramètres

![](../../_img/p0279-02.png){width=682px}

**Illustration 78: Paramètres de maintenance préventive dans MyDrive Insight**

**1.** Définissez le _type de déclencheur_ de la maintenance.

Sélectionnez la manière dont le besoin de maintenance est déterminé. Il existe quatre types de déclencheurs :

   - ¢ Désactivé (par défaut)

   - ¢ Heures de fonctionnement (les heures de fonctionnement du moteur)

   - ¢ Heures de fonctionnement (les heures de fonctionnement du variateur)

   - ¢ Nbr. de démarrages

**2.** Définissez _l’intervalle_ de maintenance. L’intervalle correspond au nombre d’heures ou au nombre de démarrages du moteur déterminant la nécessité d’une intervention de maintenance.

**3.** Appuyez sur _Apply_ pour terminer le réglage des paramètres.

Lorsqu’un besoin de maintenance est déclenché, le variateur émet un avertissement et affiche la demande de maintenance dans MyDrive Insight et sur le panneau de commande.

Pour supprimer la demande de maintenance, la notification doit être acquittée en cliquant sur _OK_ dans MyDrive Insight ou en appuyant sur le bouton _OK_ sur le panneau de commande. L’acquittement supprime l’avertissement et programme un nouveau déclencheur d’entretien avec les mêmes valeurs (par exemple 1 000 heures de fonctionnement).

<span id="page-280"></span>

![](../../_img/p0280-02.png){width=683px}

**Illustration 79: Avertissement de maintenance dans MyDrive Insight**

![](../../_img/p0280-04.png){width=683px}

**Illustration 80: Avertissement de maintenance sur le panneau de commande**

## 6.7.7.2 État maintenance préventive (indice de menu 6.8.1)

### P 6.8.1.1 Mot d’état de maintenance préventive

Indique l’état actuel des services de maintenance préventive. Le bit 0 représente l’élément 1, le bit 1 représente l’élément 2, etc.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 65535)|
|---|---|---|---|
|**Numéro de**|7042|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture seule|

### P 6.8.1.2 Mot d’acquittement de la maintenance préventive

Acquitter une demande de service de maintenance préventive. Pour acquitter la demande 1, définir le bit 0, pour la demande 2, définir le bit 1, etc. Les bits sont automatiquement réinitialisés.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 65535)|
|---|---|---|---|
|**Numéro de**|7043|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

## 6.7.7.3 Notification de demande de maintenance et accusé de réception par bus de terrain

Les déclencheurs de maintenance préventive et les paramètres d’intervalle de maintenance peuvent être définis via le bus de terrain à l’aide des paramètres suivants :

<span id="page-281"></span>

**Tableau 26: Paramètres de déclenchement du bus de terrain**

|**Nom du paramètre**|**Numéro de paramètre**|
|---|---|
|Maintenance préventive - Déclencheur 1|7002|
|Maintenance préventive - Déclencheur 2|7026|
|Maintenance préventive - Déclencheur 3|7013|
|Maintenance préventive - Déclencheur 4|7014|
|Maintenance préventive - Déclencheur 5|7029|
|Maintenance préventive - Déclencheur 6|7031|
|Maintenance préventive - Déclencheur 7|7032|
|Maintenance préventive - Déclencheur 8|7033|
|Maintenance préventive - Déclencheur 9|7034|
|Maintenance préventive - Déclencheur 10|7035|

**Tableau 27: Paramètres d’intervalle de maintenance du bus de terrain**

|**Nom du paramètre**|**Numéro de paramètre**|
|---|---|
|Maintenance préventive - Intervalle 1|7003|
|Maintenance préventive - Intervalle 2|7025|
|Maintenance préventive - Intervalle 3|7017|
|Maintenance préventive - Intervalle 4|7018|
|Maintenance préventive - Intervalle 5|7019|
|Maintenance préventive - Intervalle 6|7037|
|Maintenance préventive - Intervalle 7|7038|
|Maintenance préventive - Intervalle 8|7039|
|Maintenance préventive - Intervalle 9|7040|
|Maintenance préventive - Intervalle 10|7041|

La demande de maintenance peut également être lue via le bus de terrain à l’aide du paramètre Mot d’état de maintenance préventive (N ° 7042). Les bits du mot représentent chacun des 10 éléments de maintenance.

**Tableau 28: Paramètre Mot d’état de maintenance préventive**

|**Bit**|**Description**|
|---|---|
|0|Demande de service - Élément 1|
|1|Demande de service - Élément 2|
|2|Demande de service - Élément 3|
|3|Demande de service - Élément 4|
|4|Demande de service - Élément 5|
|5|Demande de service - Élément 6|
|6|Demande de service - Élément 7|
|7|Demande de service - Élément 8|

<span id="page-282"></span>

**Tableau 28: Paramètre Mot d’état de maintenance préventive - (suite)**

|**Bit**|**Description**|
|---|---|
|8|Demande de service - Élément 9|
|9|Demande de service - Élément 10|

Les requêtes peuvent être acquittées via le bus de terrain avec le paramètre Preventive Maintenance Acknowledge Word (N° 7043). Les bits du mot dans le paramètre représentent chacun des 10 éléments de maintenance de la même manière.
