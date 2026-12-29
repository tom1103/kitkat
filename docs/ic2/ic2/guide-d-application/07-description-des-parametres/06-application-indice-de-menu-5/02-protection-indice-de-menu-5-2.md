# 7.6.2 Protection (indice de menu 5.2)

### P 5.2.1 Avertis. référence haute

Utiliser ce paramètre pour définir la limite supérieure pour la plage de référence. Lorsque la référence réelle dépasse cette limite, le bit d’avertissement 19 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque cette limite est atteinte.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4999,000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>455</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.2 Avertis. référence basse

Utiliser ce paramètre pour définir la limite inférieure pour la plage de référence. Lorsque la référence réelle dépasse cette limite, le bit d’avertissement 20 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque cette limite est atteinte.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-4999,000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>454</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.3 Avertis. retour haut

Utiliser ce paramètre pour définir la limite supérieure pour la plage de retour. Lorsque le signal de retour dépasse cette limite, le bit d’avertissement 5 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque cette limite est atteinte.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4999,000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>457</td><td><strong>Unité :</strong></td><td>ProcessCtrlUnit</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.4 Avertis. retour bas

Utiliser ce paramètre pour définir la limite basse pour la plage de retour. Lorsque le signal de retour dépasse cette limite, le bit d’avertissement 6 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque cette limite est atteinte.

<span id="page-145"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-4999,000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>456</td><td><strong>Unité :</strong></td><td>ProcessCtrlUnit</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.9 Fonction charge perdue

Sélectionner une action en cas de détection d’une charge perdue.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2260</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>La fonction n’est pas active.</td></tr>
<tr><td>1</td><td>Avertissement</td><td>Le variateur de fréquence continue de fonctionner mais il active un avertissement. Une sortie digitale du variateur de fréquence ou un bus de communication série transmet un avertissement à un autre équipement.</td></tr>
<tr><td>2</td><td>Alarme</td><td>Le variateur de fréquence cesse de fonctionner et active un défaut. Une sortie digitale du variateur de fréquence ou un bus de communication série transmet un défaut à un autre équipement.</td></tr>
</table>
</div>

### P 5.2.10 Niveau de couple de détection de charge perdue

Définir le niveau de couple minimal autorisé en pourcentage par rapport au couple nominal du moteur. La détection de charge perdue peut être activée en dessous de ce niveau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (5-100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2261</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.11 Temporisation de détection de charge perdue

Régler la durée minimale pendant laquelle le couple doit être inférieur à la limite de détection avant d’activer l’exception de charge perdue.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-600)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2262</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.16 Réponse chien de garde

Utiliser ce paramètre pour sélectionner la fonction de temporisation. Celle-ci s’active si le mot de contrôle n’est pas mis à jour dans le laps de temps spécifié au P 5.2.17 Temporisation chien de garde.

<span id="page-146"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>804</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td></tr>
<tr><td>1</td><td>Sortie gelée</td></tr>
<tr><td>2</td><td>Arrêt</td></tr>
<tr><td>3</td><td>Jogging</td></tr>
<tr><td>4</td><td>Vitesse max.</td></tr>
<tr><td>5</td><td>Arrêt et alarme</td></tr>
<tr><td>6</td><td>Arrêt rapide et alarme</td></tr>
<tr><td>7</td><td>Sélect.proc.1</td></tr>
<tr><td>8</td><td>Sélect.proc.2</td></tr>
<tr><td>26</td><td>Alarme</td></tr>
</table>
</div>

### P 5.2.17 Temporisation chien de garde

Utiliser ce paramètre pour saisir le temps maximal théorique séparant la réception de deux télégrammes consécutifs. Si ce temps est dépassé, cela indique que la communication série s’est arrêtée, et la fonction sélectionnée au P 5.2.16 Réponse chien de garde est alors exécutée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,5-6000,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>803</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
