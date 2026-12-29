# 4.10 Dépannage

## 4.10.1 Voyants d’état

**Tableau 37: Voyants d’état**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED</strong></th><th><strong>Couleur</strong></th><th><strong>État</strong></th><th><strong>Signification</strong></th></tr>
<tr><td rowspan="3">Prêt</td><td rowspan="3">Blanc</td><td>Inactif</td><td>Vérifier si :<br>• Le variateur est hors tension.<br>• Le variateur n’est pas prêt.</td></tr>
<tr><td>Clignotement</td><td>Le variateur démarre.</td></tr>
<tr><td>Fixe</td><td>Il n’y a pas de défauts actifs et le variateur est prêt à fonctionner.</td></tr>
<tr><td rowspan="2">Avertissement</td><td rowspan="2">Orange</td><td>Inactif</td><td>Il n’y a pas d’avertissement.</td></tr>
<tr><td>Fixe</td><td>Le variateur n’est pas prêt à fonctionner. Vérifier si :<br>• Une configuration de sécurité est requise.<br>• Fonction STO active ou acquittement de la fonction STO nécessaire.<br>• Panne d’E/S ou acquittement de panne d’E/S nécessaire.<br>• La réaction STO est configurée comme défaut (avec application).</td></tr>
<tr><td rowspan="2">Défaut</td><td rowspan="2">Rouge</td><td>Inactif</td><td>Il n’y a pas de défauts actifs et le variateur est prêt à fonctionner.</td></tr>
<tr><td>Fixe</td><td>Le variateur est en état de défaut. La condition de défaut peut s’être déclenchée pour l’une des raisons suivantes :<br>• Panne du module de puissance et du raccordement de la commande<br>• Erreurs matérielles ou logicielles dans le variateur</td></tr>
</table>
</div>

## 4.10.2 Instances du signal de retour STO

Pour plus de détails sur les signaux de retour STO, voir Tableau 17.

## 4.10.3 Récupération des fonctions de sécurité après défaut

Un défaut dans un circuit de sécurité peut entraîner l’activation de l’état de sécurité ou de l’état de sécurité intégrée. L’activation de la fonction STO est déterminée par la liste des événements dans MyDrive® Insight et sur le panneau de commande.

<span id="page-53"></span>

Dans un état de sécurité intégrée, la fonction STO est activée et un code de défaut correspondant s’affiche. Réinitialiser le défaut avant de reprendre un fonctionnement normal.

1. Vérifier la raison de l’événement dans le journal des événements MyDrive® Insight.

2. Voir pour obtenir des instructions sur la manière de corriger la cause du défaut.

3. Réinitialiser le défaut.

   - Si le défaut est configuré pour un redémarrage direct : En désactivant le bouton d’arrêt d’urgence, le moteur devient opérationnel et fonctionne dans la plage de vitesse d’origine.

   - Si le variateur reste dans un état non opérationnel après la suppression du défaut, vérifier le journal des événements dans MyDrive® Insight.

   - Si un acquittement sécurisé ou non sécurisé est requis, effectuer l’acquittement via un canal configuré en envoyant un signal d’acquittement via le bus de terrain, l’E/S numérique ou le panneau de commande.

L’acquittement est configuré dans les paramètres de sécurité.

Si une panne du système de sécurité ou une fonction de sécurité empêche la récupération après défaut, contacter un représentant Danfoss local. Fournir le rapport de mise en service de la configuration des paramètres de sécurité. Pour plus d’informations, consulter la documentation de MyDrive® Insight.

## 4.10.4 Liste des événements

**Tableau 38: Groupe 0x54FE**

|**Numéro**|**Nom**|**Cause**|**Solution**|
|---|---|---|---|
|4628|La fonction STO est activée.|La fonction Safe Torque Off a été activée.|Si la fonction STO est activée involontaire-<br>ment, vérifier les points suivants :<br>l<br>câblage d’entrée<br>l<br>activation externe<br>l<br>temporisation d’impulsion de test<br>externe|
||||l<br>paramètres de sécurité pertinents|

**Tableau 39: Groupe 0x61FF**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Nom</strong></th><th><strong>Cause</strong></th><th><strong>Solution</strong></th></tr>
<tr><td>4608</td><td>Panne interne</td><td>Une panne interne a été détectée dans le système de sécurité.</td><td>Redémarrer le système.<br>Si le problème persiste, contacter l’assistance à la clientèle de Danfoss.</td></tr>
<tr><td>4609</td><td>Panne d’E/S détectée</td><td>Une panne d’E/S a été détectée dans le système de sécurité. Voir les détails de l’événement pour plus d’informations.</td><td>Vérifier les connexions du circuit d’E/S de sécurité. En cas d’utilisation d’une impul-sion de test externe, s’assurer que la tem-porisation est conforme aux spécifications. Voir 3.1.6 Propriétés de la fonction STO.</td></tr>
<tr><td>4611</td><td>SS1</td><td>L’instance 1 d’arrêt de sécurité 1 a été acti-vée.</td><td>Si SS1 est activé involontairement, vérifier les points suivants :<br>• câblage d’entrée<br>• activation externe<br>• temporisation d’impulsion de test externe<br>• paramètres de sécurité pertinents</td></tr>
</table>
</div>

<span id="page-54"></span>

**Tableau 39: Groupe 0x61FF - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Nom</strong></th><th><strong>Cause</strong></th><th><strong>Solution</strong></th></tr>
<tr><td>4612</td><td>SS1</td><td>L’instance 2 d’arrêt de sécurité 1 a été acti-vée.</td><td>Si SS1 est activé involontairement, vérifier les points suivants :<br>• câblage d’entrée<br>• activation externe<br>• temporisation d’impulsion de test externe<br>• paramètres de sécurité pertinents</td></tr>
<tr><td>4613</td><td>Avertissement détecté</td><td>Panne non critique détectée. L’opération peut continuer.</td><td>Vérifier les journaux d’événements et les messages dans l’interface utilisateur pour plus d’informations.</td></tr>
<tr><td>4614</td><td>Acquittement de démarrage nécessaire</td><td>Un acquittement de démarrage est néces-saire.</td><td>Selon la configuration, l’acquittement peut être donné via :<br>• Entrée de sécurité<br>• MyDrive® Insight<br>• Interface de bus de terrain<br>• Panneau de commande</td></tr>
<tr><td>4615</td><td>Non-correspondance de la configuration</td><td>Le système de sécurité détecté est différent du système mis en service.</td><td>Si une unité de sécurité avancée est rem-placée, remettre le système en service.</td></tr>
<tr><td>4616</td><td>Aucun paramètre de sécu-rité valide disponible</td><td>Les paramètres de sécurité ne sont pas valides ou ne sont pas présents dans l’appareil.</td><td>Vérifier la configuration de sécurité dans MyDrive® Insight. S’assurer que toutes les étapes de configuration ont bien été véri-fiées et validées.<br>Une remise en service du module de sécu-rité est nécessaire.</td></tr>
<tr><td>4617</td><td>PsAlarmFdestAddMismatch</td><td>Non-correspondance de l’adresse de desti-nation de sécurité.</td><td>S’assurer que les adresses sur le PLC et le variateur correspondent.</td></tr>
<tr><td>4226</td><td>PsAlarmWdTimeout</td><td>Temporisation de communication avec<br>le module de sécurité. F_WD_Time ou F_WD_Time_2 elapsed.</td><td>Augmenter F_WD_Time ou F_WD_Time_2.</td></tr>
<tr><td>4633</td><td>Mise à jour du logiciel sur le module de sécurité</td><td>L’unité de sécurité avancée est en état de mise à jour du logiciel.</td><td>L’appareil reste dans un état de sécurité jusqu’à la fin de la mise à jour du logiciel.</td></tr>
<tr><td>4634</td><td>Réinitialiser aux réglages d’usine</td><td>Action de réinitialisation aux réglages d’usine déclenchée par l’utilisateur.</td><td>Une fois la réinitialisation aux réglages d’usine effectuée, la configuration de sécu-rité doit être recréée.</td></tr>
<tr><td>4635</td><td>Configuration de sécurité modifiée</td><td>Action de paramétrage de sécurité déclen-chée par l’utilisateur.</td><td>La configuration de sécurité a été modifiée. S’assurer que la configuration est correcte avant de continuer.<br>Des modifications majeures de la configu-ration de sécurité peuvent nécessiter un re-démarrage du système.</td></tr>
<tr><td>4636</td><td>Acquittement de panne d’E/S nécessaire</td><td>En raison de la configuration, un acquitte-ment d’E/S est nécessaire.</td><td>Si elle est activée, la fonction de sécurité peut nécessiter un acquittement pour poursuivre le fonctionnement après la sup-pression d’une panne de signal.</td></tr>
</table>
</div>

<span id="page-55"></span>

**Tableau 39: Groupe 0x61FF -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Nom</strong></th><th><strong>Cause</strong></th><th><strong>Solution</strong></th></tr>
<tr><td>4637</td><td>Acquittement STO néces-saire</td><td>En raison de la configuration, un acquitte-ment de la fonction STO est nécessaire.</td><td>Si elle est activée, la fonction de sécurité peut nécessiter un acquittement pour poursuivre le fonctionnement après la sup-pression d’une condition STO.</td></tr>
<tr><td>4650</td><td>Échec des contrôles de dé-pendance des paramètres</td><td>Échec des contrôles des paramètres de sé-curité.</td><td>S’assurer que la configuration de sécurité est valide. Les erreurs possibles peuvent être liées aux éléments suivants :<br>• mappage des signaux d’entrée<br>• mappage des signaux de sortie<br>• paramètres de synchronisation</td></tr>
<tr><td>4651</td><td>Vérification de la plage de paramètres</td><td>La valeur d’un paramètre est en dehors de la plage autorisée. L’identifiant de la va-riable est fourni en détail.</td><td>S’assurer que la valeur de la variable don-née est définie dans la plage autorisée.</td></tr>
<tr><td>4652</td><td>Échec d’étape de paramé-trage</td><td>Une tentative de modification des para-mètres de sécurité a échoué.</td><td>Vérifier s’il existe des informations dé-taillées dans MyDrive® Insight.<br>S’assurer que la modification des para-mètres de sécurité demandée est valide. Vérifier qu’aucune condition spéciale non liée au système de variateur, telle que la mise à jour du logiciel ou la mise en service du variateur, n’est active.<br>Essayer de redémarrer le système de varia-teur.<br>Si le problème persiste, contacter l’assistance à la clientèle de Danfoss.</td></tr>
<tr><td>4730</td><td>Informations</td><td>Informations supplémentaires de l’unité de sécurité avancée. Voir la section détaillée.</td><td>Le module de sécurité a émis une in-dication qui doit être communiquée à l’utilisateur. Plus de détails se trouvent dans la section concernant les détails de l’événement dans MyDrive® Insight.</td></tr>
</table>
</div>
