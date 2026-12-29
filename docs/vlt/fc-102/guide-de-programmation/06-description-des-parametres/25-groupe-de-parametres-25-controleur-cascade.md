# 6.25 Groupe de paramètres 25- Contrôleur cascade

## 6.25.1 Présentation des paramètres du contrôleur de cascade

Paramètres de configuration du contrôleur de cascade de base pour le contrôle séquentiel de plusieurs pompes. Pour obtenir une description davantage orientée sur l’application et des exemples de câblage, voir la section _Exemples d’applications, Contrôleur de cascade_ dans le manuel de configuration.

Pour configurer le contrôleur de cascade selon le système réel et la stratégie de contrôle requise, observer la séquence commençant par le _groupe de paramètres 25-0* Régl. système_ et en continuant avec le _groupe de paramètres 25-5* Réglages alternance_ . Ces paramètres peuvent normalement être réglés à l’avance. Les paramètres des _groupes de paramètres 25-2* Régl. larg. bande_ et _25-4* Réglages démarr._ dépendent souvent de la dynamique du système et du réglage final à apporter lors de la mise en service de l’installation.

<span id="page-556"></span>

**REMARQUE**

Le contrôleur de cascade est supposé fonctionner en boucle fermée commandée par le régulateur PI intégré ([3] Boucle fermée sélectionné au paramètre 1-00 Mode Config.). Si [0] Boucle ouverte est sélectionné au paramètre 1-00 Mode Config., toutes les pompes à vitesse fixe s’arrêtent, mais la pompe à vitesse variable est toujours commandée par le variateur, cependant dans une configuration en boucle ouverte.

![](../_img/p0556-03.png){width=682px}

**Illustration 101: Exemple de configuration du contrôleur de cascade**

## 6.25.2 25-0* Régl. système

#### 25-00 Contrôleur cascade

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Convient à une exploitation de systèmes composés de plusieurs dispositifs (pompe/ventilateur), où la capacité est adaptée à la charge réelle via une commande de vitesse associée à un contrôle d’activation/désactivation des dispositifs. Pour simplifier, seuls les systèmes de pompe sont décrits. Pour activer la fonctionnalité du contrôleur de cascade, régler le paramètre 1-00 Mode Config. sur l’option [3] Boucle fermée.

<span id="page-557"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td>Le contrôleur de cascade est inactif. Tous les relais intégrés affectés aux moteurs de pompe de la fonction Cascade ne sont plus alimentés. Si une pompe à vitesse variable est directement connectée au variateur (non commandée par un relais intégré), cet ensemble pompe/ventilateur est commandé comme un système à une seule pompe.</td></tr>
<tr><td>[1]</td><td>Activé</td><td>Le contrôleur de cascade est actif et démarre/arrête la pompe en fonction de la charge du système.</td></tr>
<tr><td>25-02 Démar. mot.</td><td></td><td></td></tr>
<tr><td>Valeur par défaut :</td><td>[0] Démar. secteur</td><td>Type de paramètre : Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion : –</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant Faux<br>l’exploitation :</td></tr>
</table>
</div>

Les moteurs sont reliés directement au réseau à l’aide d’un contacteur ou d’un démarreur progressif. Lorsque la valeur du paramètre 25-02 Démar. mot. est réglée sur une option autre que [0] Démar. secteur, le paramètre 25-50 Altern.pompe princ. est automatiquement défini sur le réglage par défaut [0] Démar. secteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Démar. secteur</td><td>Chaque pompe à vitesse fixe est directement connectée au réseau via un contacteur.</td></tr>
<tr><td>[1]</td><td>Démarreur progressif</td><td>Chaque pompe à vitesse fixe est reliée au réseau via un démarreur progressif.</td></tr>
<tr><td>[2]</td><td>Étoile/triangle</td><td>Les pompes à vitesse fixe raccordées à des démarreurs étoile/triangle se déclenchent de la même façon que les pompes raccordées aux démarreurs progressifs. Elles s’arrêtent de la même façon que les pompes raccordées directement au réseau.</td></tr>
<tr><td>25-04 Cycle pompe</td><td></td><td></td></tr>
<tr><td>Valeur par défaut :</td><td>[0] Next in order</td><td>Type de paramètre : Option</td></tr>
<tr><td>Dépend de la taille :</td><td>Tous les process</td><td>Indice de conversion : –</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant Vrai<br>l’exploitation :</td></tr>
</table>
</div>

Pour que les pompes à vitesse fixe présentent le même nombre d’heures d’exploitation, il est possible de les mettre en cycle. La mise en cycle de la pompe propose deux options : premier entré-dernier sorti ou un nombre d’heures de fonctionnement identique pour toutes les pompes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Next in order</td><td>Les pompes à vitesse fixe sont connectées dans l’ordre 1-2 et déconnectées dans l’ordre 2-1 (dernier entré-premier sorti).</td></tr>
<tr><td>[1]</td><td>Least working first</td><td>Les pompes à vitesse fixe sont connectées/déconnectées de manière à ce que le nombre d’heures de fonctionnement de chaque pompe soit identique.</td></tr>
</table>
</div>

![](../_img/p0557-06.png){width=720px}

<span id="page-558"></span>

#### 25-05 Pomp.princ fixe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Oui</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

La pompe principale fixe est une configuration où la pompe à vitesse variable est directement connectée au variateur. Si un contacteur est placé entre le variateur et la pompe, ce contacteur n’est pas conmmandé par le variateur. En cas d’exploitation avec le paramètre 25-50 Altern.pompe princ. réglé sur une option autre que [0] Inactif, régler ce paramètre sur [0] Non.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Non</td><td>La fonction de pompe principale peut alterner entre les<br>pompes commandées par les deux relais intégrés. Connecter<br>une pompe au relais 1 intégré et l’autre pompe au relais 2. La fonction de la pompe (Cascade pompe1 et Cascade pompe2) est automatiquement attribuée aux relais (dans ce cas, deux pompes maximum peuvent être commandées par le variateur).</td></tr>
<tr><td>[1]*</td><td>Oui</td><td>La pompe principale est fixe (pas d’alternance) et connectée directement au variateur. Le paramètre 25-50 Altern.pompe princ. est automatiquement configuré sur [0] Inactif. Les relais 1 et 2 intégrés peuvent être attribués à des pompes à vitesse fixe séparées. Au total, le variateur peut commander trois pompes.</td></tr>
</table>
</div>

#### 25-06 Nb de pompes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>2</td><td>Type de paramètre :</td><td>Plage, 2 à 3</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Nombre de pompes connectées au contrôleur de cascade, y compris la pompe à vitesse variable. Si la pompe à vitesse variable est directement connectée au variateur et si les autres pompes à vitesse fixe (pompes décalées) sont commandées par les deux relais intégrés, il est possible de commander trois pompes. Si les pompes à vitesse variable et fixe doivent être commandées par des relais intégrés, seules deux pompes peuvent être connectées. Si le paramètre 25-05 Pomp.princ fixe est réglé sur [0] Non : il s’agit d’une pompe à vitesse variable et d’une pompe à vitesse fixe, toutes deux commandées par un relais intégré. Si le paramètre 25-05 Pomp.princ fixe est réglé sur [1] Oui : Une pompe à vitesse variable et une pompe à vitesse fixe commandées par relais intégrés. Une pompe principale, voir le paramètre 25-05 Pomp.princ fixe. Deux pompes à vitesse fixe commandées par relais intégrés.

## 6.25.3 25-2* Régl. larg. bande

Ce groupe de paramètres contient des paramètres de configuration de la largeur de bande au sein de laquelle la pression est autorisée à intervenir avant d’enclencher/arrêter les pompes à vitesse fixe. Ce groupe de paramètres comprend également diverses temporisations pour stabiliser le contrôle.

#### 25-20 Larg.bande démar.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 %</td><td>Type de paramètre :</td><td>Plage, 1 à par. 25-21 [%]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-559"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler le pourcentage de la largeur de bande de démarrage (SBW) pour permettre la fluctuation normale de la pression système. Dans les systèmes à commande en cascade, afin d’éviter une commutation fréquente des pompes à vitesse fixe, la pression système voulue est généralement maintenue dans une largeur de bande plutôt qu’à un niveau constant. La SBW est programmée sous la forme d’un pourcentage du paramètre 20-13 Réf./retour minimum et du paramètre 20-14 Réf./retour maximum. Par exemple, si la consigne est de 5 bar et la SBW réglée sur 10 %, une pression de système comprise entre 4,5 et 5,5 bar est tolérée. Aucun démarrage ou arrêt ne se produit dans cette largeur de bande.

SBW Consigne SBW

**Illustration 102: Larg.bande démar.**

#### 25-21 Dépass.larg.bande

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, par. 25-20 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

En cas de forte demande de changement rapide du système (comme une demande en eau soudaine), la pression du système change rapidement et un démarrage ou un arrêt immédiat d’une pompe à vitesse fixe s’avère nécessaire pour répondre aux exigences. Le dépassement de la largeur de bande (OBW) est programmé pour dépasser la temporisation de démarrage/arrêt (paramètre 25-23 Retard démar. SBW et paramètre 25-24 Retard d’arrêt SBW) pour une réponse immédiate. Toujours programmer l’OBW sur une valeur supérieure à celle définie au paramètre 25-20 Larg.bande démar. L’OBW correspond à un pourcentage du paramètre 3-02 Référence minimale et du paramètre 3-03 Réf. max.

<span id="page-560"></span>

![](../_img/p0560-01.png){width=682px}

![](../_img/p0560-02.png){width=695px}

**Illustration 103: Dépass.larg.bande**

Le réglage de l’OBW trop près de la SBW pourrait être préjudiciable pour l’objectif en raison de démarrages fréquents en cas de changements de pression momentanés. Un réglage de l’OBW trop élevé peut entraîner une pression élevée ou basse inacceptable pour le système lorsque les temporisateurs SBW fonctionnent. La valeur peut être optimisée quand on est plus familiarisé avec le système. Voir le paramètre 25-25 Tps OBW. Pour éviter des démarrages involontaires au cours de la phase de mise en service et de réglage fin, laisser initialement l’OBW à son réglage d’usine de 100 % (Inactif). Une fois le réglage fin terminé, régler l’OBW sur la valeur souhaitée. Une valeur de départ égale à 10 % est conseillée.

#### 25-22 Larg. bande vit.fixe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, par. 25-20 à par. 25-21 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lorsque le système de contrôle en cascade fonctionne normalement et que le variateur émet une alarme d’arrêt, il est important de gérer la hauteur de charge du système. Pour ce faire, le contrôleur de cascade continue à démarrer/arrêter la pompe à vitesse fixe. Dans la mesure où maintenir la hauteur de charge à la consigne nécessiterait des démarrages et des arrêts fréquents dans le cas du fonctionnement d’une seule pompe à vitesse fixe, une largeur de bande à vitesse fixe plus étendue (FSBW) est utilisée à la place de la SBW. En cas d’alarme ou si le signal de démarrage sur l’entrée digitale s’affaiblit, il est possible d’arrêter les pompes à vitesse fixe en appuyant sur [Off] ou [Hand On]. En cas d’alarme verrouillée, le contrôleur de cascade arrête immédiatement le système en coupant toutes les pompes à vitesse fixe. Cela correspond à peu près à un arrêt d’urgence (ordre Roue libre/Lâchage) pour le contrôleur de cascade.

#### 25-23 Retard démar. SBW

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>15 s</td><td>Type de paramètre :</td><td>Plage, 0 à 3000 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

![](../_img/p0560-10.png){width=701px}

<span id="page-561"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le démarrage immédiat d’une pompe à vitesse fixe n’est pas souhaitable lorsqu’une chute momentanée de la pression dans le système dépasse la largeur de la bande de démarrage (SBW). Le démarrage est retardé en fonction de la durée programmée. Si la pression augmente dans les limites de la SBW avant la fin de la temporisation, la temporisation est remise à zéro.

![](../_img/p0561-03.png){width=682px}

**Illustration 104: Retard démar. SBW**

#### 25-24 Retard d’arrêt SBW

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>15 s</td><td>Type de paramètre :</td><td>Plage, 0 à 3000 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

L’arrêt immédiat d’une pompe à vitesse fixe n’est pas recommandé lorsqu’une pression momentanée augmente dans le système et dépasse la largeur de bande de démarrage (SBW). L’arrêt est retardé conformément à la durée programmée. Si la pression diminue dans la SBW avant la fin de la temporisation, la temporisation est remise à zéro.

![](../_img/p0561-08.png){width=682px}

**Illustration 105: Retard d’arrêt SBW**

<span id="page-562"></span>

#### 25-25 Tps OBW

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 0 à 300 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le démarrage d’une pompe à vitesse fixe crée un pic de pression momentané dans le système qui peut excéder le dépassement de largeur de bande (OBW). Il n’est pas recommandé d’arrêter une pompe en réponse à un pic de pression de démarrage. La temporisation OBW peut être programmée pour empêcher le démarrage jusqu’à ce que la pression du système se soit stabilisée et qu’un contrôle normal soit établi. Régler la temporisation à une valeur permettant la stabilisation du système après le démarrage. Le réglage d’usine de 10 s convient à de nombreuses applications. Sur des systèmes fortement dynamiques, un temps plus court peut être souhaitable.

![](../_img/p0562-04.png){width=682px}

**Illustration 106: Temps de dépassement de largeur de bande**

#### 25-26 Arrêt en abs. débit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre garantit qu’en cas d’absence de débit, les pompes à vitesse fixe s’arrêtent l’une après l’autre jusqu’à la disparition du signal d’absence de débit. Pour cela, la détection d’absence de débit doit être active. Voir le _groupe de paramètres 22-2* Détect.abs. débit_ . Si [0] Désactivé est sélectionné, le contrôleur de cascade ne modifie pas le comportement normal du système.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]</td><td>Activé</td><td></td></tr>
</table>
</div>

#### 25-27 Fonct. démarr.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Si la fonction de démarrage est configurée sur [0] Désactivé, le paramètre 25-28 Durée fonct. démar. n’est pas activé.

<span id="page-563"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

#### 25-28 Durée fonct. démar.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>15 s</td><td>Type de paramètre :</td><td>Plage, 0 à 300 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La durée de la fonction de démarrage est programmée pour éviter des démarrages fréquents sur les pompes à vitesse fixe. La durée de fonction de démarrage démarre si [1] Activé est sélectionné dans le paramètre 25-27 Fonct. démarr. et que la pompe à vitesse variable fonctionne à la limite haute de vitesse du moteur (paramètre 4-13 Vit.mot., limite supér. [tr/min] ou paramètre 4-14 Vitesse moteur limite haute [Hz]) avec au moins une pompe à vitesse fixe en position d’arrêt. Lorsque la valeur de temporisation programmée expire, une pompe à vitesse fixe démarre.

#### 25-29 Fonction d’arrêt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La fonction d’arrêt garantit le fonctionnement d’un nombre minimum de pompes afin d’économiser de l’énergie et d’éviter une absence de circulation d’eau dans la pompe à vitesse variable. Si la fonction d’arrêt est configurée sur [0] Désactivé, le paramètre 25-30 Durée fonct. d’arrêt n’est pas activé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

#### 25-30 Durée fonct. d’arrêt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>15 s</td><td>Type de paramètre :</td><td>Plage, 0 à 300 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La temporisation de fonction d’arrêt est programmable afin d’éviter des arrêts/démarrages fréquents des pompes à vitesse fixe. La durée de fonction d’arrêt démarre lorsque la pompe à vitesse réglable tourne au réglage défini au paramètre 4-11 Vit. mot., limite infér. [tr/min] et au paramètre 4-12 Vitesse moteur limite basse [Hz], avec une ou plusieurs pompes à vitesse fixe en exploitation, et que les exigences du système sont respectées. Dans cette situation, la pompe à vitesse réglable apporte une faible contribution au système. Lorsque la valeur de temporisation programmée expire, un démarrage est supprimé évitant ainsi une circulation à vide dans la pompe à vitesse réglable.

<span id="page-564"></span>

![](../_img/p0564-01.png){width=682px}

**Illustration 107: Durée fonct. d’arrêt**

## 6.25.4 25-4* Réglages démarr.

Utiliser les paramètres de ce groupe pour déterminer les conditions de démarrage/d’arrêt des pompes.

**REMARQUE**

Les pompes à vitesse fixe raccordées à des démarreurs étoile/triangle se déclenchent de la même façon que les pompes raccordées aux démarreurs progressifs. Elles s’arrêtent de la même façon que les pompes raccordées directement au réseau.

#### 25-40 Retar.ramp.décél.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 0 à 120 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Utiliser cette option uniquement si [1] Démar.progres. ou [2] Étoile/triangle est sélectionné au paramètre 25-02 Démar. mot.

Lors de l’ajout d’une pompe à vitesse fixe contrôlée par un démarreur progressif ou un démarreur étoile-triangle, il est possible de retarder la décélération de la pompe principale jusqu’à une heure prédéfinie après le démarrage de la pompe à vitesse fixe. Ce retard supprime les à-coups de pression ou les coups de bélier dans le système.

<span id="page-565"></span>

![](../_img/p0565-01.png){width=682px}

**Illustration 108: Démarrage avec retard de rampe de décélération**

#### 25-41 Retar.ramp.accél.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>2 s</td><td>Type de paramètre :</td><td>Plage, 0 à 12 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Utiliser cette option uniquement si [1] Démar.progres. est sélectionné au paramètre 25-02 Démar. mot.

Lors du retrait d’une pompe à vitesse fixe commandée par un démarreur progressif, il est possible de retarder l’accélération de la pompe principale jusqu’à une heure prédéfinie après l’arrêt de la pompe à vitesse fixe. Ce retard supprime les à-coups de pression ou les coups de bélier dans le système.

<span id="page-566"></span>

![](../_img/p0566-01.png){width=682px}

**Illustration 109: Arrêt avec retard de rampe d’accélération**

#### 25-42 Seuil de démarr.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lors de l’ajout d’une pompe à vitesse fixe, la pompe à vitesse variable décélère pour empêcher tout dépassement de pression. Lorsque la pompe à vitesse variable atteint la vitesse de démarrage, la pompe à vitesse fixe démarre. Le seuil de démarrage permet de calculer la vitesse de la pompe à vitesse variable lorsque le point de démarrage de la pompe à vitesse fixe est atteint. Le calcul du seuil de démarrage est le rapport entre le paramètre 4-11 Vit. mot., limite infér. [tr/min] ou le paramètre 4-12 Vitesse moteur limite basse [Hz] et le paramètre 4-13 Vit.mot., limite supér. [tr/min] ou le paramètre 4-14 Vitesse moteur limite haute [Hz], exprimé en pourcentage. Le seuil d’activation doit être compris entre et 100 %, où nHAUT correspond à la vitesse moteur limite haute.

**REMARQUE**

Si la consigne est atteinte après démarrage avant que la pompe à vitesse variable n’atteigne sa vitesse minimale, le système passe à l’état boucle fermée lorsque la pression de retour rejoint la consigne.

#### 25-43 Seuil d’arrêt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-567"></span>

Lors de la suppression d’une pompe à vitesse fixe, la pompe à vitesse variable accélère afin d’empêcher une retombée en dessous du niveau de pression normal. Lorsque la pompe à vitesse variable atteint la vitesse d’arrêt, la pompe à vitesse fixe s’arrête. Le seuil d’arrêt permet de calculer la vitesse de la pompe à vitesse variable lors de l’arrêt de la pompe à vitesse fixe. Le calcul du seuil d’arrêt est le rapport entre le paramètre 4-11 Vit. mot., limite infér. [tr/min] ou le paramètre 4-12 Vitesse moteur limite basse [Hz] et le paramètre 4-13 Vit.mot., limite supér. [tr/min] ou le paramètre 4-14 Vitesse moteur limite haute [Hz], exprimé en pourcentage. Le seuil d’arrêt doit être compris entre et 100 %, où nBAS correspond à la vitesse moteur limite basse et nHAUT à la vitesse moteur limite haute.

25-44 Vit.démar. [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 000 à 0 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur calculée pour la vitesse d’enclenchement. Lors de l’ajout d’une pompe à vitesse fixe, la pompe à vitesse variable décélère pour empêcher tout dépassement de pression. Lorsque la pompe à vitesse variable atteint la vitesse de démarrage, la pompe à vitesse fixe démarre. Le calcul de la vitesse de démarrage repose sur le paramètre 25-42 Seuil de démarr. et le paramètre 4-13 Vit.mot., limite supér. [tr/min]. La vitesse de démarrage est calculée selon la formule suivante :
où nHAUT correspond à la vitesse moteur limite haute et nSTAGE100% à la valeur du seuil de démarrage.

25-45 Vit. démarr. [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Hz</td><td>Type de paramètre :</td><td>Plage, 0 à 0 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur calculée pour la vitesse d’enclenchement. Lors de l’ajout d’une pompe à vitesse fixe, la pompe à vitesse variable décélère pour empêcher tout dépassement de pression. Lorsque la pompe à vitesse variable atteint la vitesse de démarrage, la pompe à vitesse fixe démarre. Le calcul de la vitesse de démarrage repose sur le paramètre 25-42 Seuil de démarr. et le paramètre 4-14 Vitesse moteur limite haute [Hz].

La vitesse de démarrage est calculée selon la formule suivante :
où nHAUT correspond à la vitesse moteur limite haute et nSTAGE100% à la valeur du seuil de démarrage.

#### 25-46 Vit. d’arrêt [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 000 à 0 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche la valeur calculée pour la vitesse d’arrêt. Lors de la suppression d’une pompe à vitesse fixe pour éviter un dépassement de pression, la pompe à vitesse variable accélère. Lorsque la pompe à vitesse variable atteint la vitesse d’arrêt, la pompe à vitesse fixe s’arrête. Le calcul de la vitesse d’arrêt repose sur le paramètre 25-43 Seuil d’arrêt et le paramètre 4-13 Vit.mot., limite supér. [tr/min]. La vitesse de démarrage est calculée selon la formule suivante :
où nHAUT correspond à la vitesse moteur limite haute et nDESTAGE100% à la valeur du seuil d’arrêt.

<span id="page-568"></span>

#### 25-47 Vitesse d’arrêt [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Hz</td><td>Type de paramètre :</td><td>Plage, 0 à 0 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche la valeur calculée pour la vitesse d’arrêt. Lors de la suppression d’une pompe à vitesse fixe pour éviter un dépassement de pression, la pompe à vitesse variable accélère. Lorsque la pompe à vitesse variable atteint la vitesse d’arrêt, la pompe à vitesse fixe s’arrête. Le calcul de la vitesse d’arrêt repose sur le paramètre 25-43 Seuil d’arrêt et le paramètre 4-14 Vitesse moteur limite haute [Hz].

La vitesse de démarrage est calculée selon la formule suivante :
où nHAUT correspond à la vitesse moteur limite haute et nDESTAGE100% à la valeur du seuil d’arrêt.

![](../_img/p0568-06.png){width=682px}

**Illustration 110: Vitesse d’arrêt**

## 6.25.5 25-5* Réglages alternance

Les paramètres de ce groupe permettent de définir des conditions d’alternance de la pompe à vitesse variable si l’alternance a été sélectionnée dans le cadre de la stratégie de contrôle.

#### 25-50 Altern.pompe princ.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Si le paramètre 25-05 Pomp.princ fixe est réglé sur [1] Oui, seule l’option [0] Inactif peut être sélectionnée.

L’alternance de la pompe principale équilibre l’utilisation des pompes en changeant périodiquement la pompe dont la vitesse est contrôlée. Cela garantit que les pompes sont utilisées équitablement dans le temps. L’alternance équilibre également l’utilisation des pompes en choisissant de toujours activer la pompe ayant enregistré le moins d’heures de fonctionnement.

<span id="page-569"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>La pompe principale ne fait pas l’objet d’une alternance. Si le paramètre 25-02 Démar. mot. est réglé sur une valeur autre que [0] Démar. secteur, il n’est pas possible de régler ce paramètre sur des options autres que [0] Inactif.</td></tr>
<tr><td>[1]</td><td>Au démarr.</td><td>L’alternance de la pompe principale s’effectue au démarrage d’une autre pompe.</td></tr>
<tr><td>[2]</td><td>Sur ordre</td><td>L’alternance de la pompe principale s’effectue à la réception d’un signal d’ordre externe ou lors d’un événement pré-programmé. Voir le paramètre 25-51 Événement altern. pour connaître les options disponibles.</td></tr>
<tr><td>[3]</td><td>Au démarr. ou sur ordre</td><td>L’alternance de la pompe principale s’effectue au démarrage ou conformément à [2] Sur ordre.</td></tr>
</table>
</div>

#### 25-51 Événement altern.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Externe</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est uniquement actif si les options [2] Sur ordre ou [3] Démarr. ou sur ordre ont été sélectionnées au paramètre 25-50 Altern.pompe princ. En cas de sélection d’un événement d’alternance, l’alternance de la pompe principale intervient à chaque fois que l’événement se produit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Externe</td><td>L’alternance a lieu lors de l’application d’un signal à l’une<br>des entrées digitales du bornier et lorsque cette entrée a été configurée sur [121] Altern.pompe princ. dans le groupe de paramètres 5-1* Entrées digitales.</td></tr>
<tr><td>[1]</td><td>Intervalle entre altern.</td><td>L’alternance a lieu à chaque expiration du paramètre 25-52 Intervalle entre altern.</td></tr>
<tr><td>[2]</td><td>Mode veille</td><td>L’alternance a lieu à chaque fois que la pompe principale passe en mode veille. Régler le paramètre 20-23 Consigne 3 sur [1] Mode veille ou appliquer un signal externe pour cette fonction.</td></tr>
<tr><td>[3]</td><td>Temps prédéfini</td><td>L’alternance intervient à une heure définie dans la journée. Si le paramètre 25-54 Tps prédéfini d’alternance est réglé, l’alternance s’effectue tous les jours à l’heure spécifiée. L’heure par défaut est minuit (00:00 ou 12:00AM selon le format de l’heure).</td></tr>
</table>
</div>

#### 25-52 Intervalle entre altern.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>24 h</td><td>Type de paramètre :</td><td>Plage, 1 à 999 h</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-570"></span>

En cas de sélection de [1] Intervalle entre altern. dans le paramètre 25-21 Événement altern., l’alternance de la pompe à vitesse variable a lieu à chaque expiration de l’intervalle de temps d’alternance (peut être vérifiée au paramètre 25-53 Intervalle entre altern.). La temporisation s’interrompt lorsque le variateur ne fonctionne pas.

#### 25-53 Valeur tempo alternance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 7</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[7]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Paramètre d’affichage de la valeur d’intervalle de temps d’alternance réglée au paramètre 25-52 Intervalle entre altern.

#### 25-54 Tps prédéfini d’alternance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDaywoDate</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Si l’option [3] Temps prédéfini du paramètre 25-51 Événement altern. est sélectionnée, l’alternance de la pompe à vitesse variable est effectuée tous les jours à l’heure spécifiée dans le temps prédéfini d’alternance. L’heure par défaut est minuit (00:00 ou 12:00AM selon le format de l’heure).

#### 25-55 Alterne si charge < 50%

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Uniquement valide si le paramètre 25-50 Altern.pompe princ. est différent de [0] Inactif.

Si l’option [1] Activé est sélectionnée, l’alternance de la pompe peut uniquement se produire si la capacité est inférieure ou égale à 50 %. Le calcul de la capacité correspond au rapport entre les pompes en fonctionnement (y compris la pompe à vitesse variable) et le nombre total de pompes disponibles (y compris la pompe à vitesse variable, mais pas les pompes bloquées). Pour le contrôleur de cascade de base, toutes les pompes sont de même taille.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>L’alternance de la pompe principale se produit, peu importe la capacité de la pompe.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td>L’alternance de la pompe principale a lieu uniquement si le nombre de pompes en cours de fonctionnement fournit moins de 50 % de la capacité totale de la pompe.</td></tr>
</table>
</div>

<span id="page-571"></span>

#### 25-56 Mode démarr. sur alternance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Lent</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Uniquement valide si le paramètre 25-50 Altern.pompe princ. est différent de [0] Inactif.

Ce paramètre est uniquement actif si l’option sélectionnée au paramètre 25-50 Altern.pompe princ. est différente de [0] Inactif. Deux types de démarrage et d’arrêt des pompes sont possibles. Un transfert lent assure un démarrage et un arrêt souples. Un transfert rapide garantit un démarrage ou un arrêt aussi rapide que possible ; la pompe à vitesse variable est juste désactivée (en roue libre).

L’illustration suivante est un exemple de démarrage par transfert lent : La pompe à vitesse variable (graphique en haut) et une pompe à vitesse fixe (graphique en bas) sont en cours de fonctionnement avant la commande de démarrage. Lorsque _[0] Slow transfer command_ est activé, une alternance est exécutée en accélérant la pompe à vitesse variable jusqu’au _paramètre 4-13 Vit.mot., limite supér. [tr/min]_ ou au _paramètre 4-14 Vitesse moteur limite haute_ , puis en la ralentissant jusqu’à une vitesse nulle. Après un retard imposé avant de démarrer la pompe suivante ( _paramètre 25-58 Retar.fct nouv.pomp_ ), la pompe principale suivante (graphique du milieu) subit une accélération et une autre pompe principale d’origine (graphique du haut) est ajoutée après le retard avant fonctionnement sur réseau ( _paramètre 25-59 Retard fct secteur_ ) en tant que pompe à vitesse fixe. La pompe principale suivante (graphique du milieu) subit une décélération jusqu’à la limite inférieure de la vitesse du moteur, puis est autorisée à modifier sa vitesse pour maintenir la pression système.

![](../_img/p0571-07.png){width=682px}

**Illustration 111: Mode démarr. sur alternance**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Lent</td><td>Lors de l’alternance, la pompe à vitesse variable accélère jusqu’à la vitesse maximum, puis décélère jusqu’à l’arrêt.</td></tr>
<tr><td>[1]</td><td>Rapide</td><td>Lors de l’alternance, la pompe à vitesse variable accélère jusqu’à la vitesse maximum, puis s’arrête en roue libre.</td></tr>
<tr><td>[2]</td><td>Ralentis.</td><td>Lors de l’alternance, la pompe à vitesse variable décélère jusqu’à l’arrêt.</td></tr>
</table>
</div>

<span id="page-572"></span>

#### 25-58 Retar.fct nouv.pomp

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0.1 s</td><td>Type de paramètre :</td><td>Plage, 0,1 à 5 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est actif uniquement si l’option sélectionnée dans le paramètre 25-50 Altern. pompe princ. est différente de [0] Inactif. Ce paramètre règle le délai entre l’arrêt de la dernière pompe à vitesse variable et le démarrage de la prochaine. Se reporter au paramètre 25-56 Mode démarr. sur alternance pour une description du démarrage et de l’alternance.

#### 25-59 Retard fct secteur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,5 s</td><td>Type de paramètre :</td><td>Plage, par. 25-58 à 5 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est actif uniquement si l’option sélectionnée dans le paramètre 25-50 Altern. pompe princ. est différente de [0] Inactif.

Ce paramètre règle le délai entre l’arrêt de la dernière pompe à vitesse variable et le démarrage de cette nouvelle pompe à vitesse fixe. Se reporter au paramètre 25-56 Mode démarr. sur alternance pour une description du démarrage et de l’alternance.

## 6.25.6 25-8* État

Ce groupe de paramètres contient les paramètres d’affichage concernant l’état d’exploitation du contrôleur de cascade et des pompes contrôlées.

#### 25-80 État cascade

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 25</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[25]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lecture de l’état du contrôleur de cascade.

#### 25-81 État pompes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 28</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[25]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

État pompes indique l’état pour le nombre de pompes sélectionnées au paramètre 25-06 Nb de pompes. Il s’agit d’un affichage de l’état de chaque pompe identifiée par une chaîne, qui se compose du numéro et de l’état de la pompe. Exemple : Lorsque l’affichage mentionne « 1:D 2:O », cela signifie que la pompe 1 est en cours de fonctionnement, que sa vitesse est contrôlée par le variateur et que la pompe 2 est arrêtée.

<span id="page-573"></span>

#### 25-82 Pomp.princ.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à par. 25-06</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche le paramètre de la pompe à vitesse variable réelle dans le système. Le paramètre Pompe principale est mis à jour afin de refléter la pompe à vitesse variable actuelle dans le système lorsqu’une alternance a lieu. Si aucune pompe principale n’est sélectionnée (contrôleur de cascade désactivé ou toutes les pompes bloquées), l’affichage indique AUCUN.

#### 25-83 État relais

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4, tableau [9]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lecture de l’état de chaque relais affecté au contrôle des pompes. Chaque élément du tableau représente un relais. En cas d’activation d’un relais, l’élément correspondant est réglé sur Actif. Si un relais est désactivé, l’élément correspondant est réglé sur Inactif.

#### 25-84 Tps fct pompe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 h</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 h, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche la valeur de temps de fonctionnement de la pompe. Le contrôleur de cascade est doté de compteurs séparés pour les pompes et les relais chargés du contrôle des pompes. Tps fct pompe surveille les heures de mise sous tension de chaque pompe. La valeur de chaque compteur de temps de fonctionnement de la pompe peut être remis à 0 en écrivant dans le paramètre, p. ex. si la pompe est remplacée lors d’une intervention.

#### 25-85 Tps fct relais

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 h</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 h, tableau [9]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur du temps de fonctionnement du relais. Le contrôleur de cascade est doté de compteurs séparés pour les pompes et les relais chargés du contrôle des pompes. La mise en cycle de la pompe est toujours réalisée en fonction des compteurs de relais, sinon, la nouvelle pompe serait toujours utilisée en cas de remplacement et de réinitialisation de sa valeur au paramètre 25-84 Tps fct pompe. Pour utiliser le paramètre 25-04 Cycle pompe, le contrôleur de cascade surveille le temps de fonctionnement du relais.

#### 25-86 Reset compt. relais

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de reset</td><td>Type de paramètre :</td><td>Option</td></tr>
</table>
</div>

<span id="page-574"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Réinitialise tous les éléments des compteurs du paramètre 25-85 Tps fct relais.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de reset</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
</table>
</div>

#### 25-87 Verr. inversé

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 511</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher l’état de verrouillage des compresseurs raccordés.

## 6.25.7 25-9* Service

Les paramètres de ce groupe de paramètres sont utilisés en cas d’entretien sur une ou plusieurs pompes contrôlées.

#### 25-90 Verrouill.pomp

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uin8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet de désactiver une ou plusieurs des pompes principales à vitesse fixe. Par exemple, la pompe n’est pas sélectionnée pour un démarrage même s’il s’agit de la prochaine pompe dans la séquence d’exploitation. Il est impossible de désactiver la pompe principale avec la commande d’interverrouillage de pompe. Les verrouillages d’entrée digitale sont sélectionnés entre [130] Verrouill. pomp1 et [132] Verrouill. pomp3 dans le _groupe de paramètres 5-1* Digital In/Out_ .

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>La pompe est activée pour le démarrage/arrêt.</td></tr>
<tr><td>[1]</td><td>Actif</td><td>La commande d’interverrouillage de pompe est donnée. Si une pompe fonctionne, elle est immédiatement arrêtée. Si la pompe ne fonctionne pas, elle n’est pas autorisée à démarrer.</td></tr>
</table>
</div>

#### 25-91 Alternance manuel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à par. 25-06</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-575"></span>

Affiche le paramètre de la pompe à vitesse variable réelle dans le système. Lorsqu’une alternance a lieu, le paramètre de pompe principale est mis à jour afin de refléter la pompe à vitesse variable actuelle dans le système. Si aucune pompe principale n’est sélectionnée (contrôleur de cascade désactivé ou toutes les pompes bloquées), l’affichage indique AUCUN.
