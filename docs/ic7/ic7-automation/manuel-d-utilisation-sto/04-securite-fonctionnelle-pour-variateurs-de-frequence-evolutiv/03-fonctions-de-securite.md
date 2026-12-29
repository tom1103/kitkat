# 4.3 Fonctions de sécurité

## 4.3.1 Vue d’ensemble des variateurs de fréquence avec STO et SS1-t (+BEF2)

Les variateurs de fréquence avec STO et SS1-t (+BEF2) offrent les fonctions de sécurité suivantes :

- Safe Torque Off (STO) selon la norme EN CEI 61800-5-2:2017.

- Catégorie d’arrêt 0, selon la norme EN CEI 60204-1:2018.

- Arrêt de sécurité 1 temporisé (SS1-t), selon la norme EN CEI 61800-5-2:2017.

- Catégorie d’arrêt 1, selon la norme EN CEI 60204-1:2018.

La fonction Safe Torque Off (STO) est un composant du système de contrôle de la sécurité. La fonction STO empêche l’unité de générer la puissance requise pour faire tourner le moteur.

Avec SS1-t, le moteur décélère dans un temps de décélération spécifié. La fonction STO est activée à la fin d’un temps de décélération.

Les fonctions de sécurité sont conçues et approuvées comme acceptables pour les exigences suivantes :

- Catégorie 3 de la norme EN ISO 13849-1

- Niveau de performance « e » selon la norme EN ISO 13849-1

- SIL 3 selon les normes CEI 61508 et EN 61800-5-2

Les fonctions sont disponibles pour les variateurs iC7 avec code plus de sécurité fonctionnelle +BEF2. Les révisions matérielles

spécifiques sont répertoriées dans l’annexe du certificat de sécurité fonctionnelle.

Les variateurs de fréquence sont équipés d’une entrée à deux canaux isolée galvaniquement et d’un signal de retour STO à des fins de diagnostic.

Toutes les entrées et sorties de commande sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension, sauf indication contraire.

**REMARQUE**

Sélectionner et appliquer correctement les composants du système de contrôle de la sécurité pour obtenir le niveau requis de sécurité fonctionnelle. Avant d’intégrer et d’utiliser la STO dans une installation, procéder à une analyse approfondie des risques de l’installation afin de déterminer si la fonctionnalité STO et les niveaux de sécurité sont appropriés et suffisants.

<span id="page-26"></span>

## 4.3.2 Activation de la fonction STO

La fonction STO est activée pour l’une des raisons suivantes :

- Demande externe.

- Violation d’une autre fonction de sécurité.

- Défaut détecté par le diagnostic interne.

La fonction d’arrêt de sécurité 1 (SS1-t) active la fonction STO lorsqu’une temporisation spécifique à l’application s’est écoulée (surveillance du temps).

Utiliser la fonction STO pour arrêter le variateur dans les situations nécessitant une fonction de sécurité. En mode d’exploitation normal lorsque la fonction STO n’est pas nécessaire, utiliser plutôt la fonction d’arrêt habituelle.

## 4.3.3 Configuration du comportement de redémarrage et d’acquittement

Les fonctions de sécurité peuvent être configurées pour exiger un acquittement des événements liés à la sécurité. Ces événements incluent la mise sous tension de l’appareil ou la désactivation d’une fonction de sécurité.

Les options de configuration sont les suivantes :

- Direct restart : Le passage à l’état opérationnel ne nécessite aucune action.

- Nonsafe Acknowledge required : Un acquittement via une entrée ou un bus de terrain non sécurisé sélectionné est requis.

- Safe Acknowledge required : Un acquittement via une entrée ou un bus de terrain de sécurité sélectionné est requis.

IMPORTANT : Si le problème persiste et que l’appareil reste en mode erreur, contacter Danfoss.

**REMARQUE**

La prévention par défaut de tout redémarrage imprévu après la désactivation de la fonction STO ne répond pas aux exigences SIL 2 ou SIL 3. Cela s’applique lors de la configuration du redémarrage manuel à l’aide du paramètre 7.3.1 Safe Torque Off Response.

- Si un redémarrage imprévu est critique pour l’installation, il doit être contrôlé par le biais de la fonction STO, aussi bien suite à

- l’activation de la fonction STO que dans le cadre de démarrages normaux, après un cycle de puissance par exemple.

- Si l’acquittement de la fonction STO fait partie de la fonction de sécurité, l’acquittement du démarrage manuel doit être défini par un paramètre général de sécurité fonctionnelle. Voir 4.4.2 <u>Paramètres généraux de sécurité fonctionnelle pour plus</u> d’informations sur le paramètre Manual startup acknowledge.

**ATTENTION**

Le comportement de redémarrage par défaut est réglé sur manuel (paramètre 7.3.1 Safe Torque Off Response = « Fault »).

Étant donné que le variateur démarre toujours dans un état de sécurité, l’acquittement du déclenchement de la fonction STO est également nécessaire après la mise sous tension de l’appareil.

- Cela peut être évité en sélectionnant le redémarrage automatique, qui efface l’état de sécurité une fois le démarrage terminé (paramètre 7.3.1 Safe Torque Off Response = « Warning »). Avant de passer en mode Automatique, s’assurer que les exigences de la norme EN ISO 12100:2011, paragraphe 6.3.3.2.5, sont respectées. L’acquittement manuel du démarrage peut également être défini par un paramètre général de sécurité fonctionnelle. Voir 4.4.2 <u>Paramètres généraux de sécurité fonctionnelle</u> pour plus d’informations.

### Arrêt de la fonction STO et reprise du fonctionnement normal

1. Supprimer la demande de fonction STO.

<span id="page-27"></span>

Selon la configuration, cela peut être réalisé en appliquant de nouveau une alimentation 24 V CC aux entrées de sécurité ou en supprimant la demande de fonction STO via le bus de terrain de sécurité.

2. Envoyer un signal de reset via le bus de terrain, l’E/S numérique ou le panneau de commande.

Régler la fonction STO sur Warning en réglant la valeur du paramètre 7.3.1 Safe Torque Off Response de la valeur par défaut Fault (reset manuel) à la valeur Warning (reset automatique). Warning signifie que la fonction STO prend fin et que le fonctionnement normal reprend dès que l’alimentation 24 V CC est appliquée aux entrées de sécurité. Aucun signal de reset n’est requis.

## 4.3.4 Propriétés des entrées de sécurité

Pour s’adapter facilement au système de sécurité, les entrées de sécurité présentent les propriétés suivantes :

- **Isolation galvanique des bornes** : Les borniers d’E/S de sécurité fonctionnelle sur la carte de commande comportent des entrées séparées isolées galvaniquement pour permettre, par exemple, d’intervertir les polarités des bornes d’entrée de sécurité comme indiqué dans l’Illustration 9 et l’Illustration 10.

- **Filtrage des impulsions de test** : Plusieurs modules de commande testent leurs sorties de sécurité à l’aide d’un diagramme d’impulsions de test (tests marche/arrêt) afin d’identifier les défauts causés par des courts-circuits ou des courts-circuits transversaux. Lors de l’interconnexion de l’entrée de sécurité du variateur et d’une sortie de sécurité du module de commande, le variateur peut répondre aux signaux d’essai. Un changement de signal pendant un diagramme d’impulsions de test est configuré avec le paramètre Stable Signal Time (Temps de signal stable) (plage de 1 à 5 000 ms). Les impulsions de test de la longueur configurée dans le paramètre Stable Signal Time (Temps de signal stable) sont ignorées sur les lignes d’entrée de sécurité. Il est également possible de filtrer les impulsions courtes, ce qui pourrait mener à l’activation incorrecte des fonctions de sécurité.

   - Voir <u>4.4.2 Paramètres généraux de sécurité fonctionnelle</u> pour plus d’informations sur le paramètre Stable Signal Time (Temps de signal stable).

**REMARQUE**

- Le temps de signal stable rallonge le temps de réponse de la fonction de sécurité. La fonction de sécurité est activée après l’expiration du temps de réponse.

- Si le signal envoyé à l’entrée de sécurité n’est pas stable, le variateur répond avec un défaut.

![](../_img/p0027-12.png){width=661px}

**Illustration 9: Filtrage des impulsions de test**

- **Tolérance d’entrée asynchrone** : Les signaux d’entrée aux bornes d’entrée de sécurité ne sont pas toujours synchrones. Si l’écart entre les deux signaux est supérieur à 500 ms, le variateur indique une panne d’E/S comme décrit dans le <u>4.10.2 Instances du signal de retour STO. Cette fonction ne temporise pas l’activation de la fonction de sécurité.</u>

<span id="page-28"></span>

![](../_img/p0028-01.png){width=661px}

*Illustration 10: Durée de l’écart*

## 4.3.5 Retour STO

Le retour STO est un signal de retour à canal unique qui peut être utilisé à des fins de diagnostic et pour indiquer qu’une fonction STO est active. Il peut aider à améliorer la sécurité au niveau du système, par exemple dans les cas de mise à niveau, où un retour diagnostique vers le système de sécurité est nécessaire.

**ATTENTION**

l Le signal de retour n’est pas conçu pour faire partie de la fonction de sécurité et n’a pas de niveau d’intégrité de sécurité.

**Tableau 17: Instances de retour STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État</strong></th><th><strong>État de retour</strong><sup>(1)</sup></th><th><strong>Informations complémentaires</strong></th></tr>
<tr><td>Fonction standard</td><td>Hors tension</td><td>Le moteur fonctionne et aucune fonction de sécurité n’est active. Le retour STO est hors tension.</td></tr>
<tr><td>L’état STO est atteint</td><td>Sous tension</td><td>La fonction STO est demandée et l’état de sécurité est atteint. L’état STO est atteint et la connexion à tous les modules de puis-sance est établie. La sortie STO est hors tension.</td></tr>
<tr><td>Configuration nécessaire</td><td>Hors tension</td><td>La configuration des entrées de sécurité doit être validée pour s’assurer que tous les modules de puissance ont atteint l’état d’entrée de sécurité. Les modules de puissance connectés font partie de la configuration, et sans configuration validée, l’entrée de sécurité ne peut pas supposer qu’une connexion est établie avec tous les modules de puissance.</td></tr>
<tr><td>Mise à jour du logiciel</td><td>Hors tension</td><td>Pendant la mise à jour du logiciel, l’état de la sortie de sécurité n’est pas fiable. La sortie STO est hors tension.</td></tr>
<tr><td>Programme d’amorçage et dé-marrage</td><td>Hors tension</td><td>Le programme d’amorçage ne communique pas et ne connaît pas l’état de la sortie STO des modules de puissance.<br>Au démarrage, la communication n’est pas encore établie et la carte d’entrée de sécurité ne connaît pas l’état de la sortie de sécu-rité des modules de puissance.</td></tr>
</table>
</div>

<span id="page-29"></span>

**Tableau 17: Instances de retour STO -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État</strong></th><th><strong>État de retour</strong><sup>(1)</sup></th><th><strong>Informations complémentaires</strong></th></tr>
<tr><td>Panne interne</td><td>Hors tension</td><td>Indique un problème grave, par exemple dans le circuit STO. On ne peut pas supposer que l’E/S de sécurité sait que toutes les sor-ties STO sont hors tension.</td></tr>
<tr><td>Panne fatale interne</td><td>Hors tension</td><td>Se déclenche lorsqu’un problème interne fatal s’est produit, par exemple un défaut de CPU ou de RAM. Le fonctionnement ne peut pas être garanti et on ne peut pas supposer que les sorties de sécurité peuvent être mises hors tension.</td></tr>
</table>
</div>

_1)_ Sous tension _: STO_FB+_ ⇨ _STO_FB- circuit fermé = flux de courant = logique « 0 » avec configuration de commande côté bas._ Hors tension _: STO_FB+_ ⇨ _STO_FB- circuit ouvert = pas de flux de courant = logique « 1 » avec configuration de commande côté bas._

||Alimentation<br>Dispositif de<br>sécurité externe||e30bi781.10|
|---|---|---|---|
|X31 S.INA+<br>X32 S.INA-<br>Entrées STO<br>X31 S.INB+<br>X32 S.INB–|R<br>R<br>R|X31 S.FB+<br>X32 S.FB–<br>Retour STO||

**Illustration 11: Exemple de retour STO pour les variateurs de fréquence iC7**

Il peut également être utilisé comme sortie digitale pour fournir un signal d’état. Dans ce cas, la charge peut être une entrée digitale d’un PLC.

![](../_img/p0029-07.png){width=682px}

**Illustration 12: Exemple de retour STO pour les variateurs de fréquence iC7**

Le retour STO fonctionne comme un contacteur qui se ferme dès que les deux canaux d’entrée STO sont mis hors tension.
