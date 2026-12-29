# 6 Comment programmer le Variateur de fréquence

- La fréquence de commutation du VLT<sup>®</sup> doit être réglée sur la valeur spécifiée pour le filtre concerné. Merci de consulter le Guide de programmation du VLT<sup>®</sup> pour connaître les valeurs des paramètres correspondants.

- Lorsqu'un filtre de sortie est installé, seule une adaptation automatique au moteur (AMA) réduite peut être effectuée.

**REMARQUE!**

À l'inverse des filtres sinus, les filtres du/dt peuvent être utilisés à une fréquence de commutation inférieure à la fréquence de commutation nominale, mais une fréquence de commutation plus élevée entraîne une surchauffe du filtre et doit donc être évitée.

**REMARQUE!**

Des filtres sinus peuvent être utilisés à des fréquences de commutation plus élevées que la fréquence nominale, mais ils ne doivent jamais être utilisés à des fréquences de commutation inférieures de moins de 20 % à la fréquence de commutation nominale.

### 6.1.1 Réglage des paramètres pour l'exploitation avec un filtre sinus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>N° de paramètre</td><td>Nom</td><td>Réglage conseillé</td></tr>
<tr><td>14-00</td><td>Type modulation</td><td>Pour les filtres sinus, choisir SFAVM</td></tr>
<tr><td>14-01</td><td>Fréquence de commutation</td><td>Sélectionner la valeur du filtre concerné</td></tr>
<tr><td>14-55</td><td>Filtre de sortie</td><td>Sélectionner Filtre de sortie sinus fixe</td></tr>
<tr><td>14-56</td><td>Capacité filtre de sortie</td><td>Définir la capacitance<sup>1</sup></td></tr>
<tr><td>14-57</td><td>Inductance filtre de sortie</td><td>Définir l'inductance<sup>1</sup></td></tr>
</table>
</div>

1) Pour principe de fonctionnement FLUX uniquement. Ces valeurs sont disponibles dans les sections 4.2 Données électriques – Filtres dU/dt et

4.3 Données électriques - Filtres sinus.

<span id="page-45"></span>

<span id="page-46"></span>

### U

Upointe ....................................................................................................... 7

<span id="page-47"></span>

![](_img/p0047-01.png){width=209px}

www.danfoss.com/drives

MG90N504

*MG90N504*
