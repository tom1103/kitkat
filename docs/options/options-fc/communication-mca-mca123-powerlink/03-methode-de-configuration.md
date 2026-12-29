# 3 Méthode de configuration

## 3.1 Configurer les paramètres

### 3.1.1 Réglages IP

Tous les paramètres liés à l'IP sont situés dans le groupe de paramètres 12-0* Réglages IP : les paramètres sont tous définis sur les valeurs standard POWERLINK, ainsi aucun réglage n'est nécessaire. En POWERLINK, le par. 12-00 Attribution adresse IP est fixé sur l'option À partir ID nœud. L'adresse IP suit le réglage du par. 12-60 Node ID. Ainsi, l'adresse IP est 192.168.100.xxx, xxx étant l'identifiant du nœud. Pour le par. 12-02 Masque sous-réseau, l'adresse IP est fixée sur 255.255.255.0 et ne peut pas être modifiée.

L'option POWERLINK offre deux méthodes d'attribution d'identifiant de nœud : via le paramètre ou par le commutateur DIP.

### 3.1.2 Paramètres de la liaison Ethernet

Le groupe de paramètres 12-1* Paramètres lien Ethernet contient les informations sur la liaison Ethernet :

12-10 État lien

- 12-11 Durée lien

- 12-12 Négociation auto

12-13 Vitesse lien

12-14 Lien duplex

Chaque port possède ses propres paramètres de liaison Ethernet.

Le par. 12-10 État lien affiche Lien ou Pas de lien selon l'état du port actuel.

Le par . 12-11 Durée lien affiche la durée de la liaison sur le port actuel. Si la liaison est rompue, le compteur est remis à zéro.

Le par. 12-12 Négociation auto est une fonction qui active deux dispositifs Ethernet connectés pour choisir des paramètres de transmission communs tels que la vitesse ou le mode duplex. En POWERLINK, cette fonction est fixée sur Inactif et ne peut pas être modifiée.

Le par. 12-13 Vitesse lien affiche la vitesse de la liaison pour chaque port. Si aucune liaison n'est présente, Aucun s'affiche. En POWERLINK, cette fonction est fixée sur 100 MBaud et ne peut pas être modifiée.

Le par. 12-14 Lien duplex affiche le mode duplex pour chaque port.

En POWERLINK, la liaison duplex est fixée sur semi-duplex et ne peut être modifiée.

## 3.2 Configurer le variateur de fréquence

### 3.2.1 Paramètres du VLT

Veiller tout particulièrement aux paramètres suivants en configurant un variateur de fréquence avec une interface bus de terrain.

- 0-40 Touche [Hand on] sur LCP. Si la touche [Hand on] est activée sur le variateur de fréquence, le contrôle du variateur de fréquence via l'interface bus de terrain est désactivé.

- Après une mise sous tension initiale, le variateur de fréquence détecte automatiquement si une option bus est installée à l'emplacement A et définit le par. 8-02 Source mot de contrôle sur [Option A]. L'ajout, la modification ou la suppression d'une option sur un variateur de fréquence déjà mis en service ne modifie pas le par. 8-02 Source mot de contrôle. Cela active néanmoins un mode d'arrêt et le variateur de fréquence indique une erreur.

- 8-10 Profil mot contrôle. Choisir entre le profil FC Danfoss et le profil DS 402. Le changement du par. 8-10 Profil mot contrôle prend effet à la mise sous tension suivante.

- 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut. Sélection du mode de déclenchement des ordres de commande bus de terrain avec l'ordre d'entrée digitale de la carte de commande.

**AVIS!**

Lorsque le par. 8-01 Type contrôle est réglé sur [2] Mot contr. seulement, le contrôle du bus annule les réglages des par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut.

- 8-03 Mot de ctrl.Action dépas.tps à 8-05 Fonction fin dépass.tps.. La réponse à une éventuelle temporisation du temps du bus est définie par ces paramètres.

<span id="page-16"></span>

## 3.3 Configuration du réseau POWERLINK

Chaque poste POWERLINK connecté au même réseau de bus doit disposer d'une adresse de nœud unique. L'adresse de nœud du variateur de fréquence peut être sélectionnée via :

- Commutateurs mécaniques (à partir de la version 1.12)

- 12-60 Node ID

#### Réglage de l'adresse du NŒUD via les commutateurs

#### mécaniques

En utilisant les commutateurs mécaniques, il est possible de sélectionner une gamme d'adresses de 0 à 239 (réglage d'usine 1) suivant le Tableau 3.1 :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Commutateur</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td></tr>
<tr><td>Valeur d'adresse</td><td>128</td><td>+64</td><td>+32</td><td>+16</td><td>+8</td><td>+4</td><td>+2</td><td>+1</td></tr>
<tr><td>P. ex. adresse 5</td><td>Éteint</td><td>Éteint</td><td>Éteint</td><td>Éteint</td><td>Éteint</td><td>Allumé</td><td>Éteint</td><td>Allumé</td></tr>
<tr><td>P. ex. adresse 35</td><td>Éteint</td><td>Éteint</td><td>Allumé</td><td>Éteint</td><td>Éteint</td><td>Éteint</td><td>Allumé</td><td>Allumé</td></tr>
<tr><td>P. ex. adresse 82</td><td>Éteint</td><td>Allumé</td><td>Éteint</td><td>Allumé</td><td>Éteint</td><td>Éteint</td><td>Allumé</td><td>Éteint</td></tr>
<tr><td>P. ex. adresse 157</td><td>Allumé</td><td>Éteint</td><td>Éteint</td><td>Allumé</td><td>Allumé</td><td>Allumé</td><td>Éteint</td><td>Allumé</td></tr>
</table>
</div>

Tableau 3.1

**AVIS!**

Les commutateurs sont lus uniquement pendant la mise sous tension. Les changements prennent effet à la mise sous tension suivante et peuvent être lus au par. 12-60 Node ID. Noter l'emplacement et la séquence des commutateurs mécaniques comme indiqués à l'Illustration 2.3.

#### Définition de l'adresse du NŒUD via le par. 12-60 Node ID

Il est possible de définir l'adresse via le par. 12-60 Node ID seulement si les commutateurs mécaniques sont réglés sur 0 ou 255 (réglage d'usine). Le changement d'adresse prend effet à la mise sous tension suivante. L'adresse du nœud a une influence directe sur l'adresse IP dans le par. 12-01 Adresse IP. Si le commutateur mécanique est réglé sur un nombre illégal, le variateur de fréquence affiche immédiatement un avertissement 34 à l'écran, et le par. 12-69 Ethernet PowerLink Status est réglé sur 0 (zéro).

<span id="page-17"></span>
