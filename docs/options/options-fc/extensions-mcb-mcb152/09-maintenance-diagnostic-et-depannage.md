# 9 Maintenance, diagnostic et dépannage

## 9.1 Maintenance et entretien

## A T T E N T I O N

#### MODIFICATIONS DU MICROPROGRAMME

Seule la société Danfoss a l’autorisation de modifier le microprogramme. Si d’autres parties modifient le microprogramme, la garantie prend fin. De plus, la société Danfoss ne peut être tenue responsable des conséquences que les changements peuvent avoir sur la sécurité fonctionnelle.

## R E M A R Q U E

#### MISES À JOUR DU MICROPROGRAMME

Contacter Danfoss pour obtenir une mise à jour du microprogramme.

## A T T E N T I O N

#### MODIFICATIONS DE L’UNITÉ

Seule la société Danfoss a l’autorisation de modifier le matériel de l’option de sécurité. Si d’autres parties modifient l’unité, la garantie prend fin. De plus, la société Danfoss ne peut être tenue responsable des conséquences que les changements peuvent avoir sur la sécurité fonctionnelle.

## A T T E N T I O N

#### ENTRETIEN

Une fois par an, vérifier que l’option de sécurité fonctionne correctement afin d’assurer la sécurité de l’appareil. Lancer la vérification en testant la fonction de sécurité et en mettant hors/sous tension les options utilisées dans la chaîne de sécurité.

### 9.1.1 Test annuel

Conformément aux normes EN ISO 13849-1, EN CEI 62061 et EN CEI 61508, l’option de sécurité doit tester régulièrement ses circuits de sécurité pour s’assurer de leur fonctionnement correct. Il est obligatoire pour PL d ou SIL 2 de réaliser un test fonctionnel tous les 12 mois afin de détecter toute panne ou tout dysfonctionnement de la fonction STO. Cela est recommandé pour un PL ou un SIL inférieur. Après la connexion de l’alimentation, l’option de sécurité vérifie que ses circuits désactivent le couple à chaque fois que la fonction STO est sélectionnée. L’option de sécurité surveille la régularité des tests de ses circuits de sécurité au moyen d’un module de temps.

Au bout d’un an d’exploitation, le variateur affiche un message indiquant qu’un test annuel doit être effectué. Voici les types de test annuel disponibles :

- Test annuel de l’entrée digitale 1 : tester uniquement l’activation de l’entrée digitale 1. Aucune mise hors/sous tension n’est requise. Lorsque DI1 est réglée sur Désactivé, aucun test n’est nécessaire.

- Test annuel de l’entrée digitale 2 : tester uniquement l’activation de l’entrée digitale 2. Aucune mise hors/sous tension n’est requise. Lorsque DI2 est réglée sur Désactivé, aucun test n’est nécessaire.

- Test annuel PUST : mettre le variateur hors/sous tension, régler le paramètre 42-90 Redém. option de sécurité sur [1] Oui pour redémarrer l’option de sécurité, ou déclencher une erreur externe et appuyer sur [RESET].

<span id="page-55"></span>

![](_img/p0055-03.png){width=68px}

## 9.2 Réparations et dépannage

## A V E R T I S S E M E N T

#### RISQUE DE CHOC ÉLECTRIQUE

Les variateurs de fréquence contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation de réseau CA, à l’alimentation CC ou à la répartition de la charge. Si les réparations ou le dépannage ne sont pas réalisés par un personnel qualifié, cela peut entraîner la mort ou des blessures graves.

- Toujours déconnecter l’alimentation réseau du variateur avant de retirer l’option de sécurité.

- Seul un personnel qualifié est autorisé à dépanner l’option de sécurité.

Seule Danfoss est autorisée à réparer l’option de sécurité. Une option défectueuse doit être renvoyée à Danfoss.

### 9.2.1 Retrait de l’option de sécurité (FC 302 uniquement)

## R E M A R Q U E

Si l’option de sécurité n’est pas à l’état vierge initial lorsqu’elle est retirée, le variateur s’arrête avec l’alarme 84. Pour éviter ce comportement, régler l’option sur l’état vierge initial avant de la retirer. Pour cela, réinitialiser l’option de sécurité à l’aide du VLT® Motion Control Tool MCT 10. Pour plus d’informations, voir 6.1.3 Protection par mot de passe.

## R E M A R Q U E

Si le variateur détecte un changement de configuration matérielle, le LCP affiche l’alarme 67, Modif. option après une mise sous tension. Cette situation peut se produire après l’installation/le retrait d’une option, ou lorsqu’une option est défectueuse.

## R E M A R Q U E

Si le paramètre 14-89 Option Detection est réglé sur [0] Protect Option Config. et que le variateur détecte une modification de la configuration, le variateur s’arrête avec l’alarme 88, Option Detection après le démarrage. Ce comportement empêche toute modification imprévue des paramètres. Pour éviter l’alarme 88, régler le paramètre 14-89 Option Detection sur [1] Enable Option Change.

Avant de retirer l’option de sécurité, enregistrer tous les paramètres de l’option de sécurité et les réglages du dispositif en procédant de l’une des façons suivantes :

- Utiliser le logiciel de programmation du MCT 10, voir le manuel d’utilisation du VLT® Motion Control Tool MCT 10.

- Exécuter l’opération Copie LCP en sélectionnant [1] Lect.PAR.LCP au paramètre 0-50 Copie LCP. Cette opération copie les réglages existants des paramètres.

#### Procédure

**1.** Débrancher toutes les alimentations avant de retirer l’option.

**2.** Vérifier qu’aucune tension n’est présente.

**3.** Retirer l’option de sécurité en suivant les instructions figurant dans le chapitre Installation du manuel d’utilisation du VLT® AutomationDrive FC 301/FC 302 ou du VLT® Decentral Drive FCD 302.

## R E M A R Q U E

Si l’option de sécurité retirée est installée dans un autre variateur, le variateur émet un avertissement. L’utilisateur peut alors sélectionner la configuration de sécurité depuis le variateur ou l’option de sécurité.

<span id="page-56"></span>

![](_img/p0056-03.png){width=68px}

### 9.2.2 Remplacement de l’option de sécurité (FC 302 uniquement)

## A V E R T I S S E M E N T

#### RISQUE DE CHOC ÉLECTRIQUE

Les variateurs de fréquence contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation de réseau CA, à l’alimentation CC ou à la répartition de la charge. Si le remplacement de l’option de sécurité n’est pas réalisé par un personnel qualifié, cela peut entraîner la mort ou des blessures graves.

- Toujours déconnecter l’alimentation réseau du variateur avant de retirer l’option de sécurité.

- Seul un personnel qualifié est autorisé à retirer l’option de sécurité.

Lors du remplacement de l’option de sécurité, tenir compte des points suivants :

- Si la version du microprogramme a changé, les fonctions configurées et les paramètres définis peuvent ne plus être pris en charge ou peuvent avoir été modifiés. Adapter la configuration dans le VLT® Motion Control Tool MCT 10.

Utiliser l’un des modes suivants pour programmer l’option de sécurité après remplacement :

- Réinitialiser l’option de sécurité à l’état vierge initial de la façon décrite dans le manuel d’utilisation du VLT® Motion Control Tool MCT et reprogrammer l’option de sécurité en utilisant le MCT 10 comme lors de la première mise en service. Voir 5.1 Avant la mise en service et 5.2 Procédure de mise en service.

- Utiliser la fonctionnalité de non-correspondance des paramètres pour utiliser un paramètre existant réglé avec la nouvelle option de sécurité.

- Copier les paramètres de sécurité à l’aide du LCP graphique, INSÉRER XREF À 9.2.4 COPIE DE LA CONFIGURATION DES PARAMÈTRES DE SÉCURITÉ

## R E M A R Q U E

Protéger la configuration des paramètres de sécurité à partir des modifications en utilisant la protection par mot de passe. Par exemple, des modifications peuvent se produire en cas de non-correspondance des paramètres ou lors de la copie des paramètres à l’aide du LCP. Le paramètre 0-68 Safety Parameters Password et le paramètre 0-69 Password Protection of Safety Parameters permettent de configurer la protection des paramètres de sécurité par mot de passe. Cette protection est différente du mot de passe que le MCT 10 utilise. Pour plus d’informations, voir 7.2 Listes des paramètres.

## R E M A R Q U E

Si l’option de sécurité est remplacée par un modèle différent d’option de sécurité, par exemple, si le VLT® Safety OptionMCB 152 est remplacé par un VLT® Safety Option MCB 150 ou vice versa, le variateur s’arrête avec l’alarme 67, Modif. option ou l’alarme 88, Option Detection. Pour plus d’informations, voir 9.2.1 Retrait de l’option de sécurité (FC 302 uniquement).

### 9.2.3 Non-correspondance des paramètres de l’option de sécurité (FC 302 uniquement)

À chaque mise sous tension, la fonctionnalité de non-correspondance des paramètres vérifie si les paramètres de sécurité dans le variateur et l’option de sécurité sont différents. En cas de différence, par exemple après le remplacement de l’option de sécurité, il est possible de sélectionner l’une des configurations de paramètres de sécurité détectées valides en utilisant le formulaire SO Param. Selection sur le LCP.

![](_img/p0056-22.png){width=143px}

**Illustration 20: Formulaire SO Param. Selection**

Après avoir sélectionné l’un des ensembles de paramètres, régler ce dernier sur l’option de sécurité. Au cours de ce processus, l’option de sécurité enregistre une somme de contrôle avec l’ensemble de paramètres, ce qui permet d’identifier les paramètres d’option de sécurité en double. Les messages du LCP guident la procédure de transfert des paramètres.

<span id="page-57"></span>

![](_img/p0057-03.png){width=68px}

#### 9.2.3.1 Transfert de paramètres

Suivre cette procédure lors du remplacement de l’option de sécurité, en supposant que les paramètres de sécurité du variateur comportent les valeurs qui conviennent.

#### Procédure

**1.** Sélectionner VLT.

**2.** Le cas échéant, saisir le mot de passe pour la configuration de l’option de sécurité en cours de copie. Voir la description du paramètre 0-68 Safety Parameters Password et du paramètre 0-69 Password Protection of Safety Parameters dans 7.2.7 Groupe de paramètres 0-6*Mot de passe.

**3.** Le LCP affiche le message SO Data Confirmation.

**4.** Appuyer sur OK pour remplacer les paramètres de sécurité de l’option de sécurité.

**5.** Selon la configuration réelle des paramètres de sécurité, un signal de reset vers l’option de sécurité peut être nécessaire. Pour plus d’informations sur la fonctionnalité de reset, voir 6.3 Mode de reset.

**6.** Lancer un test de mise en service afin de vérifier que la bonne configuration des paramètres de sécurité est transférée vers l’option de sécurité. Voir 5.5 Essai de mise en service.Utiliser le rapport d’essai de la mise en service pour la configuration des paramètres de sécurité en cours de transfert.

En cas de remplacement du variateur, utiliser la même fonctionnalité et sélectionner SO à l’étape 1 plutôt que VLT.

### 9.2.4 Copie de la configuration des paramètres de sécurité

Le variateur permet de copier les paramètres de sécurité à l’aide du LCP. Cette fonctionnalité permet de configurer un variateur différent avec exactement la même configuration des paramètres de sécurité sans utiliser le VLT® Motion Control Tool MCA 10. Suivre cette procédure pour copier une configuration prédéfinie des paramètres de sécurité d’un variateur à un autre.

#### Procédure

**1.** Au paramètre 0-50 Copie LCP, sélectionner [1] Lect.PAR.LCP.

**2.** Surveiller le processus de chargement sur la barre de progression. **3.** Installer le LCP contenant tous les paramètres copiés sur le variateur devant être mis à jour.

**4.** Sélectionner l’une des options suivantes :

   - [2] Ecrit.PAR. LCP au paramètre 0-50 Copie LCP pour copier tous les paramètres du variateur, notamment les paramètres de sécurité.

   - [9] Safety Par. from LCP au paramètre 0-50 Copie LCP pour copier uniquement la configuration des paramètres de sécurité.

**5.** Poursuivre les étapes 2-6 dans 9.2.3.1 Transfert de paramètres pour terminer le processus de copie des paramètres de sécurité.

#### Exemple

Se reporterà 5.7 Exemples de configuration de mise en service pour avoir un exemple de configuration de la mise en service par copie LCP.

## 9.3 Conditions d’erreur

Le VLT® Safety OptionMCB 152 fait la distinction entre les types d’erreurs suivants :

- Erreurs internes

- Erreurs externes

**Tableau 16: Types d’erreur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type d’erreur</strong></th><th><strong>Description</strong></th><th><strong>Effet sur le système</strong></th><th><strong>Condition de réinitialisation</strong></th></tr>
<tr><td>Erreur interne</td><td>Erreur exceptionnellement grave causée par le pro-gramme exécuté dans l’option de sécurité. La séquence de programme cyclique n’est plus possible pour des rai-sons de sécurité. Le système entre dans l’état de sécurité défini.</td><td>La sortie S37 est désacti-vée.</td><td>Reset possible en mettant le variateur hors/sous tension ou en redémarrant l’op-tion de sécurité via le paramètre 42-90 Re-dém. option de sécurité.</td></tr>
<tr><td>Erreur externe</td><td>Erreur fonctionnelle causée par un procédé externe. Les deux systèmes continuent à fonctionner de façon cycli-que et répondent à toutes les demandes issues des in-</td><td>La sortie S37 est désacti-vée.</td><td>Appliquer un signal de reset à l’option de sécurité via l’entrée digitale 2, la touche [Reset] ou le bus de terrain. Pour plus d’in-</td></tr>
</table>
</div>

<span id="page-58"></span>

![](_img/p0058-02.png){width=68px}

### Guide d'installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type d’erreur</strong></th><th><strong>Description</strong></th><th><strong>Effet sur le système</strong></th><th><strong>Condition de réinitialisation</strong></th></tr>
<tr><td></td><td>terfaces de communication. La détection du procédé ex-terne est également maintenue. Le système entre dans l’état de sécurité défini.</td><td></td><td>formations sur la fonctionnalité de reset, voir 6.3 Mode de reset.</td></tr>
</table>
</div>

### 9.3.1 Description des erreurs

**Tableau 17: Erreurs 72–76**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="4"><strong>Indications LED</strong></th></tr>
<tr><td></td><td></td><td><strong>Raison</strong></td><td><strong>Action</strong></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED3</strong></td><td><strong>LED4</strong></td></tr>
<tr><td>72</td><td>Erreur in-terne : Er-reur du proces-seur. Réaction : STO</td><td rowspan="3">–</td><td rowspan="3">Réaliser l’une des actions suivantes :<br>• Mettre le variateur hors/sous tension.<br>• Redémarrer l’option de sécurité via le paramè-tre 42-90 Redém. option de sécurité.<br>• Si le problème persiste, contacter Danfoss.</td><td rowspan="5" colspan="2">L’état de la LED1 et de la LED2 dépend de l’état de fonction de sécurité attribué aux entrées digitales 1 et 2.</td><td rowspan="5">Si le bus de ter-rain est activé, l’état de la LED3 dépend de l’état du bus de terrain de sécurité. Sinon, la LED3 est éteinte.</td><td rowspan="5">Rouge, en con-tinu.</td></tr>
<tr><td>73</td><td>Erreur in-terne : Commu-tateur de sortie de sécurité 1. Réaction : STO</td></tr>
<tr><td>74</td><td>Erreur in-terne : Commu-tateur de sortie de sécurité 2. Réaction : STO</td></tr>
<tr><td>75</td><td>Erreur in-terne : En-trée digi-tale 2 en PUST. Réaction : STO</td><td>• L’entrée de sécurité rac-cordée à l’entrée digi-tale 2 pré-sente des ni-veaux de signal illé-gaux.<br>• Capteur cassé</td><td>• Vérifier que la configu-ration de l’entrée digi-tale 2, paramètre 42-21 Type, est définie cor-rectement ou que le capteur connecté est installé conformément à la spécification.<br>• Rallonger la durée de l’écart sur l’entrée de sécurité en utilisant le module Safe du VLT® Motion Control MCT 10.</td></tr>
<tr><td>76</td><td>Erreur in-terne : En-</td><td>• L’entrée de sécurité rac-</td><td>• Vérifier que la configu-ration de l’entrée digi-</td></tr>
</table>
</div>

<span id="page-59"></span>

![](_img/p0059-02.png){width=68px}

### Guide d'installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="3"><strong>Indications LED</strong></th></tr>
<tr><td></td><td>trée digi-tale 1 en PUST. Réaction : STO</td><td>cordée à l’entrée digi-tale 1 pré-sente un ni-veau de sig-nal illégal.<br>• Capteur cassé</td><td>tale 1, paramètre 42-21 Type, sous-indice [0], est définie correcte-ment ou que le capteur connecté est installé conformément à la spécification.<br>• Rallonger la durée de l’écart sur l’entrée de sécurité en utilisant le module Safe du VLT® Motion Control Tool MCT 10.</td><td></td><td></td><td></td></tr>
</table>
</div>

**Tableau 18: Erreurs 77–83**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="4"><strong>Indications LED</strong></th></tr>
<tr><td></td><td></td><td><strong>Raison</strong></td><td><strong>Action</strong></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED3</strong></td><td><strong>LED4</strong></td></tr>
<tr><td>77</td><td>Erreur in-terne : Non-corre-spondance CRC des données de sécurité intégrée. Réaction : STO</td><td>Le CRC de l’op-tion de sécur-ité ne corre-spond pas à la valeur de CRC enregistrée dans le varia-teur.</td><td>Configurer l’option de sé-curité à l’aide du module Safe du MCT 10 ou en utilisant CRC select/Copie LCP</td><td rowspan="4" colspan="2">L’état de la LED1 et de la LED2 dépend de l’état de fonction de sécurité attribué aux en-trées digitales 1 et 2.</td><td rowspan="4">Si le bus de ter-rain est activé, l’état de la LED3 dépend de l’état du bus de ter-rain de sécurité. Sinon, la LED3 est éteinte.</td><td rowspan="4">Rouge, en con-tinu.</td></tr>
<tr><td>78</td><td>Erreur in-terne : Ca-nal de communi-cation S1 S2. Réaction : STO</td><td rowspan="3">Erreur excep-tionnellement grave causée par le pro-gramme exé-cuté dans l’op-tion de sécur-ité.</td><td rowspan="3">Réaliser l’une des actions suivantes :<br>• Mettre le variateur hors/sous tension.<br>• Redémarrer l’option de sécurité via le par-amètre 42-90 Redém. option de sécurité.<br>• Si le problème per-siste, contacter Dan-foss.</td></tr>
<tr><td>80</td><td>Erreur in-terne : Pas de commu-nication CAN. Réaction : STO</td></tr>
<tr><td>81</td><td>Erreur in-terne : Sous-ten-sion Vuc1. Réaction : STO</td></tr>
</table>
</div>

<span id="page-60"></span>

![](_img/p0060-01.png){width=68px}

### Guide d'installation

### Maintenance, diagnostic et dépannage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="3"><strong>Indications LED</strong></th></tr>
<tr><td>82</td><td>Erreur in-terne : Sur-tension Vuc1. Réaction : STO</td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td></tr>
<tr><td>83</td><td>Erreur in-terne : Sous-ten-sion 24 V E/S. Réaction : STO</td></tr>
</table>
</div>

**Tableau 19: Erreurs 84–89**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="4"><strong>Indications LED</strong></th></tr>
<tr><td></td><td></td><td><strong>Raison</strong></td><td><strong>Action</strong></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED3</strong></td><td><strong>LED4</strong></td></tr>
<tr><td>84</td><td>Erreur in-terne : Surten-sion 24 V E/S. Réaction : STO</td><td rowspan="4">Erreur excep-tionnellement grave causée par le pro-gramme exé-cuté dans l’op-tion de sécur-ité.</td><td rowspan="4">Réaliser l’une des actions suivantes :<br>• Mettre le variateur hors/sous tension.<br>• Redémarrer l’option de sécurité via le paramè-tre 42-90 Redém. option de sécurité.<br>• Si le problème persiste, contacter Danfoss.</td><td rowspan="4" colspan="2">L’état de la LED1 et de la LED2 dépend de l’état de fonction de sécurité attribué aux en-trées digitales 1 et 2.</td><td rowspan="4">Si le bus de ter-rain est activé, l’état de la LED3 dépend de l’état du bus de ter-rain de sécurité. Sinon, la LED3 est éteinte.</td><td rowspan="4">Rouge, en con-tinu.</td></tr>
<tr><td>85</td><td>Erreur in-terne : Sous-ten-sion Vuc2. Réaction : STO</td></tr>
<tr><td>86</td><td>Erreur in-terne : Surten-sion Vuc2. Réaction : STO</td></tr>
<tr><td>87</td><td>Erreur in-terne : Sous-ten-sion int5v. Réaction : STO</td></tr>
</table>
</div>

<span id="page-61"></span>

![](_img/p0061-02.png){width=68px}

### Guide d'installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="3"><strong>Indications LED</strong></th></tr>
<tr><td>88</td><td>Erreur in-terne : Surten-sion int5v. Réaction : STO</td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td></tr>
<tr><td>89</td><td>Erreur in-terne : Er-reur mémoire S2. Réaction : STO</td></tr>
</table>
</div>

**Tableau 20: Erreurs 90–96**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="4"><strong>Indications LED</strong></th></tr>
<tr><td></td><td></td><td><strong>Raison</strong></td><td><strong>Action</strong></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED3</strong></td><td><strong>LED4</strong></td></tr>
<tr><td>90</td><td>Erreur in-terne : Er-reur mém-oire S1. Réaction : STO</td><td rowspan="5">Erreur excep-tionnellement grave causée par le pro-gramme exé-cuté dans l’op-tion de sécur-ité.</td><td rowspan="5">Réaliser l’une des actions suivantes :<br>• Mettre le variateur hors/sous tension.<br>• Redémarrer l’option de sécurité via le para-mètre 42-90 Redém. option de sécurité.<br>• Si le problème per-siste, contacter Dan-foss.</td><td rowspan="5" colspan="2">L’état de la LED1 et de la LED2 dépend de l’état de fonction de sécurité attribué aux entrées digitales 1 et 2.</td><td rowspan="5">Si le bus de ter-rain est activé, l’état de la LED3 dépend de l’état du bus de terrain de sécur-ité. Sinon, la LED3 est éteinte.</td><td rowspan="5">Rouge, en con-tinu.</td></tr>
<tr><td>91</td><td>Erreur in-terne : Sous-ten-sion Vuc2 PLL. Réaction : STO</td></tr>
<tr><td>92</td><td>Erreur in-terne : Sur-tension Vuc2 PLL. Réaction : STO</td></tr>
<tr><td>93</td><td>Erreur in-terne : Sous-ten-sion Vuc2 Core. Réaction : STO</td></tr>
<tr><td>94</td><td>Erreur in-terne : Sur-</td></tr>
</table>
</div>

<span id="page-62"></span>

![](_img/p0062-01.png){width=68px}

### Guide d'installation

### Maintenance, diagnostic et dépannage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="3"><strong>Indications LED</strong></th></tr>
<tr><td></td><td>tension Vuc2 Core. Réaction : STO</td><td rowspan="3"></td><td rowspan="3"></td><td rowspan="3"></td><td rowspan="3"></td><td rowspan="3"></td></tr>
<tr><td>95</td><td>Erreur in-terne : Sous-ten-sion Vuc2 SDRAM. Réaction : STO</td></tr>
<tr><td>96</td><td>Erreur in-terne : Sur-tension Vuc2 SDRAM. Réaction : STO</td></tr>
</table>
</div>

**Tableau 21: Erreurs 98–113**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="4"><strong>Indications LED</strong></th></tr>
<tr><td></td><td></td><td><strong>Raison</strong></td><td><strong>Action</strong></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED3</strong></td><td><strong>LED4</strong></td></tr>
<tr><td>98</td><td>Erreur in-terne : Version de fichier de personnal-isation in-valide. Réaction : STO</td><td>La version du fich-ier de personnali-sation de l’option de sécurité enre-gistrée dans l’EE-PROM ne corre-spond pas au fich-ier de personnali-sation pris en charge par la ver-sion logicielle de l’option de sécur-ité.</td><td>Procéder à une nou-velle configuration avec le module Safe du MCT 10 qui prend en charge la version logicielle de l’option de sécurité.</td><td rowspan="3" colspan="2">L’état de la LED1 et de la LED2 dépend de l’état de fonction de sécurité attrib-ué aux entrées digitales 1 et 2.</td><td rowspan="3">Si le bus de ter-rain est activé, l’état de la LED3 dépend de l’état du bus de terrain de sécurité. Sinon la LED3 est éteinte.</td><td rowspan="3">Rouge, en continu</td></tr>
<tr><td>100</td><td>Erreur in-terne : Op-tion de bus de ter-rain inva-lide. Réaction : STO</td><td>L’option actuelle du bus de terrain n’est pas prise en charge.</td><td>Vérifier que l’option de bus de terrain répond aux exigences de la ver-sion du logiciel. Une mise à jour du logiciel de l’option du bus de terrain peut être néc-essaire.</td></tr>
<tr><td>101</td><td>Erreur in-terne : Er-reur maté-rielle PSD.</td><td>Présence d’une erreur sur le maté-riel PSD.</td><td>Réaliser l’une des ac-tions suivantes :</td></tr>
</table>
</div>

<span id="page-63"></span>

![](_img/p0063-02.png){width=68px}

### Guide d'installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Descrip-tion</strong></th><th></th><th></th><th colspan="4"><strong>Indications LED</strong></th></tr>
<tr><td></td><td>Réaction : STO</td><td></td><td>• Mettre le variateur hors/sous tension.<br>• Redémarrer l’option de sécurité via le paramètre 42-90 Re-dém. option de sé-curité.<br>• Si le problème per-siste, contacter Danfoss.</td><td colspan="2"></td><td rowspan="2"></td><td></td></tr>
<tr><td>113</td><td>Erreur ex-terne de l’entrée digitale 1. Réaction : STO</td><td>• L’entrée de sécurité rac-cordée à l’en-trée digitale 1 présente un niveau de sig-nal illégal.<br>• Capteur cassé</td><td>• Vérifier que la con-figuration de l’en-trée digitale 1, para-mètre 42-21 Type, sous-indice [0], est définie correcte-ment ou que le cap-teur connecté est installé conformé-ment à la spécifica-tion.<br>• Rallonger la durée de l’écart sur l’en-trée digitale 1 en utilisant le module Safe du VLT® Mo-tion Control Tool MCT 10.</td><td>Rouge, en continu</td><td>L’état dé-pend de l’état de fonction de sécurité at-tribué à l’en-trée digitale 2.</td><td>Rouge cligno-tant, cycle (allumé pendant 500 ms, éteint pendant 500 ms).</td></tr>
</table>
</div>

**Tableau 22: Erreurs 114–121**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Description</strong></th><th></th><th></th><th colspan="4"><strong>Indications LED</strong></th></tr>
<tr><td></td><td></td><td><strong>Raison</strong></td><td><strong>Action</strong></td><td><strong>LED1</strong></td><td><strong>LED2</strong></td><td><strong>LED3</strong></td><td><strong>LED4</strong></td></tr>
<tr><td>114</td><td>Erreur externe de l’entrée digi-tale 2.<br>Réaction : STO</td><td>• L’entrée de sécurité rac-cordée à l’en-trée digitale 2 présente un niveau de signal illégal.<br>• Capteur cassé</td><td>• Vérifier que la configuration de l’entrée digi-tale 1, paramè-tre 42-21 Type, sous-indice [0], est définie cor-rectement ou que le capteur connecté est in-stallé conformé-ment à la spéci-fication.<br>• Rallonger la du-rée de l’écart sur l’entrée digitale 1 en utilisant le module Safe du</td><td>L’état dé-pend de l’état de fonction de sécurité at-tribué à l’en-trée digitale 1.</td><td>Rouge, en continu.</td><td>Si le bus de terrain est activé, l’état de la LED3 dépend de l’état du bus de ter-rain de sé-curité. Si-non la LED3 est éteinte.</td><td>Rouge clignotant, cycle (al-lumé pendant 500 ms, éteint pendant 500 ms).</td></tr>
</table>
</div>

<span id="page-64"></span>

![](_img/p0064-02.png){width=68px}

### Guide d'installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° d’er-reur</strong></th><th><strong>Description</strong></th><th></th><th></th><th colspan="4"><strong>Indications LED</strong></th></tr>
<tr><td></td><td></td><td></td><td>VLT® Motion Control Tool MCT 10.</td><td></td><td></td><td></td><td></td></tr>
<tr><td>119</td><td>Erreur externe : Non-corre-spondance de l’adresse de destination du bus de terrain de sécurité. Réaction : STO</td><td>L’adresse de des-tination sur le bus de terrain de sécurité est inva-lide.</td><td>S’assurer que les adresses sur le PLC et l’option de sécur-ité correspondent.</td><td rowspan="3" colspan="2">L’état de la LED1 et de la LED2 dépend de l’état de fonction de sécurité attribué aux en-trées digitales 1 et 2.</td><td rowspan="3" colspan="2">Rouge clignotant (allumé/éteint pendant 500 ms).</td></tr>
<tr><td>120</td><td>Erreur externe : Non-corre-spondance du télégramme du bus de terrain de sécurité. Réaction : STO</td><td>Le télégramme du bus de terrain de sécurité est in-valide.</td><td>Vérifier les réglages du format du télé-gramme dans l’API de sécurité et l’op-tion de sécurité.</td></tr>
<tr><td>121</td><td>Erreur de con-figuration PRO-FIsafe. Réaction : STO</td><td>La configuration PROFIsafe est in-valide.</td><td>Vérifier les réglages de l’option de sé-curité et du PLC.</td></tr>
</table>
</div>

## 9.4 Messages du LCP

Toutes les erreurs survenues dans l’option de sécurité sont indiquées sur le variateur.

Les options suivantes sont disponibles pour des diagnostics détaillés et la détection des erreurs :

- Les LED à l’avant de l’option de sécurité fournissent des informations sur les états d’exploitation. Elles indiquent l’état de l’option, p. ex. les fonctions de sécurité actives, les pannes et les avertissements, le cas échéant.

- Des textes ou des informations sur le LCP via le bus indiquent l’état des fonctions de sécurité, p. ex. STO.

Les messages suivants s’affichent en mode en ligne dans le VLT® Motion Control Tool MCT 10 :

- État de l’option de sécurité.

- Erreurs internes et externes et conseils de dépannage correspondants.

Pour configurer le LCP afin d’afficher les informations spécifiques à l’option de sécurité, utiliser les paramètres du groupe de paramètres 0-2* Ecran LCP.

Les paramètres compris entre le paramètre 0-20 Affich. ligne 1.1 petit et le paramètre 0-22 Affich. ligne 1.3 petit présentent les options suivantes :

- Paramètre 42-82 Mot de contrôle de sécurité

- Paramètre 42-83 Mot d’état de sécurité

- Paramètre 42-85 Fonc. de sécurité active

Les paramètres compris entre le paramètre 0-23 Affich. ligne 2 grand et le paramètre 0-24 Affich. ligne 3 grand présentent les options suivantes :

- Paramètre 42-82 Mot de contrôle de sécurité

- Paramètre 42-83 Mot d’état de sécurité

- Paramètre 42-86 Info option de sécurité

<span id="page-65"></span>

![](_img/p0065-02.png){width=68px}

### Guide d'installation

### 9.4.1 Messages d’état du LCP

Cette section décrit les messages d’état du LCP associés au VLT® Safety OptionMCB 152. L’ensemble de messages diffère en fonction de l’activation ou non d’un bus de terrain de sécurité. Les messages, qui sont affichés quel que soit l’état du bus de terrain de sécurité, sont indiqués dans le Tableau 23.Les messages, qui sont uniquement affichés lorsque le bus de terrain de sécurité est désactivé, sont indiqués dans le Tableau 24.

**Tableau 23: Messages du LCP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Message du LCP</strong></th><th><strong>Description</strong></th></tr>
<tr><td>!</td><td>La fonction de sécurité a été activée via une entrée digitale ou PROFIsafe.</td></tr>
<tr><td>!</td><td>L’origine de la condition de sécurité a cessé mais l’option de sécurité est en attente du signal de reset pour poursuivre le fonctionnement normal. Le LCP affiche ce message uniquement si le comportement de redémarrage manuel est sélectionné pour l’entrée digitale. Le LCP n’affiche pas ce message lorsque le mot de contrôle PROFIsafe active la fonction de sécurité, car la configuration PROFIsafe utilise un comportement de redémarrage automatique.</td></tr>
<tr><td>!</td><td>Le LCP affiche ce message après avoir réinitialisé l’option de sécurité à l’aide du VLT® Motion Control Tool MCT 10. Après le reset, l’option de sécurité est réglée sur l’état vierge initial. Pour plus d’informa-tions, voir 6.1.3 Protection par mot de passe.</td></tr>
<tr><td>!</td><td>Le LCP affiche ce message lorsque l’option de sécurité détecte une erreur externe. Le LCP affiche le nu-méro de l’erreur. Pour plus d’informations sur les erreurs et les solutions possibles, consulter 9.3.1 De-scription des erreurs. Pour reprendre le fonctionnement normal, vérifier que l’origine de l’erreur a cessé et réinitialiser l’option de sécurité.</td></tr>
<tr><td>!</td><td>Le LCP affiche ce message lorsque l’option de sécurité détecte une erreur interne. Le LCP affiche le nu-méro de l’erreur. Pour plus d’informations sur les erreurs et les solutions possibles, consulter 9.3.1 De-scription des erreurs. Pour reprendre le fonctionnement normal, vérifier que la source de l’erreur a cessé et lancer un cycle d’activation/désactivation de l’option de sécurité.</td></tr>
<tr><td>!</td><td>Le LCP affiche ce message lorsque l’option de sécurité détecte un problème et ne peut pas le gérer comme une erreur interne ou externe. Une action manuelle de l’utilisateur est requise dans cette situa-tion. Cette situation peut survenir dans les cas suivants :<br>• La temporisation PUST (autotest de mise sous tension) a expiré (paramètre 42-87 Temps restant avant test manuel indice [0]). Pour reprendre le fonctionnement normal, mettre l’option de sécurité hors/sous tension, mettre le variateur hors/sous tension, redémarrer l’option de sécurité via le para-mètre 42-90 Redém. option de sécurité ou déclencher une erreur externe et appuyer sur [Reset].<br>• La temporisation hors ligne pour l’entrée digitale 1 a expiré (paramètre 42-87 Temps restant avant test manuel indice [2]). Tester l’entrée digitale 1 en l’activant.<br>• La temporisation hors ligne pour l’entrée digitale 2 a expiré (paramètre 42-87 Temps restant avant test manuel indice [3]). Tester l’entrée digitale 2 en l’activant.<br>Pour configurer le LCP pour qu’il indique un message dédié pour chaque avertissement, sélectionner le paramètre 42-86 Info option de sécurité dans le paramètre 0-23 Affich. ligne 2 grand ou dans le paramètre 0-24 Affich. ligne 3 grand.</td></tr>
</table>
</div>

<span id="page-66"></span>

![](_img/p0066-02.png){width=68px}

### Guide d'installation

**Tableau 24: Messages du LCP, Bus de terrain de sécurité désactivé**

![](_img/p0066-05.png){width=663px}

## R E M A R Q U E

Lorsque l’option de sécurité indique une erreur ou un avertissement, le LCP affiche l’avertissement Safe Option Failure [W252] si l’avertissement n’est pas remplacé par une alarme prioritaire. Comme solution possible, vérifier la connexion entre la borne S12 de l’option de sécurité et la borne 37 de la carte de commande.

<span id="page-67"></span>

![](_img/p0067-03.png){width=68px}
