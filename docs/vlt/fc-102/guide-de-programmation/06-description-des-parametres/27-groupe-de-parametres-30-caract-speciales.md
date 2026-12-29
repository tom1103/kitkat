# 6.27 Groupe de paramètres 30- Caract.spéciales

## 6.27.1 30-2* Ajust. démarr. avancé

30-20 Couple dém. élevé

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0 à 60 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définir la durée d’application du courant de couple de démarrage élevé accru défini au paramètre 30-21 High Starting Torque Current.

30-21 High Starting Torque Current [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 200,0 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-590"></span>

Régler le courant de démarrage élevé qui doit être appliqué pendant la durée spécifiée au paramètre 30-20 Couple dém. élevé. L’augmentation du courant améliorera le couple de démarrage et les performances de démarrage dans les applications exigeantes. Le courant de couple de démarrage élevé est valable pour VVC+ et flux en boucle ouverte de vitesse. Le paramètre peut être utilisé avec les moteurs suivants :

- SPM

- IPM

- SynRM

- PMaSynRM

#### 30-22 Protec. rotor verr.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Disponible pour les moteurs PM uniquement, en modes flux sans capteur et VVC+ boucle ouverte.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Actif</td><td>Protège le moteur du rotor bloqué. L’algorithme de contrôle détecte une condition de rotor bloqué éventuelle dans le moteur et arrête le variateur pour protéger le moteur.</td></tr>
</table>
</div>

#### 30-23 Tps détect° rotor bloqué [s]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,05 à 1 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Taille de conversion</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Période de détection de la condition de rotor bloqué. Plus la valeur du paramètre est faible, plus la détection est rapide.

#### 30-24 Locked Rotor Detection Speed Error [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>25 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Détecte l’état de rotor bloqué pour SPMSM à grande vitesse.

## 6.27.2 30-5* Unit Configuration

Ce groupe de paramètres contient des paramètres permettant de configurer le fonctionnement des unités internes qui communiquent avec le variateur. Les réglages ont des effets sur le comportement des composants matériels à l’intérieur du variateur.

#### 30-50 Heat Sink Fan Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
</table>
</div>

<span id="page-591"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la façon dont le ventilateur du radiateur réagit aux conditions de fonctionnement. Utiliser le paramètre 14-52 Contrôle ventil pour contrôler la vitesse minimale du ventilateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Simple profile</td><td>Le profil simple est une commande passive du ventilateur reposant sur l’état actuel de la température du variateur. Cette option représente le fonctionnement classique des ventilateurs.</td></tr>
<tr><td>[1]</td><td>Reduced acoustics</td><td></td></tr>
<tr><td>[2]</td><td>Standard</td><td></td></tr>
<tr><td>[3]</td><td>Cooler operation</td><td></td></tr>
</table>
</div>

## 6.27.3 30-8* Compatibilité (I)

#### 30-85 Motor Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 5,0 à 1000,0 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

La modification de ce paramètre affecte les réglages des autres paramètres.

Sélectionner la fréquence du moteur indiquée dans les données de la plaque signalétique du moteur.

## 6.27.4 30-9* Wifi LCP

Ce groupe de paramètres contient les paramètres de configuration du LCP sans fil.

#### 30-90 SSID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 32</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[32]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le nom du réseau sans fil (SSID). La valeur par défaut est : Danfoss_<numéro de série du variateur>. Le numéro de série se trouve au paramètre 15-51 N° série variateur.

#### 30-91 Channel

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5</td><td>Type de paramètre :</td><td>Plage, 1 à 11</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-592"></span>

Saisir le numéro du canal sans fil. Le numéro de canal par défaut est 5. Changer le numéro de canal en cas d’interférences d’autres réseaux sans fil. Canaux recommandés : Territoire des États-Unis : 1, 6, 11. Europe : 1, 7, 13.

#### 30-92 Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 8 à 48</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[48]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le mot de passe du réseau sans fil. Longueur du mot de passe : 8-48 caractères.

#### Paramètre 30-93 Security Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[2] WPA_WPA2</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le type de sécurité du réseau sans fil.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[2]*</td><td>WPA_WPA2</td><td></td><td></td></tr>
<tr><td>30-94 IP Address</td><td></td><td></td><td></td></tr>
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir l’adresse IP à laquelle se connecter.

#### 30-95 Submask

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le masque sous-réseau.

#### 30-96 Port

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5001</td><td>Type de paramètre :</td><td>Plage, 1024 à 65535</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le port TCP auquel se connecter.

<span id="page-593"></span>

#### 30-97 Wifi Timeout Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Do nothing</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action à réaliser si une référence locale (mode Hand on) ou une référence distante (mode Auto on) est réglée via la connexion sans fil et si cette connexion est perdue.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do nothing</td><td>Le variateur ne réalise aucune action supplémentaire.</td></tr>
<tr><td>[1]</td><td>Stop motor</td><td>Le variateur arrête le moteur (si le moteur a été démarré via une connexion sans fil).</td></tr>
</table>
</div>

#### 30-98 Remote SSID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 32</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[32]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La longueur minimale du SSID est de 1 caractère. La longueur maximale est de 32 caractères.

#### 30-99 Wifi Network Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Point d’accès</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Point d’accès</td><td></td></tr>
<tr><td>[1]</td><td>Client</td><td></td></tr>
</table>
</div>
