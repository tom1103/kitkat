# 2 Installation

## 2.1 Installation de la carte d'extension

#### Procédure

**1.** Enfoncer un petit tournevis plat dans l'emplacement au centre du couvercle de port d'extension et retirer le couvercle du démarreur progressif.

**2.** Aligner la carte sur le port d'extension.

**3.** Pousser doucement la carte le long des rails de guidage jusqu'à ce qu'elle s'enclenche dans le démarreur progressif.

#### Exemple:

![](_img/p0005-10.png){width=328px}

**Illustration 1: Installation des cartes d'extension**

## 2.2 Connexion au réseau

#### Prerequisites:

La carte d'extension doit être installée dans le démarreur progressif.

#### Procédure

**1.** Restaurer la puissance de commande.

**2.** Brancher le câblage sur site via la fiche DB9.

#### Exemple:

**Tableau 1: Connecteur DB9**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N<sup>o</sup> de broche</strong></th><th><strong>Attribution</strong></th></tr>
<tr><td>1</td><td>Blindage</td></tr>
<tr><td>2</td><td>Négative 24 V DC (en option)</td></tr>
</table>
</div>

<span id="page-6"></span>

![](_img/p0006-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N<sup>o</sup> de broche</strong></th><th><strong>Attribution</strong></th></tr>
<tr><td>3</td><td>RxD/TxD-P</td></tr>
<tr><td>4</td><td>Inutilisée</td></tr>
<tr><td>5</td><td>DGND</td></tr>
<tr><td>6</td><td>VP (extrémité de bus esclave uniquement)</td></tr>
<tr><td>7</td><td>Positive 24 V DC (en option)</td></tr>
<tr><td>8</td><td>RxD/TxD/-N</td></tr>
<tr><td>9</td><td>DGND</td></tr>
</table>
</div>

## 2.3 Voyants indicateurs

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Éteint</strong></th><th><strong>Allumé</strong></th></tr>
<tr><td>Alimentation (rouge)</td><td>Le dispositif n'est pas sous tension.</td><td>Le dispositif est sous tension et prêt à aller en ligne.</td></tr>
<tr><td>Réseau (vert)</td><td>Aucune connexion, hors ligne ou échec d'échange de données.</td><td>Le dispositif est en ligne et en état d'échanger des données.</td></tr>
</table>
</div>

**REMARQUE**

Si la communication est inactive, le démarreur progressif peut s'arrêter dans _Network Communications (Communications réseau)_ . Si le _paramètre 6-13 Network Communications (Communications réseau)_ est réglé sur _Soft Trip and Log (Arrêt progressif et enregistrement)_ ou _Trip Starter (Déclenchement démarreur)_ , le démarreur progressif nécessite un reset.

**REMARQUE**

En cas d'échec de communication entre le dispositif et le réseau, le voyant Bus Status (État de bus) s'éteint. Une fois la communication rétablie, le voyant Bus Status (État de bus) s'allume de nouveau.

<span id="page-7"></span>

![](_img/p0007-02.png){width=68px}
