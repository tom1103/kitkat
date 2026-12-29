# 6.17 Groupe de paramètres 15- Info. variateur

## 6.17.1 15-0* Données exploit.

15-00 Heures mises ss tension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 h</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 h</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le nombre d’heures de fonctionnement du variateur. La valeur est enregistrée à la mise hors tension du variateur.

#### 15-01 Heures fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 h</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 h</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

<span id="page-385"></span>

Afficher le nombre d’heures de fonctionnement du moteur. Réinitialiser le compteur au paramètre 15-07 Reset compt. heures de fonction. La valeur est enregistrée à la mise hors tension du variateur.

#### 15-02 Compteur kWh

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 kWh</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 kWh</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>75</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Enregistre la puissance consommée sous forme de valeur moyenne sur une heure. Réinitialiser le compteur dans le paramètre 15-06 Reset comp. kWh.

#### 15-03 Mise sous tension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le nombre de mises sous tension du variateur.

#### 15-04 Surtemp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le nombre d’erreurs de température du variateur.

#### 15-05 Surtension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique le nombre de surtensions du variateur.

#### 15-06 Reset comp. kWh

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de reset</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-386"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de reset</td><td>Aucun reset du compteur kWh n’est nécessaire.</td></tr>
<tr><td>[1]</td><td>Reset compteur</td><td>Appuyer sur [OK] pour remettre le compteur kWh à 0 (voir le paramètre 15-02 Compteur kWh). La date de réinitialisation est enregistrée au paramètre 15-28 kWh Counter Reset Time.</td></tr>
</table>
</div>

15-07 Reset compt. heures de fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de reset</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de reset</td><td>Il n’est pas nécessaire de réinitialiser le compteur des heures de fonctionnement et du nombre de démarrages.</td></tr>
<tr><td>[1]</td><td>Reset compteur</td><td>Pour réinitialiser le compteur d’heures de fonctionnement et le nombre de démarrages, sélectionner [1] Reset et appuyer sur [OK] (voir le paramètre 15-01 Heures fonction. et le paramètre 15-08 Nb de démarrages). La date de réinitialisation est enregistrée au paramètre 15-29 Running Hour Reset Time.</td></tr>
</table>
</div>

#### 15-08 Nb de démarrages

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique le nombre de mises sous tension du moteur. Le compteur peut être réinitialisé au paramètre 15-07 Reset compt. heures de fonction. La valeur est enregistrée à la mise hors tension du variateur.

## 6.17.2 15-1* Réglages journal

Enregistrement continu de quatre sources de données maximum (paramètre 15-10 Source d’enregistrement) à débits distincts (paramètre 15-11 Intervalle d’enregistrement). Un événement déclencheur (paramètre 15-12 Événement déclencheur) et un intervalle (paramètre 15-14 Échantillons avant déclenchement) sont utilisés pour démarrer/arrêter l’enregistrement sous conditions.

#### 15-10 Source d’enregistrement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option, tableau [4]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner les variables à enregistrer.

<span id="page-387"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Aucun</td><td></td></tr>
<tr><td>[15]</td><td>Readout: Actual setup</td><td></td></tr>
<tr><td>[17]</td><td>Active fire mode setup</td><td></td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td></td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td></td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td></td></tr>
<tr><td>[1600]</td><td>Mot de contrôle</td><td></td></tr>
<tr><td>[1601]</td><td>Réf. [unité]</td><td></td></tr>
<tr><td>[1602]</td><td>Réf. [%]</td><td></td></tr>
<tr><td>[1603]</td><td>Mot d’état</td><td></td></tr>
<tr><td>[1610]</td><td>Puissance moteur [kW]</td><td></td></tr>
<tr><td>[1611]</td><td>Puissance moteur[CV]</td><td></td></tr>
<tr><td>[1612]</td><td>Tension du moteur</td><td></td></tr>
<tr><td>[1613]</td><td>Fréquence</td><td></td></tr>
<tr><td>[1614]</td><td>Courant du moteur</td><td></td></tr>
<tr><td>[1616]</td><td>Couple [Nm]</td><td></td></tr>
<tr><td>[1617]</td><td>Vitesse moteur [tr/min]</td><td></td></tr>
<tr><td>[1618]</td><td>Thermique moteur</td><td></td></tr>
<tr><td>[1620]</td><td>Angle moteur</td><td></td></tr>
<tr><td>[1622]</td><td>Couple [%]</td><td></td></tr>
<tr><td>[1624]</td><td>Calibrated Stator Resistance</td><td></td></tr>
<tr><td>[1626]</td><td>Puissance filtrée[kW]</td><td></td></tr>
<tr><td>[1627]</td><td>Puissance filtrée[CV]</td><td></td></tr>
<tr><td>[1630]</td><td>Tension DC bus</td><td></td></tr>
<tr><td>[1632]</td><td>Puis.Frein. /s</td><td></td></tr>
<tr><td>[1633]</td><td>Puis.Frein. /2 min</td><td></td></tr>
<tr><td>[1634]</td><td>Temp. radiateur</td><td></td></tr>
<tr><td>[1635]</td><td>Thermique onduleur</td><td></td></tr>
<tr><td>[1644]</td><td>Speed Error [RPM]</td><td></td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td></td></tr>
<tr><td>[1646]</td><td>Motor phase V current</td><td></td></tr>
<tr><td>[1647]</td><td>Motor phase W current</td><td></td></tr>
<tr><td>[1648]</td><td>Speed ref. after ramp [RPM]</td><td></td></tr>
<tr><td>[1650]</td><td>Réf.externe</td><td></td></tr>
<tr><td>[1652]</td><td>Signal de retour [Unité]</td><td></td></tr>
<tr><td>[1654]</td><td>Retour 1 [Unité]</td><td></td></tr>
<tr><td>[1655]</td><td>Retour 2 [Unité]</td><td></td></tr>
</table>
</div>

<span id="page-388"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1656]</td><td>Retour 3 [Unité]</td><td></td></tr>
<tr><td>[1659]</td><td>Adjusted setpoint</td><td></td></tr>
<tr><td>[1660]</td><td>Entrée dig.</td><td></td></tr>
<tr><td>[1662]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[1664]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[1665]</td><td>Sortie ANA 42 [mA]</td><td></td></tr>
<tr><td>[1666]</td><td>Sortie digitale [bin]</td><td></td></tr>
<tr><td>[1675]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Sortie ANA X30/8 [mA]</td><td></td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
<tr><td>[1690]</td><td>Mot d’alarme</td><td></td></tr>
<tr><td>[1691]</td><td>Mot d’alarme 2</td><td></td></tr>
<tr><td>[1692]</td><td>Mot d’avertissement</td><td></td></tr>
<tr><td>[1693]</td><td>Mot d’avertissement 2</td><td></td></tr>
<tr><td>[1694]</td><td>Mot état élargi</td><td></td></tr>
<tr><td>[1695]</td><td>Mot état élargi 2</td><td></td></tr>
<tr><td>[1697]</td><td>Mot d’alarme 3</td><td></td></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td></td></tr>
<tr><td>[1830]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[1831]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[1832]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[1833]</td><td>Sortie ANA X42/7 [V]</td><td></td></tr>
<tr><td>[1834]</td><td>Sortie ANA X42/9 [V]</td><td></td></tr>
<tr><td>[1835]</td><td>Sortie ANA X42/11 [V]</td><td></td></tr>
<tr><td>[1840]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[1841]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[1842]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[1843]</td><td>Sortie ANA X49/7</td><td></td></tr>
<tr><td>[1844]</td><td>Sortie ANA X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Sortie ANA X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>Sortie digit. X49 [bin]</td><td></td></tr>
<tr><td>[1850]</td><td>Affichage ss capt. [unité]</td><td></td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1867]</td><td>Last warning</td><td></td></tr>
<tr><td>[1868]</td><td>Last warning count</td><td></td></tr>
<tr><td>[3110]</td><td>Mot état bipasse</td><td></td></tr>
</table>
</div>

<span id="page-389"></span>

#### 15-11 Intervalle d’enregistrement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,000 à 0,000, tableau [4]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Time diff wo DateID[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir l’intervalle en millisecondes entre deux échantillons de variable à enregistrer.

#### 15-12 Événement déclencheur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Faux</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’événement déclencheur. En cas d’événement déclencheur, une fenêtre s’ouvre pour geler le journal. Le journal conserve alors un pourcentage spécifié d’échantillons avant l’événement déclencheur (paramètre 15-14 Échantillons avant déclenchement).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Faux</td><td></td></tr>
<tr><td>[1]</td><td>Vrai</td><td></td></tr>
<tr><td>[2]</td><td>Fonctionne</td><td></td></tr>
<tr><td>[3]</td><td>Dans la gamme</td><td></td></tr>
<tr><td>[4]</td><td>Sur référence</td><td></td></tr>
<tr><td>[5]</td><td>Limite couple</td><td></td></tr>
<tr><td>[6]</td><td>Limite courant</td><td></td></tr>
<tr><td>[7]</td><td>Hors gamme courant</td><td></td></tr>
<tr><td>[8]</td><td>I inf. basse</td><td></td></tr>
<tr><td>[9]</td><td>I sup. haute</td><td></td></tr>
<tr><td>[10]</td><td>Hors plage de vitesse</td><td></td></tr>
<tr><td>[11]</td><td>Vitesse inf. basse</td><td></td></tr>
<tr><td>[12]</td><td>Vitesse sup. haute</td><td></td></tr>
<tr><td>[13]</td><td>Hors gamme retour</td><td></td></tr>
<tr><td>[14]</td><td>Inf.retour bas</td><td></td></tr>
<tr><td>[15]</td><td>Sup.retour haut</td><td></td></tr>
<tr><td>[16]</td><td>Avertis.thermiq.</td><td></td></tr>
<tr><td>[17]</td><td>Tens.sect.horsplage</td><td></td></tr>
<tr><td>[18]</td><td>Inversion</td><td></td></tr>
<tr><td>[19]</td><td>Avertissement</td><td></td></tr>
<tr><td>[20]</td><td>Alarme (arrêt)</td><td></td></tr>
<tr><td>[21]</td><td>Alarme (verrouillée)</td><td></td></tr>
<tr><td>[22]</td><td>Comparateur 0</td><td></td></tr>
</table>
</div>

<span id="page-390"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[23]</td><td>Comparateur 1</td><td></td></tr>
<tr><td>[24]</td><td>Comparateur 2</td><td></td></tr>
<tr><td>[25]</td><td>Comparateur 3</td><td></td></tr>
<tr><td>[26]</td><td>Règle logique 0</td><td></td></tr>
<tr><td>[27]</td><td>Règle logique 1</td><td></td></tr>
<tr><td>[28]</td><td>Règle logique 2</td><td></td></tr>
<tr><td>[29]</td><td>Règle logique 3</td><td></td></tr>
<tr><td>[33]</td><td>Entrée dig. DI18</td><td></td></tr>
<tr><td>[34]</td><td>Entrée dig. DI19</td><td></td></tr>
<tr><td>[35]</td><td>Entrée dig. DI27</td><td></td></tr>
<tr><td>[36]</td><td>Entrée dig. DI29</td><td></td></tr>
<tr><td>[37]</td><td>Entrée dig. DI32</td><td></td></tr>
<tr><td>[38]</td><td>Entrée dig. DI33</td><td></td></tr>
<tr><td>[50]</td><td>Comparateur 4</td><td></td></tr>
<tr><td>[51]</td><td>Comparateur 5</td><td></td></tr>
<tr><td>[60]</td><td>Règle logique 4</td><td></td></tr>
<tr><td>[61]</td><td>Règle logique 5</td><td></td></tr>
</table>
</div>

#### 15-13 Mode Enregistrement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Toujours enregistrer</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Toujours enregistrer</td><td>Sélectionner [0] Toujours enregistrer pour un enregistrement continu.</td></tr>
<tr><td>[1]</td><td>Enr.au déclenchement</td><td>Sélectionner [1] Enr.au déclenchement pour démarrer et arrêter l’enregistrement sous conditions à l’aide du paramètre 15-12 Événement déclencheur et du paramètre 15-14 Échantillons avant déclenchement.</td></tr>
</table>
</div>

#### 15-14 Échantillons avant déclenchement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>50</td><td>Type de paramètre :</td><td>Plage, 0 à 100</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le pourcentage de tous les échantillons avant l’événement déclencheur, lesquels doivent être enregistrés dans le journal. Voir également le paramètre 15-12 Événement déclencheur et le paramètre 15-13 Mode Enregistrement.

<span id="page-391"></span>

#### 15-15 Info Message: "Service Log Full"

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher le journal d’entretien. En activant ce paramètre, un message texte s’affiche dans le variateur lorsque le journal d’entretien est plein : _Clear logs, Service log full: 28 [M26]_ . Le message recommande d’effacer le journal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]</td><td>Activé</td><td>Activer le message.</td></tr>
</table>
</div>

15-17 Service Log Trigger Alarm

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0=Inactif à 9999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le numéro d’alarme qui déclenche l’écriture du journal d’entretien dans la mémoire flash. Par défaut, le journal d’entretien enregistre les données spécifiques au moteur pendant les alarmes liées au moteur. En utilisant les paramètres de ligne d’affichage 0-20 Affich. ligne 1.1 petit, 0-21 Affich. ligne 1.2 petitet 0-22 Affich. ligne 1.3 petit avec le paramètre actuel, le journal d’entretien peut être configuré pour des événements d’enregistrement de données personnalisés.

#### 15-18 Service Log Trigger SLC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Faux</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le journal d’entretien peut être utilisé pour le dépannage. Les opérandes du SLC déclenchent le journal d’entretien lorsqu’un événement se produit. Le nombre maximum de journaux d’entretien est de 24. Pour effacer les journaux d’entretien, utiliser le paramètre 14-22 Mod. exploitation suivi d’un cycle de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Faux</td><td></td></tr>
<tr><td>[18]</td><td>Inversion</td><td></td></tr>
<tr><td>[19]</td><td>Avertissement</td><td></td></tr>
<tr><td>[22]</td><td>Comparateur 0</td><td></td></tr>
<tr><td>[23]</td><td>Comparateur 1</td><td></td></tr>
<tr><td>[24]</td><td>Comparateur 2</td><td></td></tr>
<tr><td>[25]</td><td>Comparateur 3</td><td></td></tr>
<tr><td>[26]</td><td>Règle logique 0</td><td></td></tr>
<tr><td>[27]</td><td>Règle logique 1</td><td></td></tr>
</table>
</div>

<span id="page-392"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[28]</td><td>Règle logique 2</td><td></td></tr>
<tr><td>[29]</td><td>Règle logique 3</td><td></td></tr>
<tr><td>[30]</td><td>Temporisation 0</td><td></td></tr>
<tr><td>[31]</td><td>Temporisation 1</td><td></td></tr>
<tr><td>[32]</td><td>Temporisation 2</td><td></td></tr>
<tr><td>[33]</td><td>Entrée dig. DI18</td><td></td></tr>
<tr><td>[34]</td><td>Entrée dig. DI19</td><td></td></tr>
<tr><td>[35]</td><td>Entrée dig. DI27</td><td></td></tr>
<tr><td>[36]</td><td>Entrée dig. DI29</td><td></td></tr>
<tr><td>[37]</td><td>Entrée dig. DI32</td><td></td></tr>
<tr><td>[38]</td><td>Entrée dig. DI33</td><td></td></tr>
<tr><td>[50]</td><td>Comparateur 4</td><td></td></tr>
<tr><td>[51]</td><td>Comparateur 5</td><td></td></tr>
<tr><td>[60]</td><td>Règle logique 4</td><td></td></tr>
<tr><td>[61]</td><td>Règle logique 5</td><td></td></tr>
<tr><td>[70]</td><td>Temporisation 3</td><td></td></tr>
<tr><td>[71]</td><td>Temporisation 4</td><td></td></tr>
<tr><td>[72]</td><td>Temporisation 5</td><td></td></tr>
<tr><td>[73]</td><td>Temporisation 6</td><td></td></tr>
<tr><td>[74]</td><td>Temporisation 7</td><td></td></tr>
<tr><td>[90]</td><td>Mode variateur ECB</td><td></td></tr>
<tr><td>[91]</td><td>Mode bipasse ECB</td><td></td></tr>
<tr><td>[94]</td><td>RS Flipflop 0</td><td></td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td></td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td></td></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td></td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td></td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td></td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td></td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td></td></tr>
<tr><td>[144]</td><td>Pressure 1 low</td><td></td></tr>
<tr><td>[145]</td><td>Pressure 2 low</td><td></td></tr>
<tr><td>[146]</td><td>Pressure 3 low</td><td></td></tr>
<tr><td>[147]</td><td>Pressure 4 low</td><td></td></tr>
<tr><td>[148]</td><td>Pressure 1 high</td><td></td></tr>
<tr><td>[149]</td><td>Pressure 2 high</td><td></td></tr>
<tr><td>[150]</td><td>Pressure 3 high</td><td></td></tr>
</table>
</div>

<span id="page-393"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[151]</td><td>Pressure 4 high</td><td></td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[232]</td><td>Logic Rule 6</td><td></td></tr>
<tr><td>[233]</td><td>Logic Rule 7</td><td></td></tr>
<tr><td>[234]</td><td>Logic Rule 8</td><td></td></tr>
<tr><td>[235]</td><td>Logic Rule 9</td><td></td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td></td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td></td></tr>
<tr><td>[238]</td><td>RS Flipflop 8</td><td></td></tr>
<tr><td>[239]</td><td>RS Flipflop 9</td><td></td></tr>
<tr><td>[240]</td><td>Sortie digitale A</td><td></td></tr>
<tr><td>[241]</td><td>Sortie digitale B</td><td></td></tr>
<tr><td>[242]</td><td>Sortie digitale contr. logique avancé C</td><td></td></tr>
<tr><td>[243]</td><td>Sortie digitale contr. logique avancé D</td><td></td></tr>
<tr><td>[244]</td><td>Sortie digitale contr. logique avancé E</td><td></td></tr>
<tr><td>[245]</td><td>Sortie digitale contr. logique avancé F</td><td></td></tr>
</table>
</div>

## 6.17.3 Journal d’entretien

Le journal d’entretien est une extension de l’enregistreur de données (données d’alarme enregistrées dans la mémoire du variateur et pouvant être exportées vers le VLT® Motion Control Tool MCT 10). Si certaines alarmes se déclenchent, le système enregistre un journal détaillé toutes les 5 s.

Les techniciens d’entretien peuvent analyser ces informations pour dépanner le variateur et l’optimiser.

Le variateur enregistre un maximum de 24 entrées de journal d’entretien dans la mémoire flash. Si l’horloge temps réel (RTC) a été réglée dans le variateur, toutes les erreurs et tous les fichiers journaux sont horodatés.

Le fichier journal d’entretien correspondant peut ensuite être analysé dans le cadre du MCT 10. Danfoss spécifie les canaux. Toutes les fonctions d’application, comme Échelle automatique et Diagnostics, peuvent être utilisées. La valeur binaire HEX ad peut être affichée, ce qui facilite également l’analyse.

**Tableau 44: Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Alarme</strong></th><th><strong>Données de journal des alarmes</strong></th><th><strong>Paramètre</strong></th></tr>
<tr><td>1</td><td>Heure du déclenchement (1 des valeurs) :<br>• RTC prioritaire (le cas échéant).<br>• Heure de fonctionnement prioritaire (si la RTC n’est pas disponible).</td><td>Paramètre 0-89 Lecture date et heure ou paramètre 15-32 Journal alarme : heure</td></tr>
<tr><td>2</td><td>Code d’alarme</td><td>Les paramètres 15-30 Journal alarme : code</td></tr>
<tr><td>3</td><td>Fréquence</td><td>Paramètre 16-13 Fréquence moteur</td></tr>
<tr><td>4</td><td>Vitesse [tr/min]</td><td>Paramètre 16-17 Vitesse moteur [tr/min]</td></tr>
</table>
</div>

<span id="page-394"></span>

**Tableau 44: Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Alarme</strong></th><th><strong>Données de journal des alarmes</strong></th><th><strong>Paramètre</strong></th></tr>
<tr><td>5</td><td>Référence %</td><td>Paramètre 16-02 Réf. %</td></tr>
<tr><td>7</td><td>Tension du bus CC</td><td>Paramètre 16-30 Tension DC Bus</td></tr>
<tr><td>9</td><td>Motor phase U current</td><td>Paramètre 16-45 Motor Phase U Current</td></tr>
<tr><td>10</td><td>Motor phase V current</td><td>Paramètre 16-46 Motor Phase V Current</td></tr>
<tr><td>11</td><td>Motor phase W current</td><td>Paramètre 16-47 Motor Phase W Current</td></tr>
<tr><td>12</td><td>Tension phase moteur</td><td>Paramètre 16-12 Tension moteur</td></tr>
<tr><td>15</td><td>Mot de contrôle</td><td>Paramètre 16-00 Mot contrôle</td></tr>
<tr><td>16</td><td>Mot d’état</td><td>Paramètre 16-03 Mot état</td></tr>
</table>
</div>

Les arrêts/alarmes dépendant des applications, comme Safe Torque Off (STO), ne déclenchent pas l’enregistrement d’une entrée de journal d’entretien.

#### Taux d’échantillonnage

Il existe 2 périodes avec différents taux d’échantillonnage :

- Échantillons lents : 20 échantillons à un taux de 250 ms, ce qui donne 5 s d’historique avant l’arrêt.

- Échantillons rapides : 50 échantillons à un taux de 5 ms, ce qui donne 250 ms d’historique avant l’arrêt.

**REMARQUE**

Pour activer l’horodatage en temps réel (RTC), utiliser le module d’horloge en temps réel. Si l’horloge temps réel n’est pas disponible, l’heure de fonctionnement du paramètre 15-32 Journal alarme : heure est enregistrée.

**Tableau 45: Canaux enregistrés**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Invitation à émettre</strong></th><th><strong>Couleur</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>CH 1</td><td>Gris clair</td><td>Fréquence</td></tr>
<tr><td>CH 2</td><td>Gris foncé</td><td>Vitesse moteur [tr/min]</td></tr>
<tr><td>CH 3</td><td>Rouge</td><td>Réf. [%]</td></tr>
<tr><td>CH 4</td><td>Orange</td><td>Tension du bus CC</td></tr>
<tr><td>CH 5</td><td>Jaune</td><td>Courant du moteur</td></tr>
<tr><td>CH 6</td><td>Kaki</td><td>Tension du moteur</td></tr>
<tr><td>CH 7</td><td>Vert clair</td><td>Mot de contrôle</td></tr>
<tr><td>CH 8</td><td>Bleu clair</td><td>Mot d’état</td></tr>
<tr><td>CH 9</td><td>Bleu foncé</td><td>[20] Heures mises ss tension</td></tr>
<tr><td>CH 10</td><td>Violet</td><td>[21] Heures fonction.</td></tr>
<tr><td>CH 11</td><td>Magenta</td><td>[22] Compteur kWh</td></tr>
</table>
</div>

Les canaux 1 à 8 sont des canaux fixes avec des signaux non filtrés et ne peuvent pas être modifiés. Les canaux 9 à 11 sont filtrés et se réfèrent aux paramètres 0-20 à 0-22, qui sont reflétés sur les 3 lignes supérieures du LCP.

<span id="page-395"></span>

## 6.17.4 Effacement du journal d’entretien

La mémoire flash enregistre un maximum de 24 entrées. Pour enregistrer de nouveaux journaux, effacer la mémoire de journal d’entretien.

Enregistrer les entrées du journal d’entretien à l’aide du VLT® Motion Control Tool MCT 10 avant d’effacer le journal.

Le journal d’entretien est stocké dans l’EEPROM de la carte de commande et sera effacé lors de l’initialisation, c’est-à-dire lors du remplacement de la carte de puissance. Avant de remplacer la carte de puissance :

- Cliquer sur l’icône Journal d’entretien pour lire le journal d’entretien à partir du variateur.

- Copier les paramètres dans un projet sur le MCT 10.

- Enregistrer les paramètres, y compris le journal d’entretien, dans le projet.

   - ¢ Lorsque les paramètres sont rechargés dans le variateur, le journal d’entretien n’est pas inclus.

Effacer le journal d’entretien après une mise en service pour éliminer toutes les alarmes qui se sont déclenchées pendant les tests.

##### Procédure

1. Sélectionner l’option [5] Clear Service Logs du paramètre 14-22 Mod. exploitation.

2. Effectuer un cycle de puissance sur le variateur. Si le journal d’entretien est effacé, cela prolonge la durée de mise sous tension d’environ 1 s.

## 6.17.5 Indication du journal d’entretien

Le paramètre 16-42 Service Log Counter indique le nombre de journaux d’entretien enregistrés dans la mémoire.

Le variateur indique que la mémoire du journal d’entretien est pleine de l’une des manières suivantes :

- Le LCP affiche le message : _Clear logs Service log full: 28 [M26]_ .

- Le bit 25 est réglé sur haut dans le paramètre 16-96 Mot maintenance (0x2000000).

La mémoire de journal d’entretien n’est pas effacée lors de l’initialisation du variateur.

## 6.17.6 Lecture des informations du journal d’entretien

Voir le VLT® Motion Control Tool MCT 10 pour lire les informations du journal d’entretien.

##### Procédure

1. Ouvrir le logiciel MCT 10.

2. Sélectionner un variateur.

3. Sélectionner le module Journal d’entretien.

4. Cliquer sur _Lire à partir du variateur_ .

<span id="page-396"></span>

![](../_img/p0396-01.png){width=638px}

*Illustration 75: MCT 10, Lire à partir du variateur*

La vue du journal d’entretien dans le MCT 10 ressemble à celle figurant dans Illustration 76. Utiliser le curseur pour afficher les relevés détaillés à un moment donné.

![](../_img/p0396-03.png){width=638px}

*Illustration 76: Vue du journal d’entretien, 5 s*

Utiliser la fonction zoom pour se focaliser sur les dernières 250 ms avant le défaut.

## 6.17.7 Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien

**Tableau 46: Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Titre de l’alarme</strong></th></tr>
<tr><td>4</td><td>Perte phase réseau</td></tr>
<tr><td>5</td><td>Tens.DC Bus Hte</td></tr>
<tr><td>6</td><td>Tens.CCbus bas</td></tr>
<tr><td>7</td><td>Surtension CC</td></tr>
<tr><td>8</td><td>Soustension CC</td></tr>
<tr><td>9</td><td>Surch.onduleur</td></tr>
<tr><td>10</td><td>Surch.ETR mot.</td></tr>
</table>
</div>

<span id="page-397"></span>

**Tableau 46: Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Titre de l’alarme</strong></th></tr>
<tr><td>12</td><td>Limite couple</td></tr>
<tr><td>13</td><td>Surcourant</td></tr>
<tr><td>14</td><td>Défaut terre</td></tr>
<tr><td>16</td><td>Court-circuit</td></tr>
<tr><td>18</td><td>Échec au démar.</td></tr>
<tr><td>25</td><td>Résis. freinage</td></tr>
<tr><td>26</td><td>Frein surcharge</td></tr>
<tr><td>27</td><td>Frein IGBT</td></tr>
<tr><td>28</td><td>Test frein</td></tr>
<tr><td>30</td><td>Phase U abs.</td></tr>
<tr><td>31</td><td>Phase V abs.</td></tr>
<tr><td>32</td><td>Phase W abs.</td></tr>
<tr><td>36</td><td>Panne secteur</td></tr>
<tr><td>37</td><td>Phase imbalance</td></tr>
<tr><td>44</td><td>Earth (ground) fault AL44</td></tr>
<tr><td>45</td><td>Défaut terre 2</td></tr>
<tr><td>59</td><td>VLT</td></tr>
</table>
</div>

**REMARQUE**

Si une alarme présente 2 états (avertissement/alarme), elle déclenche uniquement l’enregistrement d’une entrée de journal d’entretien lorsqu’elle passe à l’état d’alarme.

## 6.17.8 15-2* Journal historique

Visualiser jusqu’à 50 journaux de données via les paramètres de tableau de ce groupe. Les données sont enregistrées à chaque fois qu’un événement se produit (à ne pas confondre avec les événements du SLC). Dans ce contexte, les événements sont définis comme étant une modification de l’une des zones suivantes :

- Entrées digitales

- Sorties digitales

- Mot d’avertissement

- Mot d’alarme

- Mot d’état

- Mot de contrôle

- Mot d’état élargi

Les événements sont enregistrés avec la valeur et l’horodatage en ms. L’intervalle de temps qui sépare deux événements dépend de leur fréquence (au maximum une fois à chaque balayage). L’enregistrement de données est continu mais en cas d’alarme, le journal est enregistré et les valeurs peuvent être visualisées à l’écran. Cette caractéristique est utile, par exemple, lors d’un entretien après un arrêt. Afficher le journal historique contenu dans ce groupe de paramètres via le port de communication série ou l’écran.

<span id="page-398"></span>

15-20 Journal historique: Événement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255, tableau [50]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le type des événements enregistrés.

15-21 Journal historique: Valeur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647, tableau [50]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur de l’événement enregistré. Interpréter les valeurs d’événement comme suit :

Entrée dig. Valeur décimale. Voir le paramètre 16-60 Entrée dig. pour une description après conversion en valeur binaire.

Sortie digitale (non surveillée dans cette version logicielle) Valeur décimale. Voir le paramètre 16-66 Sortie digitale [bin] pour une description après conversion en valeur binaire.

Mot d’avertissement

Valeur décimale. Voir le paramètre 16-92 Mot avertis. pour une description.

Mot d’alarme Valeur décimale. Voir le paramètre 16-90 Mot d’alarme pour une description.

Mot d’état Valeur décimale. Voir le paramètre 16-03 Mot état [binaire] pour une description après conversion en valeur binaire.

Mot de contrôle Valeur décimale. Voir le paramètre 16-00 Mot contrôle pour une description.

Mot d’état élargi Valeur décimale. Voir le paramètre 16-94 Mot état élargi pour une description.

#### 15-22 Journal historique: heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ms</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 ms, tableau [50]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher l’heure à laquelle l’événement enregistré s’est produit. L’heure est exprimée en ms à partir du démarrage du variateur. Paramètre sous forme de tableau contenant les heures d’événements 0 à 49.

#### 15-23 Journal historique: Régler date&heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [50]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-399"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Paramètre de tableau ; date et heure 0 à 49 . Ce paramètre indique l’heure à laquelle l’événement enregistré s’est produit.

## 6.17.9 15-2* Operating Data Log

15-28 kWh Counter Reset Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la date et l’heure de la dernière réinitialisation du compteur kWh.

15-29 Running Hour Reset Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la date et l’heure de la dernière réinitialisation du compteur heures de fonctionnement.

## 6.17.10 15-3* Journal alarme

Ce groupe de paramètres comporte des paramètres de tableau permettant de visualiser 10 mémoires des défauts, 0 correspondant aux dernières données enregistrées et 9 aux plus anciennes. Les codes de défaut, valeurs et horodatages peuvent être visualisés pour toutes les données enregistrées.

15-30 Journal alarme : code d’erreur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le code d’erreur et vérifier sa signification dans le _tableau Liste des codes d’alarme/d’avertissement_ du _chapitre Dépannage_ .

15-31 Journal alarme : Valeur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -32767 à 32767, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher une description complémentaire de l’erreur. Ce paramètre est principalement utilisé avec l’ _alarme 38, Erreur interne_ .

<span id="page-400"></span>

15-32 Journal alarme : heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher l’heure à laquelle l’événement enregistré s’est produit. Le temps est mesuré en s à partir du démarrage du variateur.

15-33 Journal alarme : Régler date&heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Paramètre de tableau ; date et heure 0-9 : indique l’heure à laquelle l’événement enregistré s’est produit.

15-38 Alarm Log: Vitesse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, -30000 à 30000 tr/min, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur réelle de la vitesse du moteur lorsque l’événement enregistré s’est produit.

## 6.17.11 15-4* Type.VAR.

Les paramètres de ce groupe de paramètres contiennent des informations en lecture seule sur la configuration matérielle et logicielle du variateur.

15-40 Type. FC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 6</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[6]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le type de variateur. L’affichage est identique au champ de puissance du variateur pour la définition du code de type, caractères 1 à 6.

15-41 Partie puiss.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

![](../_img/p0400-17.png){width=701px}

<span id="page-401"></span>

Afficher la partie de puissance. L’affichage est identique au champ de puissance du variateur pour la définition du code de type, caractères 7 à 10.

### 15-42 Tension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la tension. L’affichage est identique au champ de puissance du variateur pour la définition du code de type, caractères 11 à 12.

### 15-43 Version logiciel

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 5</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[5]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la version logicielle combinée (ou version de l’ensemble) constituée des logiciels de puissance et de commande.

### 15-44 Compo.code cde

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 40</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[40]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le type de code string utilisé pour commander à nouveau le variateur dans sa config. d’origine.

### 15-45 Code composé var

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 40</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[40]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le type de code string actuel.

### 15-46 Code variateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 8</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[8]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le code produit à 8 chiffres utilisé pour commander à nouveau le variateur dans sa configuration d’origine. Pour restaurer le numéro de commande après le remplacement de la carte de puissance, voir le paramètre 14-29 Code service.

<span id="page-402"></span>

### 15-47 Code carte puissance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 8</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[8]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le code produit de la carte de puissance.

### 15-48 Version LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le numéro d’identification du LCP.

### 15-49 N°logic.carte ctrl.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le numéro de version logicielle de la carte de commande.

### 15-50 N°logic.carte puis

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le numéro de version logicielle de la carte de puissance.

### 15-51 N° série variateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 10</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[10]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le numéro de série du variateur.

### 15-53 N° série carte puissance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 19</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-403"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>VisStr[19]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le numéro de série de la carte de puissance.

### 15-54 Config File Name

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 16, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[16]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique les noms des fichiers spéciaux de configuration.

### 15-55 URL fournisseur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 40</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[40]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

#### Voir l’URL du fournisseur du variateur.

### 15-56 Nom du fournisseur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 40</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[40]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Voir le nom du fournisseur du variateur.

### 15-58 Nom fichier config. intelligente

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[16]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche le nom du fichier Smart Setup.

### 15-59 Nom du fichier

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 16</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[16]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche le nom du fichier CSIV (Customer Specific Initial Values) en cours d’utilisation.

<span id="page-404"></span>

## 6.17.12 15-6* Identif.Option

Ce groupe de paramètres en lecture seule contient des info. sur la config. matérielle et logicielle des options installées aux emplacements A, B, C0 et C1.

### 15-60 Option montée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[30]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique le type d’option installée.

### 15-61 Version logicielle option

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la version logicielle des options installées.

### 15-62 N° code option

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 8, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[8]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le code produit des options installées.

### 15-63 N° série option

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 18, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[18]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le numéro de série des options installées.

### 15-64 Application Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[30]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la version de l’application exécutée dans les options installées aux emplacements A, B, C0 et C1.

<span id="page-405"></span>

### 15-70 Option A

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[30]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le type de code string pour l’option installée à l’emplacement A et sa traduction. Par exemple, pour le type de code string _AX_ , la traduction est _Pas d’option_ .

### 15-71 Vers.logic.option A

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la version logicielle pour l’option installée à l’emplacement A.

### 15-72 Option B

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[30]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le type de code string pour l’option installée à l’emplacement B et sa traduction. Par exemple, pour le type de code string _BX_ , la traduction est _Pas d’option_ .

### 15-73 Vers.logic.option B

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la version logicielle pour l’option installée à l’emplacement B.

### 15-74 Option C0

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[30]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le type de code string pour l’option installée à l’emplacement C et sa traduction. Par exemple, pour le type de code string _CXXXX_ , la traduction est _Pas d’option_ .

<span id="page-406"></span>

### 15-75 Vers.logic.option C0

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la version logicielle pour l’option installée à l’emplacement C.

### 15-76 Option C1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[30]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le type de code string pour l’option installée à l’emplacement C1 et sa traduction. Par exemple, pour le type de code string CXXXX, la traduction est _Pas d’option_ .

### 15-77 Vers.logic.option C1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Version logicielle de l’option installée dans l’emplacement C.

## 6.17.13 15-8* Variables exploit. II

15-80 Heures de fct du ventilateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 h</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 h</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher le nombre d’heures de fonctionnement du ventilateur du radiateur (incréments par heure). La valeur est enregistrée à la mise hors tension du variateur.

### 15-81 Heures de fct de ventil. prédéf.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 h</td><td>Type de paramètre :</td><td>Plage, 0 à 99999 h</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le compteur d’heures de fonctionnement du ventilateur préréglé, voir le paramètre 15-80 Heures de fct du ventilateur. Ce paramètre ne peut pas être sélectionné via le port série RS485.

<span id="page-407"></span>

### 15-87 kWh Counter Hires

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 kWh</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 kWh</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>75</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Enregistre la puissance consommée sous forme de valeur moyenne sur une heure. Réinitialiser le compteur dans le paramètre 15-06 Reset comp. kWh. Les décimales sont réinitialisées à la mise sous tension.

## 6.17.14 15-9* Infos paramètre

### 15-92 Paramètres définis

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [2000]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher une liste de tous les paramètres définis dans le variateur. La liste se termine par 0.

### 15-93 Paramètres modifiés

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [1000]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher une liste des paramètres modifiés par rapport à la valeur par défaut. La liste se termine par 0. Certains changements peuvent ne pas être visibles jusqu’à 30 s après leur application.

### 15-94 Extended Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 65, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[65]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche une liste des ID de version logicielle dans le variateur. Dans un cas d’entretien, l’assistance peut demander des identifiants de version logicielle.

### 15-98 Type. VAR.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 40</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[40]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre contient les données utilisées par le VLT® Motion Control Tool MCT 10.

<span id="page-408"></span>

### 15-99 Métadonnées param.￿

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre contient les données utilisées par le VLT® Motion Control Tool MCT 10.
