# 7.7 Tableau récapitulatif des événements pour l’application logicielle Industry

Les tableaux suivants répertorient les événements pouvant se produire dans l’application logicielle Industry. Les événements spécifiques à Basic I/O sont répertoriés dans un tableau séparé après le tableau principal.

Les tableaux sont structurés selon les colonnes suivantes :

- Numéro de groupe (colonne 1)

Le numéro du groupe d’événements au format hexadécimal

- Numéro d’événement (colonne 2)

Le numéro d’événement unique

- Nom affiché (colonne 3)

Le nom descriptif court de l’événement

- Description (colonne 4)

   - Une description détaillée de l’événement et, le cas échéant, des causes potentielles et des mesures d’atténuation en vue d’éliminer le problème.

- Type d’événement (colonnes 5-8)

Le type d'événement : I – Info, W – Avertissement, F – Défaut, PF – Défaut bloquant

- Action de l’onduleur/du hâcheur de freinage (colonnes 9-10)

La réaction de l’onduleur (sortie du variateur) et du hâcheur de freinage : C – Mise en roue libre du moteur, RC – Décélération et mise en roue libre du moteur

<span id="page-346"></span>

**Tableau 30: Tableau récapitulatif**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x20FF</td><td>4372</td><td>Injection de courant de courte durée</td><td>L’injection de courant à court terme a com-mencé et le convertisseur de réseau se dé-clenchera si la limite de temps est dépassée.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2110</td><td>4379</td><td>Courant CM élevé</td><td>Courant en mode commun excessif détecté sur le filtre LCL.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2212</td><td>4374</td><td>Résonance du bus CC</td><td>Détection d’une résonance sur le bus CC avec des valeurs de courant RMS excessives.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2221</td><td>4384</td><td>Redresseur surcharge thermique</td><td>Le redresseur est en surcharge thermique. Le profil de mission est trop exigeant.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2222</td><td>4373</td><td>Surcourant bus CC</td><td>Un surcourant a été détecté sur les condensa-teurs principaux du bus CC.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2310</td><td>5170</td><td>Temporisation limite de courant</td><td>Le variateur a dépassé la durée autorisée dans la limite de courant.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4097</td><td>Surcharge onduleur</td><td>Détection d’une surcharge thermique sur l’onduleur du variateur. Réduire la charge de sortie.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4368</td><td>Courant de sortie haut 0</td><td>Le courant de sortie du variateur a excédé sa plage normale à vitesse faible. Ce défaut peut résulter d’une charge dynamique ou d’une accélération trop rapide avec des charges à forte inertie. Vérifier que la taille du moteur correspond au variateur et que les données du moteur sont correctes. Vérifier que l’arbre moteur peut tourner.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4369</td><td>Courant de sortie haut 1</td><td>Le courant de sortie du variateur a excédé sa plage normale. Ce défaut peut résulter d’une charge dynamique ou d’une accélération trop rapide avec des charges à forte inertie. Vérifier que la taille du moteur correspond au variateur et que les données du moteur sont correctes. Vérifier que l’arbre moteur peut tourner.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4375</td><td>Limitation de courant ex-cessive</td><td>Le courant de sortie du variateur a dépassé plusieurs fois la limite de courant. Vérifier que la taille du moteur correspond au variateur et que les données du moteur sont correctes. Vérifier que l’arbre moteur peut tourner.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2311</td><td>4377</td><td>Défaut déclassement in-telligent</td><td>Détection d’un défaut de déclassement intel-ligent. La charge est excessive pour le niveau de déclassement du courant. Réduire la fré-quence de commutation si possible.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-347"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x2311</td><td>4380</td><td>Défaut réglage limite de courant</td><td>Le réglage de la limite de courant est trop élevé par rapport au niveau de fréquence de contrôle constant sélectionné. Réduire le ré-glage de la fréquence de contrôle ou le ré-glage de la limite de courant.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x2330</td><td>4352</td><td>Défaut de terre 0</td><td>Détection d’un défaut de terre à haute impé-dance sur la sortie. Vérifier l’isolation du câble moteur et du moteur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4353</td><td>Défaut de terre 1</td><td>Détection d’un défaut de terre à haute impé-dance sur la sortie. Vérifier l’isolation du câble moteur et du moteur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4354</td><td>Défaut de terre 2</td><td>Détection d’un défaut de terre à basse impé-dance sur la sortie. Vérifier l’isolation du câble moteur et du moteur.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2330</td><td>4355</td><td>Défaut de terre 21</td><td>Détection d’un défaut de terre à haute<br>ou basse impédance sur la sortie. Vérifier l’isolation du câble moteur et du moteur.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2340</td><td>4356</td><td>Court-circuit de l’onduleur</td><td>Court-circuit détecté à la sortie de l’onduleur. Vérifier le moteur et le câblage du moteur.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2340</td><td>4370</td><td>Courant de sortie haut 2</td><td>Détection d’une surintensité de sortie cri-tique. Vérifier l’absence de court-circuit sur la sortie.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td></td></tr>
<tr><td>0x2340</td><td>4649</td><td>Commande de gâchette désaturée</td><td>Condition de désaturation détectée par la commande de gâchette.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x23FE</td><td>4371</td><td>Déséq. courant</td><td>Détection d’un déséquilibre de courant entre les modules de puissance mis en parallèle.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x23FF</td><td>4175</td><td>Moteur déconnecté</td><td>Le moteur est déconnecté.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x23FF</td><td>4176</td><td>Absence de phase moteur</td><td>Une absence de phase moteur a été détec-tée. Vérifier le moteur, les câbles moteur et les connexions.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3110</td><td>4162</td><td>Pics de tension réseau</td><td>Détection de pics de tension excessifs sur le réseau.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3110</td><td>4164</td><td>Tension réseau élevée</td><td>La tension du réseau a dépassé la limite de haute tension instantanée. Vérifier le para-mètre Limite de défaut instantané de surten-sion réseau (N° 2842).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-348"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x3120</td><td>4165</td><td>Tension réseau basse</td><td>La tension du réseau est tombée en dessous de la limite de basse tension instantanée. Vé-rifier le paramètre Limite de défaut instan-tané de sous-tension réseau (N° 2843).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3130</td><td>4160</td><td>Absence de phase réseau</td><td>Phase manquante détectée côté réseau. Vé-rifier l’alimentation réseau, les câbles, les connexions et les fusibles.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3130</td><td>4163</td><td>Déséquilibre du réseau</td><td>Détection d’un déséquilibre important des tensions réseau. Vérifier l’absence de charges inégales sur le réseau.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3140</td><td>4161</td><td>Fréquence du réseau hors plage</td><td>La fréquence du réseau n’est pas conforme<br>à la plage de fonctionnement. Vérifier le pa-ramètre Limite de défaut instantané haute fréquence (N° 2840) pour la limite de surfré-quence et le paramètre Limite de défaut ins-tantané basse fréquence (N° 2841) pour la li-mite de sous-fréquence.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3140</td><td>4166</td><td>Erreur de synchronisation réseau</td><td>Le convertisseur ne parvient pas à maintenir la synchronisation sur la tension réseau. Cette erreur est valable uniquement si le convertis-seur est dans l’un des modes de suivi du ré-seau.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x3211</td><td>4144</td><td>Tension du bus CC élevée 2</td><td>La tension du bus CC est supérieure à la plage de fonctionnement normale et a at-teint un niveau critique. Peut être causé par un freinage du moteur trop rapide ou des transitoires du réseau. Augmenter le temps de décélération, activer le contrôleur de sur-tension, utiliser le freinage CA ou utiliser une résistance de freinage pendant le freinage.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x3212</td><td>4145</td><td>Tension bus CC haute 1</td><td>La tension du bus CC est supérieure à la plage de fonctionnement normale. Peut être causé par un freinage du moteur trop rapide ou des transitoires du réseau. Augmenter le temps de décélération, activer le contrôleur de surtension, utiliser le freinage CA ou utili-ser une résistance de freinage pendant le frei-nage.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-349"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x3221</td><td>4146</td><td>Tension bus CC faible</td><td>La tension du bus CC est inférieure à la<br>plage de fonctionnement normale. Essayer d’activer la protection contre les sous-ten-sions pour maintenir le variateur en fonction-nement aussi longtemps que possible.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x32FF</td><td>4147</td><td>Ondulation tension bus CC</td><td>Détection d’une ondulation de tension ex-cessive sur les condensateurs du bus CC prin-cipal. Cela peut être dû à un déséquilibre du réseau. Réduire la puissance de sortie.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x32FF</td><td>4148</td><td>Déséquilibre du bus CC</td><td>Déséquilibre détecté entre les condensateurs du bus CC. Le déséquilibre peut être causé par un défaut de composant du bus CC. Si le défaut persiste après la réinitialisation du va-riateur, un entretien est nécessaire.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x4110</td><td>4099</td><td>Temp. ambiante élevée</td><td>La température ambiante est trop élevée. Vé-rifier la température et les conditions de re-froidissement. Diminuer la température ou améliorer les conditions de refroidissement.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4210</td><td>4107</td><td>Limit de temp. hâcheur de freinage</td><td>La température du radiateur du hâcheur de freinage est à la limite supérieure de la plage de température normale. Vérifier l’état de l’appareil de refroidissement et du radiateur. Réduire la puissance générée.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4210</td><td>4108</td><td>Temp. haute hâcheur de freinage 1</td><td>La température du radiateur du hâcheur de freinage est supérieure à la plage de tempé-rature normale. Vérifier l’état de l’appareil de refroidissement et du radiateur. Réduire la puissance générée.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4210</td><td>4109</td><td>Temp. haute hâcheur de freinage 2</td><td>La température du radiateur du hâcheur de freinage a atteint un niveau critique. Vérifier l’état de l’appareil de refroidissement et du radiateur. Réduire la puissance générée.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4220</td><td>4106</td><td>Temp. basse hâcheur de freinage</td><td>La température du radiateur du hâcheur de freinage est trop faible. Vérifier la tempéra-ture ambiante. Augmenter la température ambiante ou envisager l’utilisation d’un ap-pareil de chauffage externe pour augmenter la température autour du variateur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4280</td><td>5132</td><td>Protection thermique 1</td><td>La protection thermique 1 est déclenchée. La température a dépassé la valeur configurée.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
</table>
</div>

<span id="page-350"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x4280</td><td>5133</td><td>Protection thermique 2</td><td>La protection thermique 2 est déclenchée. La température a dépassé la valeur configurée.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5134</td><td>Protection thermique 3</td><td>La protection de température 3 est déclen-chée. La température a dépassé la valeur configurée.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5135</td><td>Protection thermique 4</td><td>La protection thermique 4 est déclenchée. La température a dépassé la valeur configurée.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5136</td><td>Protection thermique 5</td><td>La protection thermique 5 est déclenchée. La température a dépassé la valeur configurée.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5137</td><td>Protection thermique 6</td><td>La protection thermique 6 est déclenchée. La température a dépassé la valeur configurée.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x4280</td><td>5158</td><td>T° moteur</td><td>La sonde de température analogique a dé-passé la valeur configurée.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x4281</td><td>5157</td><td>Thermistance du moteur</td><td>La thermistance du moteur est trop chaude.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x42FE</td><td>4136</td><td>Tmax1Lcl</td><td>Température LCL supérieure à la plage de fonctionnement normal.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x42FF</td><td>4200</td><td>Temp. option de puis-sance élevée 1</td><td>La température d’une option de puissance est supérieure à la plage de température nor-male. Vérifier les conditions de refroidisse-ment. Réduire la charge ou la température ambiante.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4201</td><td>Temp. option de puis-sance élevée 2</td><td>La température d’une option de puissance a atteint un niveau critique. Vérifier les condi-tions de refroidissement. Réduire la charge ou la température ambiante.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4202</td><td>Temp. option de puis-sance basse</td><td>La température d’un composant de l’option de puissance est trop basse. Vérifier la tem-pérature ambiante. Augmenter la tempéra-ture ambiante ou envisager l’utilisation d’un appareil de chauffage externe pour augmen-ter la température autour de l’option de puis-sance.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4203</td><td>Limit de temp. option de puissance</td><td>La température d’un composant de l’option de puissance a atteint la limite supérieure de la température normale. Vérifier les condi-tions de refroidissement. Réduire la charge ou la température ambiante.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x42FF</td><td>4204</td><td>Déséqu. 1 temp. option de puissance</td><td>Le déséquilibre thermique entre les com-posants de l’option de puissance dépasse la plage de fonctionnement normale.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
</table>
</div>

<span id="page-351"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x42FF</td><td>4205</td><td>Déséqu. 2 temp. option de puissance</td><td>Détection d’un déséquilibre thermique ex-cessif entre les composants de l’option de puissance.</td><td></td><td>X</td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x42FF</td><td>4206</td><td>Déséque. temp. option de puissance Limite</td><td>Le déséquilibre thermique entre les compo-sants de l’option de puissance a atteint la li-mite supérieure de la plage de fonctionne-ment normal.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4103</td><td>Limit de temp. onduleur</td><td>La température du radiateur de l’onduleur<br>a atteint la limite supérieure de la plage<br>de température normale. Vérifier l’état de l’appareil de refroidissement et du radiateur. Réduire le courant de sortie ou la tempéra-ture ambiante. Le variateur peut se déclasser si la température n’est pas réduite.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4104</td><td>Temp. onduleur élevée 1</td><td>La température du radiateur de l’onduleur a excédé le niveau de température normal. Vé-rifier l’état de l’appareil de refroidissement et du radiateur. Réduire le courant de sortie ou la température ambiante.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4105</td><td>Température élevée 2 on-duleur</td><td>La température du radiateur de l’onduleur<br>a atteint un niveau critique. Vérifier l’état de l’appareil de refroidissement et du radiateur. Réduire le courant de sortie pour éviter un défaut de protection.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4110</td><td>Temp. IGBT élevée</td><td>Détection d’une surtempérature de l’IGBT de l’onduleur. Réduire la température ambiante, le courant de sortie et/ou la fréquence de commutation. Vérifier le refroidissement et l’état du radiateur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4113</td><td>Limit de temp. redresseur</td><td>La température du radiateur du redresseur est à la limite supérieure de la plage de tem-pérature normale. Vérifier l’état de l’appareil de refroidissement et du radiateur. Réduire la puissance de sortie (couple, vitesse) ou la température ambiante.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4114</td><td>Temp. redresseur élevée 1</td><td>La température du radiateur du redresseur a excédé la plage de température normale. Vé-rifier l’état de l’appareil de refroidissement et du radiateur. Réduire la puissance de sortie (couple, vitesse) ou la température ambiante.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-352"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x4310</td><td>4115</td><td>Temp. redresseur élevée 2</td><td>La température du radiateur du redresseur<br>a atteint un niveau critique. Vérifier l’état de l’appareil de refroidissement et du radiateur. Réduire la puissance de sortie (couple, vi-tesse) ou la température ambiante.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4117</td><td>Limit de temp. module de puissance</td><td>La température de l’air interne du variateur est à la limite supérieure de la plage de tem-pérature normale. Vérifier l’état de l’appareil de refroidissement et du radiateur. Réduire la puissance de sortie (couple, vitesse) ou la température ambiante.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4310</td><td>4118</td><td>Température élevée mo-dule de puissance 1</td><td>La température de l’air interne du variateur<br>a dépassé sa plage de température normale. Vérifier l’état de l’appareil de refroidissement et du radiateur. Réduire la puissance de sortie (couple, vitesse) ou la température ambiante.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4119</td><td>Température élevée mo-dule de puissance 2</td><td>La température de l’air interne du variateur<br>a atteint une valeur critique. Vérifier l’état<br>de l’appareil de refroidissement et du radia-teur. Réduire la puissance de sortie (couple, vitesse) ou la température ambiante.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4310</td><td>4125</td><td>Temp. IGBT élevée</td><td>La température d’un IGBT de l’onduleur a at-teint une valeur critique. Réduire le courant de sortie du variateur si possible pour éviter un défaut de protection.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4320</td><td>4102</td><td>Temp. ambiante basse</td><td>Le variateur fonctionne à une température ambiante trop basse. Vérifier la température ambiante. Augmenter la température am-biante ou envisager l’utilisation d’un appa-reil de chauffage externe pour augmenter la température autour du variateur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4320</td><td>4112</td><td>Temp. redresseur basse</td><td>La température du radiateur du redresseur est trop basse. Vérifier la température am-biante. Augmenter la température ambiante ou envisager l’utilisation d’un appareil de chauffage externe pour augmenter la tempé-rature autour du variateur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-353"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x4320</td><td>4116</td><td>Température basse mo-dule de puissance</td><td>La température de l’air interne du variateur est inférieure à la plage de fonctionnement normale. Le variateur fonctionne à une tem-pérature ambiante trop basse. Envisager un élément chauffant externe pour éviter cet avertissement ou ce défaut.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x4380</td><td>5240</td><td>Surveillance de refroidis-sement</td><td>Le signal de refroidissement est absent.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FE</td><td>4120</td><td>Temp. carte de com-mande basse</td><td>La température de la carte de commande est inférieure à la plage de température normale. Le variateur fonctionne à une température ambiante trop basse. Vérifier la température ambiante. Augmenter la température am-biante ou envisager un système de chauffage externe pour augmenter la température au niveau du variateur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FE</td><td>4121</td><td>Limite temp. carte de commande</td><td>La température de la carte de commande<br>a atteint la limite supérieure de la plage de température normale. Vérifier les conditions de refroidissement et la charge de la carte de commande. Réduire la charge sur la carte de commande ou la température ambiante.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FE</td><td>4122</td><td>Température carte de commande élevée 1</td><td>La température de la carte de commande a excédé sa plage normale. Vérifier les condi-tions de refroidissement et la charge de la carte de commande. Réduire la charge sur la carte de commande ou la température am-biante.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FE</td><td>4123</td><td>Température carte de commande élevée 2</td><td>La température de la carte de commande a atteint un niveau critique. Vérifier les condi-tions de refroidissement et la charge de la carte de commande. Réduire la charge sur la carte de commande ou la température am-biante.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4124</td><td>Déséquilibre de tempé-rature du hacheur de frei-nage</td><td>Déséquilibre de température entre un ou plu-sieurs IGBT du hâcheur de freinage.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FF</td><td>4126</td><td>Déséquilibre de tempéra-ture IGBT</td><td>Déséquilibre de température entre un ou plu-sieurs IGBT.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-354"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x43FF</td><td>4127</td><td>Déséquilibre de tempéra-ture IGBT</td><td>Détection d’un déséquilibre thermique ex-cessif entre les modules IGBT. Vérifier l’état des modules IGBT, leurs connexions, le refroi-dissement et les cartes de pilote.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x43FF</td><td>4131</td><td>Déséquilibre de tempéra-ture IGBT de feinage</td><td>Déséquilibre de température entre un ou plu-sieurs IGBT du hâcheur de freinage.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4132</td><td>Delta température IGBT</td><td>Déséquilibre de température entre un ou plu-sieurs IGBT.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4840</td><td>Déséquilibre maximal temp. redresseur</td><td>Il y a un déséquilibre entre une ou plusieurs températures du module d’alimentation du redresseur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x43FF</td><td>4841</td><td>Déséquilibre temp. redres-seur</td><td>Il y a un déséquilibre entre une ou plusieurs températures du module d’alimentation du redresseur.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x4480</td><td>5400</td><td>Déclass. temp. AHF élevée</td><td>Une température trop élevée a été détec-tée sur l’AHF (filtre harmonique avancé) connecté. La sortie est déclassée à 50 %.</td><td></td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>0x4480</td><td>5401</td><td>Arrêt temp. AHF élevée</td><td>Une température trop élevée a été détec-tée sur l’AHF (filtre harmonique avancé) connecté. Le variateur cesse de fonctionner.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x5100</td><td>4208</td><td>Quitter le mode entretien</td><td>Le variateur a quitté le mode entretien. Un cycle de puissance est requis pour réinitiali-ser le variateur.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x5100</td><td>4641</td><td>Mode sauvegarde 24 V</td><td>Le variateur est en mode sauvegarde 24 V. La section de commande (y compris la configu-ration des paramètres) et les options instal-lées restent opérationnelles.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x5100</td><td>4803</td><td>Mode entretien actif</td><td>Le variateur est en mode d’entretien.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x5112</td><td>4640</td><td>Défaut alimentation 24 V</td><td>L’alimentation 24 V n’est pas conforme à sa plage de fonctionnement normale.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x5114</td><td>4642</td><td>Alimentation 3,3 V basse</td><td>La tension de l’alimentation interne 3,3 V est inférieure à sa plage de fonctionnement nor-male.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x5118</td><td>4643</td><td>Alim. 28 V basse</td><td>La tension de l’alimentation interne 28 V est inférieure à sa plage de fonctionnement nor-male.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x51FE</td><td>4644</td><td>Défaut de tension sur la commande de gâchette</td><td>La tension d’alimentation du circuit de com-mande de gâchette n’est pas conforme à sa plage de fonctionnement normale.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-355"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x51FE</td><td>4653</td><td>Défaut de commande de gachette</td><td>Un défaut de commande de gachette a été est détecté ou une liaison avec la commande de gachette a été interrompue.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x51FF</td><td>4645</td><td>Défaut d’alimentation de la carte de puissance</td><td>Un défaut d’alimentation sur la carte de puis-sance a été détecté.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x51FF</td><td>4646</td><td>Tension d’alimentation</td><td>Une tension d’alimentation n’est pas conforme à sa plage de fonctionnement nor-male.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x5210</td><td>4378</td><td>Défaut capteur de courant</td><td>Détection d’un capteur de courant défec-tueux ou d’une erreur d’étalonnage des cap-teurs de courant.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x5400</td><td>5173</td><td>Temporisation limite de puissance mode généra-teur</td><td>Le variateur a dépassé le temps autorisé dans la limite de puissance.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x5400</td><td>5174</td><td>Temporisation limite de puissance mode moteur</td><td>Le variateur a dépassé le temps autorisé dans la limite de puissance.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x5480</td><td>4152</td><td>Erreur déclenchement dans Afe</td><td>Détection de déclenchement du convertis-seur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x54FD</td><td>4647</td><td>Fonction désactivée</td><td>La logique de protection maintient le déclen-chement actif jusqu’à ce que la configura-tion des niveaux de protection du module de puissance soit prête.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FE</td><td>4628</td><td>Fonction STO activée</td><td>La fonction STO s’active et empêche tout re-démarrage involontaire tant que la demande STO n’a pas été réinitialisée.</td><td></td><td>X</td><td></td><td></td><td>C</td><td></td></tr>
<tr><td>0x54FE</td><td>4629</td><td>Défaut STO canal A</td><td>La fonction STO (Arrêt sécurisé du couple) s’active en raison d’un défaut d’écart : Le ca-nal A n’est pas activé alors que le canal B est activé.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FE</td><td>4630</td><td>Défaut STO canal B</td><td>La fonction STO (Arrêt sécurisé du couple) s’active en raison d’un défaut d’écart : Le ca-nal B n’est pas activé alors que le canal A est activé.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FF</td><td>4149</td><td>Court-circuit du bus CC</td><td>Court-circuit interne détecté sur le bus CC. Un entretien est nécessaire.</td><td></td><td></td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x54FF</td><td>4150</td><td>Court-circuit du conden-sateur CC</td><td>Court-circuit détecté sur un condensateur du bus CC. Un entretien est nécessaire.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x54FF</td><td>4151</td><td>Court-circuit du bus CC 2</td><td>Court-circuit détecté dans le condensateur du bus CC. Un entretien est nécessaire.</td><td>X</td><td></td><td></td><td>X</td><td>C</td><td></td></tr>
</table>
</div>

<span id="page-356"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x5530</td><td>4790</td><td>Erreur de données de contrôle</td><td>Une erreur de données a été détectée dans la base de données de contrôle EEPROM.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x5530</td><td>4791</td><td>PUD non valide</td><td>Détection d’une erreur de données dans la base de données EEPROM du module de puissance.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x6100</td><td>4134</td><td>Réglage de l’heure sys-tème</td><td>L’heure du système est réglée.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4135</td><td>Erreur matérielle horloge temps réel</td><td>Détection d’une erreur matérielle dans l’horloge temps réel.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4304</td><td>Licence manquante</td><td>Une licence requise est manquante.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4349</td><td>Erreur d’authenticité</td><td>Une erreur de vérification d’authenticité des fichiers s’est produite.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x6100</td><td>4351</td><td>Défaut système</td><td>Détection d’un défaut système. Voir les infor-mations complémentaires pour plus de dé-tails.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4357</td><td>Panne du micrologiciel</td><td>Une panne du micrologiciel s’est produite et des informations détaillées sont fournies.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4567</td><td>État de la restauration</td><td>Fournit des informations sur l’opération de restauration d’un réglage.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4568</td><td>Réinit. automatique</td><td>Toutes les conditions d’événement ont été ef-facées et les événements déclenchés sont au-tomatiquement réinitialisés.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4816</td><td>Débordement tâche PLC</td><td>La charge élevée de la CPU inhibe le fonc-tionnement normal de l’application (débor-dement de la tâche PLC).</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4817</td><td>Erreur d’exécution PLC</td><td>Le PLC a cessé de répondre. L’application est arrêtée.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4832</td><td>DécouverteDeNœuds</td><td>Découverte et configuration des nœuds en cours. La modulation est inhibée.</td><td>X</td><td></td><td></td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x6100</td><td>4833</td><td>Mise en service du nœud</td><td>Les nœuds sont actuellement mis en service.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4834</td><td>Nœud manquant</td><td>Un nœud précédemment mis en service n’est plus disponible. Le variateur attend que le nœud soit disponible. Si le nœud a été sup-primé, remettre le variateur en service.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4851</td><td>Redémarrage nécessaire</td><td>Un changement de configuration nécessite un cycle progressif ou un cycle de puissance pour prendre effet. La modulation est inhi-bée.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-357"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x6100</td><td>4853</td><td>StartupOccurrence</td><td>Cette occurrence masque diverses occur-rences qui peuvent être actives au démar-rage, que l’on ne souhaite pas montrer à l’utilisateur final</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>4854</td><td>Réinitialisation à la de-mande</td><td>La réinitialisation du variateur est demandée par l’utilisateur et sera effectuée sous peu</td><td>X</td><td></td><td></td><td></td><td>C</td><td></td></tr>
<tr><td>0x6100</td><td>4855</td><td>Défaut interne</td><td>Détection d’un défaut interne. Mettre hors tension puis sous tension, vérifier le câblage le cas échéant. Contacter le prestataire de service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ultérieur.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x6100</td><td>4856</td><td>Défaut interne</td><td>Détection d’un défaut interne (connexion de-puis le contrôleur). Mettre hors tension puis sous tension, vérifier le câblage interne et contacter le prestataire de service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ultérieur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6100</td><td>4857</td><td>Mise à jour du logiciel</td><td>Le variateur effectue actuellement une mise à jour du logiciel.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6100</td><td>5100</td><td>Démarrage désactivé dans le sens de référence</td><td>Le démarrage est désactivé parce que « auto-riser démarrage avant » ou « autoriser démar-rage inversé » n’est pas activé via l’entrée.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6180</td><td>5260</td><td>Simulation d’événement</td><td>L’événement portant le numéro 5260 est si-mulé.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6180</td><td>5264</td><td>Simulation d’événement SS2 Inst. 1</td><td>Simulation d’événement SS2 Instance 1.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6180</td><td>5265</td><td>Simulation d’événement SS2 Inst. 2</td><td>Simulation d’événement SS2 Instance 2.</td><td></td><td>X</td><td></td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6181</td><td>4980</td><td>Une borne d’entrée digi-tale n’est pas reconnue par le système</td><td>Une borne d’entrée digitale inconnue du système a été sélectionnée. Il est possible qu’une option ait été déplacée ou supprimée.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4981</td><td>Une borne de sortie digi-tale n’est pas reconnue par le système</td><td>Une borne de sortie digitale inconnue du système a été sélectionnée. Il est possible qu’une option ait été déplacée ou supprimée.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4982</td><td>Une borne d’entrée analo-gique n’est pas reconnue par le système</td><td>Une borne d’entrée analogique inconnue du système a été sélectionnée. Il est possible qu’une option ait été déplacée ou supprimée.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-358"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x6181</td><td>4983</td><td>Une borne de sortie ana-logique n’est pas recon-nue par le système</td><td>Une borne de sortie analogique inconnue du système a été sélectionnée. Il est possible qu’une option ait été déplacée ou supprimée.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4984</td><td>Sortie digitale occupée</td><td>Une sortie digitale est utilisée par une autre fonction ou un autre bus de terrain. Si un bus de terrain a pris le contrôle d’une borne, il est prioritaire sur la sélection des paramètres.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x6181</td><td>4985</td><td>Sortie analogique occu-pée</td><td>Une sortie analogique est utilisée par une autre fonction ou un autre bus de terrain.<br>Si un bus de terrain a pris le contrôle d’une borne, il est prioritaire sur la sélection des pa-ramètres.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61F7</td><td>4800</td><td>Espace de stockage faible</td><td>L’espace de stockage disponible pour le sys-tème de fichiers est bas.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61F7</td><td>4801</td><td>Stockage enregistreur de données</td><td>Les limites de restriction de volume em-pêchent le stockage de fichiers de capture de journaux de données supplémentaires.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61F7</td><td>4802</td><td>Stockage du journal des événements</td><td>Les limites de restriction de volume em-pêchent le stockage de fichiers de capture de journaux d’événements supplémentaires.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FB</td><td>4600</td><td>Défaut communication option</td><td>Détection d’un défaut de communication avec une option. Mettre hors tension puis sous tension, vérifier que l’option est cor-rectement installée. Contacter le fournis-seur Danfoss ou le service de maintenance<br>si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ulté-rieur.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4601</td><td>Erreur de communication interne</td><td>Détection d’une erreur de communication in-terne. Mettre hors tension puis sous tension, vérifier le câblage le cas échéant. Contacter le prestataire de service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ultérieur.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
</table>
</div>

<span id="page-359"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x61FB</td><td>4602</td><td>Défaut communication option</td><td>Détection d’un défaut de communication avec une option. Mettre hors tension puis sous tension, vérifier que l’option est cor-rectement installée. Contacter le fournis-seur Danfoss ou le service de maintenance<br>si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ulté-rieur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4607</td><td>Erreur de communication interne</td><td>Détection d’une erreur de communication in-terne. Mettre l’appareil hors tension puis sous tension, vérifier le câblage le cas échéant. Contacter le fournisseur Danfoss ou le dépar-tement service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dé-pannage ultérieur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4631</td><td>Erreur de communication interne</td><td>Détection d’une erreur de communication in-terne. Mettre l’appareil hors tension puis sous tension, vérifier le câblage le cas échéant. Contacter le fournisseur Danfoss ou le dépar-tement service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dé-pannage ultérieur.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td>C</td></tr>
<tr><td>0x61FB</td><td>4632</td><td>Erreur de communication interne</td><td>Détection d’une erreur de communication in-terne. Mettre hors tension puis sous tension, vérifier le câblage le cas échéant. Contacter le prestataire de service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ultérieur.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FB</td><td>4654</td><td>Nœud de contrôle décon-necté</td><td>Le chemin de communication interne vers un ou plusieurs nœuds de commande est dé-connecté.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x61FC</td><td>4605</td><td>Erreur de communication interne</td><td>Détection d’une erreur de communication in-terne. Mettre hors tension puis sous tension, vérifier le câblage le cas échéant. Contacter le prestataire de service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ultérieur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-360"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x61FC</td><td>4606</td><td>Erreur de communication interne</td><td>Détection d’une erreur de communication in-terne. Mettre l’appareil hors tension puis sous tension, vérifier le câblage le cas échéant. Contacter le fournisseur Danfoss ou le dépar-tement service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dé-pannage ultérieur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4639</td><td>Erreur de synchronisation du bus haute vitesse</td><td>Erreur interne détectée entre le raccorde-ment du bus haute vitesse et l’unité de contrôle parallèle.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4648</td><td>Erreur de bus haute vi-tesse</td><td>Erreur interne détectée entre le raccorde-ment du bus haute vitesse et l’unité de contrôle parallèle.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4858</td><td>Défaut interne</td><td>Détection d’un défaut interne. Le système de puissance n’a pas reçu la référence requise pour la modulation. Mettre l’appareil hors tension puis sous tension, vérifier le câblage le cas échéant. Contacter le fournisseur Dan-foss ou le département service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ultérieur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x61FC</td><td>4859</td><td>Défaut interne</td><td>Détection d’un défaut interne (connexion<br>du système d’alimentation). Mettre hors ten-sion puis sous tension, vérifier le câblage interne et contacter le prestataire de ser-vice si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ulté-rieur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x61FC</td><td>4860</td><td>Ajustement de l’heure im-prévu</td><td>Détection d’un défaut interne (réglage d’heure imprévu). Mettre hors tension puis sous tension, vérifier le câblage interne et contacter le prestataire de service si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ultérieur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4861</td><td>Défaut synchronisation</td><td>Détection d’un défaut interne (erreur de syn-chronisation de l’heure entre le contrôleur<br>et le système d’alimentation). Mettre hors tension puis sous tension, vérifier le câblage interne et contacter le prestataire de ser-vice si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ulté-rieur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-361"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x61FC</td><td>4862</td><td>PDS</td><td>Détection d’une erreur de communication in-terne. Effectuer un cycle de puissance, vérifier le câblage le cas échéant, puis contacter le fournisseur Danfoss ou le service d’entretien si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ulté-rieur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FC</td><td>4863</td><td>Défaut interne</td><td>Détection d’un défaut interne (connexion<br>au système d’alimentation). Mettre hors ten-sion puis sous tension, vérifier le câblage interne et contacter le prestataire de ser-vice si le défaut persiste. Noter le numéro de l’événement pour faciliter le dépannage ulté-rieur.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x61FF</td><td>4608</td><td>Panne interne détectée</td><td>Détection d’une panne interne.</td><td></td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>0x61FF</td><td>4609</td><td>Panne d’E/S détectée</td><td>Une panne d’E/S a été détectée.</td><td></td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>0x6320</td><td>4350</td><td>Erreur de configuration</td><td>Détection d’une configuration système non valide.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x6320</td><td>5301</td><td>Config. contrôle non va-lide.</td><td>Une configuration de contrôle non valide empêche le fonctionnement.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x6320</td><td>5302</td><td>Démarrage bloqué</td><td>Le démarrage du moteur est bloqué. Vérifier le Mot d’état prêt du contrôle moteur corres-pondant à la cause.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7012</td><td>5604</td><td>Retour du moteur inversé</td><td>Le signal de retour fonctionnait dans le sens négatif ta,dis que le moteur fonctionnait dans le sens positif.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7012</td><td>5605</td><td>Aucun retour moteur</td><td>Le signal de retour est nul ou très faible.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7080</td><td>5220</td><td>État incorrect du retour de freinage</td><td>L’état du signal de retour du frein méca-nique est incorrect. L’état du signal de retour doit refléter l’état du frein, sauf pendant les phases d’ouverture et de fermeture.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7080</td><td>5221</td><td>Dépassement temps amorçage du frein</td><td>Le délai d'amorçage du frein a expiré. Le variateur n’a pas pu générer le couple d'amorçage configuré pour ouvrir le frein en toute sécurité.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7080</td><td>5222</td><td>Temporisation signal de retour de freinage</td><td>Le signal de retour de freinage a expiré. Le signal de retour indique que le frein méca-nique ne s’est pas ouvert ou fermé dans le délai imparti.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-362"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x7080</td><td>5225</td><td>Erreur de glissement du frein</td><td>Détection d’un glissement supérieur à la li-mite définie dans le frein mécanique. Vérifier l’état du frein mécanique.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4128</td><td>Panne du ventilateur de contrôle</td><td>Le ventilateur de refroidissement de la carte de commande ne fonctionne pas à la vitesse demandée.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4129</td><td>Panne ventilateur princi-pal</td><td>Le ventilateur de refroidissement principal ne suit pas sa vitesse de référence. Vérifier le câblage du ventilateur et assurez-vous qu’il n’est pas bloqué ou encrassé. Remplacer le ventilateur si nécessaire.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4130</td><td>Panne du ventilateur in-terne</td><td>Le ventilateur interne fonctionne en dessous de sa vitesse de référence. Vérifier le câblage du ventilateur et assurez-vous qu’il n’est pas bloqué ou encrassé. Remplacer le ventilateur si nécessaire.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x70FF</td><td>4133</td><td>Défaut vitesse ventilateur LCL</td><td>Le ventilateur de refroidissement LCL ne suit pas la sortie commandée.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7110</td><td>5204</td><td>Test de la résistance de freinage actif</td><td>Le test de la résistance de freinage est actif. Le fonctionnement normal du variateur est impossible.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7110</td><td>5205</td><td>Échec du test de la résis-tance de freinage</td><td>Le test de la résistance de freinage a échoué. Vérifier la résistance de freinage et ses connexions.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7110</td><td>5206</td><td>Test de résistance de frei-nage réussi</td><td>Le test de la résistance de freinage a été ef-fectué correctement.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7111</td><td>4403</td><td>Commutateur hâcheur de freinage court-circuité</td><td>Un court-circuit est détecté au niveau du commutateur du hâcheur de freinage, ce qui peut être dangereux. Couper l’alimentation. Un entretien est nécessaire.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7113</td><td>4400</td><td>Surcharge du hâcheur de freinage</td><td>Détection d’une surcharge du hâcheur de freinage. Réduire le niveau de tension du frein et vérifier la valeur nominale de la résis-tance de freinage.</td><td></td><td>X</td><td></td><td>X</td><td>C</td><td>C</td></tr>
<tr><td>0x7113</td><td>4401</td><td>Temp. élevée résistance de freinage</td><td>La température de la résistance de freinage est trop élevée. Vérifier la valeur nominale de la résistance de freinage et les conditions de refroidissement. Réduire la puissance géné-rée.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-363"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x7113</td><td>4402</td><td>Résistance de freinage manquante</td><td>La résistance de freinage ou sa connexion est manquante.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7113</td><td>4404</td><td>Panne frein</td><td>Panne du frein détectée. Des tests supplé-mentaires permettront de déterminer la source de la panne. Mettre en roue libre d’abord pour effectuer le test.</td><td></td><td>X</td><td></td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4177</td><td>Surcharge thermique mo-teur</td><td>Détection d’une surcharge thermique du mo-teur. Vérifier si le couple de l’arbre est trop élevé.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4178</td><td>Vitesse du moteur élevée</td><td>La vitesse du moteur est supérieure à la plage de fonctionnement normale.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4179</td><td>Courant AMA bas</td><td>Le courant nominal du moteur est trop<br>faible pour obtenir des résultats précis de l’adaptation automatique au moteur (AMA).</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>4180</td><td>Erreur de détection angle du rotor</td><td>La détection de l’angle du rotor a échoué. Cela peut indiquer que le moteur n’est pas adapté au variateur ou que le moteur est ab-sent.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4181</td><td>Faible saillance du moteur pour le mode d’injection haute fréquence</td><td>La saillance du moteur est trop faible pour le mode d’injection HF.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>4382</td><td>Rotor bloqué</td><td>Le rotor est verrouillé.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>5200</td><td>AMA active</td><td>L’AMA (adaptation automatique au moteur) est active. Il est impossible de faire fonction-ner le moteur normalement. Appliquer un si-gnal de démarrage pour exécuter l’AMA.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>5201</td><td>Données moteur AMA</td><td>La mesure des données du moteur de l’AMA (adaptation automatique au moteur) a échoué.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5202</td><td>Type de moteur AMA</td><td>La détection du type de moteur de l’AMA (adaptation automatique au moteur) a échoué.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5203</td><td>AMA réussie</td><td>L’AMA (adaptation automatique au moteur) a été effectuée correctement.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>5300</td><td>Données moteur non va-lides</td><td>Des données moteur non valides empêchent le fonctionnement. Vérifier les réglages des données du moteur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7120</td><td>5600</td><td>Test de retour actif</td><td>Fonctionnement normal interrompu pour réaliser un cycle de test de retour du moteur.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-364"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x7120</td><td>5601</td><td>Test de retour réussi</td><td>Le test de retour du moteur a pu vérifier le si-gnal de retour du moteur.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7120</td><td>5602</td><td>Retour résolution/pôles élevé</td><td>Le signal de retour était plus lent que prévu.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5603</td><td>Retour résolution/pôles faible</td><td>Le signal de retour était plus rapide que prévu.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7120</td><td>5606</td><td>Retour peu stable</td><td>Le signal de retour était incohérent.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7122</td><td>4182</td><td>Perte de synchronisation moteur</td><td>Sélectionnez la réponse du variateur en cas de perte de la synchronisation entre le mo-teur et le variateur. Ceci est valable unique-ment en cas d’utilisation d’un aimant perma-nent ou d’un moteur à réluctance.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x72FF</td><td>4417</td><td>Défaut option de retour</td><td>L’option de retour indique une condition de défaut.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7300</td><td>4207</td><td>Configuration du capteur</td><td>Détection d’une erreur de configuration du capteur. Capteur manquant, imprévu ou mal connecté.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x7310</td><td>4418</td><td>Mauvais retour vitesse</td><td>La valeur du retour vitesse n’est pas fiable.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x7500</td><td>4638</td><td>Perte de connexion entre variateurs</td><td>La connexion entre les variateurs ne fonc-tionne plus.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x7580</td><td>5141</td><td>Perte de connexion de panneau de commande</td><td>La connexion au panneau de commande ne fonctionne plus. La commande via le pan-neau de commande est libérée.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x7580</td><td>5142</td><td>Perte de connexion PC</td><td>La connexion à l’outil PC ne fonctionne plus. La commande PC est relâchée.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4256</td><td>Conflit d’adresse</td><td>Le bus de terrain a détecté un conflit d’adresses sur le réseau qui a provoqué la désactivation de l’appareil.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4257</td><td>Défaut du câble Ethernet</td><td>En l’absence de lien, une mesure est effec-tuée pour déterminer la distance jusqu’à l’autre extrémité du câble. Cet avertissement apparaît à des distances mesurées &gt; 4 m. Cela peut se produire lorsque l’appareil à l’extrémité est éteint, débranché ou que le câble est cassé. Vérifier le câble à la distance indiquée dans les informations détaillées.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-365"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x8100</td><td>4258</td><td>Configuration bus de ter-rain non valide</td><td>Détection d’un problème dû à une configu-ration non valide de la connexion au bus de terrain. Fonctionnalités non prises en charge par l’appareil, non concordance entre les fonctionnalités configurées et celles réelle-ment disponibles ou modules non dispo-nibles sur cet appareil. Voir les détails supplé-mentaires.</td><td>X</td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4260</td><td>Contrôleur redondant manquant</td><td>Un ou plusieurs des contrôleurs de bus de terrain prévus sont absents.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4261</td><td>Non-concordance topolo-gie bus de terrain</td><td>La topologie actuelle du bus de terrain ne correspond pas à celle fournie lors de la mise en service.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4263</td><td>État de la liaison Ethernet modifié</td><td>Détection d’un changement de l’état de la liaison Ethernet. Des détails sur le port et l’état se trouvent dans les informations sup-plémentaires.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4265</td><td>Erreur de redondance Ethernet</td><td>Chemin physique primaire ou de secours manquant.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4266</td><td>Redondance câble X1</td><td>Indique que le chemin physique entre l’interface X1 et le contrôleur est absent ou mal configuré.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4267</td><td>Redondance câble X2</td><td>Indique que le chemin physique entre l’interface X2 et le contrôleur est absent ou mal configuré.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4268</td><td>FieldbusStartUp</td><td>Occurrence interne pour masquer l’occurrence TNon-concordance de topologie au démarrage</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4269</td><td>Protocole de synchronisa-tion réseau</td><td>Informations sur le serveur NTP. Voir les infor-mations détaillées.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4280</td><td>Le contrôleur ne fonc-tionne pas</td><td>Le contrôleur n’est pas dans l’état RUN.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>4281</td><td>Changement de configu-ration de l’interface</td><td>La configuration de l’interface d’un port Ethernet a changé. Voir les informations dé-taillées.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8100</td><td>5162</td><td>Source de commande al-ternative en raison d’une temporisation du bus de terrain</td><td>La temporisation des données de traitement du bus de terrain a entraîné un changement de la source de commande alternative.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-366"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x81FD</td><td>4270</td><td>Aucune connexion Mod-bus TCP</td><td>Aucune communication Modbus TCP n’est actuellement établie. Cette erreur peut se produire avant l’établissement de la première connexion, ou en cas d’interruption de toutes les connexions (de manière perturbatrice ou non).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4271</td><td>Aucune connexion PROFI-NET</td><td>Aucune communication PROFINET I/O n’est actuellement établie. Cette erreur peut se produire avant l’établissement de la première connexion, ou en cas d’interruption de toutes les connexions (de manière perturbatrice ou non).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4272</td><td>Aucune connexion EtherNet/IP</td><td>Aucune communication Ethernet/IP n’est ac-tuellement établie. Cette erreur peut se pro-duire avant l’établissement de la première connexion, ou en cas d’interruption de toutes les connexions (de manière perturbatrice ou non).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4273</td><td>Aucune connexion Ether-CAT</td><td>Aucune communication EtherCAT n’est ac-tuellement établie. Cette erreur se produit au démarrage avant l’établissement de la pre-mière connexion, ou en cas d’interruption de toutes les connexions (de manière perturba-trice ou non).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FD</td><td>4282</td><td>Aucune connexion Mod-bus RTU</td><td>Aucune communication Modbus RTU n’est actuellement établie. Cet événement se pro-duit au démarrage avant l’établissement de la première connexion, ou en cas d’interruption de toutes les connexions (de manière pertur-batrice ou non).</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4274</td><td>Perte I/O Modbus TCP</td><td>Une ou plusieurs connexions E/S du bus de terrain ont échoué. Cette condition peut<br>se produire en cas d’interruption d’une connexion E/S de bus de terrain établie, par exemple, à cause de la rupture d’un câble, ou encore d’une coupure de courant sur le PLC ou d’autres composants de l’infrastructure.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-367"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x81FE</td><td>4275</td><td>Perte d’E/S PROFINET</td><td>Une ou plusieurs connexion(s) E/S du bus<br>de terrain a/ont échoué. Cette condition peut se produire en cas d’interruption d’une connexion E/S de bus de terrain établie, par exemple, à cause de la rupture d’un câble, ou encore d’une coupure de courant sur le PLC ou d’autres composants de l’infrastructure.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4276</td><td>Perte d’E/S Ethernet/IP</td><td>Une ou plusieurs connexion(s) E/S du bus<br>de terrain a/ont échoué. Cette condition peut se produire en cas d’interruption d’une connexion E/S de bus de terrain établie, par exemple, à cause de la rupture d’un câble, ou encore d’une coupure de courant sur le PLC ou d’autres composants de l’infrastructure.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4277</td><td>Perte de la connexion EtherCAT</td><td>Une ou plusieurs connexions E/S du bus de terrain ont échoué. Cette condition peut<br>se produire en cas d’interruption d’une connexion E/S de bus de terrain établie, par exemple, à cause de la rupture d’un câble, ou encore d’une coupure de courant sur le PLC ou d’autres composants de l’infrastructure.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FE</td><td>4283</td><td>Perte de connexion Mod-bus RTU</td><td>Une ou plusieurs connexions E/S du bus de terrain ont échoué. Cette condition peut<br>se produire en cas d’interruption d’une connexion E/S de bus de terrain établie, par exemple, à cause de la rupture d’un câble, ou encore d’une coupure de courant sur le PLC ou d’autres composants de l’infrastructure.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x81FF</td><td>4278</td><td>Temporisation des don-nées de process primaires</td><td>Les données d’E/S du bus de terrain n’ont pas mis à jour les données de process surveillées par la surveillance de données de process pri-maire (Watchdog1). Cela peut arriver en cas de perte de contrôle du bus de terrain ou si les données d’E/S actuellement transférées ne sont pas valides.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x81FF</td><td>4279</td><td>Temporisation données de process secondaire</td><td>Les données d’E/S du bus de terrain n’ont pas mis à jour les données de process surveillées par la surveillance de données de process se-condaire (Watchdog2). Cela peut arriver en cas de perte de contrôle du bus de terrain ou si les données d’E/S actuellement transférées ne sont pas valides.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-368"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0x8331</td><td>5171</td><td>Temporisation limite de couple mode moteur</td><td>Le variateur a dépassé la durée autorisée dans la limite de couple.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x8331</td><td>5172</td><td>Temporisation limite de couple mode générateur</td><td>Le variateur a dépassé la durée autorisée dans la limite de couple.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0x8400</td><td>5210</td><td>Inf. à la vitesse min.</td><td>Le contrôleur de vitesse a détecté que la vitesse est inférieure à la vitesse minimale configurée.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8400</td><td>5211</td><td>Inf. à la vitesse min.</td><td>Le contrôleur de vitesse a détecté que la vitesse est inférieure à la vitesse minimale configurée.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8400</td><td>5290</td><td>Vitesse trop élevée</td><td>Le contrôleur de vitesse a détecté que la vi-tesse est supérieure au maximum configuré.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8400</td><td>5291</td><td>Vitesse trop élevée</td><td>Le contrôleur de vitesse a détecté que la vi-tesse est supérieure au maximum configuré.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8400</td><td>5292</td><td>Démarrage inf. à la vitesse min.</td><td>Le démarrage a pris trop de temps. La vitesse minimale n’a pas été atteinte dans le délai imparti configuré.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8611</td><td>4192</td><td>Erreur suivi de position</td><td>La position réelle n’est pas conforme à la plage autorisée pendant plus longtemps que le délai d’erreur de position.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8612</td><td>4193</td><td>Limite de position positive</td><td>La position du moteur n’est pas conxforme à la plage autorisée (PositionMax).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4194</td><td>Ordre de position rejeté</td><td>L’ordre de position a été refusé en raison de la fin de course logicielle de positionnement.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x8612</td><td>4195</td><td>Limite fin de course maté-rielle positive</td><td>Le contrôleur de positionnement a détecté un dépassement des limites de fin de course matérielle positives sur le variateur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4196</td><td>Limite de position néga-tive</td><td>La position du moteur n’est pas conforme à la plage autorisée (PositionMin).</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x8612</td><td>4197</td><td>Limite fin de course maté-rielle négative</td><td>Le contrôleur de positionnement a détecté un dépassement des limites de fin de course matérielle négatives sur le variateur.</td><td></td><td>X</td><td>X</td><td></td><td>C</td><td>C</td></tr>
<tr><td>0x9080</td><td>5230</td><td>Perte de charge détectée</td><td>Le variateur ne détecte aucune charge sur l’arbre moteur.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xF004</td><td>5270</td><td>Estimation de l’inertie ac-tive</td><td>Le variateur est prêt à effectuer l’estimation de l’inertie. Une commande de démarrage est requise.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xF004</td><td>5271</td><td>Échec de l’estimation de l’inertie</td><td>L’estimation de l’inertie a échoué.</td><td></td><td></td><td>X</td><td></td><td>C</td><td>C</td></tr>
</table>
</div>

<span id="page-369"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Frein</strong></td></tr>
<tr><td>0xF004</td><td>5272</td><td>Estimation de l’inertie réussie</td><td>L’estimation de l’inertie a été effectuée cor-rectement.</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF01</td><td>5123</td><td>Exception externe 1</td><td>Exception externe 1.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0xFF01</td><td>5124</td><td>Exception externe 2</td><td>Exception externe 2.</td><td></td><td></td><td>X</td><td></td><td>C</td><td></td></tr>
<tr><td>0xFF02</td><td>5701</td><td>Maintenance préventive 1</td><td>Demande de service de maintenance préventive 1.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5702</td><td>Maintenance préventive 2</td><td>Demande de service de maintenance préventive 2.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5703</td><td>Maintenance préventive 3</td><td>Demande de service de maintenance préventive 3.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5704</td><td>Maintenance préventive 4</td><td>Demande de service de maintenance préventive 4.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5705</td><td>Maintenance préventive 5</td><td>Demande de service de maintenance préventive 5.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5706</td><td>Maintenance préventive 6</td><td>Demande de service de maintenance préventive 6.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5707</td><td>Maintenance préventive 7</td><td>Demande de service de maintenance préventive 7.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5708</td><td>Maintenance préventive 8</td><td>Demande de service de maintenance préventive 8.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5709</td><td>Maintenance préventive 9</td><td>Demande de service de maintenance préventive 9.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF02</td><td>5710</td><td>Maintenance<br>préventive 10</td><td>Demande de service de maintenance préventive 10.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5901</td><td>Erreur d’entrée logique</td><td>La fonction d’entrée configurée signale une erreur.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5902</td><td>Erreur de sortie logique</td><td>La fonction de sortie configurée signale une erreur.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5903</td><td>Erreur de configuration du bloc logique</td><td>La configuration du bloc logique est incor-recte.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0xFF06</td><td>5904</td><td>Erreur d’état logique</td><td>Le traitement de l’état logique signale une er-reur.</td><td></td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-370"></span>

**Tableau 31: Tableau récapitulatif Basic I/O**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe (Hex)</strong></th><th><strong>Chiffre (déci-mal)</strong></th><th><strong>Nom affichage</strong></th><th><strong>Description</strong></th><th colspan="4"><strong>Type d'événement</strong></th><th colspan="2"><strong>Action de l’onduleur et du hâcheur de frei-nage</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td><strong>I</strong></td><td><strong>W</strong></td><td><strong>F</strong></td><td><strong>PF</strong></td><td><strong>Ondu-leur</strong></td><td><strong>Temps de</strong></td></tr>
<tr><td>0x5110</td><td>4224</td><td>Surcharge sur l’entrée ana-logique</td><td>Surcharge d’entrée analogique détectée.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x5112</td><td>4226</td><td>Surcharge d’alimentation 24 V</td><td>Surcharge d’alimentation 24 V détectée.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x511A</td><td>4227</td><td>Surcharge d’alimentation 10 V</td><td>Surcharge d’alimentation 10 V détectée.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x5160</td><td>4225</td><td>Surcharge de sortie digi-tale</td><td>Surcharge de sortie digitale détectée.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
<tr><td>0x7502</td><td>4416</td><td>Entrée analogique zéro si-gnal</td><td>Détection d’un événement de perte du signal sur une borne d’entrée analogique.</td><td></td><td></td><td>X</td><td></td><td>RC</td><td></td></tr>
</table>
</div>

* indique que la réponse de l’événement peut être configurée à l’aide d’un paramètre.

<span id="page-371"></span>

<span id="page-372"></span>

![](../_img/p0372-00.png){width=518px}

![](../_img/p0372-01.png){width=137px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.

M00104

*136R0283*
