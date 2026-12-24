# 4 Méthode de configuration

### 4.1.1 Réglages IP

Tous les paramètres liés à l'IP sont situés dans le groupe de paramètres 12-0* : les paramètres sont tous définis sur les valeurs standard EtherCAT, ainsi aucun réglage n'est nécessaire.

L'option EtherCAT propose plusieurs méthodes d'attribution d'adresse IP.

### 4.1.2 Paramètres de la liaison Ethernet

Le groupe de paramètres 12-1* contient les informations sur la liaison Ethernet :

Le par. 12-14 Lien duplex affiche/détermine le mode duplex pour chaque port.

Le semi-duplex assure la communication dans les deux sens, mais uniquement dans un sens à la fois (pas de simultanéité).

Le duplex intégral permet la communication simultanée dans les deux sens.

## 4.2 Configurer le variateur de fréquence

### 4.2.1 Paramètres du VLT

Faire particulièrement attention aux paramètres suivants en configurant un variateur de fréquence avec une interface EtherCAT.

12-10 État lien

- 12-11 Durée lien

- 12-12 Négociation auto

12-13 Vitesse lien

12-14 Lien duplex

Chaque port possède ses propres paramètres de liaison Ethernet.

Les par. 12-10 État lien et 12-11 Durée lien affichent des informations sur l'état de la liaison, par port. Le par. 12-10 État lien affiche Lien ou Pas de lien selon l'état du port actuel.

Le par. 12-11 Durée lien affiche la durée de la liaison sur le port actuel. Si la liaison est rompue, le compteur est remis à zéro.

Le par. 12-12 Négociation auto est une caractéristique qui active deux dispositifs Ethernet connectés pour choisir des paramètres de transmission communs tels que la vitesse ou le mode duplex. Dans ce process, les dispositifs connectés partagent d'abord leurs capacités puis choisissent le mode de transmission le plus rapide qu'ils peuvent tous deux prendre en charge. Une incapacité entre les dispositifs connectés peut amoindrir les performances de communication. Pour éviter cela, Négociation auto peut être désactivé. Si le par. 12-12 Négociation auto est réglé sur Inactif, la vitesse de la liaison et le mode duplex peuvent être configurés manuellement aux par. 12-13 Vitesse lien et 12-12 Négociation auto.

- 0-40 Touche [Hand on] sur LCP. Si la touche [Hand on] est activée sur le variateur de fréquence, le contrôle du variateur de fréquence via l'interface EtherCAT est désactivé.

- Après une mise sous tension initiale, le variateur de fréquence détecte automatiquement si une option de bus de terrain est installée à l'emplacement A et définir le par. 8-02 Source mot de contrôle sur [Option A]. L'ajout, la modification ou la suppression d'une option sur un variateur de fréquence déjà mis en service ne modifie pas le par. 8-02 Source mot de contrôle. Cela active néanmoins un mode d'arrêt et le variateur de fréquence indique une erreur.

- 8-10 Profil mot contrôle. Choisir entre le profil FC Danfoss et le profil DS 402.

- 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut. Sélection du mode de déclenchement des ordres de commande EtherCAT avec l'ordre d'entrée digitale de la carte de commande.

**REMARQUE!**

Lorsque le par. 8-01 Type contrôle est réglé sur [2] Mot contr. seulement, les réglages des par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut sont modifiés et influencent le contrôle du bus.

- 8-03 Mot de ctrl.Action dépas.tps à 8-05 Fonction fin dépass.tps.. La réponse à une éventuelle temporisation du temps du bus est définie par ces paramètres.

Le par. 12-13 Vitesse lien affiche/règle la vitesse de la liaison pour chaque port. Si aucune liaison n'est présente, Aucun s'affiche.

<span id="page-13"></span>
