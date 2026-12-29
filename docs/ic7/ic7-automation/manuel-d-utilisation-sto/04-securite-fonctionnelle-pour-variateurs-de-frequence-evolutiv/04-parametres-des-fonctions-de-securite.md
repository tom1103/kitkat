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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du paramètre</strong><sup>(1)</sup></th><th><strong>Sélections</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Stable Signal Time (Temps de si-gnal stable) (A)</td><td>1 à 5 000 ms</td><td>10</td><td>Temporisation jusqu’à ce qu’un changement de signal à Bas soit détecté comme stable.<br>Ce paramètre spécifie une tem-porisation en plus du temps spécifié pour l’interprétation du signal d’entrée dans le variateur.</td></tr>
<tr><td rowspan="2">Acknowledge input for IO fai-lures (Entrée d’acquittement des pannes d’E/S) (B)</td><td>Non sélectionné</td><td rowspan="2">Non sélectionné</td><td rowspan="2">Spécifie l’entrée digitale de sé-curité qui peut être associée à l’acquittement des pannes d’E/S.</td></tr>
<tr><td>Safe Input (X31/X32) (Entrée de sécurité (X31/X32))</td></tr>
<tr><td rowspan="2">Triggering edge for IO failure acknowledge (Front de déclen-chement pour acquitt. pannes E/S) (C)</td><td>Rising edge (Front montant)</td><td rowspan="2">Rising edge (Front montant)</td><td rowspan="2">Spécifie le front pour l’acquittement des pannes d’E/S.</td></tr>
<tr><td>Falling edge (Front descendant)</td></tr>
</table>
</div>

<span id="page-31"></span>

**Tableau 18: Paramètres généraux de sécurité fonctionnelle -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du paramètre</strong><sup>(1)</sup></th><th><strong>Sélections</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="2">Restart behavior for release of IO (Comportement de redémar-rage pour libération d’E/S) (D)</td><td>Nonsafe Acknowledge required (Acquittement non sécurisé re-quis)</td><td rowspan="2">Nonsafe Acknowledge required (Acquittement non sécurisé re-quis)</td><td rowspan="2">Spécifie le comportement de re-démarrage en cas de panne d’E/S.</td></tr>
<tr><td>Safe Acknowledge required (Ac-quittement sécurisé requis)</td></tr>
<tr><td rowspan="2">Acknowledge input for startup (Entrée d’acquittement pour le démarrage) (E)</td><td>Non sélectionné</td><td rowspan="2">Non sélectionné</td><td rowspan="2">Spécifie l’entrée digitale de sé-curité qui peut être associée à l’acquittement du démarrage.</td></tr>
<tr><td>Safe Input (X33) (Entrée de sé-curité (X33))</td></tr>
<tr><td rowspan="2">Triggering edge for startup ack-nowledge (Front de déclenche-ment pour acquitt. redém.) (F)</td><td>Rising edge (Front montant)</td><td rowspan="2">Rising edge (Front montant)</td><td rowspan="2">Spécifie le front pour l’acquittement des pannes d’E/S.</td></tr>
<tr><td>Falling edge (Front descendant)</td></tr>
<tr><td rowspan="3">Manual startup acknowledge (Acquittement démarrage ma-nuel) (G)</td><td>Direct restart (Redémarrage di-rect)</td><td rowspan="3">Direct restart (Redémarrage di-rect)</td><td rowspan="3">Spécifie le comportement de re-démarrage pour l’acquittement du démarrage.</td></tr>
<tr><td>Nonsafe Acknowledge required (Acquittement non sécurisé re-quis)</td></tr>
<tr><td>Safe Acknowledge required (Ac-quittement sécurisé requis)</td></tr>
</table>
</div>

_1) Les paramètres sont identifiés par des lettres dans la section Safety configuration (Configuration de sécurité) de MyDrive® Insight. La lettre est indiquée entre parenthèses après le nom de chaque paramètre dans ce tableau._

## 4.4.3 Configuration des pannes

**Tableau 19: Paramètres de configuration des pannes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du paramètre</strong><sup>(1)</sup></th><th><strong>Sélections</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="2">IO Fault mapping (Mappage des défauts d’E/S) (A)</td><td>STO</td><td rowspan="2">STO</td><td rowspan="2">Mappage de l’instance de dé-faut sur l’E/S.</td></tr>
<tr><td>Première instance de SS1</td></tr>
</table>
</div>

_1) Les paramètres sont identifiés par des lettres dans la section Safety configuration (Configuration de sécurité) de MyDrive® Insight. La lettre est indiquée entre parenthèses après le nom de chaque paramètre dans ce tableau._

## 4.4.4 Bus de terrain de sécurité

**Tableau 20: Paramètres généraux de sécurité fonctionnelle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du paramètre</strong><sup>(1)</sup></th><th><strong>Sélections</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Safe fieldbus address (A)</td><td>1-65535</td><td>1</td><td>Adresse de l’appareil dans le sous-système de bus de terrain de sécurité.</td></tr>
<tr><td>Safe fieldbus configuration (B)</td><td>FAUX/VRAI<br>(Case Enabled non cochée/co-chée).</td><td>FAUX<br>(Case Enabled non cochée)</td><td>Spécifie si le bus de terrain de sécurité est activé.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du paramètre</strong><sup>(1)</sup></th><th><strong>Sélections</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="3">Activation configuration (Confi-guration activation) (A)</td><td>De-energized (Function always on) (Hors tension (fonction tou-jours activée))</td><td rowspan="3">Safe Input (X31/X32) (Entrée de sécurité (X31/X32))</td><td rowspan="3">Spécifie l’entrée digitale de sé-curité qui peut être associée à l’activation de la fonction de sé-curité.</td></tr>
<tr><td>Safe Input (X31/X32) (Entrée de sécurité (X31/X32))</td></tr>
<tr><td>Energized (Function always off) (Sous tension (fonction toujours désactivée))</td></tr>
<tr><td rowspan="3">Restart behavior for release of STO (Comportement de redé-marrage pour libération de STO) (B)</td><td>Direct restart (Redémarrage di-rect)</td><td rowspan="3">Direct restart (Redémarrage di-rect)</td><td rowspan="3">Spécifie le comportement de re-démarrage de la fonction STO.</td></tr>
<tr><td>Nonsafe Acknowledge required (Acquittement non sécurisé re-quis)</td></tr>
<tr><td>Safe Acknowledge required (Ac-quittement sécurisé requis)</td></tr>
<tr><td rowspan="2">Digital input assignment for STO restart acknowledge (At-tribution d’une entrée digitale pour l’acquitt. de redémarrage STO) (C)</td><td>Non sélectionné</td><td rowspan="2">Non sélectionné</td><td rowspan="2">Spécifie l’entrée digitale de sé-curité qui peut être associée à l’acquittement de redémarrage de la fonction STO.</td></tr>
<tr><td>Safe Input (X31/X32) (Entrée de sécurité (X31/X32))</td></tr>
<tr><td rowspan="2">Triggering edge for STO restart acknowledge (Front de déclen-chement pour acquitt. redém. STO) (D)</td><td>Rising edge (Front montant)</td><td rowspan="2">Rising edge (Front montant)</td><td rowspan="2">Spécifie le changement sur l’entrée digitale de sécurité, qui est associée à l’acquittement du redémarrage de la fonction STO.</td></tr>
<tr><td>Falling edge (Front descendant)</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du paramètre</strong></th><th><strong>Sélections</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td colspan="4"><strong>Instance SS1 1</strong></td></tr>
<tr><td rowspan="3">Activation configuration (Confi-guration activation) (A)</td><td>De-energized (Function always on) (Hors tension (fonction tou-jours activée))</td><td rowspan="3">Energized (Function always off) (Sous tension (fonction toujours désactivée))</td><td rowspan="3">Spécifie l’entrée digitale de sé-curité qui peut être associée à l’activation de la fonction de sé-curité.</td></tr>
<tr><td>Safe Input (X31/X32) (Entrée de sécurité (X31/X32))</td></tr>
<tr><td>Energized (Function always off) (Sous tension (fonction toujours désactivée))</td></tr>
<tr><td>Maximum time (Durée maxi-male) (B)</td><td>2-3 600 000 ms</td><td>2 ms</td><td>Durée maximale de la procé-dure d’arrêt.</td></tr>
<tr><td>Delay before monitoring (Tem-porisation avant surveillance) (C)<sup>(1)(1)</sup></td><td>1-60 000 ms</td><td>1 ms</td><td>Durée pour ignorer la décéléra-tion après l’activation de SS1.</td></tr>
<tr><td>Delay to detect limited state (Temporisation de détection de l’état limité) (D)<sup>(1)</sup></td><td>1-60 000 ms</td><td>1 ms</td><td>Durée pendant laquelle la vi-tesse doit se trouver dans les li-mites avant l’activation de l’état final (activation anticipée).</td></tr>
<tr><td>Deceleration limit (Limite de dé-célération) (E)<sup>(1)</sup></td><td>1/500 tours/(s*s)</td><td>0</td><td>Limite de la décélération.<br>a_SS1 = 0 signifie « Pas de sur-veillance de décélération ».</td></tr>
<tr><td>Limit for the Speed (Limite de vitesse) (F)<sup>(1)</sup></td><td>2^-16 tours/s</td><td>1</td><td>La limite dans laquelle la vitesse est acceptée comme 0.</td></tr>
<tr><td colspan="4"><strong>Instance SS1 2</strong></td></tr>
</table>
</div>

<span id="page-34"></span>

**Tableau 22: Paramètres SS1 -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du paramètre</strong></th><th><strong>Sélections</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="3">Activation configuration (Confi-guration activation) (A)</td><td>De-energized (Function always on) (Hors tension (fonction tou-jours activée))</td><td rowspan="3">Energized (Function always off) (Sous tension (fonction toujours désactivée))</td><td rowspan="3">Spécifie l’entrée digitale de sé-curité qui peut être associée à l’activation de la fonction de sé-curité.</td></tr>
<tr><td>Safe Input (X31/X32) (Entrée de sécurité (X31/X32))</td></tr>
<tr><td>Energized (Function always off) (Sous tension (fonction toujours désactivée))</td></tr>
<tr><td>Maximum time (Durée maxi-male) (B)</td><td>2-3 600 000 ms</td><td>2 ms</td><td>Durée maximale de la procé-dure d’arrêt.</td></tr>
<tr><td>Delay before monitoring (Tem-porisation avant surveillance) (C)<sup>(1)</sup></td><td>1-60 000 ms</td><td>1 ms</td><td>Durée pour ignorer la décéléra-tion après l’activation de SS1.</td></tr>
<tr><td>Delay to detect limited state (Temporisation de détection de l’état limité) (D)<sup>(1)</sup></td><td>1-60 000 ms</td><td>1 ms</td><td>Durée pendant laquelle la vi-tesse doit se trouver dans les li-mites avant l’activation de l’état final (activation anticipée).</td></tr>
<tr><td>Deceleration limit (Limite de dé-célération) (E)<sup>(1)</sup></td><td>1/500 tours/(s*s)</td><td>0</td><td>Limite de la décélération.<br>a_SS1 = 0 signifie « Pas de sur-veillance de décélération ».</td></tr>
<tr><td>Limit for the Speed (Limite de vitesse) (F)<sup>(1)</sup></td><td>2^-16 tours/s</td><td>1</td><td>La limite dans laquelle la vitesse est acceptée comme 0.</td></tr>
</table>
</div>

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
