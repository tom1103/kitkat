# 10.19 Groupe de paramètres 40- Défaut de terre

## R E M A R Q U E

La protection contre les défauts de terre est disponible uniquement si une carte d’extension compatible est installée.

**Tableau 210: 40-1 – Niveau défaut de terre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*0 A</td><td>0-50 A</td><td>Définit le point de déclenchement de la protection contre les défauts de terre. Un réglage de 0 désactive cette protection.</td></tr>
</table>
</div>

|**Tableau 211: 40-2 –**||**Temporisation défaut de terre**|
|---|---|---|
|**Plage**||**Fonction**|
|*1 s|00:00–|Ralentit la réponse du démarreur progressif à la variation des défauts de terre, en évitant les déclenchements|
||01:30|dus à des fluctuations passagères. Si le démarreur progressif détecte des courants à la terre supérieurs à|
||mm:ss|50 A, il ignore le réglage de la temporisation et s’arrête dans un délai de 1 s.|

<span id="page-121"></span>

![](../_img/p0121-02.png){width=68px}

## Paramètres programmables

**Tableau 212: 40-3 – Décl. déf. terre actif**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Détermine à quel moment un déclenchement de défaut de terre peut survenir.</td></tr>
<tr><td></td><td>Toujours actif</td><td>Un déclenchement peut se produire à tout moment lorsque le démarreur progressif est sous ten-sion.</td></tr>
<tr><td>*</td><td>En fonctionnement seulement.</td><td>Un déclenchement peut survenir alors que le démarreur progressif est en marche, s’arrête ou dé-marre.</td></tr>
<tr><td></td><td>En régime établi</td><td>Un déclenchement peut uniquement se produire lorsque le démarreur progressif est en marche.</td></tr>
</table>
</div>

**Tableau 213: 40-4 – Action défaut de terre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 214: 40-5 – Rapport TC défaut de terre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Le régler pour qu’il corresponde au rapport du TC de mesure du courant à la terre.</td></tr>
<tr><td>*</td><td>1000:1</td><td></td></tr>
<tr><td></td><td>2000:1</td><td></td></tr>
</table>
</div>

<span id="page-122"></span>

![](../_img/p0122-03.png){width=68px}
