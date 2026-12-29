# 6.2 Réseau (indice de menu 1)

## 6.2.1 Vue d’ensemble du réseau

Ce groupe de paramètres contient les paramètres de configuration et de surveillance de la source d’énergie du système du variateur. Généralement, la source d’énergie est le réseau. Le menu permet également à l’utilisateur de configurer les réglages de protection du réseau et de visualiser l’état du réseau.

## 6.2.2 État du réseau (indice de menu 1.1)

#### P 1.1.1 Fréquence du réseau

Indique la fréquence actuelle du réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9041</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.2 Tension réseau (RMS)

Indique la tension réseau moyenne (RMS).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
</table>
</div>

<span id="page-85"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>9040</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.3 Tension réseau L1-L2 (RMS)

Indique la tension réseau L1-L2 (RMS).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9048</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.4 Tension réseau L2-L3 (RMS)

Indique la tension réseau L2-L3 (RMS).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9049</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.5 Tension réseau L3-L1 (RMS)

Indique la tension réseau L3-L1 (RMS).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9050</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.6 Déséquilibre de la tension réseau

Indique le déséquilibre de la tension du réseau en %. Une valeur supérieure à 3 % peut indiquer des problèmes de réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9047</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.7 Distorsion harmonique totale (THDv)

Indique la distorsion harmonique totale de la tension du réseau (THDv) en %.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9046</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.8 Courant réseau

Indique le courant au point de couplage commun.

<span id="page-86"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9060</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.9 % courant réseau

Indique le courant au point de couplage commun en % du courant nominal du réseau. Le courant nominal du réseau est défini dans les réglages du réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9061</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.10 % courant actif réseau

Indique le courant actif en % du courant nominal réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9062</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.11 % courant actif réseau

Indique le courant réactif en % du courant nominal du réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9063</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.12 Puissance active réseau

Indique la puissance active au point de raccordement au réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9064</td><td><strong>Unité :</strong></td><td>kW</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.13 % puissance active réseau

Indique la puissance active du réseau en % de la puissance nominale du réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9065</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

<span id="page-87"></span>

#### P 1.1.14 Puissance réactive du réseau

Indique la puissance réactive du réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9051</td><td><strong>Unité :</strong></td><td>kVA</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.15 % puissance réactive réseau

Indique la puissance réactive du réseau en % de la puissance nominale du réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9052</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.16 Facteur de puissance du réseau

Indique le facteur de puissance du réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1 à 1)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9053</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.25 Courant réseau de phase 1 (RMS)

Indique le courant réseau (RMS) de la phase 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9066</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.26 Courant réseau de phase 2 (RMS)

Indique le courant réseau (RMS) de la phase 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9067</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.27 Courant réseau de phase 3 (RMS)

Indique le courant réseau (RMS) de la phase 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9068</td><td><strong>Unité :</strong></td><td>A</td></tr>
</table>
</div>

![](../_img/p0087-17.png){width=701px}

<span id="page-88"></span>

##### Description des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 1.1.28 Harmoniques de courant totales (THC)

Indique les harmoniques de courant totales (THC) du courant de réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9069</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

## 6.2.3 Réglages du réseau (indice de menu 1.2)

#### P 1.2.1 Type de réseau

Sélectionner le type de réseau du système d’alimentation. S’il est réglé sur « Comme type de réseau », la sélection affecte le réglage de « 1.2.2 Filtre RFI » et de « 2.2.1.7 Mode filtre bus CC HF ».

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (TN)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2942</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>TN</td><td>Variateur connecté à un réseau TN.</td></tr>
<tr><td>1</td><td>TT</td><td>Variateur connecté à un réseau TT.</td></tr>
<tr><td>2</td><td>IT</td><td>Variateur connecté à un réseau IT.</td></tr>
<tr><td>3</td><td>HRG</td><td>Variateur connecté à un réseau haute résistance (HRG).</td></tr>
<tr><td>4</td><td>Delta mis à la terre</td><td>Le variateur est connecté à un réseau delta mis à la terre.</td></tr>
</table>
</div>

#### P 1.2.2 Mode filtre RFI

Sélectionner le mode Filtre d’interférences de radiofréquence (RFI).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>\*</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2943</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

<span id="page-89"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Filtre inactif</td><td>Le filtre est inactif.</td></tr>
<tr><td>1</td><td>Filtre actif</td><td>Le filtre est actif.</td></tr>
<tr><td>2</td><td>Le filtre correspond à la sélection du type de réseau</td><td>Le filtre est configuré en fonction du type de réseau sélectionné.</td></tr>
</table>
</div>

## 6.2.4 Protection du réseau (indice de menu 1.3)

#### P 1.3.1 Réponse fréquence non valide

Sélectionner la réponse en cas de détection d’une fréquence du réseau non valide.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Défaut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2337</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Défaut</td><td>Le variateur émet un défaut et s’arrête.</td></tr>
<tr><td>2</td><td>Déclassement auto</td><td>Le variateur continue de fonctionner avec des performances déclassées.</td></tr>
</table>
</div>

#### P 1.3.2 Réponse absence de phase réseau

Sélectionner la réponse en cas de détection d’absence d’une phase réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Défaut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2338</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Défaut</td><td>Le variateur émet un défaut et s’arrête.</td></tr>
<tr><td>2</td><td>Déclassement auto</td><td>Le variateur continue de fonctionner avec des performances déclassées.</td></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
</table>
</div>

#### P 1.3.3 Protection contre la sous-tension

Active la protection contre les sous-tensions. Le variateur disjoncte lorsque la tension réseau est inférieure de 20 % au niveau de la classe de tension sélectionnée. La classe de tension est définie par le paramètre « 2.2.1.1 Classe de tension de l’unité ».

**Valeur par défaut :** 1 (Activé) **Type de paramètre :** Sélection

<span id="page-90"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>2344</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0090-03.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

#### P 1.3.9 Réponse au déséquilibre de la tension réseau

Sélectionner le mode de protection contre un déséquilibre du réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Défaut ou avertissement)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9056</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Off</td><td>Désactive la protection.</td></tr>
<tr><td>1</td><td>Défaut ou avertissement</td><td>Émet un avertissement ou un défaut en cas de détection d’un déséquilibre de la tension réseau.</td></tr>
<tr><td>2</td><td>Déclassement auto</td><td>Le variateur continue de fonctionner avec des performances déclassées.</td></tr>
</table>
</div>

#### P 1.3.10 Réponse au pic du réseau

Sélectionner la réponse en cas de surveillance de pics de tension réseau. La réponse protège le variateur en cas de pics importants.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Avertissement)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2342</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
</table>
</div>

<span id="page-91"></span>
