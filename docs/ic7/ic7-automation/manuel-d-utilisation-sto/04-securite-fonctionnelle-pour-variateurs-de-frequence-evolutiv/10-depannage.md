# 4.10 Dépannage

## 4.10.1 Voyants d’état

**Tableau 37: Voyants d’état**

|**LED**|**Couleur**|**État**|**Signification**|
|---|---|---|---|
|Prêt|Blanc|Inactif|Vérifier si :<br>l<br>Le variateur est hors tension.<br>l<br>Le variateur n’est pas prêt.|
|||Clignotement|Le variateur démarre.|
|||Fixe|Il n’y a pas de défauts actifs et le variateur est prêt à fonctionner.|
|Avertissement|Orange|Inactif|Il n’y a pas d’avertissement.|
|||Fixe|Le variateur n’est pas prêt à fonctionner. Vérifier si :<br>l<br>Une configuration de sécurité est requise.<br>l<br>Fonction STO active ou acquittement de la fonction STO<br>nécessaire.<br>l<br>Panne d’E/S ou acquittement de panne d’E/S nécessaire.<br>l<br>La réaction STO est configurée comme défaut (avec<br>application).|
|Défaut|Rouge|Inactif|Il n’y a pas de défauts actifs et le variateur est prêt à fonctionner.|
|||Fixe|Le variateur est en état de défaut. La condition de défaut peut<br>s’être déclenchée pour l’une des raisons suivantes :<br>l<br>Panne du module de puissance et du raccordement de la<br>commande<br>l<br>Erreurs matérielles ou logicielles dans le variateur|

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

|**Numéro**|**Nom**|**Cause**|**Solution**|
|---|---|---|---|
|4608|Panne interne|Une panne interne a été détectée dans le<br>système de sécurité.|Redémarrer le système.<br>Si le problème persiste, contacter<br>l’assistance à la clientèle de Danfoss.|
|4609|Panne d’E/S détectée|Une panne d’E/S a été détectée dans le<br>système de sécurité. Voir les détails de<br>l’événement pour plus d’informations.|Vérifier les connexions du circuit d’E/S de<br>sécurité. En cas d’utilisation d’une impul-<br>sion de test externe, s’assurer que la tem-<br>porisation est conforme aux spécifications.<br>Voir3.1.6<br>Propriétés de la fonction STO<br>.|
|4611|SS1|L’instance 1 d’arrêt de sécurité 1 a été acti-<br>vée.|Si SS1 est activé involontairement, vérifier<br>les points suivants :<br>l<br>câblage d’entrée<br>l<br>activation externe<br>l<br>temporisation d’impulsion de test<br>externe<br>l<br>paramètres de sécurité pertinents|

<span id="page-54"></span>

**Tableau 39: Groupe 0x61FF - (suite)**

|**Numéro**|**Nom**|**Cause**|**Solution**|
|---|---|---|---|
|4612|SS1|L’instance 2 d’arrêt de sécurité 1 a été acti-<br>vée.|Si SS1 est activé involontairement, vérifier<br>les points suivants :<br>l<br>câblage d’entrée<br>l<br>activation externe<br>l<br>temporisation d’impulsion de test<br>externe<br>l<br>paramètres de sécurité pertinents|
|4613|Avertissement détecté|Panne non critique détectée. L’opération<br>peut continuer.|Vérifier les journaux d’événements et les<br>messages dans l’interface utilisateur pour<br>plus d’informations.|
|4614|Acquittement de démarrage<br>nécessaire|Un acquittement de démarrage est néces-<br>saire.|Selon la configuration, l’acquittement peut<br>être donné via :<br>l<br>Entrée de sécurité<br>l<br>MyDrive® Insight<br>l<br>Interface de bus de terrain<br>l<br>Panneau de commande|
|4615|Non-correspondance de la<br>configuration|Le système de sécurité détecté est différent<br>du système mis en service.|Si une unité de sécurité avancée est rem-<br>placée, remettre le système en service.|
|4616|Aucun paramètre de sécu-<br>rité valide disponible|Les paramètres de sécurité ne sont pas<br>valides ou ne sont pas présents dans<br>l’appareil.|Vérifier la configuration de sécurité dans<br>MyDrive® Insight. S’assurer que toutes les<br>étapes de configuration ont bien été véri-<br>fiées et validées.<br>Une remise en service du module de sécu-<br>rité est nécessaire.|
|4617|PsAlarmFdestAddMismatch|Non-correspondance de l’adresse de desti-<br>nation de sécurité.|S’assurer que les adresses sur le PLC et le<br>variateur correspondent.|
|4226|PsAlarmWdTimeout|Temporisation de communication avec<br>le module de sécurité. F_WD_Time ou<br>F_WD_Time_2 elapsed.|Augmenter F_WD_Time ou F_WD_Time_2.|
|4633|Mise à jour du logiciel sur le<br>module de sécurité|L’unité de sécurité avancée est en état de<br>mise à jour du logiciel.|L’appareil reste dans un état de sécurité<br>jusqu’à la fin de la mise à jour du logiciel.|
|4634|Réinitialiser aux réglages<br>d’usine|Action de réinitialisation aux réglages<br>d’usine déclenchée par l’utilisateur.|Une fois la réinitialisation aux réglages<br>d’usine effectuée, la configuration de sécu-<br>rité doit être recréée.|
|4635|Configuration de sécurité<br>modifiée|Action de paramétrage de sécurité déclen-<br>chée par l’utilisateur.|La configuration de sécurité a été modifiée.<br>S’assurer que la configuration est correcte<br>avant de continuer.<br>Des modifications majeures de la configu-<br>ration de sécurité peuvent nécessiter un re-<br>démarrage du système.|
|4636|Acquittement de panne d’E/<br>S nécessaire|En raison de la configuration, un acquitte-<br>ment d’E/S est nécessaire.|Si elle est activée, la fonction de sécurité<br>peut nécessiter un acquittement pour<br>poursuivre le fonctionnement après la sup-<br>pression d’une panne de signal.|

<span id="page-55"></span>

**Tableau 39: Groupe 0x61FF -** (suite)

|**Numéro**|**Nom**|**Cause**|**Solution**|
|---|---|---|---|
|4637|Acquittement STO néces-<br>saire|En raison de la configuration, un acquitte-<br>ment de la fonction STO est nécessaire.|Si elle est activée, la fonction de sécurité<br>peut nécessiter un acquittement pour<br>poursuivre le fonctionnement après la sup-<br>pression d’une condition STO.|
|4650|Échec des contrôles de dé-<br>pendance des paramètres|Échec des contrôles des paramètres de sé-<br>curité.|S’assurer que la configuration de sécurité<br>est valide. Les erreurs possibles peuvent<br>être liées aux éléments suivants :<br>l<br>mappage des signaux d’entrée<br>l<br>mappage des signaux de sortie<br>l<br>paramètres de synchronisation|
|4651|Vérification de la plage de<br>paramètres|La valeur d’un paramètre est en dehors de<br>la plage autorisée. L’identifiant de la va-<br>riable est fourni en détail.|S’assurer que la valeur de la variable don-<br>née est définie dans la plage autorisée.|
|4652|Échec d’étape de paramé-<br>trage|Une tentative de modification des para-<br>mètres de sécurité a échoué.|Vérifier s’il existe des informations dé-<br>taillées dans MyDrive® Insight.<br>S’assurer que la modification des para-<br>mètres de sécurité demandée est valide.<br>Vérifier qu’aucune condition spéciale non<br>liée au système de variateur, telle que la<br>mise à jour du logiciel ou la mise en service<br>du variateur, n’est active.<br>Essayer de redémarrer le système de varia-<br>teur.<br>Si le problème persiste, contacter<br>l’assistance à la clientèle de Danfoss.|
|4730|Informations|Informations supplémentaires de l’unité de<br>sécurité avancée. Voir la section détaillée.|Le module de sécurité a émis une in-<br>dication qui doit être communiquée à<br>l’utilisateur. Plus de détails se trouvent<br>dans la section concernant les détails de<br>l’événement dans MyDrive® Insight.|
