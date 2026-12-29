# 10 Dépannage

### 10.1.1 État des voyants

![](_img/p0045-05.png){width=308px}

Illustration 10.1

![](_img/p0045-07.png){width=647px}

Tableau 10.1 Indication de la LED d'état

![](_img/p0045-09.png){width=647px}

Tableau 10.2 Led de liaison/act.

![](_img/p0045-11.png){width=18px}

![](_img/p0045-12.png){width=6px}

Illustration 10.2

Illustration 10.3

Vert

Rouge

<span id="page-46"></span>

0 10

### 10.1.2 Absence de communication avec le variateur de fréquence

S'il n'y a aucune communication avec le variateur de fréquence, effectuer les contrôles suivants :
Contrôle 1 : le câblage est-il correct ?Vérifier que le câble est correctement raccordé. Vérifier si la LED réseau correspondante indique l'activité de la liaison. Liaison/act.
Contrôle 2 : la configuration matérielle convient-elle ?Vérifier que l'alias de la station dans le maître correspond à la valeur du par. 12-50 Configured Station Alias.
Contrôle 3 : le fichier XML installé est-il correct ?Télécharger le fichier XML approprié à l'adresse http://www.danfoss.com/BusinessAreas/DrivesSolutions/.
Contrôle 4 : quelle est la valeur du paramètre 12-59 ?Le par. 12-59 EtherCAT Status contient 32 bits liés chacun aux informations internes. Les différents bits offrent un bon aperçu des erreurs possibles.

![](_img/p0046-09.png){width=308px}

![](_img/p0046-10.png){width=308px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>15-61 Version logicielle option</td><td>Fichier XML</td></tr>
<tr><td>1.x</td><td>Danfoss_FC_series_ECAT_00 1.XML</td></tr>
<tr><td>1.x ou 2.x</td><td>Danfoss_FC_series_ECAT_00 20.XML</td></tr>
</table>
</div>

Tableau 10.3

### 10.1.3 L'avertissement 34 apparaît quand bien même la communication est établie

Si le maître est en mode d'arrêt, Avertissement 34 apparaît. Vérifier que le maître est en mode de fonctionnement.

### 10.1.4 Le variateur de fréquence ne répond pas aux signaux de contrôle
Contrôle 1 : le mot de contrôle est-il valable ?Si le bit 10 du mot de contrôle = 0, le variateur de fréquence n'accepte pas le mot de contrôle.
Contrôle 2 : le rapport entre les bits entre le mot de contrôle et les bornes d'E/S est-il correct ?Contrôler le rapport logique dans le variateur.

Définir le rapport logique désiré aux par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut, selon la plage d'options suivante. Sélectionner le mode de contrôle FC, l'entrée digitale et/ou la communication série à l'aide des par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut.

Les tableaux suivants montrent l'effet sur le variateur de fréquence d'une commande de roue libre pour la gamme complète de réglages du par. 8-50 Sélect.roue libre.

L'effet du mode de contrôle sur la fonction des par. 8-50 Sélect.roue libre, 8-51 Sélect. arrêt rapide et 8-52 Sélect.frein CC est le suivant :

Si [0] Entrée dig. est sélectionné, les bornes contrôlent les fonctions de roue libre et de freinage par injection de courant continu.

<span id="page-47"></span>

**REMARQUE!**

Les fonctions Roue libre, Arrêt rapide et Freinage par injection de courant continu sont actives en cas de logique 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>0</td><td>1</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>0</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
</table>
</div>

Tableau 10.4 [0] Entrée dig.

Si [1] Communication série est sélectionné, les commandes sont activées seulement si elles sont transmises par la communication série.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>0</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
</table>
</div>

Tableau 10.5 [1] Communication série

Si [2] Digital et bus est sélectionné, les deux signaux doivent être activés pour exécuter la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>0</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>0</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
</table>
</div>

Tableau 10.6 [2] Digital et bus

Si [3] Digital ou bus est sélectionné, l'activation d'un seul signal active la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>0</td><td>1</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
</table>
</div>

Tableau 10.7 [3] Digital ou bus

Effet du mode de contrôle sur la fonction des par. 8-53 Sélect.dém. et 8-54 Sélect.Invers. :

Si [0] Entrée dig. est sélectionné, les bornes contrôlent les fonctions de démarrage et d'inversion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 06/15</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>0</td><td>1</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>1</td><td>0</td><td>Démarrage/Sens horaire</td></tr>
<tr><td>1</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
</table>
</div>

Tableau 10.8 [0] Entrée dig.

Si [1] Communication série est sélectionné, les commandes sont activées seulement si elles sont transmises par la communication série.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>0</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
<tr><td>1</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>1</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
</table>
</div>

**Tableau 10.9 [1] Communication série**

Si [2] Digital et bus est sélectionné, les deux signaux doivent être activés pour exécuter la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>0</td><td>1</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>1</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>1</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
</table>
</div>

Tableau 10.10 [2] Digital et bus

Si [3] Digital ou bus est sélectionné, l'activation d'un seul signal active la fonction.

<span id="page-48"></span>

#### Dépannage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>0</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
<tr><td>1</td><td>0</td><td>Démarrage/Sens horaire</td></tr>
<tr><td>1</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
</table>
</div>

Tableau 10.11 [3] Digital ou bus

Effet du mode de contrôle sur la fonction des par. 8-55 Sélect.proc. et 8-56 Sélect. réf. par défaut :

Si [0] Entrée dig. est sélectionné, les bornes contrôlent les fonctions de process et de référence prédéfinie.

![](_img/p0048-07.png){width=311px}

Tableau 10.12 [0] Entrée dig.

Si [1] Communication série est sélectionné, les commandes sont activées seulement si elles sont transmises par la communication série.

![](_img/p0048-10.png){width=311px}

Tableau 10.13 [1] Communication série

Si [2] Digital et bus est sélectionné, les deux signaux doivent être activés pour exécuter la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="2">Borne</td><td colspan="2">Bit 00/01, 13/14</td><td>Fonction</td></tr>
<tr><td>Msb</td><td>Lsb</td><td>Msb</td><td>Lsb</td><td>Réf. prédéfinie, N° process</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
</table>
</div>

Tableau 10.14 [2] Digital et bus

Si [3] Digital ou bus est sélectionné, l'activation d'un seul signal active la fonction.

<span id="page-49"></span>

|Borne||Bit 00/01, 13/14||Fonction|Bit (Hex)|Bit de||Mot d'alarme ( 16-90 Mot|N° alarme||
|---|---|---|---|---|---|---|---|---|---|---|
|Msb|Lsb|Msb|Lsb|Réf. prédéfinie, N° process||diagnostic||d'alarme )|||
|0|0|0|0|1||de l'unité|||||
|0|0|0|1|2|00000001||48|Ctrl freinage||28|
|0|0|1|0|3|00000002||49|Surtempérature carte de||29|
|0|0|1|1|4||||puissance|||
|0|1|0|0|2|00000004||50|Défaut de mise à la terre||14|
|0|1|0|1|2|00000008||51|Surtempérature carte de||65|
|0|1|1|0|4||||commande|||
|0|1|1|1|4|00000010||52|Reset dépas. temps||18|
|1|0|0|0|3|00000020||53|Surcourant||13|
|1|0|0|1|4|00000040||54|Limite de couple||12|
|1|0|1|0|3|00000080||55|Surchauffe therm. mot.||11|
|1|0|1|1|4|00000100||40|Surchauffe mot.||10|
|1|1|0|0|4|00000200||41|Surcharge onduleur||9|
|1|1|0|1|4|00000400||42|Soustension CC||8|
|1|1|1|0|4|00000800<br>00001000||43<br>44|Surtension CC<br>Court-circuit||7<br>16|
|Tableau 10.15 [3] Digital ou bus|||||00002000<br>00004000||45<br>46|Erreur charge<br>Perte phase secteur||33<br>4|

### 10.1.5 Mots d'alarme et d'avertissement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>00008000</td><td>47</td><td>AMA pas OK</td><td>50</td></tr>
<tr><td>00010000</td><td>32</td><td>Déf zéro signal</td><td>2</td></tr>
<tr><td>00020000</td><td>33</td><td>Erreur interne</td><td>38</td></tr>
</table>
</div>

Les mot d'alarme, mot d'avertissement et mot d'avertissement EtherCAT sont présentés à l'écran au format hexadécimal. En présence de plusieurs avertissements ou alarmes, leur total est affiché. Les mots d'avertissement, d'alarme et d'alarme EtherCAT peuvent également être affichés via le bus série aux par. 16-90 Mot d'alarme, 16-92 Mot avertis. et 12-59 EtherCAT Status.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>00040000</td><td>34</td><td>Frein surcharge</td><td>26</td></tr>
<tr><td>00080000</td><td>35</td><td>Phase U abs.</td><td>30</td></tr>
<tr><td>00100000</td><td>36</td><td>Phase V abs.</td><td>31</td></tr>
<tr><td>00200000</td><td>37</td><td>Phase W abs.</td><td>32</td></tr>
<tr><td>00400000</td><td>38</td><td>Défaut communication<br>bus</td><td>34</td></tr>
<tr><td>00800000</td><td>39</td><td>Panne alimentation 24 V</td><td>47</td></tr>
<tr><td>01000000</td><td>24</td><td>Défaut secteur</td><td>36</td></tr>
<tr><td>02000000</td><td>25</td><td>Panne alimentation 1,8 V</td><td>48</td></tr>
<tr><td>04000000</td><td>26</td><td>Court-circuit résistance de freinage</td><td>25</td></tr>
<tr><td>08000000</td><td>27</td><td>Panne hacheur de<br>freinage</td><td>27</td></tr>
<tr><td>10000000</td><td>28</td><td>Modif. option</td><td>67</td></tr>
<tr><td>20000000</td><td>29</td><td>Init. variateur</td><td>80</td></tr>
<tr><td>40000000</td><td>30</td><td>Arrêt de sécurité</td><td>68</td></tr>
<tr><td>80000000</td><td>31</td><td>Frein mécanique bas</td><td>63</td></tr>
</table>
</div>

Tableau 10.16 FC 301/FC 302

<span id="page-50"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit (Hex)</td><td>Bit de diagnostic de l'unité</td><td>Mot d'avertissement (16-92 Mot avertis.)</td><td>N° alarme</td></tr>
<tr><td>00000001</td><td>112</td><td>Ctrl freinage</td><td>28</td></tr>
<tr><td>00000002</td><td>113</td><td>Surtempérature carte de puissance</td><td>29</td></tr>
<tr><td>00000004</td><td>114</td><td>Défaut de mise à la terre</td><td>14</td></tr>
<tr><td>00000008</td><td>115</td><td>Carte de commande</td><td>65</td></tr>
<tr><td>00000010</td><td>116</td><td>Reset dépas. temps</td><td>18</td></tr>
<tr><td>00000020</td><td>117</td><td>Surcourant</td><td>13</td></tr>
<tr><td>00000040</td><td>118</td><td>Limite de couple</td><td>12</td></tr>
<tr><td>00000080</td><td>119</td><td>Surchauffe therm. mot.</td><td>11</td></tr>
<tr><td>00000100</td><td>104</td><td>Surchauffe mot.</td><td>10</td></tr>
<tr><td>00000200</td><td>105</td><td>Surcharge onduleur</td><td>9</td></tr>
<tr><td>00000400</td><td>106</td><td>Soustension CC</td><td>8</td></tr>
<tr><td>00000800</td><td>107</td><td>Surtension CC</td><td>7</td></tr>
<tr><td>00001000</td><td>108</td><td>Tension CC bus basse</td><td>6</td></tr>
<tr><td>00002000</td><td>109</td><td>Tension DC bus élevée</td><td>5</td></tr>
<tr><td>00004000</td><td>110</td><td>Perte phase secteur</td><td>4</td></tr>
<tr><td>00008000</td><td>111</td><td>Pas de moteur</td><td>3</td></tr>
<tr><td>00010000</td><td>96</td><td>Déf zéro signal</td><td>2</td></tr>
<tr><td>00020000</td><td>97</td><td>10 V bas</td><td>1</td></tr>
<tr><td>00040000</td><td>98</td><td>Frein surcharge</td><td>26</td></tr>
<tr><td>00080000</td><td>99</td><td>Court-circuit résistance de freinage</td><td>25</td></tr>
<tr><td>00100000</td><td>100</td><td>Panne hacheur de freinage</td><td>27</td></tr>
<tr><td>00200000</td><td>101</td><td>Limite Vit.</td><td>49</td></tr>
<tr><td>00400000</td><td>102</td><td>Défaut communication bus</td><td>34</td></tr>
<tr><td>00800000</td><td>103</td><td>Panne alimentation 24 V</td><td>47</td></tr>
<tr><td>01000000</td><td>88</td><td>Défaut secteur</td><td>36</td></tr>
<tr><td>02000000</td><td>89</td><td>Limite de courant</td><td>59</td></tr>
<tr><td>04000000</td><td>90</td><td>Temp. basse</td><td>66</td></tr>
<tr><td>08000000</td><td>91</td><td>Limite tension</td><td>64</td></tr>
<tr><td>10000000</td><td>92</td><td>Perte codeur</td><td>61</td></tr>
<tr><td>20000000</td><td>93</td><td>Limite fréquence de sortie</td><td>62</td></tr>
<tr><td>40000000</td><td>94</td><td>Inutilisé</td><td>-</td></tr>
<tr><td>80000000</td><td>95</td><td>Mot d'avertissement 2 (mot d'état élargi)</td><td>-</td></tr>
</table>
</div>

Tableau 10.17 FC 301/FC 302

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit (Hex)</td><td>Bit de diagnostic de l'unité</td><td>Mot avertis. PROFIBUS (9-53 Mot d'aver-tissement profibus.)</td></tr>
<tr><td>00000001</td><td>160</td><td>La connexion avec le maître DP n'est pas ok</td></tr>
<tr><td>00000002</td><td>161</td><td>Inutilisé</td></tr>
<tr><td>00000004</td><td>162</td><td>Le FDL (couche de liaison de données du bus de terrain) n'est pas ok</td></tr>
<tr><td>00000008</td><td>163</td><td>Commande d'effacement de données reçue</td></tr>
<tr><td>00000010</td><td>164</td><td>Valeur effective non actualisée</td></tr>
<tr><td>00000020</td><td>165</td><td>Recherche vitesse de transmission</td></tr>
<tr><td>00000040</td><td>166</td><td>Le PROFIBUS ASIC ne transmet pas</td></tr>
<tr><td>00000080</td><td>167</td><td>L'initialisation du PROFIBUS est incorrecte</td></tr>
<tr><td>00000100</td><td>152</td><td>Le variateur s'arrête</td></tr>
<tr><td>00000200</td><td>153</td><td>Erreur CAN interne</td></tr>
<tr><td>00000400</td><td>154</td><td>Données de configuration erronées en provenance du PLC</td></tr>
<tr><td>00000800</td><td>155</td><td>ID incorrecte transmise par le PLC</td></tr>
<tr><td>00001000</td><td>156</td><td>Une erreur interne s'est produite</td></tr>
<tr><td>00002000</td><td>157</td><td>Non configuré</td></tr>
<tr><td>00004000</td><td>158</td><td>Temporisation active</td></tr>
<tr><td>00008000</td><td>159</td><td>Avertissement 34 actif</td></tr>
</table>
</div>

Tableau 10.18 FC 301/FC 302

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit (Hex)</td><td>Impulsion démarrage (16-84 Impulsion démarrage)</td></tr>
<tr><td>00000001</td><td>Paramétrage ok</td></tr>
<tr><td>00000002</td><td>Configuration ok</td></tr>
<tr><td>00000004</td><td>Mode d'effacement actif</td></tr>
<tr><td>00000008</td><td>Recherche vitesse de transmission</td></tr>
<tr><td>00000010</td><td>Attente de paramétrage</td></tr>
<tr><td>00000020</td><td>Attente de configuration</td></tr>
<tr><td>00000040</td><td>Dans l'échange de données</td></tr>
<tr><td>00000080</td><td>Inutilisé</td></tr>
<tr><td>00000100</td><td>Inutilisé</td></tr>
<tr><td>00000200</td><td>Inutilisé</td></tr>
<tr><td>00000400</td><td>Inutilisé</td></tr>
<tr><td>00000800</td><td>MCL2/1 connecté</td></tr>
<tr><td>00001000</td><td>MCL2/2 connecté</td></tr>
<tr><td>00002000</td><td>MCL2/3 connecté</td></tr>
<tr><td>00004000</td><td>Transport de données actif</td></tr>
<tr><td>00008000</td><td>Inutilisé</td></tr>
</table>
</div>

Tableau 10.19 FC 301/FC 302

**REMARQUE!**

Le par. 16-84 Impulsion démarrage ne fait pas partie du diagnostic étendu.

<span id="page-51"></span>

### 10.1.6 Messages d'avertissement et d'alarme

Il y a une distinction nette entre les avertissements et les alarmes. Quand il y a une alarme, le variateur de fréquence introduit une condition de panne. Une fois la cause de l'alarme réglée, le maître doit acquitter le message d'alarme pour que le variateur de fréquence puisse recommencer à fonctionner. L'avertissement, quant à lui, apparaît lorsqu'une condition d'avertissement apparaît, puis disparaît lorsque la condition redevient normale, sans interférence avec le processus.

#### Avertissements

Un seul bit dans un mot d’avertissement représente les avertissements dans le variateur de fréquence. L'état [0] FALSE du bit indique une absence d'avertissement ; l'état [1] TRUE indique un avertissement. Tout changement de bit dans le mot d'avertissement est notifié par un changement au bit 7 du mot d'état.

#### Alarmes

À la suite du message d'alarme, le variateur de fréquence entre en condition de panne. Une fois la panne supprimée et le message d'alarme acquitté par le contrôleur (par définition du bit 7 du mot de contrôle), le variateur de fréquence peut reprendre son activité. Un seul bit dans un mot d'alarme représente les alarmes dans le variateur de fréquence L'état [0] FALSE du bit indique une absence de panne ; l'état [1] TRUE indique une panne.

<span id="page-52"></span>
