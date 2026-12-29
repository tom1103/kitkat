# 7.6.8 Marche par à-coups (indice de menu 5.9)

### P 5.9.1 Tps rampe Jog.

Utiliser ce paramètre pour saisir le temps de la rampe de jogging, c.-à-d. le temps de décélération/accélération entre 0 Hz et la fréquence nominale du moteur P 4.2.2.4 Fréquence nominale. S’assurer que le courant de sortie qui en résulte, nécessaire pour le temps de la rampe de jogging donné, ne dépasse pas la limite de courant définie au P 2.7.1 Limite de courant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01-3600,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>380</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0173-11.png){width=682px}

**Illustration 79: Tps rampe Jog.**

<span id="page-174"></span>

### P 5.9.2 Référence Jog

Utiliser ce paramètre pour définir la vitesse de jogging. La vitesse de jogging est la fréquence de sortie fixe à laquelle le variateur de fréquence tourne lorsque la fonction Jogging est activée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-500,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>311</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
