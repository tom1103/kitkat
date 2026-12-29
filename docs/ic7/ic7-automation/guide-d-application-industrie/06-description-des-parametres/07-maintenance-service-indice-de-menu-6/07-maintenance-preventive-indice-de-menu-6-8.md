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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 65535)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7042</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.8.1.2 Mot d’acquittement de la maintenance préventive

Acquitter une demande de service de maintenance préventive. Pour acquitter la demande 1, définir le bit 0, pour la demande 2, définir le bit 1, etc. Les bits sont automatiquement réinitialisés.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 65535)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7043</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.7.7.3 Notification de demande de maintenance et accusé de réception par bus de terrain

Les déclencheurs de maintenance préventive et les paramètres d’intervalle de maintenance peuvent être définis via le bus de terrain à l’aide des paramètres suivants :

<span id="page-281"></span>

**Tableau 26: Paramètres de déclenchement du bus de terrain**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>Maintenance préventive - Déclencheur 1</td><td>7002</td></tr>
<tr><td>Maintenance préventive - Déclencheur 2</td><td>7026</td></tr>
<tr><td>Maintenance préventive - Déclencheur 3</td><td>7013</td></tr>
<tr><td>Maintenance préventive - Déclencheur 4</td><td>7014</td></tr>
<tr><td>Maintenance préventive - Déclencheur 5</td><td>7029</td></tr>
<tr><td>Maintenance préventive - Déclencheur 6</td><td>7031</td></tr>
<tr><td>Maintenance préventive - Déclencheur 7</td><td>7032</td></tr>
<tr><td>Maintenance préventive - Déclencheur 8</td><td>7033</td></tr>
<tr><td>Maintenance préventive - Déclencheur 9</td><td>7034</td></tr>
<tr><td>Maintenance préventive - Déclencheur 10</td><td>7035</td></tr>
</table>
</div>

**Tableau 27: Paramètres d’intervalle de maintenance du bus de terrain**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>Maintenance préventive - Intervalle 1</td><td>7003</td></tr>
<tr><td>Maintenance préventive - Intervalle 2</td><td>7025</td></tr>
<tr><td>Maintenance préventive - Intervalle 3</td><td>7017</td></tr>
<tr><td>Maintenance préventive - Intervalle 4</td><td>7018</td></tr>
<tr><td>Maintenance préventive - Intervalle 5</td><td>7019</td></tr>
<tr><td>Maintenance préventive - Intervalle 6</td><td>7037</td></tr>
<tr><td>Maintenance préventive - Intervalle 7</td><td>7038</td></tr>
<tr><td>Maintenance préventive - Intervalle 8</td><td>7039</td></tr>
<tr><td>Maintenance préventive - Intervalle 9</td><td>7040</td></tr>
<tr><td>Maintenance préventive - Intervalle 10</td><td>7041</td></tr>
</table>
</div>

La demande de maintenance peut également être lue via le bus de terrain à l’aide du paramètre Mot d’état de maintenance préventive (N ° 7042). Les bits du mot représentent chacun des 10 éléments de maintenance.

**Tableau 28: Paramètre Mot d’état de maintenance préventive**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Demande de service - Élément 1</td></tr>
<tr><td>1</td><td>Demande de service - Élément 2</td></tr>
<tr><td>2</td><td>Demande de service - Élément 3</td></tr>
<tr><td>3</td><td>Demande de service - Élément 4</td></tr>
<tr><td>4</td><td>Demande de service - Élément 5</td></tr>
<tr><td>5</td><td>Demande de service - Élément 6</td></tr>
<tr><td>6</td><td>Demande de service - Élément 7</td></tr>
<tr><td>7</td><td>Demande de service - Élément 8</td></tr>
</table>
</div>

<span id="page-282"></span>

**Tableau 28: Paramètre Mot d’état de maintenance préventive - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>8</td><td>Demande de service - Élément 9</td></tr>
<tr><td>9</td><td>Demande de service - Élément 10</td></tr>
</table>
</div>

Les requêtes peuvent être acquittées via le bus de terrain avec le paramètre Preventive Maintenance Acknowledge Word (N° 7043). Les bits du mot dans le paramètre représentent chacun des 10 éléments de maintenance de la même manière.
