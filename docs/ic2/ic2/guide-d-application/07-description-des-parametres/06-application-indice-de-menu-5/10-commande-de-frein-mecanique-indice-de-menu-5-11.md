# 7.6.10 Commande de frein mécanique (indice de menu 5.11)

### P 5.11.1 Vit. fermeture frein

Utiliser ce paramètre pour régler la fréquence du moteur à l’activation du frein mécanique, en présence d’une condition d’arrêt.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-400,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>222</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.11.2 Temporisation de fermeture frein

Utiliser ce paramètre pour saisir la temporisation du freinage en roue libre après la rampe de décélération. L’arbre est maintenu à vitesse nulle avec couple de maintien complet. S’assurer que le frein mécanique a verrouillé la charge avant le passage du moteur en mode roue libre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-5,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>223</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0175-17.png){width=720px}

<span id="page-176"></span>

#### P 5.11.3 Activation courant frein

Utiliser ce paramètre pour régler le courant du moteur de déclenchement du frein mécanique, en présence d’une condition de démarrage. La limite supérieure est spécifiée au P 2.1.5 Limite de courant de sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-100,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>220</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

Lorsque la sortie de commande de frein mécanique est sélectionnée alors qu’aucun frein mécanique n’est raccordé, la fonction ne marche pas à la valeur par défaut en raison du courant du moteur trop faible.

#### P 5.11.4 Frein méc. av. changement sens

Utiliser ce paramètre pour choisir si le frein mécanique doit être utilisé dans les changements de sens. Sélectionner [1] Actif si le frein mécanique doit être engagé lorsque l’arbre change de sens. La vitesse à laquelle le frein mécanique s’engage est sélectionnée au P 5.11.1 Vit. fermeture frein.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>239</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections du paramètre :

**Numéro de sélection Nom de la sélection** 0 Inactif 1 Actif 2 Actif avec retard du démarrage
