# 6.3 Conversion de puissance et bus CC (indice de menu 2)

## 6.3.1 Vue d’ensemble de la conversion de puissance et du bus CC

Ce groupe de paramètres contient les paramètres de configuration, de surveillance et de commande de la conversion de puissance du variateur. Le groupe permet à l’utilisateur de configurer les réglages de protection du module de puissance et les réglages du redresseur, du bus CC et de l’onduleur.

## 6.3.2 État conversion de puissance et bus CC (indice de menu 2.1)

#### P 2.1.1 Tension nominale de l’unité

Indique le réglage de la tension nominale résultant du réglage du paramètre « 2.2.1.1 Classe de tension de l’unité ».

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>400</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2830</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.2 Courant nominal de l’unité

Affiche le courant nominal de l’unité.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>23</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2831</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.3 Tension bus CC

Affiche la tension réelle du bus CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9044</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.7 Puissance du bus CC

Affiche la puissance réelle du bus CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5117</td><td><strong>Unité :</strong></td><td>kW</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.10 Courant RMS de la phase U

Indique le courant RMS de la phase U.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9020</td><td><strong>Unité :</strong></td><td>A</td></tr>
</table>
</div>

![](../_img/p0091-20.png){width=701px}

<span id="page-92"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.11 Courant RMS de la phase V

Indique le courant RMS de la phase V.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9021</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.12 Courant RMS de la phase W

Indique le courant RMS de la phase W.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9022</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.14 Limite actuelle relative de courant de sortie

Indique la limite actuelle du courant de sortie par rapport au courant nominal du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2700</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.15 Température du radiateur

Indique la température du radiateur du module de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-50 à 200)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2950</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.16 Vitesse du ventilateur principal

Indique la vitesse du ventilateur de refroidissement principal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 32767)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2931</td><td><strong>Unité :</strong></td><td>tr/min</td></tr>
<tr><td><strong>Type de données :</strong></td><td>INT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.17 Vitesse du ventilateur interne

Indique la vitesse du ventilateur de refroidissement interne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 32767)</td></tr>
</table>
</div>

<span id="page-93"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>2926</td><td><strong>Unité :</strong></td><td>tr/min</td></tr>
<tr><td><strong>Type de données :</strong></td><td>INT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.18 Capacité de puissance

Indique la capacité de puissance du variateur en pourcentage. La valeur est dérivée du nombre de modules de puissance actifs par rapport au nombre de modules de puissance nominaux du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2836</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 2.1.19 Sortie température du radiateur

Sélectionner la sortie indiquant si la température du radiateur se trouve dans la plage définie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2312</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.1.20 Sortie de tension du bus CC du variateur

Sélectionner la sortie indiquant si la tension du bus CC est dans la plage définie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2311</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.3.3 Réglages du module de puissance (indice de menu 2.2)

### 6.3.3.1 Réglages généraux (indice de menu 2.2.1)

#### P 2.2.1.1 Classe de tension de l’unité

Sélectionner la classe de tension de l’unité pour optimiser les performances du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>\*</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2832</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

<span id="page-94"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Plage de tension faible</td><td>Classe 1 – Plage de tension faible.</td></tr>
<tr><td>2</td><td>Plage de tension moyenne</td><td>Classe 2 – Plage de tension moyenne.</td></tr>
<tr><td>3</td><td>Plage de haute tension</td><td>Classe 3 – Plage de haute tension.</td></tr>
</table>
</div>

#### P 2.2.1.2 Mode de surcharge

Sélectionner le mode de surcharge.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>\*</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2833</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Automatique</td><td>Combinaison de surcharge élevée et faible. Le variateur démarre en cas de surcharge élevée, mais passe en surcharge faible pendant un certain temps à une charge trop élevée.</td></tr>
<tr><td>1</td><td>Surcharge faible (LO)</td><td>Fonctionnement en surcharge faible (LO). Fournit un courant de surcharge pouvant atteindre 110 %.</td></tr>
<tr><td>2</td><td>Surcharge élevée (HO1)</td><td>Fonctionnement en surcharge élevée (HO1). Fournit un courant de surcharge plus élevé jusqu’à 160 % pour l’accélération.</td></tr>
<tr><td>3</td><td>Surcharge élevée, augmentation de l'usage (HO2)</td><td>Fonctionnement en surcharge élevée, usage intensif (HO2). Fournit un courant de surcharge plus élevé avec des temps de cycle plus courts.</td></tr>
</table>
</div>

#### P 2.2.1.3 Limite du courant de sortie

Configurer la limite du courant de sortie par rapport au courant nominal du moteur indiqué sur la plaque signalétique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>150</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 999)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1325</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.2.1.5 Mode d’alimentation

Sélectionner le mode d’alimentation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (CA)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1328</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

<span id="page-95"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>CA</td><td>Le variateur est alimenté par le réseau CA.</td></tr>
<tr><td>1</td><td>CC</td><td>Le variateur est alimenté par les bornes CC.</td></tr>
</table>
</div>

#### P 2.2.1.6 Masque d’activation du module de puissance

Sélectionner les modules de puissance mis en service à activer. La valeur est donnée par bit pour chaque unité. Le bit 0 correspond au premier port de la carte Star et le bit 15 au 16e port, etc.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>65535</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2835</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>WORD</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

#### P 2.2.1.7 Mode filtre bus CC HF

Sélectionner le mode du filtre haute fréquence dans le bus CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>\*</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2944</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Filtre inactif</td><td>Le filtre est inactif.</td></tr>
<tr><td>1</td><td>Filtre actif</td><td>Le filtre est actif.</td></tr>
<tr><td>2</td><td>Le filtre correspond à la sélection du type de réseau</td><td>Le filtre est configuré en fonction du type de réseau sélectionné.</td></tr>
</table>
</div>

#### P 2.2.1.8 Limite de puissance mode moteur

Configurer la limite de puissance du moteur en % de la puissance nominale du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>300</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1814</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.2.1.9 Limite de puissance mode générateur

Configurer la limite de puissance en mode générateur en % de la puissance nominale du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>300</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1815</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.2.1.12 Entrée de la mise à l'échelle de la limite de courant

<span id="page-96"></span>

Sélectionner l’entrée pour la mise à l’échelle de la limite de courant de sortie entre 0 % et 100 % de la limite de courant définie. Désactivé équivaut à 100 %.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1322</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.2.1.13 Réponse limite de courant de sortie

Sélectionner la réponse au fonctionnement à la limite de courant une fois le retard défini.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Pas de réponse)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2359</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>L’événement est ignoré.</td></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

#### P 2.2.1.14 Temporisation limite de courant de sortie

Configurer la temporisation avant déclenchement de la réponse sélectionnée une fois que le variateur a atteint la limite de courant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 65000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2360</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.2.1.15 Réponse limite de puissance mode moteur

Sélectionner la réponse au fonctionnement à la limite de puissance après le retard défini.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Pas de réponse)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2366</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>L’événement est ignoré.</td></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

![](../_img/p0096-17.png){width=702px}

<span id="page-97"></span>

#### P 2.2.1.16 Temporisation limite de puissance mode moteur

Configurer la temporisation avant déclenchement de la réponse sélectionnée une fois que le variateur a atteint la limite de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 65000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2364</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.2.1.17 Réponse limite de puissance mode générateur

Sélectionner la réponse au fonctionnement à la limite de puissance après le retard défini.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Pas de réponse)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2367</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>L’événement est ignoré.</td></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

#### P 2.2.1.18 Temporisation limite de puissance mode générateur

Configurer la temporisation avant déclenchement de la réponse sélectionnée une fois que le variateur a atteint la limite de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 65000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2365</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### 6.3.3.2 Contrôle du ventilateur de refroidissement (indice de menu 2.2.2)

#### P 2.2.2.1 Vit. min. ventilateur principal

Configurer la vitesse min. du ventilateur de refroidissement principal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2932</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.2.2.2 Vitesse min. ventilateur interne

Configurer la vitesse minimale du ventilateur de refroidissement interne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2928</td><td><strong>Unité :</strong></td><td>%</td></tr>
</table>
</div>

![](../_img/p0097-20.png){width=701px}

<span id="page-98"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.2.2.3 Réponse défaillance ventilateur principal

Sélectionner la réponse du variateur en cas de défaillance du ventilateur principal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Avertissement)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2939</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

#### P 2.2.2.4 Réponse défaillance du ventilateur interne

Sélectionner la réponse du variateur en cas de défaillance du ventilateur interne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Avertissement)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2940</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

#### P 2.2.2.5 Mode d’exploitation du ventilateur principal

Sélectionner le mode d’exploitation du ventilateur principal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Fonctionnement standard)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2949</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0098-16.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Fonctionnement standard</td><td></td></tr>
<tr><td>1</td><td>Acoustique réduite</td><td></td></tr>
<tr><td>2</td><td>Fonctionnement du refroidisseur</td><td></td></tr>
</table>
</div>

![](../_img/p0098-19.png){width=702px}

<span id="page-99"></span>

## 6.3.4 Protection (indice de menu 2.3)

### 6.3.4.1 Réglages (indice de menu 2.3.1)

#### P 2.3.1.1 Réessayer après un défaut

Active la fonctionnalité de réessai (sous-tension) après un défaut.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2927</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0099-07.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

#### P 2.3.1.2 Mode de déclassement intelligent

Sélectionner le niveau de déclassement en cas de dépassement des limites opérationnelles nominales du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Déclassement maximal)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2345</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0099-13.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Déclassement maximal</td><td>Le variateur se déclasse autant que possible.</td></tr>
<tr><td>1</td><td>Déclassement minimal</td><td>Le variateur se déclasse le moins possible.</td></tr>
</table>
</div>

#### P 2.3.1.3 Réponse ondulation de tension du bus CC

Sélectionner le mode de protection contre les ondulations de tension du bus CC trop élevées.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Défaut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2929</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la protection.</td></tr>
<tr><td>1</td><td>Défaut</td><td>Le variateur émet un défaut s’il détecte une ondulation excessive de la tension du bus CC.</td></tr>
</table>
</div>

![](../_img/p0099-21.png){width=702px}

<span id="page-100"></span>

#### P 2.3.1.4 Réponse en cas de déséquilibre du bus CC

Sélectionner une réponse en cas de déséquilibre de tension sur les condensateurs du bus CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 (Défaut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2346</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

#### P 2.3.1.5 Réponse surcharge thermique du redresseur

Sélectionner le mode de protection contre la surcharge thermique du redresseur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Défaut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2340</td><td><strong>Unité :</strong></td><td>–</td></tr>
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

#### P 2.3.1.6 Réponse surcharge thermique de l’onduleur

Sélectionner le mode de protection contre la surcharge thermique de l’onduleur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Défaut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2341</td><td><strong>Unité :</strong></td><td>–</td></tr>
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

#### P 2.3.1.7 Réponse défaut de terre 0

<span id="page-101"></span>

Sélectionner une réponse en cas de défaut de terre de haute impédance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2347</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>L’événement est ignoré.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
</table>
</div>

### P 2.3.1.8 Contrôleur à perte constante

Active le contrôleur à perte constante. Cette fonction permet de maintenir une température constante sur le variateur dans des conditions de charge faible.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2355</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0101-09.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### 6.3.4.2 Protection contre la surtension (indice de menu 2.3.2)

### P 2.3.2.1 Contrôle de la surtension

Active le contrôleur de surtension du bus CC. Il est recommandé de désactiver le contrôleur de surtension si le frein est actionné ou si l’unité est alimentée par un courant continu régulé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1802</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0101-16.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### P 2.3.2.2 Contrôle de surtension Kp

<span id="page-102"></span>

#### Description des paramètres

Configurer la mise à l’échelle du gain proportionnel du contrôle de surtension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1803</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 2.3.2.3 Contrôle de surtension Ti

Configurer la mise à l’échelle du temps d’intégration du contrôle de surtension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1804</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 2.3.2.4 Contrôle de surtension Td

Configurer la mise à l’échelle du temps de dérivation du contrôle de surtension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1805</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 2.3.2.5 Limite supérieure de contrôle de surtension

Configurer la limite supérieure pour le contrôle de surtension. Toutefois, la tension peut être limitée en interne par le variateur en raison du matériel disponible, de la température et du temps.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>796.5</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1816</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### 6.3.4.3 Perte de puissance (indice de menu 2.3.3)

### P 2.3.3.3 Réponse perte de puissance

Sélectionner la réponse en cas de tension d’alimentation insuffisante.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Contrôle de sous-tension)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1818</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

<span id="page-103"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>La fonction est désactivée.</td></tr>
<tr><td>1</td><td>Contrôle de sous-tension</td><td>Le variateur utilise l’énergie cinétique dans le système pour maintenir le fonctionnement aussi longtemps que possible.</td></tr>
<tr><td>2</td><td>Rampe de décélération contrôlée</td><td>Le variateur utilise l’énergie cinétique du système pour effectuer une décélération contrôlée.</td></tr>
<tr><td>3</td><td>Roue libre</td><td>Le variateur met le moteur en roue libre.</td></tr>
</table>
</div>

### P 2.3.3.4 Réponse récupération de puissance

Sélectionner l’action à effectuer lorsque la tension d’alimentation revient après une perte de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Rampe jusqu’à référence)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1819</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Rampe jusqu’à référence</td><td>Le variateur accélère jusqu’à atteindre la référence.</td></tr>
<tr><td>1</td><td>Rampe rapide vers la référence</td><td>Le variateur fonctionne aussi vite que possible pour atteindre la référence.</td></tr>
<tr><td>2</td><td>Décélération jusqu’à zéro</td><td>Le variateur décélère et passe en roue libre.</td></tr>
</table>
</div>

### P 2.3.3.5 Contrôle de sous-tension Kp

Configurer la mise à l’échelle du gain proportionnel du contrôle de sous-tension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.001 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1806</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 2.3.3.6 Contrôle de sous-tension Ti

Configurer la mise à l’échelle du temps d’intégration du contrôle de sous-tension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1807</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 2.3.3.7 Contrôle de sous-tension Td

Configurer la mise à l’échelle du temps de dérivation de la commande de sous-tension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
</table>
</div>

<span id="page-104"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>1808</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 2.3.3.8 Niveau d’activation du contrôle de sous-tension

Configurer le niveau d’activation du contrôle de sous-tension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1817</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 2.3.3.12 Temps de décélération lors d'une perte de puissance

Configurer le temps de décélération de la vitesse nominale à 0 en mode perte de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.02 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1139</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.3.5 Modulation (indice de menu 2.4)

### P 2.4.1 Fréquence de commutation max.

Configurer la fréquence de commutation maximale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>16.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2924</td><td><strong>Unité :</strong></td><td>kHz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 2.4.2 Fréquence de commutation min.

Configurer la fréquence de commutation minimale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2925</td><td><strong>Unité :</strong></td><td>kHz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 2.4.3 Fréquence de commutation

Configurer la fréquence de commutation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2920</td><td><strong>Unité :</strong></td><td>kHz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-105"></span>

### P 2.4.4 Forçage fréquence de commutation

Configurer la fréquence de commutation souhaitée. Cette valeur permet d’activer une fréquence de commutation constante. Si elle est réglée sur 0,0, la fréquence de commutation constante est désactivée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2921</td><td><strong>Unité :</strong></td><td>kHz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

### P 2.4.6 Surmodulation

Permet à l’indice de modulation de dépasser 1.0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5094</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0105-08.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>
