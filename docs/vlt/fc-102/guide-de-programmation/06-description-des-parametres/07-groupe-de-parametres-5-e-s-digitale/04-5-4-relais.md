# 6.7.4 5-4* Relais

Paramètres de configuration des fonctions de temporisation et de sortie des relais.

### 5-40 Fonction relais

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Option, tableau [9]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner des options pour définir la fonction des relais. Standard : Relais 1 [0], Relais 2 [1]. Lorsque le VLT® Extended Relay Card MCB 113 est installé : Relais 3 [2], Relais 4 [3], Relais 5 [4], Relais 6 [5]. Lorsque le VLT® Relay Card MCB 105 est installé : Relais 7 [6], Relais 8 [7], Relais 9 [8].

<span id="page-179"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td>Toutes les sorties digitales et relais sont réglées par défaut sur Inactif.</td></tr>
<tr><td>[1]</td><td>Comm.prete</td><td>La carte de commande est prête.</td></tr>
<tr><td>[2]</td><td>Variateur prêt</td><td>Le variateur est prêt à fonctionner. Les alimentations réseau et commande sont correctes.</td></tr>
<tr><td>[3]</td><td>Var.prêt en ctrl.dist.</td><td>Le variateur est prêt à fonctionner et est en mode Auto on.</td></tr>
<tr><td>[4]</td><td>Attente/pas d’avert.</td><td>Le variateur est prêt à fonctionner. Aucune commande de démarrage ou d’arrêt n’a été donnée (démarrage/désactivé). Il n’y a pas d’avertissements.</td></tr>
<tr><td>[5]</td><td>Fonctionne</td><td>Le moteur fonctionne et le couple de l’arbre est présent.</td></tr>
<tr><td>[6]</td><td>Fonction./pas d’avert.</td><td>La fréquence de sortie est supérieure à celle définie au paramètre 1-81 Vit. min. pour fonct. à l’arrêt [tr/min]. Le moteur fonctionne et il n’y a pas d’avertissements.</td></tr>
<tr><td>[8]</td><td>F.sur réf/pas avert.</td><td>Le moteur fonctionne à la vitesse de référence. Pas d’avertissements.</td></tr>
<tr><td>[9]</td><td>Alarme</td><td>Une alarme active la sortie. Pas d’avertissements.</td></tr>
<tr><td>[10]</td><td>Alarme ou avertis.</td><td>La sortie est activée par une alarme ou un avertissement.</td></tr>
<tr><td>[11]</td><td>À la limite du couple</td><td>La limite de couple définie au paramètre 4-16 Mode moteur limite couple ou paramètre 4-17 Mode générateur limite couple a été dépassée.</td></tr>
<tr><td>[12]</td><td>Hors gamme courant</td><td>Le courant du moteur n’est pas dans la plage définie dans le paramètre 4-18 Limite courant.</td></tr>
<tr><td>[13]</td><td>Courant inf. bas</td><td>Le courant du moteur est inférieur à celui défini au paramètre 4-50 Avertis. courant bas.</td></tr>
<tr><td>[14]</td><td>Courant sup. haut</td><td>Le courant du moteur est supérieur à celui défini au paramètre 4-51 Avertis. courant haut.</td></tr>
<tr><td>[15]</td><td>Hors plage de vitesse</td><td>La vitesse/fréquence de sortie n’est pas dans la plage de fréquences définie dans le paramètre 4-52 Avertis. vitesse basse et dans le paramètre 4-53 Avertis. vitesse haute.</td></tr>
<tr><td>[16]</td><td>Vitesse inf. basse</td><td>La fréquence de sortie est inférieure à la valeur définie au paramètre 4-52 Avertis. vitesse basse.</td></tr>
<tr><td>[17]</td><td>Vitesse sup. haute</td><td>La fréquence de sortie est supérieure à la valeur définie au paramètre 4-53 Avertis. vitesse haute.</td></tr>
<tr><td>[18]</td><td>Hors gamme retour</td><td>Le signal de retour n’est pas dans la plage de fréquences définie dans le paramètre 4-56 Avertis.retour bas et dans le paramètre 4-57 Avertis.retour haut.</td></tr>
<tr><td>[19]</td><td>Inf.retour bas</td><td>Le signal de retour est en dessous de la limite définie au paramètre 4-56 Avertis.retour bas.</td></tr>
<tr><td>[20]</td><td>Sup.retour haut</td><td>Le signal de retour est au-dessus de la limite définie au paramètre 4-57 Avertis.retour haut.</td></tr>
<tr><td>[21]</td><td>Avertis.thermiq.</td><td>L’avertissement thermique apparait lorsque la limite de température est dépassée dans le moteur, le variateur, la résistance de freinage ou la thermistance raccordée.</td></tr>
</table>
</div>

![](../../_img/p0179-02.png){width=720px}

<span id="page-180"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[25]</td><td>Inverse</td><td>Le moteur fonctionne (ou est prêt à fonctionner) dans le sens horaire lorsque le niveau logique est 0 et dans le sens antihoraire lorsque le niveau logique est 1. La sortie change dès que le signal d’inversion est appliqué.</td></tr>
<tr><td>[26]</td><td>Bus OK</td><td>Active un échange de données au niveau du port de communication série (absence de temporisation).</td></tr>
<tr><td>[27]</td><td>Limite couple &amp; arrêt</td><td>À utiliser lors d’un arrêt en roue libre en condition de limite de couple. Si le variateur se trouve en limite de couple alors qu’il a reçu un signal d’arrêt, le signal a le niveau logique 0.</td></tr>
<tr><td>[28]</td><td>Frein ss avertis.</td><td>Le frein est actif et il n’y a pas d’avertissements.</td></tr>
<tr><td>[29]</td><td>Frein prêt sans déf.</td><td>Le frein est prêt à fonctionner et il n’y a pas d’erreurs.</td></tr>
<tr><td>[30]</td><td>Défaut frein. (IGBT)</td><td>La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT de freinage. Cette fonction sert à protéger le variateur en cas de défaut du module de freinage. Utiliser la sortie digitale/le relais pour couper la tension réseau du variateur.</td></tr>
<tr><td>[31]</td><td>Relais 123</td><td>La sortie digitale/le relais est activé lorsque [0] Digital. et mot<br>ctrl. a été sélectionné dans le groupe de paramètres 8-** Comm. et options.</td></tr>
<tr><td>[33]</td><td>Arrêt sécurité actif</td><td>Indique que la fonction Safe Torque Off de la borne 37 a été activée.</td></tr>
<tr><td>[35]</td><td>Verrouillage ext.</td><td>La fonction de verrouillage externe a été activée via l’une des entrées digitales.</td></tr>
<tr><td>[36]</td><td>Mot contrôle bit 11</td><td>Active le relais 1 par mot de contrôle depuis le bus de terrain. Pas d’autre impact fonctionnel sur le variateur. Application typique : contrôle d’un dispositif auxiliaire à partir du bus de terrain.<br>La fonction est valide lorsque [0] Profil FC est sélectionné au paramètre 8-10 Profil mot contrôle.</td></tr>
<tr><td>[37]</td><td>Mot contrôle bit 12</td><td>Active le relais 2 par mot de contrôle depuis le bus de terrain. Pas d’autre impact fonctionnel sur le variateur. Application typique : contrôle d’un dispositif auxiliaire à partir du bus de terrain.<br>La fonction est valide lorsque [0] Profil FC est sélectionné au paramètre 8-10 Profil mot contrôle.</td></tr>
<tr><td>[40]</td><td>Hors plage réf.</td><td>Actif lorsque la vitesse réelle est hors des réglages définis dans les paramètres 4-54 Avertis. vitesse basse à 4-55 Avertis. référence haute.</td></tr>
<tr><td>[41]</td><td>Inf. réf., bas</td><td>Actif lorsque la vitesse réelle est inférieure au réglage de référence de vitesse.</td></tr>
<tr><td>[42]</td><td>Sup. réf., haut</td><td>Actif lorsque la vitesse réelle est supérieure au réglage de référence de vitesse.</td></tr>
<tr><td>[45]</td><td>Ctrl bus</td><td>Contrôle la sortie digitale/le relais via le bus. L’état de la sortie est défini au paramètre 5-90 Ctrl bus sortie dig.&amp;relais. L’état de la sortie est conservé en cas de temporisation du bus.</td></tr>
<tr><td>[46]</td><td>Ctrl bus, 1 si tempo.</td><td>Contrôle la sortie via le bus. L’état de la sortie est défini au paramètre 5-90 Ctrl bus sortie dig.&amp;relais. En cas de temporisation du bus, l’état de la sortie est réglé sur haut (Actif).</td></tr>
</table>
</div>

![](../../_img/p0180-02.png){width=701px}

<span id="page-181"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[47]</td><td>Ctrl bus, 0 si tempo.</td><td>Contrôle la sortie via le bus. L’état de la sortie est défini au paramètre 5-90 Ctrl bus sortie dig.&amp;relais. En cas de temporisation du bus, l’état de la sortie est réglé sur bas (Inactif).</td></tr>
<tr><td>[51]</td><td>Contrôle par MCO</td><td></td></tr>
<tr><td>[59]</td><td>Remote, enable, no TW</td><td></td></tr>
<tr><td>[60]</td><td>Comparateur 0</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 0 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[61]</td><td>Comparateur 1</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 1 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[62]</td><td>Comparateur 2</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 2 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[63]</td><td>Comparateur 3</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 3 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[64]</td><td>Comparateur 4</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 4 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[65]</td><td>Comparateur 5</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 5 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[66]</td><td>Comparator 6</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparator 6 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[67]</td><td>Comparator 7</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparator 7 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[68]</td><td>Comparator 8</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparator 8 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[69]</td><td>Comparator 9</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparator 9 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[70]</td><td>Règle logique 0</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Règle logique 0 dans le SLC est vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[71]</td><td>Règle logique 1</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Règle logique 1 dans le SLC est vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[72]</td><td>Règle logique 2</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Règle logique 2 dans le SLC est vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[73]</td><td>Règle logique 3</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Règle logique 3 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[74]</td><td>Règle logique 4</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Règle logique 4 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[75]</td><td>Règle logique 5</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Règle logique 5 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
</table>
</div>

![](../../_img/p0181-02.png){width=720px}

<span id="page-182"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[76]</td><td>Logic Rule 6</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Logic Rule 6 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[77]</td><td>Logic Rule 7</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Logic Rule 7 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[78]</td><td>Logic Rule 8</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Logic Rule 8 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[79]</td><td>Logic Rule 9</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si Logic Rule 9 dans le SLC est vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[80]</td><td>Sortie digitale A</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie A est basse sur l’action logique avancée [32] Déf. sort. dig. A bas. La sortie A est haute sur l’action logique avancée [38] Déf. sort. dig. A haut.</td></tr>
<tr><td>[81]</td><td>Sortie digitale B</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie B est basse sur l’action logique avancée [33] Déf. sort. dig. B bas. La sortie B est haute sur l’action logique avancée [39] Déf. sort. dig. B haut.</td></tr>
<tr><td>[82]</td><td>Sortie digitale contr. logique avancé C</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie C est basse sur l’action logique avancée [34] Déf. sort. dig. C bas. La sortie C est haute sur l’action logique avancée [40] Déf. sort. dig. C haut.</td></tr>
<tr><td>[83]</td><td>Sortie digitale contr. logique avancé D</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie D est basse sur l’action logique avancée [35] Déf. sort. dig. D bas. La sortie D est haute sur l’action logique avancée [41] Déf. sort. dig. D haut.</td></tr>
<tr><td>[84]</td><td>Sortie digitale contr. logique avancé E</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie E est basse sur l’action logique avancée [36] Déf. sort. dig. E bas. La sortie E est haute sur l’action logique avancée [42] Déf. sort. dig. E haut.</td></tr>
<tr><td>[85]</td><td>Sortie digitale contr. logique avancé F</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie F est basse sur l’action logique avancée [37] Déf. sort. dig. F bas. La sortie F est haute sur l’action logique avancée [43] Déf. sort. dig. F haut.</td></tr>
<tr><td>[150]</td><td>CBM warning</td><td></td></tr>
<tr><td>[151]</td><td>ATEX ETR cur. alarm</td><td>Sélectionnable si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’ alarme 164 ATEX ETR cur.lim.alarm est active, la sortie est 1.</td></tr>
<tr><td>[152]</td><td>ATEX ETR freq. alarm</td><td>Sélectionnable si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 166, ATEX ETR freq.lim.alarm est active, la sortie est 1.</td></tr>
<tr><td>[153]</td><td>ATEX ETR cur. warning</td><td>Sélectionnable si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 163, ATEX ETR cur.lim.warning est active, la sortie est 1.</td></tr>
<tr><td>[154]</td><td>ATEX ETR freq. warning</td><td>Sélectionnable si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’avertissement 165 ATEX ETR freq.lim.warning est actif, la sortie est 1.</td></tr>
</table>
</div>

![](../../_img/p0182-02.png){width=701px}

<span id="page-183"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[160]</td><td>Pas d’alarme</td><td>La sortie est haute en l’absence d’alarmes.</td></tr>
<tr><td>[161]</td><td>Fonct. inversé</td><td>La sortie est haute dès lors que le variateur fonctionne dans le sens antihoraire (produit logique des bits d’état Fonctionne ET Inverse).</td></tr>
<tr><td>[163]</td><td>Capteur de pression</td><td></td></tr>
<tr><td>[165]</td><td>Référence locale act.</td><td>La sortie est haute lorsque le paramètre 3-13 Type référence est réglé sur [2] Local ou lorsque le paramètre 3-13 Type référence est réglé sur [0] Mode hand/auto alors que le LCP est en mode Hand on.</td></tr>
<tr><td>[166]</td><td>Réf.dist.active</td><td>La sortie est haute lorsque le paramètre 3-13 Type référence est réglé sur [1] A distance ou [0] Mode hand/auto alors que le LCP est en mode Auto on.</td></tr>
<tr><td>[167]</td><td>Ordre dém. actif</td><td>La sortie est haute dès lors qu’il existe une commande de démarrage active (via l’entrée digitale, le raccordement du bus, [Hand On] ou [Auto On]) et qu’aucune commande d’arrêt n’est active.</td></tr>
<tr><td>[168]</td><td>Hand/Off</td><td>La sortie est haute dès lors que le variateur est en mode Hand on (comme indiqué par le voyant LED au-dessus de [Hand On]).</td></tr>
<tr><td>[169]</td><td>Mode automatique</td><td>La sortie est haute dès lors que le variateur est en mode Auto on (comme indiqué par le voyant LED au-dessus de [Auto On]).</td></tr>
<tr><td>[173]</td><td>10Wh counter pulse</td><td></td></tr>
<tr><td>[178]</td><td>RS Flipflop 8</td><td></td></tr>
<tr><td>[179]</td><td>RS Flipflop 9</td><td></td></tr>
<tr><td>[180]</td><td>Déf. horloge</td><td>La fonction d’horloge a été réinitialisée à la valeur par défaut (01-01-2000) suite à une panne d’alimentation.</td></tr>
<tr><td>[181]</td><td>Maintenance prév.</td><td>Au moins un événement de maintenance préventive programmé au paramètre 23-10 Élément entretenu a dépassé le délai prévu pour l’action spécifiée au paramètre 23-22 Maintenance Action.</td></tr>
<tr><td>[188]</td><td>Connex° condens. AHF</td><td></td></tr>
<tr><td>[189]</td><td>Commde ventil. ext.</td><td>La logique interne de la commande du ventilateur interne est transférée à cette sortie pour permettre la commande d’un ventilateur externe (utile pour le refroidissement par gaine HP).</td></tr>
<tr><td>[190]</td><td>Abs. de débit</td><td></td></tr>
<tr><td>[191]</td><td>Pompe à sec</td><td></td></tr>
<tr><td>[192]</td><td>Fin de courbe</td><td></td></tr>
<tr><td>[193]</td><td>Mode veille</td><td>Le variateur/système est passé en mode veille. Voir le groupe de paramètres 22-4* Mode veille.</td></tr>
<tr><td>[194]</td><td>Courroie cassée</td><td>Une condition de courroie cassée a été détectée. Activer cette fonction dans le paramètre 22-60 Fonct.courroi.cassée.</td></tr>
<tr><td>[195]</td><td>Bipasse vanne contrôle</td><td></td></tr>
<tr><td>[196]</td><td>Mode incendie</td><td>Le variateur fonctionne en mode incendie. Voir le groupe de paramètres 24-0* Mode incendie.</td></tr>
</table>
</div>

![](../../_img/p0183-02.png){width=720px}

<span id="page-184"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[197]</td><td>Fire mode was act.</td><td>Le variateur a fonctionné en mode incendie. Dans la version logicielle 7.2X, cette sortie est active une minute uniquement après l’arrêt du mode incendie. Voir le groupe de paramètres 24-0* Mode incendie.</td></tr>
<tr><td>[198]</td><td>Bipasse variateur</td><td>À utiliser comme signal pour activer un bipasse électromécanique externe qui commute le moteur sur le réseau. Voir le groupe de paramètres 24-1* Bipasse variateur.<br><strong>REMARQUE</strong><br>PERTE DE LA CERTIFICATION<br>En cas d’activation de la fonction bipasse variateur, le variateur n’est plus certifié pour l’utilisation de la fonction<br>Safe Torque Off dans les versions qui la comportent.</td></tr>
<tr><td>[211]</td><td>Pompe cascade 1</td><td></td></tr>
<tr><td>[212]</td><td>Pompe cascade 2</td><td></td></tr>
<tr><td>[213]</td><td>Pompe cascade 3</td><td></td></tr>
<tr><td>[234]</td><td>PE power off</td><td></td></tr>
<tr><td>[236]</td><td>Ext. CL 1 on ref</td><td></td></tr>
<tr><td>[237]</td><td>Ext. CL 2 on ref</td><td></td></tr>
<tr><td>[238]</td><td>Ext. CL 3 on ref</td><td></td></tr>
<tr><td>[240]</td><td>RS Flipflop 0</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[241]</td><td>RS Flipflop 1</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[242]</td><td>RS Flipflop 2</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[243]</td><td>RS Flipflop 3</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[244]</td><td>RS Flipflop 4</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[245]</td><td>RS Flipflop 5</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[246]</td><td>RS Flipflop 6</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[247]</td><td>RS Flipflop 7</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[249]</td><td>Fire m OPR unexpected</td><td>L’entrée du mode incendie ou l’arrêt de sécurité ne fonctionne pas comme prévu, par exemple, la surveillance zéro signal sur une entrée analogique est activée.</td></tr>
<tr><td>[250]</td><td>Limites du mode incendie</td><td>Pendant le fonctionnement en mode incendie, une des alarmes critiques a été activée et supprimée par le mode incendie. Cela peut entraîner une réduction des performances du variateur et de la durée de vie prévue avant qu’un entretien ne soit nécessaire.</td></tr>
<tr><td>[254]</td><td>Test du mode incendie</td><td>Le mode incendie est activé dans un mode de test spécial où le variateur s’arrête à toutes les alarmes.</td></tr>
</table>
</div>

### 5-41 Relais, retard ON

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0.01 s</td><td>Type de paramètre :</td><td>Plage, 0,01 à 600 s, tableau [9]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
</table>
</div>

<span id="page-185"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la temporisation de la durée d'enclenchement du relais. Choisir un des deux relais mécaniques internes dans une fonction de tableau. Voir le paramètre 5-40 Fonction relais pour plus de détails.

![](../../_img/p0185-03.png){width=682px}

**Illustration 49: Relais, retard ON**

### 5-42 Relais, retard OFF

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0.01 s</td><td>Type de paramètre :</td><td>Plage, 0,01 à 600 s, tableau [9]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le délai de désactivation des relais. Choisir un des deux relais mécaniques internes dans une fonction de tableau. Voir le paramètre 5-40 Fonction relais pour plus de détails. Si la condition Événement sélectionné est modifiée avant l’expiration d’une temporisation, la sortie relais n’est pas affectée.

![](../../_img/p0185-08.png){width=682px}

**Illustration 50: Relais, retard OFF**
