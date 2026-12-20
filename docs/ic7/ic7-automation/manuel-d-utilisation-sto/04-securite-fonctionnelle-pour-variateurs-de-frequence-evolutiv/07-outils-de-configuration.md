# 4.7 Outils de configuration

## 4.7.1 Vue d’ensemble

MyDrive® Insight est un outil logiciel indépendant des plateformes pour la mise en service, la configuration et la surveillance des variateurs. MyDrive® Insight est également utilisé pour configurer les paramètres du variateur.

MyDrive® Insight est le seul outil permettant de configurer les fonctions et caractéristiques standard liées à la sécurité des variateurs iC7. Les fonctions de sécurité avancées et les bus de terrain de sécurité nécessitent MyDrive® Insight.

Pour plus d’informations sur les caractéristiques de MyDrive® Insight, consulter l’aide en ligne dans MyDrive® Insight.

## 4.7.2 Sécurité relative à la configuration système

Les variateurs iC7 sont équipés de fonctions de sécurité obligatoires et configurables qui empêchent tout accès non autorisé au variateur, garantissent une connectivité sécurisée au variateur et protègent le variateur contre toute modification logicielle non autorisée.

Pour plus de détails sur les fonctions de sécurité incluses dans l’application logicielle, se reporter à la documentation de l’application logicielle.

Les fonctions de sécurité configurables peuvent être adaptées aux exigences de l’application. Les paramètres liés à la sécurité sont protégés par mot de passe.

## 4.7.3 Préparation pour une connexion PC

Suivez ces instructions pour connecter le variateur ou plusieurs variateurs à un PC à l’aide d’un câble RJ45.

1. Raccordez un câble RJ45 au PC.

Pour connecter plusieurs variateurs en même temps, utilisez un switch Ethernet entre le PC et l’unité de commande.

<span id="page-45"></span>

![](../_img/p0045-01.png){width=638px}

- 1 Commutateur Ethernet

**Illustration 20: Connexion du variateur à un PC**

2. Raccordez le câble provenant du PC ou du switch Ethernet au port Ethernet X0 de l’unité de commande du variateur.

3. Reportez-vous au guide d’application pour plus d’informations sur les étapes suivantes.

## 4.7.4 MyDrive® Insight

- 4.7.4.1 Installation de MyDrive® Insight

   1. Pour installer l’outil, se rendre sur <u>[https://suite.mydrive.danfoss.com/content/tools.](https://suite.mydrive.danfoss.com/content/tools)</u>

   2. Installer MyDrive® Insight.

      - Pour plus d’informations sur l’utilisation de l’outil, consulter l’aide en ligne dans MyDrive® Insight.

   3. Utiliser MyDrive® Insight pour connecter le variateur à un PC.

### 4.7.4.2 Sauvegarde et restauration des paramètres

La fonctionnalité de sauvegarde et de restauration des paramètres dans MyDrive® Insight peut être utilisée pour sauvegarder et restaurer tout ou partie des paramètres du variateur.

1. Se connecter à MyDrive® Insight® en tant qu’administrateur.

2. Accéder à _Device (Appareil)_ > _Setup & Service (Configuration et entretien)_ > _Parameters (Paramètres)_ > _Live (En direct)_ .

3. Cliquer sur _Create backup/Restore (Créer une sauvegarde/Restaurer)_ dans la barre de menus.

**Que faire ensuite:** Pour plus d’informations, consulter la documentation de MyDrive® Insight.

### 4.7.4.3 Réinitialiser aux réglages d’usine

Les réglages d’usine peuvent être réinitialisés séparément pour chaque groupe de paramètres ou pour tous les réglages.

1. Dans MyDrive® Insight, accéder à _Device (Appareil)_ > _Setup & Service (Configuration et entretien)_ > _Restore (Restauration)_ > _Select Restore Content (Sélectionner le contenu à restaurer)_ .

   - Pour réinitialiser tous les réglages, sélectionner _All Settings (Tous les réglages)_ .

   - Pour réinitialiser uniquement les réglages de sécurité fonctionnelle, sélectionner _Functional Safety Configuration Variables (Variables de configuration de sécurité fonctionnelle)_ .

<span id="page-46"></span>

-  Après une réinitialisation aux réglages d’usine, tous les paramètres sont à l’état **Not commissioned (Non mis en service)** et leurs valeurs sont restaurées aux valeurs par défaut. Une réinitialisation aux réglages d’usine réinitialise également le nom d’utilisateur et le mot de passe à leurs valeurs par défaut. Les paramètres doivent être reconfigurés ou restaurés à partir d’une sauvegarde.

**REMARQUE**

Après une réinitialisation aux réglages d’usine, tous les paramètres doivent être vérifiés et réglés à nouveau.

- Les paramètres des fonctions de sécurité qui ne sont pas utilisées doivent également être vérifiés. Par exemple, les paramètres doivent également être vérifiés pour les fonctions SS1, même si seule la fonction STO est utilisée, et inversement.

### 4.7.4.4 Mise à jour du logiciel

##### Conditions préalables:

**REMARQUE**

- Le variateur ne doit pas fonctionner pendant le processus de mise à jour.

- La mise à jour d’un logiciel lié à la sécurité fonctionnelle nécessite de se connecter à MyDrive® Insight avec le compte administrateur par défaut dans le variateur.

Pendant une mise à jour du logiciel, ne pas mettre les appareils hors tension ou les redémarrer. Il est fortement recommandé de créer une sauvegarde des paramètres actuels avant de mettre à jour tout logiciel, au cas où les paramètres doivent être restaurés après la mise à jour du logiciel. Pour plus d’informations, voir <u>4.7.4.2 Sauvegarde et restauration des paramètres.</u>

1. Se connecter à MyDrive® Insight en tant qu’administrateur.

2. Dans MyDrive® Insight, accéder à _Device (Appareil)_ > _Setup & Service (Configuration et entretien)_ > _Software update (Mise à jour du logiciel)_ .

3. Pour mettre à jour le logiciel, sélectionner le fichier à mettre à jour dans le variateur.

4. Le cas échéant, sélectionner _Allow devices to restart (Autoriser les appareils à redémarrer)_ pour permettre aux appareils de redémarrer une fois la mise à jour terminée. Cette sélection est facultative.

5. Vérifier la version installée, la version disponible et l’état.

6. Cliquer sur _Update (Mettre à jour)_ .

7. Vérifier le message d’alerte et cliquer sur _Yes (Oui)_ / _No (Non)_ .

8. Cliquer sur _Done (Terminé)_ pour confirmer et terminer la mise à jour.

9. Vérifier que la mise à jour du logiciel a réussi.

   - a. Accéder à _Device info (Informations sur l’appareil)_ > _Extended device information (Informations avancées sur l’appareil)_ et vérifier la version du micrologiciel.

   - b. Réaliser l’essai de mise en service.

Un essai de mise en service est requis après chaque modification de l’installation ou d’une application relative aux fonctions de sécurité. Pour plus d’informations, voir 4.8.2 <u>Essai de mise en service.</u>

**Que faire ensuite:** Pour plus d’informations, consulter la documentation de MyDrive® Insight.

## Dépannage de la mise à jour du logiciel

1. Redémarrer l’appareil.

2. Vérifier que l’appareil est en état normal et qu’il n’y a pas d’erreurs.

<span id="page-47"></span>

3. Vérifier la version et la compatibilité de l’ensemble logiciel, puis réessayer de mettre le logiciel à jour.

Si le problème persiste et que l’appareil reste en mode erreur, contacter Danfoss.
