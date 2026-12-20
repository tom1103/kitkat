# 4.4 Paramètres des fonctions de sécurité

## 4.4.1 Vue d’ensemble des paramètres de fonction de sécurité

La configuration de la sécurité fonctionnelle est effectuée dans MyDrive® Insight, dans _Setup & Service (Configuration et entretien)_ > _Functional safety (Sécurité fonctionnelle)_ > _Safety configuration (Configuration de sécurité)_ . Pour modifier les paramètres liés à la sécurité fonctionnelle, il est nécessaire d’être connecté en tant qu’administrateur.

<span id="page-30"></span>

Les paramètres liés à l’application logicielle, par exemple le comportement de redémarrage automatique/manuel après la désactivation de la fonction STO, sont inclus dans le groupe de paramètres Functional Safety (Sécurité fonctionnelle). Les valeurs de préréglage usine et les autres valeurs prédéfinies ne sont pas valides pour les applications de sécurité en tant que telles, et toutes les valeurs de paramètres doivent être vérifiées pour s’assurer que la configuration est adaptée à l’application. Pour plus d’informations sur le réglage des paramètres, consulter la documentation de l’application logicielle.

IMPORTANT : Après le démarrage initial et la modification de la configuration ou des paramètres de sécurité fonctionnelle, un essai de mise en service doit être effectué pour vérifier la fonctionnalité des fonctions de sécurité individuelles. Pour plus d’informations, voir 4.8.4 <u>Essai de mise en service de la fonction de sécurité STO</u> et 4.8.5 <u>Essai de mise en service de la fonction de sécurité Arrêt de sécurité 1 temporisé (SS1-t).</u>

La configuration des fonctions de sécurité fonctionnelle doit être effectuée en fonction de l’installation et du câblage du système de sécurité, et comprend les étapes suivantes :

1. Configuration générale des paramètres

2. Configuration des pannes

3. Configuration du bus de terrain de sécurité

4. Configuration de la fonction STO

5. Configuration de SS1

6. Enregistrement sur l’appareil

7. Vérification des paramètres

8. Validation du rapport

9. Rapport de mise en service

## 4.4.2 Paramètres généraux de sécurité fonctionnelle

**Tableau 18: Paramètres généraux de sécurité fonctionnelle**

|**Nom du paramètre**<sup>(1)</sup>|**Sélections**|**Valeur par défaut**|**Description**|
|---|---|---|---|
|Stable Signal Time (Temps de si-<br>gnal stable) (A)|1 à 5 000 ms|10|Temporisation jusqu’à ce qu’un<br>changement de signal àBassoit<br>détecté comme stable.<br>Ce paramètre spécifie une tem-<br>porisation en plus du temps<br>spécifié pour l’interprétation du<br>signal d’entrée dans le variateur.|
|Acknowledge input for IO fai-|Non sélectionné|Non sélectionné|Spécifie l’entrée digitale de sé-|
|lures (Entrée d’acquittement<br>des pannes d’E/S) (B)|Safe Input (X31/X32) (Entrée de<br>sécurité (X31/X32))||curité qui peut être associée à<br>l’acquittement des pannes d’E/<br>S.|
|Triggering edge for IO failure<br>acknowledge (Front de déclen-<br>chement pour acquitt. pannes<br>E/S) (C)|Rising edge (Front montant)<br>Falling edge (Front descendant)|Rising edge (Front montant)|Spécifie le front pour<br>l’acquittement des pannes d’E/<br>S.|

<span id="page-31"></span>

**Tableau 18: Paramètres généraux de sécurité fonctionnelle -** (suite)

|**Nom du paramètre**<sup>(1)</sup>|**Sélections**|**Valeur par défaut**|**Description**|
|---|---|---|---|
|Restart behavior for release of<br>IO (Comportement de redémar-<br>rage pour libération d’E/S) (D)|Nonsafe Acknowledge required<br>(Acquittement non sécurisé re-<br>quis)<br>Safe Acknowledge required (Ac-<br>quittement sécurisé requis)|Nonsafe Acknowledge required<br>(Acquittement non sécurisé re-<br>quis)|Spécifie le comportement de re-<br>démarrage en cas de panne d’E/<br>S.|
|Acknowledge input for startup|Non sélectionné|Non sélectionné|Spécifie l’entrée digitale de sé-|
|(Entrée d’acquittement pour le<br>démarrage) (E)|Safe Input (X33) (Entrée de sé-<br>curité (X33))||curité qui peut être associée à<br>l’acquittement du démarrage.|
|Triggering edge for startup ack-<br>nowledge (Front de déclenche-<br>ment pour acquitt. redém.) (F)|Rising edge (Front montant)<br>Falling edge (Front descendant)|Rising edge (Front montant)|Spécifie le front pour<br>l’acquittement des pannes d’E/<br>S.|
|Manual startup acknowledge<br>(Acquittement démarrage ma-<br>nuel) (G)|Direct restart (Redémarrage di-<br>rect)<br>Nonsafe Acknowledge required<br>(Acquittement non sécurisé re-<br>quis)|Direct restart (Redémarrage di-<br>rect)|Spécifie le comportement de re-<br>démarrage pour l’acquittement<br>du démarrage.|
||Safe Acknowledge required (Ac-<br>quittement sécurisé requis)|||

_1) Les paramètres sont identifiés par des lettres dans la section Safety configuration (Configuration de sécurité) de MyDrive® Insight. La lettre est indiquée entre parenthèses après le nom de chaque paramètre dans ce tableau._

## 4.4.3 Configuration des pannes

**Tableau 19: Paramètres de configuration des pannes**

|**Nom du paramètre**<sup>(1)</sup>|**Sélections**|**Valeur par défaut**|**Description**|
|---|---|---|---|
|IO Fault mapping (Mappage des|STO|STO|Mappage de l’instance de dé-|
|défauts d’E/S) (A)|Première instance de SS1||faut sur l’E/S.|

_1) Les paramètres sont identifiés par des lettres dans la section Safety configuration (Configuration de sécurité) de MyDrive® Insight. La lettre est indiquée entre parenthèses après le nom de chaque paramètre dans ce tableau._

## 4.4.4 Bus de terrain de sécurité

**Tableau 20: Paramètres généraux de sécurité fonctionnelle**

|**Nom du paramètre**<sup>(1)</sup>|**Sélections**|**Valeur par défaut**|**Description**|
|---|---|---|---|
|Safe fieldbus address (A)|1-65535|1|Adresse de l’appareil dans le<br>sous-système de bus de terrain<br>de sécurité.|
|Safe fieldbus configuration (B)|FAUX/VRAI|FAUX|Spécifie si le bus de terrain de|
||(CaseEnablednon cochée/co-<br>chée).|(CaseEnablednon cochée)|sécurité est activé.|

_1) Les paramètres sont identifiés par des lettres dans la section Safety configuration de MyDrive® Insight. La lettre est indiquée entre parenthèses après le nom de chaque paramètre dans ce tableau._

<span id="page-32"></span>

## 4.4.5 Safe Torque Off (STO)

La fonction de sécurité Safe Torque Off (STO) permet de désactiver la sortie du variateur afin que celui-ci ne puisse pas générer de couple sur l’arbre moteur.

La fonction STO correspond à un arrêt incontrôlé, conformément à la catégorie d’arrêt 0 de la norme CEI 60204-1. Les événements pouvant activer la fonction STO sont les suivants :

- Demande externe.

- Violation d’une autre fonction de sécurité.

- Défaut détecté par le diagnostic interne.

**REMARQUE**

Le variateur démarre toujours dans un état de sécurité, qui est supprimé automatiquement une fois le démarrage terminé.

- Lorsque le paramètre Restart behavior for release of STO (Comportement de redémarrage pour libération de STO) est configuré pour nécessiter un acquittement, l’acquittement est également requis lors de la mise sous tension de l’appareil, et pas seulement lorsqu’une fonction de sécurité a été désactivée.

**Tableau 21: Paramètres de la fonction STO**

|**Nom du paramètre**<sup>(1)</sup>|**Sélections**|**Valeur par défaut**|**Description**|
|---|---|---|---|
|Activation configuration (Confi-<br>guration activation) (A)|De-energized (Function always<br>on) (Hors tension (fonction tou-<br>jours activée))|Safe Input (X31/X32) (Entrée de<br>sécurité (X31/X32))|Spécifie l’entrée digitale de sé-<br>curité qui peut être associée à<br>l’activation de la fonction de sé-|
||Safe Input (X31/X32) (Entrée de<br>sécurité (X31/X32))||curité.|
||Energized (Function always off)<br>(Sous tension (fonction toujours<br>désactivée))|||
|Restart behavior for release of<br>STO (Comportement de redé-|Direct restart (Redémarrage di-<br>rect)|Direct restart (Redémarrage di-<br>rect)|Spécifie le comportement de re-<br>démarrage de la fonction STO.|
|marrage pour libération de STO)<br>(B)|Nonsafe Acknowledge required<br>(Acquittement non sécurisé re-<br>quis)|||
||Safe Acknowledge required (Ac-<br>quittement sécurisé requis)|||
|Digital input assignment for|Non sélectionné|Non sélectionné|Spécifie l’entrée digitale de sé-|
|STO restart acknowledge (At-<br>tribution d’une entrée digitale<br>pour l’acquitt. de redémarrage<br>STO) (C)|Safe Input (X31/X32) (Entrée de<br>sécurité (X31/X32))||curité qui peut être associée à<br>l’acquittement de redémarrage<br>de la fonction STO.|
|Triggering edge for STO restart<br>acknowledge (Front de déclen-<br>chement pour acquitt. redém.|Rising edge (Front montant)<br>Falling edge (Front descendant)|Rising edge (Front montant)|Spécifie le changement sur<br>l’entrée digitale de sécurité, qui<br>est associée à l’acquittement du|
|STO) (D)|||redémarrage de la fonction STO.|

_1) Les paramètres sont identifiés par des lettres dans la section Safety configuration (Configuration de sécurité) de MyDrive® Insight. La lettre est indiquée entre parenthèses après le nom de chaque paramètre dans ce tableau._

<span id="page-33"></span>

## 4.4.6 Arrêt de sécurité 1 temporisé (SS1-t)

La fonction de sécurité Arrêt de sécurité 1 temporisé (SS1-t) déclenche la décélération contrôlée jusqu’à la vitesse 0, et active la fonction de sécurité Safe Torque Off (STO) après un temps spécifié.

Les caractéristiques de la fonction de sécurité sont les suivantes :

- La fonction de sécurité Arrêt de sécurité 1 correspond à un arrêt de catégorie 1 (arrêt contrôlé) selon la norme EN CEI 60204-1.

- Le moteur passe en mode sans couple, ce qui élimine tous les mouvements dangereux.

La fonction SS1-t fonctionne avec le mode de surveillance de temps et active la fonction STO lorsqu’une temporisation spécifique à l’application s’est écoulée.

Il est possible de configurer deux instances séparées de la fonction SS1 avec des ensembles de paramètres individuels.

**ATTENTION**

- Ne pas oublier de configurer les paramètres 7.4.1 Réponse arrêt de sécurité 1 et 7.4.3 Rampe de décélération sécurisée dans le groupe de paramètres 7.4 SS1 SS2.

- Avec les réglages par défaut des paramètres du groupe 7.4 SS1 SS2, la fonction STO est activée après l’expiration de la temporisation Maximum time (Durée maximale) sans aucune rampe de décélération du moteur lors de l’activation de la fonction SS1.

Les paramètres sont identifiés par des lettres dans la section _Configuration de sécurité_ de MyDrive® Insight. La lettre est indiquée entre parenthèses après le nom de chaque paramètre dans le Tableau 22.

**Tableau 22: Paramètres SS1**

|**Nom du paramètre**|**Sélections**|**Valeur par défaut**|**Description**|
|---|---|---|---|
|**Instance SS1 1**||||
|Activation configuration (Confi-<br>guration activation) (A)|De-energized (Function always<br>on) (Hors tension (fonction tou-<br>jours activée))|Energized (Function always off)<br>(Sous tension (fonction toujours<br>désactivée))|Spécifie l’entrée digitale de sé-<br>curité qui peut être associée à<br>l’activation de la fonction de sé-|
||Safe Input (X31/X32) (Entrée de<br>sécurité (X31/X32))||curité.|
||Energized (Function always off)<br>(Sous tension (fonction toujours<br>désactivée))|||
|Maximum time (Durée maxi-<br>male) (B)|2-3 600 000 ms|2 ms|Durée maximale de la procé-<br>dure d’arrêt.|
|Delay before monitoring (Tem-<br>porisation avant surveillance)<br>(C)<sup>(1)(1)</sup>|1-60 000 ms|1 ms|Durée pour ignorer la décéléra-<br>tion après l’activation de SS1.|
|Delay to detect limited state<br>(Temporisation de détection de<br>l’état limité) (D)<sup>(1)</sup>|1-60 000 ms|1 ms|Durée pendant laquelle la vi-<br>tesse doit se trouver dans les li-<br>mites avant l’activation de l’état<br>final (activation anticipée).|
|Deceleration limit (Limite de dé-<br>célération) (E)<sup>(1)</sup>|1/500 tours/(s*s)|0|Limite de la décélération.<br>a_SS1 = 0 signifie « Pas de sur-<br>veillance de décélération ».|
|Limit for the Speed (Limite de<br>vitesse) (F)<sup>(1)</sup>|2^-16 tours/s|1|La limite dans laquelle la vitesse<br>est acceptée comme 0.|
|**Instance SS1 2**||||

<span id="page-34"></span>

**Tableau 22: Paramètres SS1 -** (suite)

|**Nom du paramètre**|**Sélections**|**Valeur par défaut**|**Description**|
|---|---|---|---|
|Activation configuration (Confi-<br>guration activation) (A)|De-energized (Function always<br>on) (Hors tension (fonction tou-<br>jours activée))|Energized (Function always off)<br>(Sous tension (fonction toujours<br>désactivée))|Spécifie l’entrée digitale de sé-<br>curité qui peut être associée à<br>l’activation de la fonction de sé-|
||Safe Input (X31/X32) (Entrée de<br>sécurité (X31/X32))||curité.|
||Energized (Function always off)<br>(Sous tension (fonction toujours<br>désactivée))|||
|Maximum time (Durée maxi-<br>male) (B)|2-3 600 000 ms|2 ms|Durée maximale de la procé-<br>dure d’arrêt.|
|Delay before monitoring (Tem-<br>porisation avant surveillance)<br>(C)<sup>(1)</sup>|1-60 000 ms|1 ms|Durée pour ignorer la décéléra-<br>tion après l’activation de SS1.|
|Delay to detect limited state<br>(Temporisation de détection de<br>l’état limité) (D)<sup>(1)</sup>|1-60 000 ms|1 ms|Durée pendant laquelle la vi-<br>tesse doit se trouver dans les li-<br>mites avant l’activation de l’état<br>final (activation anticipée).|
|Deceleration limit (Limite de dé-<br>célération) (E)<sup>(1)</sup>|1/500 tours/(s*s)|0|Limite de la décélération.<br>a_SS1 = 0 signifie « Pas de sur-<br>veillance de décélération ».|
|Limit for the Speed (Limite de<br>vitesse) (F)<sup>(1)</sup>|2^-16 tours/s|1|La limite dans laquelle la vitesse<br>est acceptée comme 0.|

_1) Les paramètres C-F ne peuvent pas être configurés pour SS1-t._

**REMARQUE**

La fonction de temporisation SS1 ne surveille pas l’arrêt du variateur. Le délai de sécurité permet au variateur de s’arrêter avant l’activation de la fonction Safe Torque Off et garantit que le système est arrêté avant l’activation de la fonction Safe Torque Off.

Si un défaut se produit, le variateur ne s’arrête pas. Il passe en roue libre à la fin du délai de temporisation, peu importe la vitesse du variateur.

Lorsque la temporisation SS1 est utilisée, le moteur peut continuer à tourner après l’activation de Safe Torque Off.

- L’analyse des risques pour la machine doit indiquer si ce comportement peut être toléré.

- Un interverrouillage peut s’avérer nécessaire.

## 4.4.7 Sauvegarde sur l’appareil

Après avoir configuré les paramètres de sécurité pour l’application, les sauvegarder sur l’appareil.

1. Dans MyDrive® Insight, accéder à _Setup & Service (Configuration et entretien)_ > _Functional safety (Sécurité fonctionnelle)_ > _Safety configuration (Configuration de sécurité)_ > _Save to device (Sauvegarder sur l’appareil)_ .

2. Cliquer sur _Accept (Accepter)_ .

   -  Les paramètres sont vérifiés et l’état est mis à jour de Ready (Prêt) à Verify (Vérifier).

<span id="page-35"></span>

## 4.4.8 Valider et générer un rapport de mise en service

Pour les variateurs avec l’option de sécurité fonctionnelle +BEF2, un rapport de mise en service peut être généré à l’aide de MyDrive® Insight. Le rapport de mise en service présente les valeurs définies pour les paramètres liés à la sécurité sur le variateur.

1. Dans MyDrive® Insight, accéder à _Device (Appareil)_ > _Setup & Service (Configuration et entretien)_ > _Functional safety (Sécurité fonctionnelle)_ > _Validate report (Valider le rapport)_ .

2. Accéder à _Device (Appareil)_ > _Setup & Service (Configuration et entretien)_ > _Functional safety (Sécurité fonctionnelle)_ > _Commissioning Report (Rapport de mise en service)_ pour consulter le rapport de mise en service.

   -  Après la mise en service de toutes les fonctions de sécurité, cliquer sur l’icône de téléchargement en haut à droite pour télécharger le rapport au format PDF. Il est recommandé d’enregistrer une copie du rapport de mise en service dans un emplacement externe.

3. Conserver les rapports des tests de réception dans le registre de la machine.

Le rapport doit inclure :

   - ¢ Une description de l’application de sécurité.

   - ¢ Une description et des révisions des composants de sécurité utilisés dans l’application de sécurité.

   - ¢ Une liste de toutes les fonctions de sécurité utilisées dans l’application de sécurité.

   - ¢ Une liste de tous les paramètres liés à la sécurité et de leurs valeurs. Il est également recommandé de répertorier les paramètres et les valeurs non liés à la sécurité.

   - ¢ Une documentation des activités de démarrage, avec des références aux rapports de panne et à la résolution des pannes.

   - ¢ Les résultats des tests pour chaque fonction de sécurité, toutes les valeurs des paramètres de sécurité, y compris la valeur CRC de la configuration de sécurité, les dates des essais et la confirmation par le personnel d’essai.

4. Valider le rapport de mise en service.

   - a. Vérifier que les informations relatives au matériel et à la configuration sont correctes et que les versions logicielles des composants et sous-systèmes liés à la sécurité sont correctes.

   - b. Vérifier que les informations du module mis en service correspondent aux informations du plan de mise en service et du rapport de mise en service.

IMPORTANT : Après chaque modification ou maintenance du système, de nouveaux rapports de test de réception doivent être enregistrés dans le registre de la machine.
