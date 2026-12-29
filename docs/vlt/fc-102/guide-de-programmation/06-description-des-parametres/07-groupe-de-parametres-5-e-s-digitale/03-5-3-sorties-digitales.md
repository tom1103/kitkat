# 6.7.3 5-3* Sorties digitales

Les deux sorties digitales statiques sont communes aux bornes 27 et 29. Régler la fonction E/S de la borne 27 dans le paramètre 5-01 Mode born.27 et la fonction E/S de la borne 29 dans le paramètre 5-02 Mode born.29.

**REMARQUE**

Les paramètres de ce groupe ne peuvent pas être réglés lorsque le moteur est en marche.

<span id="page-168"></span>

**Tableau 30: Sorties digitales, descriptions des fonctions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td>Valeur par défaut pour toutes les sorties digitales et sorties relais.</td></tr>
<tr><td>[1]</td><td>Comm.prete</td><td>La carte de commande est prête.</td></tr>
<tr><td>[2]</td><td>Variateur prêt</td><td>Le variateur est prêt à fonctionner et applique un signal d’alimentation à la carte de commande.</td></tr>
<tr><td>[3]</td><td>Var.prêt en ctrl.dist.</td><td>Le variateur est prêt à fonctionner et est en mode Auto on.</td></tr>
<tr><td>[4]</td><td>Attente/pas d’avert.</td><td>Le variateur est prêt à fonctionner. Aucune commande de démar-rage ou d’arrêt n’a été donnée (démarrage/désactivé). Il n’y a pas d’avertissements.</td></tr>
<tr><td>[5]</td><td>Fonctionne</td><td>Le moteur fonctionne, et le couple de l’arbre est présent.</td></tr>
<tr><td>[6]</td><td>Fonction./pas d’avert.</td><td>Le moteur fonctionne à la vitesse de référence. Il n’y a pas d’avertissements.</td></tr>
<tr><td>[8]</td><td>F.sur réf/pas avert.</td><td>Le moteur fonctionne à la vitesse de référence. Il n’y a pas d’avertissement.</td></tr>
<tr><td>[9]</td><td>Alarme</td><td>Une alarme active la sortie. Il n’y a pas d’avertissement.</td></tr>
<tr><td>[10]</td><td>Alarme ou avertis.</td><td>La sortie est activée par une alarme ou un avertissement.</td></tr>
<tr><td>[11]</td><td>À la limite du couple</td><td>La limite de couple définie dans le paramètre 4-16 Mode moteur limite couple ou le paramètre 4-17 Mode générateur limite couple a été dépassée.</td></tr>
<tr><td>[12]</td><td>Hors gamme courant</td><td>Le courant du moteur n’est pas dans la plage définie dans le paramètre 4-18 Limite courant.</td></tr>
<tr><td>[13]</td><td>Courant inf. bas</td><td>Le courant du moteur est inférieur à celui défini au paramètre 4-50 Avertis. courant bas.</td></tr>
<tr><td>[14]</td><td>Courant sup. haut</td><td>Le courant du moteur est supérieur à celui défini au paramètre 4-51 Avertis. courant haut.</td></tr>
<tr><td>[15]</td><td>Hors plage de vitesse</td><td>La fréquence de sortie est inférieure au réglage défini au paramètre 4-52 Avertis. vitesse basse et au paramètre 4-53 Avertis. vitesse haute.</td></tr>
<tr><td>[16]</td><td>Vitesse inf. basse</td><td>La fréquence de sortie est inférieure au réglage défini au paramètre 4-52 Avertis. vitesse basse.</td></tr>
<tr><td>[17]</td><td>Vitesse sup. haute</td><td>La fréquence de sortie est supérieure à la valeur définie au paramètre 4-53 Avertis. vitesse haute.</td></tr>
<tr><td>[18]</td><td>Hors gamme retour</td><td>Le signal de retour est en dessous de la limite définie au paramètre 4-56 Avertis.retour bas et au paramètre 4-57 Avertis.retour haut.</td></tr>
<tr><td>[19]</td><td>Inf.retour bas</td><td>Le signal de retour est en dessous de la limite définie au paramètre 4-56 Avertis.retour bas.</td></tr>
<tr><td>[20]</td><td>Sup.retour haut</td><td>Le signal de retour est au-dessus de la limite définie au paramètre 4-57 Avertis.retour haut.</td></tr>
<tr><td>[21]</td><td>Avertis.thermiq.</td><td>L’avertissement thermique s’allume lorsque la limite de tempéra-ture est dépassée dans le moteur, le variateur, la résistance de frei-nage ou la thermistance.</td></tr>
</table>
</div>

<span id="page-169"></span>

|Description des paramètres < VLT® HVAC Drive FC 102 < Guide de programmation|
|---|

|**Tableau 30: Sorties digitales, descriptions des fonctions -**(suite)|
|---|

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>[25]</td><td>Inverse</td><td>Le moteur fonctionne (ou est prêt à fonctionner) dans le sens ho-raire lorsque le niveau logique est 0 et fonctionne dans le sens an-tihoraire lorsque le niveau logique est 1. La sortie change lorsque le signal d’inversion est appliqué.</td></tr>
<tr><td>[26]</td><td>Bus OK</td><td>Active un échange de données au niveau du port de communica-tion série (absence de temporisation).</td></tr>
<tr><td>[27]</td><td>Limite couple &amp; arrêt</td><td>Utilisé pour l’arrêt en roue libre et dans des conditions de limite de couple. Le signal a le niveau logique 0 si le variateur, en limite de couple, a reçu un signal d’arrêt.</td></tr>
<tr><td>[28]</td><td>Frein ss avertis.</td><td>Le frein est actif et il n’y a pas d’avertissements.</td></tr>
<tr><td>[29]</td><td>Frein prêt sans déf.</td><td>Le frein est prêt à fonctionner et il n’y a pas de défauts.</td></tr>
<tr><td>[30]</td><td>Défaut frein. (IGBT)</td><td>La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT de freinage. Cette fonction sert à protéger le variateur en cas de défaut des modules de freinage. Utiliser la sortie/le relais pour couper la tension réseau depuis le variateur.</td></tr>
<tr><td>[31]</td><td>Relais 123</td><td>Le relais est activé lorsque [0] Digital. et mot ctrl. est sélectionné dans le groupe de paramètres 8-** Comm. et options.</td></tr>
<tr><td>[33]</td><td>Arrêt sécurité actif</td><td>Indique que la fonction Safe Torque Off (STO) de la borne 37 est activée.</td></tr>
<tr><td>[35]</td><td>Verrouillage ext.</td><td></td></tr>
<tr><td>[40]</td><td>Hors plage réf.</td><td>Actif lorsque la vitesse réelle est hors des réglages définis du paramètre 4-54 Avertis. référence basse et du paramètre Avertis. référence haute.</td></tr>
<tr><td>[41]</td><td>Inf. réf., bas</td><td>Actif lorsque la vitesse réelle est inférieure au réglage de référence de vitesse.</td></tr>
<tr><td>[42]</td><td>Sup. réf., haut</td><td>Actif lorsque la vitesse réelle est supérieure au réglage de réfé-rence de vitesse.</td></tr>
<tr><td>[45]</td><td>Ctrl bus</td><td>Contrôle la sortie via le bus. L’état de la sortie est défini au paramètre 5-90 Ctrl bus sortie dig.&amp;relais. En cas de dépassement de temporisation de perte du bus, l’état de la sortie est conservé.</td></tr>
<tr><td>[46]</td><td>Ctrl bus, 1 si tempo.</td><td>Contrôle la sortie via le bus. L’état de la sortie est défini au paramètre 5-90 Ctrl bus sortie dig.&amp;relais. En cas de temporisation du bus, l’état de la sortie est réglé sur haut (Actif).</td></tr>
<tr><td>[47]</td><td>Ctrl bus, 0 si tempo.</td><td>Contrôle la sortie via le bus. L’état de la sortie est défini au paramètre 5-90 Ctrl bus sortie dig.&amp;relais. En cas de temporisation du bus, l’état de la sortie est réglé sur bas (Inactif).</td></tr>
<tr><td>[51]</td><td>Contrôle par MCO</td><td>Actif lorsqu’un VLT<sup>®</sup> Advanced Cascade Controller MCO 102 or VLT<sup>®</sup> Motion Control MCO 305 est connecté. La sortie est contrôlée à partir de l’option.</td></tr>
<tr><td>[55]</td><td>Sortie impulsions</td><td></td></tr>
<tr><td>[59]</td><td>Remote, enable, no TW</td><td></td></tr>
</table>
</div>

|AU430028034214fr-000201 > 130R0310 >**169**|
|---|

<span id="page-170"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>[60]</td><td>Comparateur 0</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 0 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[61]</td><td>Comparateur 1</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 1 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[62]</td><td>Comparateur 2</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 2 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[63]</td><td>Comparateur 3</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 3 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[64]</td><td>Comparateur 4</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 4 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[65]</td><td>Comparateur 5</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 5 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[66]</td><td>Comparator 6</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si le comparateur 6 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[67]</td><td>Comparator 7</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si le comparateur 7 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[68]</td><td>Comparator 8</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si le comparateur 8 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[69]</td><td>Comparator 9</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si le comparateur 9 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[70]</td><td>Règle logique 0</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 0 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[71]</td><td>Règle logique 1</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 1 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[72]</td><td>Règle logique 2</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 2 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[73]</td><td>Règle logique 3</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 3 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
</table>
</div>

<span id="page-171"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>[74]</td><td>Règle logique 4</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 4 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[75]</td><td>Règle logique 5</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 5 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[76]</td><td>Logic Rule 6</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 6 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[77]</td><td>Logic Rule 7</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 7 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[78]</td><td>Logic Rule 8</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 8 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[79]</td><td>Logic Rule 9</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle lo-gique 9 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[80]</td><td>Sortie digitale A</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie s’active dès lors que l’action logique avancée [38] Déf. sort. dig. A haut est exécutée. La sortie se désactive dès lors que l’action lo-gique avancée [32] Déf. sort. dig. A bas est exécutée.</td></tr>
<tr><td>[81]</td><td>Sortie digitale B</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie s’active dès lors que l’action logique avancée [39] Déf. sort. dig. B haut est exécutée. La sortie se désactive dès lors que l’action lo-gique avancée [33] Déf. sort. dig. B bas est exécutée.</td></tr>
<tr><td>[82]</td><td>Sortie digitale contr. logique avancé C</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie s’active dès lors que l’action logique avancée [40] Déf. sort. dig. C haut est exécutée. La sortie se désactive dès lors que l’action lo-gique avancée [34] Déf. sort. dig. C bas est exécutée.</td></tr>
<tr><td>[83]</td><td>Sortie digitale contr. logique avancé D</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie s’active dès lors que l’action logique avancée [41] Déf. sort. dig. D haut est exécutée. La sortie se désactive dès lors que l’action lo-gique avancée [35] Déf. sort. dig. D bas est exécutée.</td></tr>
<tr><td>[84]</td><td>Sortie digitale contr. logique avancé E</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie s’active dès lors que l’action logique avancée [42] Déf. sort. dig. E haut est exécutée. La sortie se désactive dès lors que l’action lo-gique avancée [36] Déf. sort. dig. E bas est exécutée.</td></tr>
<tr><td>[85]</td><td>Sortie digitale contr. logique avancé F</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie s’active dès lors que l’action logique avancée [43] Déf. sort. dig. F haut est exécutée. La sortie se désactive dès lors que l’action lo-gique avancée [37] Déf. sort. dig. F bas est exécutée.</td></tr>
<tr><td>[90]</td><td>Impuls. compteur kWh</td><td>Envoie une impulsion (largeur d’impulsion de 200 ms) à la borne de sortie lorsque le compteur kWh change (paramètre 15-02 Compteur kWh).</td></tr>
</table>
</div>

<span id="page-172"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>[150]</td><td>CBM warning</td><td></td></tr>
<tr><td>[151]</td><td>ATEX ETR cur. alarm</td><td>Sélectionnable si le paramètre 1-90 Protect. thermique mot. est ré-glé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 164, ATEX ETR cur.lim.alarm est active, la sortie est 1.</td></tr>
<tr><td>[152]</td><td>ATEX ETR freq.alarm</td><td>Sélectionnable si le paramètre 1-90 Protect. thermique mot. est ré-glé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 166, ATEX ETR freq.lim.alarm est active, la sortie est 1.</td></tr>
<tr><td>[153]</td><td>ATEX ETR cur.warning</td><td>Sélectionnable si le paramètre 1-90 Protect. thermique mot. est ré-glé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 163, ATEX ETR cur.lim.warning est active, la sortie est 1.</td></tr>
<tr><td>[154]</td><td>ATEX ETR freq.warning</td><td>Sélectionnable si le paramètre 1-90 Protect. thermique mot. est ré-glé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 165, ATEX ETR freq.lim.warning est active, la sortie est 1.</td></tr>
<tr><td>[160]</td><td>Pas d’alarme</td><td>La sortie est haute en l’absence d’alarmes.</td></tr>
<tr><td>[161]</td><td>Fonct. inversé</td><td>La sortie est haute dès lors que le variateur fonctionne dans le sens antihoraire (produit logique des bits d’état Fonctionne ET In-verse).</td></tr>
<tr><td>[163]</td><td>Capteur de pression</td><td></td></tr>
<tr><td>[165]</td><td>Référence locale act.</td><td>La sortie est haute lorsque le paramètre 3-13 Type référence est ré-glé sur [2] Local ou lorsque le paramètre 3-13 Type référence est réglé sur [0] Mode hand/auto alors que le LCP est en mode Hand on.</td></tr>
<tr><td>[166]</td><td>Réf.dist.active</td><td>La sortie est haute si le paramètre 3-13 Type référence est réglé sur [1] A distance ou [0] Mode hand/auto alors que le LCP est en mode Auto on.</td></tr>
<tr><td>[167]</td><td>Ordre dém. actif</td><td>La sortie est haute dès lors qu’il existe une commande de démar-rage active (via l’entrée digitale, le raccordement du bus, [Hand On] ou [Auto On]) et qu’aucune commande d’arrêt n’est active.</td></tr>
<tr><td>[168]</td><td>Hand/Off</td><td>La sortie est haute dès lors que le variateur est en mode Hand on (comme indiqué par le voyant LED au-dessus de [Hand On]).</td></tr>
<tr><td>[169]</td><td>Mode automatique</td><td>La sortie est haute dès lors que le variateur est en mode Auto on (comme indiqué par le voyant LED au-dessus de [Auto On]).</td></tr>
<tr><td>[173]</td><td>10Wh counter pulse</td><td></td></tr>
<tr><td>[178]</td><td>RS Flipflop 8</td><td></td></tr>
<tr><td>[179]</td><td>RS Flipflop 9</td><td></td></tr>
<tr><td>[180]</td><td>Déf. horloge</td><td>La fonction d’horloge a été réinitialisée à la valeur par défaut (01-01-2000) suite à une panne d’alimentation.</td></tr>
<tr><td>[181]</td><td>Maintenance prév.</td><td>Des événements de maintenance préventive programmés dans<br>le paramètre 23-10 Élément entretenu ont dépassé le délai prévu pour l’action spécifiée dans le paramètre 23-11 Action de mainten.</td></tr>
</table>
</div>

<span id="page-173"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>[188]</td><td>Connex° condens. AHF</td><td>Les condensateurs s’activent à 20 % (une hystérésis de 50 % donne un intervalle de 10 à 30 %). Les condensateurs se décon-nectent en dessous de 10 %. La temporisation de coupure est de 10 s et redémarre si la puissance nominale dépasse 10 % pendant ce temps. Le paramètre 5-80 Temporisation reconnex° condens. AHF sert à garantir une période d’inactivité minimale pour les condensateurs.</td></tr>
<tr><td>[189]</td><td>Commde ventil. ext.</td><td>La logique interne de la commande du ventilateur interne est transférée à cette sortie pour permettre la commande d’un venti-lateur externe (utile pour le refroidissement par gaine HP).</td></tr>
<tr><td>[190]</td><td>Abs. de débit</td><td></td></tr>
<tr><td>[191]</td><td>Pompe à sec</td><td></td></tr>
<tr><td>[192]</td><td>Fin de courbe</td><td></td></tr>
<tr><td>[193]</td><td>Mode veille</td><td>Le variateur/système est passé en mode veille. Voir le groupe de paramètres 22-4* Mode veille.</td></tr>
<tr><td>[194]</td><td>Courroie cassée</td><td>Une condition de courroie cassée a été détectée. Cette fonction doit être activée au paramètre 22-60 Fonct.courroi.cassée.</td></tr>
<tr><td>[195]</td><td>Bipasse vanne contrôle</td><td></td></tr>
<tr><td>[196]</td><td>Mode incendie</td><td>Le variateur fonctionne en mode incendie. Voir le groupe de para-mètres 24-0* Mode incendie.</td></tr>
<tr><td>[197]</td><td>Fire mode was act.</td><td>Le variateur a fonctionné en mode incendie. Dans la version logi-cielle 7.3x, cette sortie est uniquement active une minute après l’arrêt du mode incendie. Voir le groupe de paramètres 24-0* Mode incendie.</td></tr>
<tr><td>[198]</td><td>Bipasse variateur</td><td>À utiliser comme signal pour activer un bipasse électromécanique externe qui commute le moteur sur le réseau. Voir le groupe de pa-ramètres 24-1* Bipasse variateur.<br><strong>REMARQUE</strong><br>En cas d’activation de la fonction bipasse variateur, le<br>variateur n’est plus certifié pour l’utilisation de la fonction<br>Safe Torque Off dans les versions qui la comportent.</td></tr>
<tr><td>[200]</td><td>Pleine capacité</td><td>Toutes les pompes à pleine vitesse</td></tr>
<tr><td>[201]</td><td>Pompe 1 en fct</td><td>Au moins une des pompes commandées par le contrôle en cas-cade est en cours de fonctionnement. La fonction dépend égale-ment du paramètre 25-06 Nb de pompes. Si elle est définie sur [0] Non, alors la pompe 1 fait référence à la pompe contrôlée par le relais 1, etc. Si elle est définie sur [1] Oui, la pompe 1 fait référence à la pompe contrôlée par le variateur uniquement (sans implica-tion des relais intégrés) et la pompe 2 fait référence à la pompe contrôlée par le relais 1.</td></tr>
<tr><td>[202]</td><td>Pompe 2 en fct</td><td>Voir [201] Pompe 1 en fct.</td></tr>
<tr><td>[203]</td><td>Pompe 3 en fct</td><td>Voir [201] Pompe 1 en fct.</td></tr>
</table>
</div>

<span id="page-174"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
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
<tr><td>[249]</td><td>Fire M. OPR. unextected</td><td>L’entrée du mode incendie ou l’arrêt de sécurité ne fonctionne pas comme prévu, par exemple, la surveillance zéro signal sur une en-trée analogique est activée.</td></tr>
<tr><td>[250]</td><td>Limites du mode incendie</td><td>Pendant le fonctionnement en mode incendie, une des alarmes critiques a été activée et supprimée par le mode incendie. Cela peut entraîner une réduction des performances du variateur et de la durée de vie prévue avant qu’un entretien ne soit nécessaire.</td></tr>
<tr><td>[254]</td><td>Test du mode incendie</td><td>Le mode incendie est activé dans un mode de test spécial où le va-riateur s’arrête à toutes les alarmes.</td></tr>
</table>
</div>

**Tableau 31: Réglages de pompe**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Réglage dans le</strong> groupe de paramètres 5-3* Digital Outputs</th><th colspan="2"><strong>Réglage dans le</strong> paramètre 25-06 Nb de pompes</th></tr>
<tr><td></td><td>[0] Non</td><td>[1] <strong>oui</strong></td></tr>
<tr><td>[200] Pompe 1 en fct</td><td>Contrôlé par relais 1.</td><td>Contrôlé par variateur.</td></tr>
<tr><td>[201] Pompe 2 en fct</td><td>Contrôlé par relais 2.</td><td>Contrôlé par relais 1.</td></tr>
<tr><td>[202] Pompe 3 en fct</td><td>Contrôlé par relais 3.</td><td>Contrôlé par relais 2.</td></tr>
</table>
</div>

### 5-30 S.digit.born.27

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction dans la plage de sorties digitales disponibles. Toutes les fonctions sont décrites dans le <u>Tableau 30.</u>

<span id="page-175"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Comm.prete</td><td></td></tr>
<tr><td>[2]</td><td>Variateur prêt</td><td></td></tr>
<tr><td>[3]</td><td>Roue libre NF</td><td></td></tr>
<tr><td>[4]</td><td>Attente/pas d’avert.</td><td></td></tr>
<tr><td>[5]</td><td>Fonctionne</td><td></td></tr>
<tr><td>[6]</td><td>Fonction./pas d’avert.</td><td></td></tr>
<tr><td>[8]</td><td>F.sur réf/pas avert.</td><td></td></tr>
<tr><td>[9]</td><td>Alarme</td><td></td></tr>
<tr><td>[10]</td><td>Alarme ou avertis.</td><td></td></tr>
<tr><td>[11]</td><td>À la limite du couple</td><td></td></tr>
<tr><td>[12]</td><td>Hors gamme courant</td><td></td></tr>
<tr><td>[13]</td><td>Courant inf. bas</td><td></td></tr>
<tr><td>[14]</td><td>Courant sup. haut</td><td></td></tr>
<tr><td>[15]</td><td>Hors plage de vitesse</td><td></td></tr>
<tr><td>[16]</td><td>Vitesse inf. basse</td><td></td></tr>
<tr><td>[17]</td><td>Vitesse sup. haute</td><td></td></tr>
<tr><td>[18]</td><td>Hors gamme retour</td><td></td></tr>
<tr><td>[19]</td><td>Inf.retour bas</td><td></td></tr>
<tr><td>[20]</td><td>Sup.retour haut</td><td></td></tr>
<tr><td>[21]</td><td>Avertis.thermiq.</td><td></td></tr>
<tr><td>[25]</td><td>Inverse</td><td></td></tr>
<tr><td>[26]</td><td>Bus OK</td><td></td></tr>
<tr><td>[27]</td><td>Limite couple &amp; arrêt</td><td></td></tr>
<tr><td>[28]</td><td>Frein ss avertis.</td><td></td></tr>
<tr><td>[29]</td><td>Frein prêt sans déf.</td><td></td></tr>
<tr><td>[30]</td><td>Défaut frein. (IGBT)</td><td></td></tr>
<tr><td>[31]</td><td>Relais 123</td><td></td></tr>
<tr><td>[33]</td><td>Arrêt sécurité actif</td><td></td></tr>
<tr><td>[35]</td><td>Verrouillage ext.</td><td></td></tr>
<tr><td>[40]</td><td>Hors plage réf.</td><td></td></tr>
<tr><td>[41]</td><td>Inf. réf., bas</td><td></td></tr>
<tr><td>[42]</td><td>Sup. réf., haut</td><td></td></tr>
<tr><td>[45]</td><td>Ctrl bus</td><td></td></tr>
<tr><td>[46]</td><td>Ctrl bus, 1 si tempo.</td><td></td></tr>
<tr><td>[47]</td><td>Ctrl bus, 0 si tempo.</td><td></td></tr>
<tr><td>[51]</td><td>Contrôle par MCO</td><td></td></tr>
</table>
</div>

<span id="page-176"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[55]</td><td>Sortie impulsions</td><td></td></tr>
<tr><td>[59]</td><td>Remote,enable,no TW</td><td></td></tr>
<tr><td>[60]</td><td>Comparateur 0</td><td></td></tr>
<tr><td>[61]</td><td>Comparateur 1</td><td></td></tr>
<tr><td>[62]</td><td>Comparateur 2</td><td></td></tr>
<tr><td>[63]</td><td>Comparateur 3</td><td></td></tr>
<tr><td>[64]</td><td>Comparateur 4</td><td></td></tr>
<tr><td>[65]</td><td>Comparateur 5</td><td></td></tr>
<tr><td>[66]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[67]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[68]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[69]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[70]</td><td>Règle logique 0</td><td></td></tr>
<tr><td>[71]</td><td>Règle logique 1</td><td></td></tr>
<tr><td>[72]</td><td>Règle logique 2</td><td></td></tr>
<tr><td>[73]</td><td>Règle logique 3</td><td></td></tr>
<tr><td>[74]</td><td>Règle logique 4</td><td></td></tr>
<tr><td>[75]</td><td>Règle logique 5</td><td></td></tr>
<tr><td>[76]</td><td>Logic Rule 6</td><td></td></tr>
<tr><td>[77]</td><td>Logic Rule 7</td><td></td></tr>
<tr><td>[78]</td><td>Logic Rule 8</td><td></td></tr>
<tr><td>[79]</td><td>Logic Rule 9</td><td></td></tr>
<tr><td>[80]</td><td>Sortie digitale A</td><td></td></tr>
<tr><td>[81]</td><td>Sortie digitale B</td><td></td></tr>
<tr><td>[82]</td><td>Sortie digitale contr. logique avancé C</td><td></td></tr>
<tr><td>[83]</td><td>Sortie digitale contr. logique avancé D</td><td></td></tr>
<tr><td>[84]</td><td>Sortie digitale contr. logique avancé E</td><td></td></tr>
<tr><td>[85]</td><td>Sortie digitale contr. logique avancé F</td><td></td></tr>
<tr><td>[90]</td><td>Impuls. compteur kWh</td><td></td></tr>
<tr><td>[151]</td><td>ATEX ETR cur. alarm</td><td></td></tr>
<tr><td>[152]</td><td>ATEX ETR freq. alarm</td><td></td></tr>
<tr><td>[153]</td><td>ATEX ETR cur. warning</td><td></td></tr>
<tr><td>[154]</td><td>ATEX ETR freq. warning</td><td></td></tr>
<tr><td>[160]</td><td>Pas d’alarme</td><td></td></tr>
<tr><td>[161]</td><td>Fonct. inversé</td><td></td></tr>
<tr><td>[163]</td><td>Capteur de pression</td><td></td></tr>
<tr><td>[165]</td><td>Référence locale act.</td><td></td></tr>
</table>
</div>

<span id="page-177"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[166]</td><td>Réf.dist.active</td><td></td></tr>
<tr><td>[167]</td><td>Ordre dém. actif</td><td></td></tr>
<tr><td>[168]</td><td>Hand/Off</td><td></td></tr>
<tr><td>[169]</td><td>Mode automatique</td><td></td></tr>
<tr><td>[173]</td><td>10Wh counter pulse</td><td></td></tr>
<tr><td>[178]</td><td>RS Flipflops 8</td><td></td></tr>
<tr><td>[179]</td><td>RS flipflops 9</td><td></td></tr>
<tr><td>[180]</td><td>Déf. horloge</td><td></td></tr>
<tr><td>[181]</td><td>Maintenance prév.</td><td></td></tr>
<tr><td>[188]</td><td>Connex condens. AHF</td><td></td></tr>
<tr><td>[189]</td><td>Commde ventil. ext.</td><td></td></tr>
<tr><td>[190]</td><td>Abs. de débit</td><td></td></tr>
<tr><td>[191]</td><td>Pompe à sec</td><td></td></tr>
<tr><td>[192]</td><td>Fin de courbe</td><td></td></tr>
<tr><td>[193]</td><td>Mode veille</td><td></td></tr>
<tr><td>[194]</td><td>Courroie cassée</td><td></td></tr>
<tr><td>[195]</td><td>Bipasse vanne contrôle</td><td></td></tr>
<tr><td>[196]</td><td>Mode incendie</td><td></td></tr>
<tr><td>[197]</td><td>Fire mode was act.</td><td></td></tr>
<tr><td>[198]</td><td>Bipasse variateur</td><td></td></tr>
<tr><td>[200]</td><td>Pleine capacité</td><td></td></tr>
<tr><td>[201]</td><td>Pompe 1 en fct</td><td></td></tr>
<tr><td>[202]</td><td>Pompe 2 en fct</td><td></td></tr>
<tr><td>[203]</td><td>Pompe 3 en fct</td><td></td></tr>
<tr><td>[234]</td><td>PE power off</td><td></td></tr>
<tr><td>[236]</td><td>Ext. CL 1 on ref</td><td></td></tr>
<tr><td>[237]</td><td>Ext. CL 2 on ref</td><td></td></tr>
<tr><td>[238]</td><td>Ext. CL 3 on ref</td><td></td></tr>
<tr><td>[240]</td><td>RS Flipflop 0</td><td></td></tr>
<tr><td>[241]</td><td>RS Flipflop 1</td><td></td></tr>
<tr><td>[242]</td><td>RS Flipflop 2</td><td></td></tr>
<tr><td>[243]</td><td>RS Flipflop 3</td><td></td></tr>
<tr><td>[244]</td><td>RS Flipflop 4</td><td></td></tr>
<tr><td>[245]</td><td>RS Flipflop 5</td><td></td></tr>
<tr><td>[246]</td><td>RS Flipflop 6</td><td></td></tr>
<tr><td>[247]</td><td>RS Flipflop 7</td><td></td></tr>
<tr><td>[249]</td><td>Fire m. OPR unexpected</td><td></td></tr>
</table>
</div>

<span id="page-178"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[250]</td><td>Limites du mode incendie</td><td></td></tr>
<tr><td>[254]</td><td>Test du mode incendie</td><td></td></tr>
</table>
</div>

#### 5-31 S.digit.born.29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Les options de ce paramètre sont les mêmes que celles du paramètre 5-30 S.digit.born.27.

#### 5-32 S.digit.born. X30/6 (MCB 101)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est actif lorsque le module d’option VLT® General Purpose I/O MCB 101 est installé sur le variateur. Les options de ce paramètre sont les mêmes que celles du paramètre 5-30 S.digit.born.27.

#### 5-33 S.digit.born. X30/7 (MCB 101)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est actif lorsque le module d’option VLT® General Purpose I/O MCB 101 est installé sur le variateur. Les options de ce paramètre sont les mêmes que celles du paramètre 5-30 S.digit.born.27.
