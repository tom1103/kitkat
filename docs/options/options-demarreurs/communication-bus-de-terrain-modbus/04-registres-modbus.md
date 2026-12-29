# 4 Registres Modbus

## 4.1 Configuration du PLC

Utiliser les tableaux dans 4.5 Mode standard pour mapper les registres dans le dispositif aux adresses dans le PLC.

**REMARQUE**

Toutes les références aux registres concernent les registres dans le dispositif sauf indication contraire.

## 4.2 Compatibilité

La Modbus RTU Card prend en charge 2 modes d'exploitation :

- En mode standard, le dispositif utilise des registres définis dans les spécifications du protocole Modbus.

- En mode antérieur, le dispositif utilise les mêmes registres que le module Modbus amovible fourni par Danfoss pour être utilisé avec des démarreurs progressifs antérieurs. Certains registres sont différents de ceux indiqués dans les spécifications du protocole Modbus.

## 4.3 Garantir une commande sûre et réussie

Les données écrites dans le dispositif restent dans ses registres jusqu'à ce qu'elles soient écrasées ou que le dispositif soit réinitialisé.

Si le démarreur progressif doit être commandé via le _paramètre 7-1 Command Override (Annul. ordre)_ ou désactivé via l'entrée Reset (bornes RESET, COM+), les ordres de bus de terrain doivent être effacés des registres. Si un ordre n'est pas effacé, il est renvoyé au démarreur progressif une fois que la commande de bus de terrain reprend.

## 4.4 Gestion des paramètres

Il est possible de lire et d'écrire des paramètre sur le démarreur progressif. La Modbus RTU peut lire ou écrire un maximum de 125 registres en une opération.

**REMARQUE**

Le nombre total de paramètres dans le démarreur progressif peut varier selon le modèle et la liste des paramètres du démarreur progressif. Toute tentative d'écrire sur un registre non associé à un paramètre génère un code d'erreur 02 (adresse de données illégale). Lire le registre 30602 pour déterminer le nombre total de paramètres dans le démarreur progressif.

**REMARQUE**

Ne pas modifier les valeurs par défaut des paramètres avancés ( _groupe de paramètres 20-** Advanced Parameters (Paramètres avancés)_ ). Si ces valeurs sont modifiées, le démarreur progressif pourrait avoir un comportement imprévisible.

<span id="page-10"></span>

![](_img/p0010-02.png){width=68px}

## 4.5 Mode standard

### 4.5.1 Registres d'ordre et de configuration (lecture/écriture)

**Tableau 2: Description des registres d'écriture/lecture**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="3">40001</td><td rowspan="3">Ordre (écriture unique)</td><td>0–7</td><td>Pour envoyer un ordre au démarreur, écrire la valeur requise :<br>00000000 = Arrêt<br>00000001 = Démarrage<br>00000010 = Reset<br>00000100 = Arrêt rapide (arrêt en roue libre)<br>00001000 = Arrêt de communication forcé<br>00010000 = Démarrage à l'aide de l'ensemble de paramètres 1<br>00100000 = Démarrage à l'aide de l'ensemble de paramètres 2<br>01000000 = Réservé<br>10000000 = Réservé</td></tr>
<tr><td>8–14</td><td>Réservé</td></tr>
<tr><td>15</td><td>Doit = 1</td></tr>
<tr><td>40002</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>40003</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>40004</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>40005</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>40006</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>40007</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>40008</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>40009–40xxx</td><td>Gestion des paramètres (lec-ture/écriture unique ou multiple)</td><td>0–15</td><td>Gérer les paramètres programmables du démarreur progressif. Voir le man-uel d'utilisation du VLT<sup>®</sup> Soft Starter MCD 600 pour une liste complète des paramètres.</td></tr>
</table>
</div>

### 4.5.2 Registres de rapports d'état (lecture seule)

**REMARQUE**

Pour les modèles MCD6-0063B et plus petits (ID de modèle de démarreur progressif 1~4), le courant rapporté par les registres de communication est 10 fois plus important que la valeur réelle.

<span id="page-11"></span>

![](_img/p0011-02.png){width=68px}

**Tableau 3: Description des registres de lecture**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>30003</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>30004</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>30005</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>30006</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>30007</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>30008</td><td>Réservé</td><td></td><td></td></tr>
<tr><td rowspan="3">30600</td><td rowspan="3">Version</td><td>0–5</td><td>Version du protocole binaire</td></tr>
<tr><td>6–8</td><td>Version majeure de liste des paramètres</td></tr>
<tr><td>9–15</td><td>Code type de produit : 15 = MCD 600</td></tr>
<tr><td rowspan="2">30601</td><td rowspan="2">Numéro de modèle</td><td>0–7</td><td>Réservé</td></tr>
<tr><td>8–15</td><td>ID de modèle de démarreur progressif</td></tr>
<tr><td rowspan="2">30602</td><td rowspan="2">Numéro de paramètre modi-fié</td><td>0–7</td><td>0 = Aucun paramètre n'a été modifié<br>1–255 = Numéro d'indice du dernier paramètre modifié</td></tr>
<tr><td>8–15</td><td>Nombre total de paramètres disponibles dans le démarreur progressif</td></tr>
<tr><td>30603</td><td>Valeur de paramètre modifié</td><td>0–15</td><td>Valeur du dernier paramètre qui a été modifié, comme indiquée dans le registre 30602</td></tr>
</table>
</div>

<span id="page-12"></span>

![](_img/p0012-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="7">30604</td><td rowspan="7">État du démarreur</td><td>0–4</td><td>0 = Réservé<br>1 = Prêt<br>2 = Démarrage en cours<br>3 = Fonctionne<br>4 = Arrêt en cours<br>5 = Pas prêt (temporisation de redémarrage, vérification de température de redémarrage, simulation de fonctionnement, entrée Reset ouverte)<br>6 = Arrêté<br>7 = Mode de programmation<br>8 = Jogging vers l'avant<br>9 = Jogging inverse</td></tr>
<tr><td>5</td><td>1 = Avertissement</td></tr>
<tr><td>6</td><td>0 = Non initialisé<br>1 = Initialisé</td></tr>
<tr><td>7</td><td>Source de l'ordre<br>0 = Clavier à distance, entrée digitale, horloge<br>1 = Réseau</td></tr>
<tr><td>8</td><td>0 = Des paramètres ont été modifiés depuis la dernière lecture de para-mètre<br>1 = Aucun paramètre n'a été modifié</td></tr>
<tr><td>9</td><td>0 = Séquence de phase négative<br>1 = Séquence de phase positive</td></tr>
<tr><td>10–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30605</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant efficace moyen sur les 3 phases</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30606</td><td rowspan="2">Courant</td><td>0–9</td><td>Courant (% de FLC du moteur)</td></tr>
<tr><td>10–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30607</td><td rowspan="2">Température du moteur</td><td>0–7</td><td>Modèle thermique du moteur (%)</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-13"></span>

![](_img/p0013-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="3">30608</td><td rowspan="3">Alimentation</td><td>0–11</td><td>Alimentation</td></tr>
<tr><td>12–13</td><td>Échelle de puissance<br>0 = Multiplier la puissance par 10 pour obtenir W<br>1 = Multiplier la puissance par 100 pour obtenir W<br>2 = Puissance (kW)<br>3 = Multiplier la puissance par 10 pour obtenir kW</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30609</td><td rowspan="2">Facteur de puissance %</td><td>0–7</td><td>100 % = facteur de puissance de 1</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30610</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension efficace moyenne sur les 3 phases</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30611</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 1 (efficace)</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30612</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 2 (efficace)</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30613</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 3 (efficace)</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30614</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension de phase 1</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30615</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension de phase 2</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30616</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension de phase 3</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">30617</td><td rowspan="2">Numéro de version de liste des paramètres</td><td>0–7</td><td>Révision mineure de liste des paramètres</td></tr>
<tr><td>8–15</td><td>Version majeure de liste des paramètres</td></tr>
<tr><td>30618</td><td>État d'entrée digitale</td><td>0–15</td><td>Pour toutes les entrées, 0 = ouverte, 1 = fermée (court-circuit)<br>0 = Marche/arrêt<br>1 = Réservé<br>2 = Reset<br>3 = Entrée A<br>4 = Entrée B<br>5 à 15 = Réservé</td></tr>
</table>
</div>

<span id="page-14"></span>

![](_img/p0014-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="2">30619</td><td rowspan="2">Code d'arrêt</td><td>0–15</td><td>Voir les 4.8 Codes d'arrêt</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
<tr><td>30620–30631</td><td>Réservé</td><td></td><td></td></tr>
</table>
</div>

**REMARQUE**

La lecture du registre 30603 (Valeur de paramètre modifié) réinitialise les registres 30602 (Numéro de paramètre modifié) et 30604 (Des paramètres ont été modifiés). Toujours lire les registres 30602 et 30604 avant de lire le registre 30603.

## 4.6 Mode antérieur

### 4.6.1 Registres

**REMARQUE**

Pour les modèles MCD6-0063B et plus petits (ID de modèle de démarreur progressif 1~4), le courant rapporté par les registres de communication est 10 fois plus important que la valeur réelle.

**REMARQUE**

Le mode antérieur signale des informations d'état en lecture seule dans les registres 40003 et suivants qui correspondent aux définitions de registres du module Modbus amovible. Des données identiques sont également disponibles via les registres 30003 et suivants.

**Tableau 4: Description des registres en mode antérieur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>40001</td><td>Réservé</td><td></td><td></td></tr>
<tr><td rowspan="2">40002</td><td rowspan="2">Ordre (écriture unique)</td><td>0–2</td><td>Pour envoyer un ordre au démarreur, écrire la valeur requise :<br>1 = Démarrage<br>2 = Arrêt<br>3 = Reset<br>4 = Arrêt rapide (arrêt en roue libre)<br>5 = Arrêt de communication forcé<br>6 = Démarrage à l'aide de l'ensemble de paramètres 1<br>7 = Démarrage à l'aide de l'ensemble de paramètres 2</td></tr>
<tr><td>3–15</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-15"></span>

![](_img/p0015-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="5">40003</td><td rowspan="5">État du démarreur progressif</td><td>0–3</td><td>1 = Prêt<br>2 = Démarrage en cours<br>3 = Fonctionne<br>4 = Arrêt en cours (y compris freinage)<br>5 = Temporisation de redémarrage (y compris contrôle de température) 6 = Arrêté<br>7 = Mode de programmation<br>8 = Jogging vers l'avant<br>9 = Jogging inverse</td></tr>
<tr><td>4</td><td>1 = Séquence de phase positive (uniquement valide si le bit 6 = 1)</td></tr>
<tr><td>5</td><td>1 = Courant dépasse FLC</td></tr>
<tr><td>6</td><td>0 = Non initialisé<br>1 = Initialisé</td></tr>
<tr><td>7–15</td><td>Réservé</td></tr>
<tr><td>40004</td><td>Réservé</td><td></td><td></td></tr>
<tr><td rowspan="2">40005</td><td rowspan="2">Courant du moteur</td><td>0–7</td><td>Courant du moteur triphasé moyen (A)</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40006</td><td rowspan="2">Température du moteur</td><td>0–7</td><td>Modèle thermique du moteur (%)</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
<tr><td>40007</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>40008</td><td>Réservé</td><td></td><td></td></tr>
<tr><td rowspan="2">40009– 40xxx</td><td rowspan="2">Gestion des paramètres (lec-ture/écriture unique ou multi-ple)</td><td>0–7</td><td>Gérer les paramètres programmables du démarreur progressif. Voir le manuel d'utilisation du VLT<sup>®</sup> Soft Starter MCD 600 pour une liste com-plète des paramètres.</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
<tr><td rowspan="3">40600</td><td rowspan="3">Version</td><td>0–5</td><td>Version du protocole binaire</td></tr>
<tr><td>6–8</td><td>Numéro de version de liste des paramètres</td></tr>
<tr><td>9–15</td><td>Code type de produit :<br>15 = MCD 600</td></tr>
<tr><td rowspan="2">40601</td><td rowspan="2">Numéro de modèle</td><td>0–7</td><td>Réservé</td></tr>
<tr><td>8–15</td><td>ID de modèle de démarreur progressif</td></tr>
</table>
</div>

<span id="page-16"></span>

![](_img/p0016-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="2">40602</td><td rowspan="2">Numéro de paramètre modi-fié</td><td>0–7</td><td>0 = Aucun paramètre n'a été modifié<br>1–255 = Numéro d'indice du dernier paramètre modifié</td></tr>
<tr><td>8–15</td><td>Nombre total de paramètres disponibles dans le démarreur progressif</td></tr>
<tr><td>40603</td><td>Valeur de paramètre modifié</td><td>0–15</td><td>Valeur du dernier paramètre qui a été modifié, comme indiquée dans le registre 40602</td></tr>
<tr><td rowspan="7">40604</td><td rowspan="7">État du démarreur</td><td>0–4</td><td>0 = Réservé<br>1 = Prêt<br>2 = Démarrage en cours<br>3 = Fonctionne<br>4 = Arrêt en cours<br>5 = Pas prêt (temporisation de redémarrage, vérification de température de redémarrage, simulation de fonctionnement, entrée Reset ouverte)<br>6 = Arrêté<br>7 = Mode de programmation<br>8 = Jogging vers l'avant<br>9 = Jogging inverse</td></tr>
<tr><td>5</td><td>1 = Avertissement</td></tr>
<tr><td>6</td><td>0 = Non initialisé<br>1 = Initialisé</td></tr>
<tr><td>7</td><td>Source de l'ordre<br>0 = Clavier à distance, entrée digitale, horloge<br>1 = Réseau</td></tr>
<tr><td>8</td><td>0 = Des paramètres ont été modifiés depuis la dernière lecture de para-mètre<br>1 = Aucun paramètre n'a été modifié</td></tr>
<tr><td>9</td><td>0 = Séquence de phase négative<br>1 = Séquence de phase positive</td></tr>
<tr><td>10–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40605</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant efficace moyen sur les 3 phases</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40606</td><td rowspan="2">Courant</td><td>0–9</td><td>Courant (% de FLC du moteur)</td></tr>
<tr><td>10–15</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-17"></span>

![](_img/p0017-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="2">40607</td><td rowspan="2">Température du moteur</td><td>0–7</td><td>Modèle thermique du moteur (%)</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
<tr><td rowspan="3">40608</td><td rowspan="3">Alimentation</td><td>0–11</td><td>Alimentation</td></tr>
<tr><td>12–13</td><td>Échelle de puissance<br>0 = Multiplier la puissance par 10 pour obtenir W<br>1 = Multiplier la puissance par 100 pour obtenir W<br>2 = Puissance (kW)<br>3 = Multiplier la puissance par 10 pour obtenir kW</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40609</td><td rowspan="2">Facteur de puissance %</td><td>0–7</td><td>100 % = facteur de puissance de 1</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40610</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension efficace moyenne sur les 3 phases</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40611</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 1 (efficace)</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40612</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 2 (efficace)</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40613</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 3 (efficace)</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40614</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension de phase 1</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40615</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension de phase 2</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40616</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension de phase 3</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">40617</td><td rowspan="2">Numéro de version de liste des paramètres</td><td>0–7</td><td>Révision mineure de liste des paramètres</td></tr>
<tr><td>8–15</td><td>Version majeure de liste des paramètres</td></tr>
</table>
</div>

<span id="page-18"></span>

![](_img/p0018-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Registre</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>40618</td><td>État d'entrée digitale</td><td>0–15</td><td>Pour toutes les entrées, 0 = ouverte, 1 = fermée (court-circuit)<br>0 = Marche/arrêt<br>1 = Réservé<br>2 = Reset<br>3 = Entrée A<br>4 = Entrée B<br>5–15 = Réservé</td></tr>
<tr><td rowspan="2">40619</td><td rowspan="2">Code d'arrêt</td><td>0–7</td><td>Voir les 4.8 Codes d'arrêt</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
<tr><td>40620– 40631</td><td>Réservé</td><td></td><td></td></tr>
</table>
</div>

**REMARQUE**

La lecture du registre 40603 (Valeur de paramètre modifié) réinitialise les registres 40602 (Numéro de paramètre modifié) et 40604 (Des paramètres ont été modifiés). Toujours lire les registres 40602 et 40604 avant de lire le registre 40603.

## 4.7 Exemples

**Tableau 5: Ordre : Démarrage**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Message</strong></th><th><strong>Adresse du démarreur progressif</strong></th><th><strong>Code de fonction</strong></th><th><strong>Adresse du registre</strong></th><th><strong>Données</strong></th><th><strong>CRC</strong></th></tr>
<tr><td>Entrée</td><td>20</td><td>06</td><td>40002</td><td>1</td><td>CRC1, CRC2</td></tr>
<tr><td>Sortie</td><td>20</td><td>06</td><td>40002</td><td>1</td><td>CRC1, CRC2</td></tr>
</table>
</div>

**Tableau 6: État du démarreur progressif : Fonctionne**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Message</strong></th><th><strong>Adresse du démarreur progressif</strong></th><th><strong>Code de fonction</strong></th><th><strong>Adresse du registre</strong></th><th><strong>Données</strong></th><th><strong>CRC</strong></th></tr>
<tr><td>Entrée</td><td>20</td><td>03</td><td>40003</td><td>1</td><td>CRC1, CRC2</td></tr>
<tr><td>Sortie</td><td>20</td><td>03</td><td>2</td><td>xxxx0011</td><td>CRC1, CRC2</td></tr>
</table>
</div>

**Tableau 7: Code d'arrêt : Surcharge moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Message</strong></th><th><strong>Adresse du démarreur progressif</strong></th><th><strong>Code de fonction</strong></th><th><strong>Adresse du registre</strong></th><th><strong>Données</strong></th><th><strong>CRC</strong></th></tr>
<tr><td>Entrée</td><td>20</td><td>03</td><td>40004</td><td>1</td><td>CRC1, CRC2</td></tr>
<tr><td>Sortie</td><td>20</td><td>03</td><td>2</td><td>00000010</td><td>CRC1, CRC2</td></tr>
</table>
</div>

<span id="page-19"></span>

![](_img/p0019-02.png){width=68px}

**Tableau 8: Télécharger le paramètre du démarreur progressif – Lire le paramètre 5 (paramètre 1-5 Locked Rotor Current (Courant de rotor verrouillé)), 600 %**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Message</strong></th><th><strong>Adresse du démarreur progressif</strong></th><th><strong>Code de fonction</strong></th><th><strong>Registre</strong></th><th><strong>Données</strong></th><th><strong>CRC</strong></th></tr>
<tr><td>Entrée</td><td>20</td><td>03</td><td>40013</td><td>1</td><td>CRC1, CRC2</td></tr>
<tr><td>Sortie</td><td>20</td><td>03</td><td>2 (octets)</td><td>600</td><td>CRC1, CRC2</td></tr>
</table>
</div>

**Tableau 9: Charger un seul paramètre sur le démarreur progressif – Écrire le paramètre 61 (paramètre 2-9 Stop Mode (Mode d'arrêt)), régler = 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Message</strong></th><th><strong>Adresse du démarreur progressif</strong></th><th><strong>Code de fonction</strong></th><th><strong>Registre</strong></th><th><strong>Données</strong></th><th><strong>CRC</strong></th></tr>
<tr><td>Entrée</td><td>20</td><td>06</td><td>40024</td><td>1</td><td>CRC1, CRC2</td></tr>
<tr><td>Sortie</td><td>20</td><td>06</td><td>40024</td><td>1</td><td>CRC1, CRC2</td></tr>
</table>
</div>

**Tableau 10: Charger de multiples paramètres sur le démarreur progressif – Écrire les paramètres 9, 10, 11 (paramètres 2-2 à 2-4), régler aux valeurs de 15 s, 300 % et 350 %, respectivement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Message</strong></th><th><strong>Adresse du démarreur progressif</strong></th><th><strong>Code de fonction</strong></th><th><strong>Registre</strong></th><th><strong>Données</strong></th><th><strong>CRC</strong></th></tr>
<tr><td>Entrée</td><td>20</td><td>16</td><td>40017, 3</td><td>15, 300, 350</td><td>CRC1, CRC2</td></tr>
<tr><td>Sortie</td><td>20</td><td>16</td><td>40017, 3</td><td>15, 300, 350</td><td>CRC1, CRC2</td></tr>
</table>
</div>

**REMARQUE**

Cette fonction peut uniquement être utilisée pour charger des paramètres consécutifs. Le champ Register (Registre) indique le nombre de paramètres à charger et le numéro du registre du 1er paramètre.

<span id="page-20"></span>

![](_img/p0020-02.png){width=68px}

## 4.8 Codes d'arrêt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Pas d'arrêt</td></tr>
<tr><td>1</td><td>Temps de démarrage excessif</td></tr>
<tr><td>2</td><td>Surcharge moteur</td></tr>
<tr><td>3</td><td>Thermistance moteur</td></tr>
<tr><td>4</td><td>Déséquilibre du courant</td></tr>
<tr><td>5</td><td>Fréquence</td></tr>
<tr><td>6</td><td>Séquence de phase</td></tr>
<tr><td>7</td><td>Surcourant instantané</td></tr>
<tr><td>8</td><td>Perte de puissance</td></tr>
<tr><td>9</td><td>Sous-courant</td></tr>
<tr><td>10</td><td>Surtempérature du dissipateur de chaleur</td></tr>
<tr><td>11</td><td>Raccordement du moteur</td></tr>
<tr><td>12</td><td>Déclenchement de l'entrée A</td></tr>
<tr><td>13</td><td>FLC trop élevé</td></tr>
<tr><td>14</td><td>Option non prise en charge (fonction non disponible en triangle intérieur)</td></tr>
<tr><td>15</td><td>Panne de carte de communication</td></tr>
<tr><td>16</td><td>Arrêt de réseau forcé</td></tr>
<tr><td>17</td><td>Erreur interne</td></tr>
<tr><td>18</td><td>Surtension</td></tr>
<tr><td>19</td><td>Sous-tension</td></tr>
<tr><td>23</td><td>Paramètre hors gamme</td></tr>
<tr><td>24</td><td>Déclenchement de l'entrée B</td></tr>
<tr><td>26</td><td>Perte de phase L1</td></tr>
<tr><td>27</td><td>Perte de phase L2</td></tr>
<tr><td>28</td><td>Perte de phase L3</td></tr>
<tr><td>29</td><td>L1-T1 en court-circuit</td></tr>
<tr><td>30</td><td>L2-T2 en court-circuit</td></tr>
<tr><td>31</td><td>L3-T3 en court-circuit</td></tr>
<tr><td>33</td><td>Temps - surcourant (surcharge bipasse)</td></tr>
</table>
</div>

<span id="page-21"></span>

![](_img/p0021-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Description</strong></th></tr>
<tr><td>34</td><td>Surtempérature thyristor</td></tr>
<tr><td>35</td><td>Batterie/horloge</td></tr>
<tr><td>36</td><td>Circuit de thermistance</td></tr>
<tr><td>47</td><td>Surpuissance</td></tr>
<tr><td>48</td><td>Sous-puissance</td></tr>
<tr><td>56</td><td>LCP débranché</td></tr>
<tr><td>57</td><td>Détection de vitesse nulle</td></tr>
<tr><td>58</td><td>ITSM thyristor</td></tr>
<tr><td>59</td><td>Surcourant instantané</td></tr>
<tr><td>60</td><td>Capacité nominale</td></tr>
<tr><td>70</td><td>Erreur lecture courant L1</td></tr>
<tr><td>71</td><td>Erreur lecture courant L2</td></tr>
<tr><td>72</td><td>Erreur lecture courant L3</td></tr>
<tr><td>73</td><td>Couper tension secteur (tension secteur branchée en simulation de fonctionnement)</td></tr>
<tr><td>74</td><td>Raccordement du moteur T1</td></tr>
<tr><td>75</td><td>Raccordement du moteur T2</td></tr>
<tr><td>76</td><td>Raccordement du moteur T3</td></tr>
<tr><td>77</td><td>Échec d'allumage P1</td></tr>
<tr><td>78</td><td>Échec d'allumage P2</td></tr>
<tr><td>79</td><td>Échec d'allumage P3</td></tr>
<tr><td>80</td><td>Échec VZC P1</td></tr>
<tr><td>81</td><td>Échec VZC P2</td></tr>
<tr><td>82</td><td>Échec VZC P3</td></tr>
<tr><td>83</td><td>Tension de commande faible</td></tr>
<tr><td>84–96</td><td>Erreur interne x. Contacter le fournisseur local en lui indiquant le code de défaut (x).</td></tr>
</table>
</div>

<span id="page-22"></span>

![](_img/p0022-02.png){width=68px}

## 4.9 Codes d'erreur Modbus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Description</strong></th><th><strong>Exemple</strong></th></tr>
<tr><td>1</td><td>Code de fonction illégale</td><td>L'adaptateur ou le démarreur progressif ne prend pas en charge la fonction demandée.</td></tr>
<tr><td>2</td><td>Adresse de données illégale</td><td>L'adaptateur ou le démarreur progressif ne prend pas en charge l'adresse de registre spécifiée.</td></tr>
<tr><td>3</td><td>Valeur de données illégale</td><td>L'adaptateur ou le démarreur progressif ne prend pas en charge une des valeur de données reçues.</td></tr>
<tr><td>4</td><td>Erreur de dispositif esclave</td><td>Une erreur s'est produite au cours de la tentative d'exécution de la fonction demandée.</td></tr>
<tr><td>6</td><td>Dispositif esclave occupé</td><td>L'adaptateur est occupé (par exemple, écriture de paramètres sur le démarreur progressif).</td></tr>
</table>
</div>

<span id="page-23"></span>

![](_img/p0023-02.png){width=68px}
