# 5 Mise en service

## 5.1 Avant la mise en service

Lors des mises en service :

- Sécuriser le site conformément aux réglementations (barrière, avertissements, signalétique, etc.). Seul le personnel qualifié est autorisé à mettre le système en service.

- Se reporter aux directives, informations et spécifications indiquées dans le manuel d’utilisation du système de commande programmable concerné.

- S’assurer qu’aucune blessure et/ou qu’aucun dégât matériel ne peut se produire, même en cas de déplacement imprévu de l’installation/la machine.

## A T T E N T I O N

#### DÉCHARGE ÉLECTROSTATIQUE

Une décharge électrostatique peut endommager les composants.

- Veiller à effectuer une décharge avant de toucher l’option de sécurité, p. ex. en touchant une surface conductrice mise à la terre ou en portant un brassard antistatique.

## A V E R T I S S E M E N T

#### RISQUE D’ÉLECTROCUTION

Si des raccordements électriques sont câblés sur le variateur lorsque la tension est appliquée, cela peut entraîner la mort ou des blessures graves.

- Couper le courant.

- S’assurer que l’armoire de commande est munie d’un verrou d’accès ou de panneaux d’avertissement.

- NE PAS mettre sous tension tant que le système n’est pas mis en service.

Se reporter au manuel d’utilisation du VLT® AutomationDrive FC 301/FC 302 ou du VLT® Decentral Drive FCD 302 pour plus d’informations sur le variateur. Se reporter au manuel d’utilisation du VLT® Motion Control Tool MCT 10 pour plus d’informations sur le module Safe.

## 5.2 Procédure de mise en service

Il faut les composants suivants pour réaliser les étapes nécessaires à la mise en service de l’option de sécurité :

- Installation de la version 4.40 ou ultérieure du logiciel de programmation MCT 10.

- Connexion entre le PC et la carte de commande du variateur.

## R E M A R Q U E

Si RS485 est utilisé, régler le protocole de communication série sur [1] FC-MC au paramètre 8-30 Protocole (accessible uniquement à partir du LCP).

#### Procédure

**1.** Configurer l’option de sécurité dans le MCT 10 à l’aide du module Safe. S’assurer de configurer seulement les fonctions de sécurité connectées aux entrées de l’option de sécurité.

**2.** S’assurer que le numéro de série et le numéro de commande de l’option de sécurité sur le variateur correspondent au numéro de série du paramètre 15-63 N° série option et au numéro de commande du paramètre 15-62 N° code option. Utiliser l’indice 1 du tableau pour connaître le numéro associé à l’option de sécurité.

**3.** S’assurer que le variateur est prêt à être mis en service (voir le manuel d’utilisation du VLT® AutomationDrive FC 301/FC 302 ou du VLT® Decentral Drive FCD 302).

## 5.3 Autotest de mise sous tension

Une fois l’alimentation appliquée au variateur, ce dernier détecte automatiquement l’option de sécurité. Au démarrage, l’option de sécurité exécute un test automatique. Si l’option de sécurité est à l’état vierge initial, le message Safe Opt. Initialized - SO RESET requested ou SO in Self-test s’affiche sur le LCP. Après l’autotest, les LED s’allument en fonction de l’état du dispositif.

<span id="page-30"></span>

![](_img/p0030-03.png){width=68px}

## 5.4 Mise en service en mode En ligne

Cette procédure donne un exemple de procédure de mise en service de l’option de sécurité avec le VLT® Motion Control Tool MCT 10. Dans cet exemple :

- Une option VLT® PROFINET MCA 120 est installée dans le variateur et la communication PROFIsafe est requise pour l’application.

## R E M A R Q U E

Si des erreurs se produisent lors du changement de mot de passe ou après l’étape d’approbation, le module Safe Plug-in affiche une notification avec une description de l’erreur.

## R E M A R Q U E

Si la fonction STO est inactive (le variateur est opérationnel) lors du démarrage du processus de personnalisation, le module Safe Plug-in affiche la boîte de dialogue Confirmation Required. Cette boîte de dialogue invite l’utilisateur à confirmer que la fonction STO est activée pendant la mise en service.

#### Procédure

**1.** Dans le MCT 10, établir une connexion entre le PC et le variateur.

**2.** Dans le MCT 10, sélectionner le module Safe Plug-in.

![](_img/p0030-14.png){width=620px}

**3.** Sélectionner PROFIsafe dans Safe input⇒Telegram Selection et saisir l’adresse de destination dans le champ Destination Address.

![](_img/p0030-16.png){width=620px}

**4.** Sélectionner la fonction de sécurité appropriée pour l’entrée digitale 1 du groupe DI1.

<span id="page-31"></span>

![](_img/p0031-02.png){width=68px}

### Mise en service

![](_img/p0031-04.png){width=621px}

**5.** Procéder aux autres réglages spécifiques à l’application. **6.** Dans le module Safe Plug-in, cliquer sur Write to Drive.

**7.** Si l’option de sécurité est à l’état vierge initial, elle demande un nouveau mot de passe.

   - **a.** Dans la boîte de dialogue New password, saisir le mot de passe actuel (le mot de passe par défaut est 12345678) puis le nouveau mot de passe avant de cliquer sur OK.

![](_img/p0031-08.png){width=578px}

- Le module Safe Plug-in affiche le message de confirmation.

![](_img/p0031-10.png){width=8px}

- **b.** Cliquer sur OK.

**8.** Dans la boîte de dialogue Confirm password, saisir le nouveau mot de passe de l’option de sécurité et cliquer sur OK.

<span id="page-32"></span>

![](_img/p0032-01.png){width=68px}

### Guide d'installation

### Mise en service

![](_img/p0032-04.png){width=620px}

**9.** Dans la boîte de dialogue Configuration Approval, vérifier la configuration de sécurité et cliquer sur Approve pour commencer à écrire les paramètres de sécurité.

![](_img/p0032-06.png){width=10px}

Pour annuler le processus de personnalisation et revenir à l’état précédent de l’option de sécurité, cliquer sur Cancel. Le MCT 10 ouvre la boîte de dialogue Writing Safety Parameters.

**10.** Lorsque la barre de progression atteint 100 %, les paramètres sont écrits.

**11.** Le MCT 10 génère et ouvre le rapport de mise en service.

<span id="page-33"></span>

![](_img/p0033-01.png){width=68px}

### Guide d'installation

### Mise en service

![](_img/p0033-04.png){width=621px}

**12.** Enregistrer et imprimer le rapport de mise en service. Le rapport est obligatoire pour toute maintenance ultérieure.

**13.** Fermer la boîte de dialogue du rapport de mise en service et la boîte de dialogue Writing Safety Parameters.

La personnalisation de l’option de sécurité est maintenant terminée. Un reset peut être nécessaire selon la configuration de l’option de sécurité. Il faut parfois compter jusqu’à 10 secondes avant que l’option de sécurité ne soit prête à fonctionner.

## 5.5 Essai de mise en service

Les normes EN CEI 61508, EN CEI 62061 et EN ISO 13849 exigent que le monteur final de la machine valide l’opérationnalité de la fonction de sécurité avec un essai de mise en service. Les essais des fonctions de sécurité configurées sont décrits dans le rapport de mise en service généré par le module Safe Plug-in du MCT 10. L’essai de mise en service doit être réalisé dans les situations suivantes :

- lors du premier démarrage de l’option de sécurité ;

- après toute modification relative à la fonction de sécurité (câblage, composants, réglages des paramètres, etc.) ;

- après toute opération de maintenance liée à la fonction de sécurité.

L’essai de mise en service des systèmes munis de fonctions de sécurité est centré sur :

- la validation de la fonctionnalité de la surveillance de la sécurité et des fonctions d’arrêt configurées dans le système de variateur ;

- la sélection correcte des valeurs des paramètres de l’option de sécurité ;

- l’examen de la réponse des fonctions de surveillance spécifiques à la saisie explicite de valeurs hors des limites de tolérance.

Réaliser l’essai de mise en service en fonction de l’analyse des risques. Respecter toutes les normes et réglementations applicables.

### 5.5.1 Réalisation de l’essai de mise en service

S’assurer que les conditions préalables suivantes sont respectées :

- Le variateur doit être câblé correctement. Se reporter au 4.4.3 Procédures de câblage.

- Tous les équipements de sécurité, tels que les dispositifs de protection de surveillance, les barrières immatérielles ou les interrupteurs d’arrêt d’urgence, sont connectés et prêts à fonctionner.

- Tous les paramètres du moteur et de commande sont réglés correctement sur le variateur.

#### Procédure

**1.** Utiliser le logiciel du VLT® Motion Control Tool MCT 10 pour générer le rapport d’essai de mise en service.

**2.** Respecter la séquence d’essai dans le rapport pour garantir le fonctionnement correct de l’option de sécurité.

**3.** Documenter chaque étape de l’essai.

**4.** Noter la somme de contrôle des paramètres de l’option de sécurité dans les dossiers.

**5.** Ne pas libérer le système tant qu’il n’a pas passé avec succès toutes les étapes de l’essai.

**6.** Redémarrer le variateur et vérifier que le moteur tourne normalement.

<span id="page-34"></span>

![](_img/p0034-02.png){width=68px}

### Mise en service

## 5.6 Fonctionnement

## A V E R T I S S E M E N T

#### COMPORTEMENT IMPRÉVU

De nombreuses données ou de nombreux réglages enregistré(e)s commandent le comportement du système de variateur. Des réglages ou des données impropres peuvent donc déclencher des mouvements ou des réponses aux signaux inattendus et désactiver les fonctions de surveillance. Suivez les instructions ci-dessous pour éviter tout risque de décès, de blessures graves ou de dégâts matériels.

- NE PAS faire fonctionner le système de variateur avec des réglages ou données inconnu(e)s.

- Vérifier que les données et les réglages enregistrés sont corrects.

- Lors de la mise en service, exécuter attentivement les tests pour tous les états d’exploitation et toutes les situations d’erreurs possibles.

- Vérifier les fonctions après avoir remplacé le produit et après avoir modifié les réglages ou les données.

- Démarrer le système uniquement lorsque personne ni aucun obstacle ne se trouve dans la zone de danger.

Les conditions préalables à un fonctionnement normal sont les suivantes :

- la mise en service est terminée ;

- l’option de sécurité contient les données de configuration ;

- les sous-fonctions de sécurité ont été testées ;

- les LED 1, LED 2 et LED 4 sont allumées.

En cours de fonctionnement :

- toute modification du front d’impulsion à l’entrée de sécurité de l’option de sécurité est surveillée ;

- les sous-fonctions de sécurité sont exécutées conformément à la configuration.

<span id="page-35"></span>

![](_img/p0035-03.png){width=68px}

## 5.7 Exemples de configuration de mise en service

![](_img/p0035-05.png){width=645px}

**Illustration 13: Exemples de configuration de mise en service**

![](_img/p0035-07.png){width=628px}

<span id="page-36"></span>

![](_img/p0036-03.png){width=68px}
