# 10.12 Groupe de paramètres 8- Sorties relais

**Tableau 147: 8-1 – Fonction relais A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la fonction du relais A.<br>Le relais A est un relais inverseur.</td></tr>
<tr><td></td><td>Arrêt</td><td>Le relais A n’est pas utilisé.</td></tr>
<tr><td></td><td>Prêt</td><td>Le relais est fermé lorsque le démarreur progressif est réglé sur l’état Prêt.</td></tr>
<tr><td>*</td><td>Régime établi</td><td>La sortie Régime établi se ferme lorsque le démarrage progressif est terminé (lorsque le courant de démarrage tombe en dessous de 120 % du courant de pleine charge programmé du moteur). La sortie reste fermée jusqu’au début d’un arrêt (arrêt progressif ou arrêt en roue libre).</td></tr>
<tr><td></td><td>Avertissement</td><td>Le relais se ferme lorsque le démarreur progressif émet un avertissement.</td></tr>
<tr><td></td><td>Disjonction</td><td>Le relais se ferme lorsque le démarreur disjoncte.</td></tr>
<tr><td></td><td>Détect. courant fai-ble</td><td>Le relais se ferme lorsque la détection de courant faible s’active pendant que le moteur fonctionne (voir le paramètre 8-7 Détect. I faible).</td></tr>
<tr><td></td><td>Détect. courant fort</td><td>Le relais se ferme lorsque la détection de courant fort s’active pendant que le moteur fonctionne (voir le paramètre 8-8 Détect. I fort).</td></tr>
<tr><td></td><td>Détect. temp. mot.</td><td>Le relais se ferme lorsque la détection de température du moteur s’active (voir le paramètre 8-9 Détect. temp. mot.).</td></tr>
<tr><td></td><td>Relais « arrêt en cours »</td><td>Le relais se ferme lorsque le démarreur progressif reçoit un signal d’arrêt et reste fermé jusqu’à la fin du freinage progressif.</td></tr>
<tr><td></td><td>Contacteur Inver-seur</td><td>Le relais commande un contacteur externe, pour l’inversion.</td></tr>
<tr><td></td><td>Disjonction sécurité</td><td>Le relais se ferme lorsque l’alimentation de commande est appliquée. Le relais s’ouvre si le démarreur progressif s’arrête ou si l’alimentation de commande est perdue.</td></tr>
</table>
</div>

**Tableau 148: 8-2 – Tempo ON relais A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0 s</td><td>0:00-5:00 (minutes:secondes)</td><td>Règle la temporisation pour le changement de l’état du relais A.</td></tr>
</table>
</div>

**Tableau 149: 8-3 – Tempo OFF relais A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0 s</td><td>0:00-5:00 (minutes:secondes)</td><td>Règle la temporisation pour le changement de l’état du relais A.</td></tr>
</table>
</div>

**Tableau 150: 8-4 – Fonction relais B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la fonction du relais B (normalement ouvert).</td></tr>
</table>
</div>

<span id="page-109"></span>

![](../_img/p0109-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Voir le paramètre 8-1 Fonction relais A pour plus de détails.</td></tr>
<tr><td></td><td>Arrêt</td><td></td></tr>
<tr><td></td><td>Prêt</td><td></td></tr>
<tr><td>*</td><td>Régime établi</td><td></td></tr>
<tr><td></td><td>Avertissement</td><td></td></tr>
<tr><td></td><td>Disjonction</td><td></td></tr>
<tr><td></td><td>Détect. courant faible</td><td></td></tr>
<tr><td></td><td>Détect. courant fort</td><td></td></tr>
<tr><td></td><td>Détect. temp. mot.</td><td></td></tr>
<tr><td></td><td>Relais « arrêt en cours »</td><td></td></tr>
<tr><td></td><td>Contacteur Inverseur</td><td></td></tr>
<tr><td></td><td>Disjonction sécurité</td><td></td></tr>
</table>
</div>

**Tableau 151: 8-5 – Tempo ON relais B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0 s</td><td>0:00-5:00 (minutes:secondes)</td><td>Définit le délai pour la fermeture du relais B.</td></tr>
</table>
</div>

**Tableau 152: 8-6 – Tempo OFF relais B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0 s</td><td>0:00-5:00 (minutes:secondes)</td><td>Définit la temporisation pour la réouverture du relais B.</td></tr>
</table>
</div>

**Tableau 153: 8-7 – Détect. I faible**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*<br>50 %</td><td>1-100 % FLC</td><td>Le démarreur progressif dispose de détections de courant faible et fort pour fournir un avertissement antic-ipé en cas de fonctionnement anormal. Les détections de courant peuvent être configurées pour signaler un niveau de courant anormal en cours de fonctionnement, entre le niveau de fonctionnement normal et les niveaux de déclenchement pour sous-courant ou surcourant instantané. Ces détections peuvent signal-er la situation à un équipement externe via l’une des sorties programmables.<br>Elles s’effacent lorsque le courant revient dans la plage de fonctionnement normal correspondant à 10 % de la valeur de détection programmée.<br>Définir le niveau auquel la détection de courant faible fonctionne, sous la forme d’un pourcentage du cou-rant de pleine charge du moteur.</td></tr>
</table>
</div>

**Tableau 154: 8-8 – Détect. I fort**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*100%</td><td>50-600 % FLC</td><td>Définit le niveau auquel la détection de courant haut fonctionne, sous la forme d’un pourcentage du courant de pleine charge du moteur.</td></tr>
</table>
</div>

<span id="page-110"></span>

![](../_img/p0110-02.png){width=68px}

## Manuel d’utilisation

**Tableau 155: 8-9 – Détect. temp. mot.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 80%</td><td>0– 160%</td><td>Le démarreur progressif comporte un indicateur de température du moteur qui fournit un avertissement an-ticipé en cas de fonctionnement anormal. L’indicateur peut signaler que le moteur fonctionne au-dessus de sa température normale de service, mais en dessous de la limite de surcharge. Il peut indiquer la situation à un équipement externe via l’une des sorties programmables.<br>Régler le niveau auquel l’indicateur de température du moteur s’active sous la forme d’un pourcentage de la capacité thermique du moteur.</td></tr>
</table>
</div>

**Tableau 156: 8-10 – Tps contact. rés.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*400 ms</td><td>100–<br>2000 ms</td><td>Définit la temporisation entre le moment où le démarreur progressif commute la sortie du contacteur principal (bornes 13, 14) et celui où il lance les vérifications de prédémarrage (avant le démarrage) ou passe à l’état « Pas prêt » (après un arrêt). Régler en fonction des spécifications du contacteur principal utilisé.</td></tr>
</table>
</div>
