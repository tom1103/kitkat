# 6.5 Groupe de paramètres 3- Référence / rampes

## 6.5.1 3-0* Limites de réf.

#### 3-02 Référence minimale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Reference-FeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-126"></span>

Saisir la référence minimale. La référence minimale est la valeur minimum pouvant être obtenue en additionnant toutes les références. La référence minimale est uniquement active lorsque le paramètre 3-00 Reference Range est défini sur [0] Min.- Max. L’unité de la référence minimale correspond à :

- La configuration du paramètre 1-00 Mode Config. : pour [1] Boucle fermée, RPM ; pour [2] Torque, Nm.

- L’unité sélectionnée au paramètre 3-01 Reference/ Feedback Unit.

Si l’option [10] Synchronization est sélectionnée dans le paramètre 1-00 Mode Config., ce paramètre définit l’écart de vitesse maximal lors de la réalisation de l’écart de position défini dans le paramètre 3-26 Master Offset. Voir également le paramètre 3-28 Master Offset Speed Ref.

#### 3-03 Réf. max.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, paramètre<br>3-02 Référence<br>minimale à 999999,999 ReferenceFeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la référence maximale. La référence maximale est la valeur maximum obtenue par la somme de toutes les références. L’unité de la référence maximale correspond à :

- La configuration sélectionnée au paramètre 1-00 Mode Config. : pour [1] Boucle fermée, RPM ; pour [2] Torque, Nm.

- L’unité sélectionnée au paramètre 3-00 Reference Range.

Si [9] Positioning est sélectionné au paramètre 1-00 Mode Config., ce paramètre définit la vitesse par défaut pour le positionnement.

#### 3-04 Fonction référence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Somme</td><td>Additionne les sources de référence prédéfinies et externes.</td></tr>
<tr><td>[1]</td><td>Externe/prédéfinie</td><td>Utiliser la source de référence externe ou prédéfinie. Le passage entre externe et prédéfinie s’effectue via un ordre ou une entrée digitale.</td></tr>
</table>
</div>

#### 3-05 Intervalle à la référence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 999999,999 ReferenceFeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-127"></span>

Saisir l’intervalle de tolérance pour l’état Sur réf. En fonction de l’option sélectionnée au paramètre 1-00 Mode Config., ce paramètre définit les éléments suivants :

- Mode vitesse : intervalle de vitesse pour l’état sur réf.

- Mode couple : intervalle de couple pour l’état sur réf.

## 6.5.2 3-1* Consignes

Sélectionner la ou les références prédéfinies. Sélectionner Réf prédéfinie bit 0/1/2 [16], [17] ou [18] pour les entrées digitales correspondantes dans le _groupe de paramètres 5-1* Entrées digitales_ .

#### 3-10 Réf.prédéfinie

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, -100 à 100 %, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir jusqu’à huit références prédéfinies (0 à 7) dans ce paramètre en utilisant une programmation de type tableau. La référence prédéfinie est exprimée en pourcentage de la valeur RéfMAX (paramètre 3-03 Réf. max.). Lorsqu’une RéfMIN différente de 0 (paramètre 3-02 Référence minimale) est programmée, la référence prédéfinie est calculée sous forme d’un pourcentage de la plage de référence totale, c.-à-d. sur la base de la différence entre RéfMAX et RéfMIN. Par la suite, la valeur est ajoutée à RéfMIN. En cas d’utilisation de références prédéfinies, sélectionner Réf prédéfinie bit 0/1/2 [16], [17] ou [18] pour les entrées digitales correspondantes dans le _groupe de paramètres 5-1* Entrées digitales_ .

![](../_img/p0127-09.png){width=394px}

**Illustration 38: Référence prédéfinie**

<span id="page-128"></span>

|||12|(+24 V)|149.11|
|---|---|---|---|---|
|Prédéfinie|76543210|||e30ba|
||10101010|29|[P 5-13=Réf prédéfinie bit 0]||
||11001100|32|[P 5-14=Réf prédéfinie bit 1]||
||11110000|33|[P 5-15=Réf prédéfinie bit 2]||

**Illustration 39: Schéma de références prédéfinies**

**Tableau 17: Bits de référence prédéfinie**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit de réf. prédéfinie</strong></th><th><strong>2</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Réf.prédéfinie 0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>Réf. prédéfinie 1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>Réf. prédéfinie 2</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>Réf. prédéfinie 3</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>Réf. prédéfinie 4</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td>Réf. prédéfinie 5</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>Réf. prédéfinie 6</td><td>1</td><td>1</td><td>0</td></tr>
<tr><td>Réf. prédéfinie 7</td><td>1</td><td>1</td><td>1</td></tr>
</table>
</div>

<span id="page-129"></span>

![](../_img/p0129-01.png){width=696px}

*Illustration 40: Exemple de fonctionnement en boucle ouverte et fermée*

La vitesse de jogging est la fréquence de sortie fixe à laquelle le variateur tourne lorsque la fonction Jogging est activée. Voir également le paramètre 3-80 Jog/Homing Ramp Time.

<span id="page-130"></span>

#### 3-13 Type référence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Mode hand/auto</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le type de référence à activer.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Mode hand/auto</td><td>Utiliser la référence locale en mode Hand on ou la référence à distance en mode Auto on.</td></tr>
<tr><td>[1]</td><td>A distance</td><td>Utiliser la référence distante dans les deux modes.</td></tr>
<tr><td>[2]</td><td>Local</td><td>Utiliser la référence locale en mode Hand on et Auto on.<br><strong>REMARQUE</strong><br>Lorsqu’il est réglé sur [2] Local, le variateur démarre à nouveau avec ce paramètre après une mise hors tension.</td></tr>
<tr><td>[3]</td><td>Linked to H/A MCO</td><td>Sélectionner cette option afin d’activer le facteur FFACC dans<br>le paramètre 32-66 Acceleration Feed-Forward. L’activation de FFACC réduit la déviation et accélère la transmission entre le contrôleur de mouvement et la carte de commande du variateur. Ainsi, les temps de réponse sont raccourcis pour les applications dynamiques et le contrôle de position. Pour plus d’informations sur FFACC, voir le manuel d’utilisation du VLT® Motion Control MCO 305.</td></tr>
</table>
</div>

#### 3-14 Réf.prédéf.relative

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, -100 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La référence réelle X est augmentée ou diminuée du pourcentage Y, ce qui donne la référence réelle Z. La référence réelle (X) est la somme des entrées sélectionnées au :

- Paramètre 3-15 Source référence 1.

- Paramètre 3-16 Source référence 2.

- Paramètre 3-17 Source référence 3.

- Paramètre 8-02 Source contrôle.

Y Relatif Z RéférenceXZ=X+X*Y/100 réelle résultante

**Illustration 41: Réf. prédéf. relative**

<span id="page-131"></span>

![](../_img/p0131-01.png){width=682px}

**Illustration 42: Référence réelle**

#### 3-15 Source référence 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Entrée ANA 53</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’entrée de référence à utiliser pour le premier signal de référence. Le paramètre 3-15 Source référence 1, le paramètre 3-16 Source référence 2 et le paramètre 3-17 Source référence 3 définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle. Sélectionner la source de référence de vitesse au paramètre 3-15 Source référence 1 lorsque le paramètre 1-00 Mode Config. est réglé sur [9] Positioning en mode positionnement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Pas de fonction</td><td></td></tr>
<tr><td>[1]*</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[7]</td><td>Frequency input 29</td><td></td></tr>
<tr><td>[8]</td><td>Frequency input 33</td><td></td></tr>
<tr><td>[11]</td><td>Référence bus locale</td><td>Référence des bornes 68 et 69.</td></tr>
<tr><td>[20]</td><td>Potentiomètre digital</td><td></td></tr>
<tr><td>[21]</td><td>Entrée ANA X30/11</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[22]</td><td>Entrée ANA X30/12</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[23]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[31]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[32]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[37]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Entrée ANA X49/3</td><td></td></tr>
</table>
</div>

<span id="page-132"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[39]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

#### 3-16 Source référence 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[20] Potentiomètre digital</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’entrée de référence à utiliser pour le deuxième signal de référence. Le paramètre 3-15 Source référence 1, le paramètre 3-16 Source référence 2 et le paramètre 3-17 Source référence 3 définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle. Lorsque le paramètre 1-00 Mode Config. est réglé sur [9] Positioning. Configurer le paramètre 3-16 Source référence 2 pour sélectionner la source de la position cible.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Pas de fonction</td><td></td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[7]</td><td>Frequency input 29</td><td></td></tr>
<tr><td>[8]</td><td>Frequency input 33</td><td></td></tr>
<tr><td>[11]</td><td>Référence bus locale</td><td>Référence des bornes 68 et 69.</td></tr>
<tr><td>[20]*</td><td>Potentiomètre digital</td><td></td></tr>
<tr><td>[21]</td><td>Entrée ANA X30/11</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[22]</td><td>Entrée ANA X30/12</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[23]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[31]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[32]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[37]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

#### 3-16 Source référence 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

![](../_img/p0132-07.png){width=701px}

<span id="page-133"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’entrée de référence à utiliser pour le troisième signal de référence. Le paramètre 3-15 Source référence 1, le paramètre 3-16 Source référence 2 et le paramètre 3-17 Source référence 3 définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle. Lorsque le paramètre 1-00 Mode Config. est réglé sur [9] Positioning. Configurer le paramètre 3-16 Source référence 2 pour sélectionner la source de la position cible.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de fonction</td><td></td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[7]</td><td>Frequency input 29</td><td></td></tr>
<tr><td>[8]</td><td>Frequency input 33</td><td></td></tr>
<tr><td>[11]</td><td>Référence bus locale</td><td>Référence des bornes 68 et 69.</td></tr>
<tr><td>[20]</td><td>Potentiomètre digital</td><td></td></tr>
<tr><td>[21]</td><td>Entrée ANA X30/11</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[22]</td><td>Entrée ANA X30/12</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[23]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[31]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[32]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[37]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

#### 3-19 Fréq.Jog. [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à par. 4-13 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir une valeur pour la vitesse de jogging nJOG qui est une fréquence de sortie fixe. Le variateur fonctionne à cette vitesse quand la fonction jogging est activée. La limite maximale est définie au paramètre 4-13 Vit.mot., limite supér. [tr/min]. Voir également le paramètre 3-80 Jog/Homing Ramp Time.

<span id="page-134"></span>

## 6.5.3 3-4* Rampe 1

Pour chacune des deux rampes ( _groupes de paramètre 3-4* Rampe 1_ et _groupe de paramètres 3-5* Rampe 2_ ), configurer les paramètres de rampe :

- Type de rampe

- Temps de rampe (durée de l’accélération et de la décélération)

- Niveau de compensation des à-coups des rampes S

Commencer par définir les temps de rampe linéaire correspondant à l’Illustration 43 et à l’Illustration 44.

![](../_img/p0134-07.png){width=682px}

**Illustration 43: Temps de rampe linéaires**

Si les rampes S sont sélectionnées, régler le niveau de compensation non linéaire des à-coups requis. Régler la compensation des à- coups en définissant la proportion des rampes d’accélération et de décélération lorsque les accélérations et décélérations sont variables (lorsqu’elles augmentent ou diminuent). Les réglages des accélérations et décélérations de la rampe S correspondent à un pourcentage du temps de rampe réel.

![](../_img/p0134-10.png){width=682px}

**Illustration 44: Temps de rampe non linéaires**

#### 3-41 Temps d’accél. rampe 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1,00 à 3600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la rampe d’accélération, c.-à-d. le temps qu’il faut pour passer de 0 tr/min à la vitesse du moteur synchrone nS. Choisir une rampe d’accélération qui empêche le courant de sortie de dépasser la limite de courant définie au paramètre 4-18 Limite courant au cours de la rampe. Valeur 0,00 = 0,01 s en mode vitesse. Augmenter la rampe de décélération au paramètre 3-42 Temps décél. rampe 1.

<span id="page-135"></span>

#### 3-42 Temps décél. rampe 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1,00 à 3600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le temps de décélération, c.-à-d. le temps de décélération qu’il faut pour passer de la vitesse du moteur synchrone ns à 0 tr/min. Sélectionner une rampe de décélération telle que le mode régénérateur du moteur n’occasionne pas de surtension dans l’onduleur et que le courant généré ne dépasse pas la limite de courant définie au paramètre 4-18 Limite courant . Valeur 0,00 = 0,01 s en mode

vitesse. Voir la rampe d’accélération au paramètre 3-41 Temps d’accél. rampe 1.

## 6.5.4 3-5* Rampe 2

3-51 Temps d’accél. rampe 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1,00 à 3600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la rampe d’accélération, c.-à-d. le temps d’accélération qu’il faut pour passer de 0 tr/min à la vitesse nominale du moteur ns. Sélectionner une rampe d’accélération telle que le courant de sortie ne dépasse pas la limite de courant définie au paramètre 4-18 Limite courant au cours de la rampe. Valeur 0,00 = 0,01 s en mode vitesse. Voir la rampe de décélération au paramètre 3-52 Temps décél. rampe 2.

#### 3-52 Temps décél. rampe 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1,00 à 3600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la rampe de décélération, c.-à-d. le temps de décélération qu’il faut pour passer de la vitesse nominale du moteur ns à 0 tr/min. Sélectionner une rampe de décélération de manière à ce que le mode régénérateur du moteur n’occasionne pas de surtension dans le variateur et que le courant généré ne dépasse pas la limite de courant définie dans le paramètre 4-18 Limite courant. Valeur 0,00 = 0,01 s en mode vitesse. Voir la rampe d’accélération dans le paramètre 3-51 Temps d’accél. rampe 2.

## 6.5.5 3-8* Autres rampes

3-80 Tps rampe Jog.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 3600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-136"></span>

Saisir le temps de la rampe de jogging, c.-à-d. le temps d’accélération/de décélération entre 0 tr/min et la fréquence nominale du moteur ns. S’assurer que le courant de sortie qui en résulte, nécessaire pour le temps de la rampe de jogging donné, ne dépasse pas la limite de courant définie au paramètre 4-18 Limite courant. Le temps de la rampe de jogging est déclenché par l’activation d’un signal dédié au niveau du LCP, d’une entrée digitale sélectionnée ou du port de la communication série. Lorsque l’état de jogging est désactivé, les temps de rampe normaux sont valides.

#### 3-81 Temps rampe arrêt rapide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 3600 s</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le temps de rampe de décélération à arrêt rapide, c.-à-d. le temps de décélération de la vitesse synchrone du moteur à 0 tr/min. S’assurer qu’aucune surtension consécutive ne se produit dans l’onduleur suite au fonctionnement en mode régénérateur du moteur nécessaire pour réaliser le temps de rampe de décélération donné. S’assurer également que le courant généré nécessaire pour effectuer la rampe de décélération donnée ne dépasse pas la limite de courant (définie au paramètre 4-18 Limite courant). L’arrêt rapide est activé à l’aide d’un signal sur une entrée digitale sélectionnée ou via le port de communication série.

![](../_img/p0136-05.png){width=682px}

**Illustration 45: Temps rampe arrêt rapide**

#### 3-82 Tps rampe accél. démar.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,01 à 3600 s</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le temps de rampe d’accélération est le temps nécessaire pour passer de 0 tr/min à la vitesse nominale du moteur réglée au paramètre 3-82 Tps rampe accél. démar. quand [0] Couple compresseur est actif au paramètre 1-03 Caract.couple.

## 6.5.6 3-9* Potentiomètre dig.

Le potentiomètre digital permet d’augmenter ou de diminuer la référence réelle en ajustant la programmation des entrées digitales à l’aide des fonctions Augmenter, Diminuer ou Effacer. Pour activer cette fonction, au moins une entrée digitale doit être programmée comme Augmenter ou Diminuer.

<span id="page-137"></span>

![](../_img/p0137-01.png){width=682px}

*Illustration 46: Augmenter la référence réelle*

*Illustration 47: Augmenter/diminuer la référence réelle*

#### 3-90 Dimension de pas

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,1 %</td><td>Type de paramètre :</td><td>Plage, 0,01 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la taille d’incrément nécessaire pour augmenter/diminuer, sous forme de % de la vitesse de moteur synchrone ns. Si la fonction augmenter/diminuer est activée, la référence résultante augmente/diminue selon la quantité définie dans ce paramètre.

#### 3-91 Temps de rampe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1 s</td><td>Type de paramètre :</td><td>Plage, 0 à 3600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le temps de rampe, c.-à-d. le temps qu’il faut pour régler la référence de 0 % à 100 % de la fonction de potentiomètre digital spécifiée (Augmenter, Diminuer ou Effacer). Si la fonction augmenter/diminuer est activée pendant un retard de rampe plus long que le retard spécifié au paramètre 3-95 Retard de rampe, la référence réelle accélère/décélère selon ce temps de rampe. Le temps de rampe est défini comme le temps qu’il faut pour régler la référence grâce à la dimension de pas spécifiée au paramètre 3-90 Dimension de pas.

#### 3-92 Restauration de puissance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-138"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Réinitialise la référence du potentiomètre à 0 % après la mise sous tension.</td></tr>
<tr><td>[1]</td><td>Actif</td><td>Restaure la référence du potentiomètre la plus récente lors de la mise sous tension.</td></tr>
</table>
</div>

#### 3-93 Limite maximale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, -200 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définir la valeur maximale autorisée pour la référence résultante. Cela est recommandé si le potentiomètre digital est destiné à ajuster précisément la référence résultante.

#### 3-94 Limite minimale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, -200 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définir la valeur minimale autorisée pour la référence résultante. Cela est recommandé si le potentiomètre digital est destiné à ajuster précisément la référence résultante.

#### 3-95 Retard de rampe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,000 à 0,000</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>TimeD</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le retard requis à partir de l’activation de la fonction du potentiomètre digital jusqu’à ce que le variateur commence à accélérer jusqu’à la référence. Avec un retard de 0 ms, la référence commence à monter dès que Augmenter/Diminuer est activé. Voir également le paramètre 3-91 Temps de rampe.
