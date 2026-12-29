# 9 Fonctionnement

## 9.1 Commandes de démarrage, d’arrêt et de reset

Le VLT® Soft Starter MCD 600 peut être démarré et arrêté via les entrées digitales, le LCP à distance, le réseau de communication, la carte métier ou le démarrage/arrêt automatique programmé. La source de la commande peut être définie via les Outils de configuration ou à l’aide du paramètre 1-1 Origine commande.

- Le MCD 600 n’accepte que les commandes de démarrage et de reset émises par l’origine de commande désignée.

- Le MCD 600 accepte les commandes d’arrêt de la source de commande désignée, mais peut être contraint de s’arrêter en ouvrant l’entrée de reset ou en ouvrant l’entrée de démarrage/arrêt pendant un cycle de démarrage/arrêt automatique.

- L’entrée programmable peut servir à remplacer la source de commande sélectionnée (voir le paramètre 7-1 Fonction entrée A).

## 9.2 Commande ignorée

L’entrée programmable (DI-A, COM+) peut être utilisée pour remplacer la source de commande dans les situations où le mécanisme de contrôle normal a été perdu. Régler le paramètre 7-1 Fonction entrée A sur la source de commande alternative (par exemple, Cmd ignorée : clav).

Lorsque l’entrée est active, le démarreur progressif n’accepte que les commandes provenant de la source de remplacement sélectionnée. Pour rétablir le contrôle sur la source de commande sélectionnée au paramètre 1-1 Origine commande, rouvrir l’entrée.

## 9.3 Démar./arrêt auto

Le démarreur progressif peut être configuré pour démarrer et/ou arrêter automatiquement le moteur à un moment donné ou pour le faire fonctionner par cycles d’une durée spécifique.

## R E M A R Q U E

Les fonctions « Tempo. démarrage », « Tempo redémarrage » et « Tempo auto-reset » s’appliquent toutes au démarrage automatique.

### 9.3.1 Mode Horloge

Le démarreur progressif peut démarrer et/ou arrêter le moteur une fois par jour.

Pour que le mode horloge fonctionne :

- Le paramètre 4-1 Mode auto-dém/arr doit être réglé sur Mode horlo. actif.

- Le paramètre 1-1 Origine commande doit être réglé sur Horloge.

- L’entrée de reset doit être fermée.

- L’entrée de démarrage (START, COM+) doit être active. Cela permet d’arrêter le démarreur progressif via les entrées digitales en cas d’urgence.

Le fonctionnement du mode horloge est commandé par les paramètres 4-4 à 4-24.

### 9.3.2 Mode temporisation

Le démarreur progressif peut arrêter automatiquement le moteur après un temps de fonctionnement spécifique, puis le redémarrer après un temps d’arrêt spécifique. Le démarreur progressif répète le cycle tant que le signal de démarrage reste actif. Pour que le mode temporisation fonctionne :

- Le paramètre 4-1 Mode auto-dém/arr doit être réglé sur Mode tempo actif.

- Le paramètre 1-1 Origine commande doit être réglé sur Temporisation.

- L’entrée de reset doit être fermée.

- Le premier démarrage doit être commandé par un signal de démarrage.

Le fonctionnement du mode temporisation est commandé par les paramètres 4-2 à 4-3.

## 9.4 Contrôle 2 ph.

La fonction « Contrôle 2 ph. » permet au démarreur progressif de contrôler le moteur même si le démarreur progressif est endommagé sur 1 phase. Le VLT® Soft Starter MCD 600 utilise des techniques de contrôle biphasé pour démarrer et arrêter progressivement le moteur.

<span id="page-63"></span>

![](_img/p0063-01.png){width=68px}

### Manuel d’utilisation

### Fonctionnement

La fonction « Contrôle 2 ph. » ne prend pas en charge le démarrage ou l’arrêt progressif par contrôle progressif. En contrôle biphasé, le démarreur progressif utilise le démarrage progressif par courant constant et l’arrêt progressif par rampe de tension programmée. Si la fonction « Contrôle 2 ph. » est activée, les paramètres 2-3 et 2-4 doivent être réglés de manière appropriée.

## R E M A R Q U E

Lors de la première tentative de démarrage, après l’application de l’alimentation de commande, le démarreur progressif s’arrête en cas de Lx-Tx en court-circuit. La fonction « Contrôle 2 ph. » ne fonctionne pas si l’alimentation de commande est déconnectée puis reconnectée entre les démarrages.

- La fonction « Contrôle 2 ph. » n’est disponible qu’en cas d’installation en ligne. Si le démarreur progressif est installé en triangle intérieur, la fonction « Contrôle 2 ph. » ne fonctionnera pas.

- La fonction « Contrôle 2 ph. » reste active jusqu’à ce que « Ctrl triphasé seul » soit à nouveau sélectionné. Pendant le fonctionnement en « Contrôle 2 ph. », le voyant de déclenchement clignote et l’écran indique « 2PH. THYRIS. DEFECT. ».

## R E M A R Q U E

La fonction « Contrôle 2 ph. » fait appel à une technologie de démarrage progressif en 2 phases. Une attention tout particulière doit être accordée au dimensionnement des disjoncteurs et de la protection. Contacter le fournisseur local pour obtenir de l’aide.

## 9.5 Mode urgence

Le mode urgence permet au démarreur progressif de faire fonctionner le moteur et d’ignorer les conditions de déclenchement. Le mode urgence est commandé via une entrée programmable (entrée A DI-A, COM+ ou entrée B DI-B, COM+). Le paramètre 7-1 Fonction entrée A ou le paramètre 7-5 Fonction entrée B doit être réglé sur Mode urgence. Un circuit fermé au niveau des bornes DI-A, COM+ active le mode urgence. Lorsque le démarreur progressif reçoit un ordre de démarrage, il fonctionne jusqu’à ce qu’il reçoive un ordre d’arrêt, ignorant tous les déclenchements et avertissements.

Le mode urgence peut être utilisé avec n’importe quelle source de commande.

## R E M A R Q U E

Même si le mode urgence répond aux exigences des fonctionnalités du mode incendie, Danfoss déconseille son utilisation dans des situations qui impliquent la réalisation de tests et/ou requièrent une conformité avec des normes spécifiques, car ce mode n’est pas certifié.

## R E M A R Q U E

#### DURÉE DE VIE RÉDUITE DE L’ÉQUIPEMENT

L’utilisation continue du mode urgence est déconseillée. Le mode urgence peut compromettre la durée de vie du démarreur progressif et/ou du moteur, car toutes les protections et tous les déclenchements sont désactivés. L’utilisation du démarreur progressif en mode urgence annule la garantie du produit.

- Ne pas faire fonctionner le démarreur progressif en mode urgence en permanence.

## 9.6 Déclenchement auxiliaire

Un circuit de déclenchement externe (tel qu’un commutateur d’alarme basse pression pour système de pompage) peut être utilisé pour déclencher le démarreur progressif et arrêter le moteur. Le circuit externe est raccordé à une entrée programmable (entrée A DI-A, COM+ ou entrée B DI-B, COM+). Pour commander le comportement du déclenchement, régler les paramètres suivants :

- Paramètre 7-1 Fonction entrée A : sélectionner Sécurité entrée NO.

- Paramètre 7-2 Securité entrée A : régler en fonction des besoins. Par exemple, l’option En régime établi limite le déclenchement d’entrée uniquement au moment où le démarreur progressif est en marche.

- Paramètre 7-3 Tempo secu. ent A : définit un délai entre l’activation de l’entrée et l’arrêt du démarreur progressif.

- Paramètre 7-4 Tempo init. ent A : définit un délai entre le moment du signal de démarrage et le moment où le démarreur progressif commence à surveiller l’état de l’entrée. Par exemple, un délai peut être nécessaire pour permettre à la pression de monter dans la canalisation.

- Paramètre 7-10 Nom entrée A : sélectionner un nom, par exemple Sécurité entrée A (en option).

<span id="page-64"></span>

![](_img/p0064-03.png){width=68px}

## 9.7 Méthodes de commande habituelles

Les exigences d’une application diffèrent d’une installation à l’autre, mais les méthodes répertoriées ci-dessous constituent souvent un bon point de départ pour des applications courantes.

**Tableau 28: Méthodes de commande habituelles**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Mode démarrage</strong></th><th><strong>Tps rampe démar. [s]</strong></th><th><strong>Courant initial (%In-Mot)</strong></th><th><strong>Limite de cou-rant (%In-Mot)</strong></th><th><strong>Mode d’arrêt</strong></th><th><strong>Temps d’ar-rêt [s]</strong></th></tr>
<tr><td>Propulseur d’étrave</td><td>Courant constant</td><td>5</td><td>100</td><td>400</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Centrifugeuse (séparateur)</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Broyeur</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Compresseur – alternatif – chargé</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Compresseur – alternatif – non chargé</td><td>Courant constant</td><td>1</td><td>200</td><td>400</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Compresseur – vis – chargé</td><td>Courant constant</td><td>1</td><td>200</td><td>400</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Compresseur – vis – non chargé</td><td>Courant constant</td><td>1</td><td>200</td><td>350</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Convoyeur – horizontal</td><td>Courant constant</td><td>5</td><td>200</td><td>400</td><td>Arrêt rampe tension</td><td>10</td></tr>
<tr><td>Convoyeur – incliné</td><td>Courant constant</td><td>2</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Convoyeur – vertical (god-et)</td><td>Courant constant</td><td>2</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Concasseur – cône</td><td>Courant constant</td><td>1</td><td>200</td><td>350</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Concasseur – mâchoire</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Concasseur – rotatif</td><td>Courant constant</td><td>1</td><td>200</td><td>400</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Machine à écorcer</td><td>Courant constant</td><td>1</td><td>200</td><td>350</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Ventilateur – axial (amorti)</td><td>Courant constant</td><td>1</td><td>200</td><td>350</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Ventilateur – axial (non am-orti)</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Ventilateur – centrifuge (amorti)</td><td>Courant constant</td><td>1</td><td>200</td><td>350</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Ventilateur – centrifuge (non amorti)</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Ventilateur – haute press-ion</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Broyeur – boulets</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Broyeur – marteaux</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Pompe – forage</td><td>Contrôle progressif (accel. rapide)</td><td>3</td><td>n/a</td><td>500</td><td>Contrôle progressif (décel. lente)</td><td>3</td></tr>
</table>
</div>

<span id="page-65"></span>

![](_img/p0065-01.png){width=68px}

### Manuel d’utilisation

### Fonctionnement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Mode démarrage</strong></th><th><strong>Tps rampe démar. [s]</strong></th><th><strong>Courant initial (%In-Mot)</strong></th><th><strong>Limite de cou-rant (%In-Mot)</strong></th><th><strong>Mode d’arrêt</strong></th><th><strong>Temps d’ar-rêt [s]</strong></th></tr>
<tr><td>Pompe – centrifuge</td><td>Contrôle progressif (accel. rapide)</td><td>10</td><td>n/a</td><td>500</td><td>Contrôle progressif (décel. lente)</td><td>15</td></tr>
<tr><td>Pompe – hydraulique</td><td>Courant constant</td><td>2</td><td>200</td><td>350</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Pompe – volumétrique</td><td>Contrôle progressif (accel. constante)</td><td>10</td><td>n/a</td><td>400</td><td>Contrôle progressif (décel. constante)</td><td>10</td></tr>
<tr><td>Pompe – immergée</td><td>Contrôle progressif (accel. rapide)</td><td>5</td><td>n/a</td><td>500</td><td>Contrôle progressif (décel. lente)</td><td>5</td></tr>
<tr><td>Scie – ruban</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Scie – circulaire</td><td>Courant constant</td><td>1</td><td>200</td><td>350</td><td>Arrêt roue libre</td><td>n/a</td></tr>
<tr><td>Déchiquetteuse</td><td>Courant constant</td><td>1</td><td>200</td><td>450</td><td>Arrêt roue libre</td><td>n/a</td></tr>
</table>
</div>

## 9.8 Méthodes de démarrage progressif

### 9.8.1 Courant constant

Le courant constant est la forme traditionnelle de démarrage progressif, qui fait augmenter le courant de 0 au niveau spécifié et maintient le courant stable à ce niveau jusqu’à ce que le moteur ait accéléré.

Le démarrage par courant constant est idéal pour les applications où le courant de démarrage doit être maintenu sous un certain niveau.

![](_img/p0065-09.png){width=342px}

**Illustration 29: Exemple de courant constant**

- 1 Courant initial (à définir au paramètre 2-3 Courant in3 Courant à pleine tension itial)

- 2 Limite de courant (à définir au paramètre 2-4 Limite de courant)

### 9.8.2 Courant constant avec rampe de courant

Le démarrage progressif par rampe de courant augmente le courant depuis le niveau de démarrage spécifié (1) jusqu’à une limite maximale (3), sur une longue durée (2).

Le démarrage par rampe de courant peut être utilisé pour les applications où :

<span id="page-66"></span>

![](_img/p0066-03.png){width=68px}

- La charge peut varier entre les démarrages (par exemple un convoyeur qui peut démarrer chargé ou déchargé). Régler le paramètre 2-3 Courant initial sur un niveau permettant de démarrer le moteur avec une charge faible. Ensuite, régler le paramètre 2-4 Limite de courant à un niveau permettant de démarrer le moteur avec une charge lourde.

- La charge se met en mouvement facilement, mais le temps de démarrage doit être prolongé (par exemple, une pompe centrifuge sur laquelle la pression des canalisations doit monter lentement).

- L’alimentation électrique est limitée (par exemple un groupe électrogène) et une application plus lente de la charge offre plus de temps pour que l’alimentation réponde.

![](_img/p0066-07.png){width=342px}

**Illustration 30: Exemple de démarrage progressif par rampe de courant**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 Paramètre 2-3 Courant initial<br>2 Paramètre 2-2 Tps rampe démar.</td><td>3 Paramètre 2-4 Limite de courant<br>4 Courant à pleine tension</td></tr>
</table>
</div>

### 9.8.3 Courant constant avec dégommage

Le dégommage fournit une courte augmentation de couple supplémentaire au début du démarrage et peut être utilisé avec un démarrage par rampe de courant ou courant constant.

Le dégommage peut contribuer au démarrage des charges qui nécessitent un couple de démarrage élevé, mais qui accélèrent ensuite facilement (par exemple, des pompes à rotor hélicoïdal).

![](_img/p0066-13.png){width=342px}

**Illustration 31: Exemple de dégommage utilisé avec un courant constant**

<span id="page-67"></span>

![](_img/p0067-01.png){width=68px}

### Manuel d’utilisation

### Fonctionnement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 Paramètre 2-7 Niv. dégommage<br>2 Paramètre 2-6 Temps dégommage<br>3 Paramètre 2-3 Courant initial</td><td>4 Paramètre 2-2 Tps rampe démar.<br>5 Paramètre 2-4 Limite de courant<br>6 Courant à pleine tension</td></tr>
</table>
</div>

### 9.8.4 Rampe de tension programmée

Le démarrage progressif par rampe de tension programmée (TVR) augmente la tension appliquée au moteur sur une période définie. La rampe de tension réduit le couple de démarrage initial et ralentit le niveau d’accélération du moteur. Le démarrage par TVR peut servir aux applications dans lesquelles plusieurs moteurs de tailles différentes sont connectés en parallèle et/ou les charges ne sont pas liées mécaniquement.

## R E M A R Q U E

Le démarrage progressif par TVR ne convient pas aux charges à forte inertie (comme les ventilateurs), qui nécessitent un niveau de tension élevé pour accélérer la charge.

## R E M A R Q U E

Pour plusieurs moteurs de même taille et/ou des charges couplées mécaniquement, utiliser le démarrage par courant constant.

Pour un démarrage par rampe de tension programmée, les valeurs suivantes sont typiques et peuvent être ajustées en fonction d’une application spécifique :

- Faire la somme des courants nominaux de tous les moteurs connectés. Utiliser cette valeur combinée pour définir le paramètre 1-2 I nom. moteur.

## R E M A R Q U E

La valeur combinée ne doit pas dépasser la valeur nominale du démarreur progressif.

- Régler le paramètre 2-3 Courant initial sur 100 %, le paramètre 2-4 Limite de courant sur 500 % et régler le temps de rampe comme requis (paramètre 2-2 Tps rampe démar.).

![](_img/p0067-16.png){width=342px}

**Illustration 32: Exemple de TVR**

- 1 Courant initial (paramètre 2-3)

- 2 Limite de courant (paramètre 2-4)

   - 4 Pleine tension

   - 5 Courant moteur 1

- 3 Tps rampe démar. (paramètre 2- 2) 6 Courant moteur 2

<span id="page-68"></span>

![](_img/p0068-01.png){width=68px}

### Manuel d’utilisation

### Fonctionnement

### 9.8.5 Contrôle progressif pour le démarrage

Avec un démarrage progressif par contrôle progressif, le démarreur progressif règle le courant pour démarrer le moteur dans un délai spécifié et utilise un profil d’accélération sélectionné.

## R E M A R Q U E

Le démarreur progressif applique la limite de courant à tous les démarrages progressifs, y compris ceux par contrôle progressif. Si la limite de courant est trop faible ou si le temps de rampe de démarrage (à définir au paramètre 2-2 Tps rampe démar.) est trop court, le moteur peut ne pas démarrer.

![](_img/p0068-08.png){width=342px}

**Illustration 33: Exemple de démarrage par contrôle progressif (paramètre 2-5 Profil dém prog)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 Accel. rapide<br>2 Accel. constante</td><td>3 Accel. lente<br>4 Paramètre 2-2 Tps rampe démar.</td></tr>
</table>
</div>

#### 9.8.5.1 Réglage de la régulation adaptative

Si le moteur ne démarre ou ne s’arrête pas doucement, ajuster le paramètre 2-12 Gain progress.. Le réglage du gain détermine à quel point le démarreur progressif adapte les futurs démarrages et arrêts par régulation adaptative, sur la base des informations du démarrage précédent. Le réglage du gain affecte les performances de démarrage et d’arrêt.

- Si le moteur accélère ou décélère trop vite à la fin d’un démarrage ou d’un arrêt, augmenter le réglage du gain de 5 à 10 %.

- Si la vitesse du moteur fluctue pendant le démarrage ou l’arrêt, diminuer légèrement le réglage du gain.

## R E M A R Q U E

Le démarreur progressif ajuste la régulation adaptative en fonction du moteur. La modification des paramètres suivants réinitialise la régulation adaptative et le premier cycle de démarrage/d’arrêt fera appel au démarrage par courant constant/à l’arrêt par rampe de tension temporisée : paramètre 1-2 I nom. moteur, paramètre 2-4 Limite de courant et paramètre 2-12 Gain progress..

## 9.9 Méthodes d’arrêt

### 9.9.1 Arrêt roue libre

L’arrêt en roue libre laisse le moteur ralentir à son rythme naturel, sans contrôle de la part du démarreur progressif. Le temps nécessaire pour s’arrêter dépend du type de charge.

### 9.9.2 Rampe de tension temporisée

La rampe de tension temporisée (TVR) réduit la tension fournie au moteur graduellement sur une durée définie. Cela peut prolonger le temps d’arrêt du moteur et éviter des transitoires sur les alimentations par groupe électrogène.

## R E M A R Q U E

La charge peut continuer à fonctionner une fois la rampe d’arrêt terminée.

<span id="page-69"></span>

![](_img/p0069-03.png){width=68px}

![](_img/p0069-04.png){width=324px}

**Illustration 34: Exemple de TVR**

1 Paramètre 2-10 Temps d’arrêt

### 9.9.3 Contrôle progressif pour l’arrêt

Lors d’un arrêt progressif par contrôle progressif, le démarreur progressif commande le courant pour arrêter le moteur dans un délai spécifique et utilise un profil de décélération sélectionné. Le contrôle progressif peut contribuer à prolonger le temps d’arrêt des charges à faible inertie.

Si le contrôle progressif est sélectionné, le premier arrêt progressif utilise la TVR. Cela permet au démarreur progressif d’apprendre les caractéristiques du moteur raccordé. Les données du moteur sont utilisées par le démarreur progressif pendant les arrêts par contrôle progressif suivants.

## R E M A R Q U E

Le contrôle progressif ne ralentit pas activement le moteur et ne l’arrête pas plus vite qu’un arrêt en roue libre. Pour réduire le temps d’arrêt de charges à forte inertie, utiliser le frein.

## R E M A R Q U E

Le contrôle progressif gère le profil de vitesse du moteur au sein des limites de temps programmées. Cela peut entraîner un niveau de courant supérieur par rapport aux méthodes de commande traditionnelles.

En cas de remplacement d’un moteur raccordé à un démarreur progressif programmé pour un démarrage ou arrêt par contrôle progressif, le démarreur progressif doit apprendre les caractéristiques du nouveau moteur. Modifier la valeur du paramètre 1-2 I nom. moteur ou du paramètre 2-12 Gain progress. pour lancer le processus de réapprentissage. Le prochain démarrage utilisera un courant constant et le prochain arrêt utilisera la TVR.

![](_img/p0069-15.png){width=324px}

**Illustration 35: Exemple d’arrêt par contrôle progressif (paramètre 2-11 Profil arrêt prog)**

<span id="page-70"></span>

![](_img/p0070-01.png){width=68px}

### Manuel d’utilisation

### Fonctionnement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 Décel. rapide<br>2 Décel. constante</td><td>3 Décel. lente<br>4 Paramètre 2-10 Temps d’arrêt</td></tr>
</table>
</div>

Le contrôle progressif est idéal pour les applications de pompage pour lesquelles il peut minimiser les effets dommageables du coup de bélier. Tester les trois profils pour identifier le meilleur profil pour l’application.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Profil arrêt prog</strong></th><th><strong>Application</strong></th></tr>
<tr><td>Décélération lente</td><td>Les systèmes haute pression, dans lesquels une petite baisse de la vitesse de la pompe ou du moteur entraîne une transition rapide entre le débit avant et le débit arrière.</td></tr>
<tr><td>Décélération constante</td><td>Les applications à débit élevé et à basse ou moyenne pression, dans lesquelles le fluide présente une vitesse importante.</td></tr>
<tr><td>Décélération rapide</td><td>Les systèmes de pompage ouverts dans lesquels le fluide doit s’égoutter par la pompe sans inverser le sens de la pompe.</td></tr>
</table>
</div>

### 9.9.4 Freinage DC

Un frein réduit le temps nécessaire pour arrêter le moteur.

Pendant le freinage, un niveau sonore accru du moteur peut être perçu. Cela fait partie du freinage du moteur.

## R E M A R Q U E

Lors de l’utilisation du freinage par injection de courant continu, l’alimentation secteur doit être raccordée au démarreur progressif (bornes d’entrée L1, L2, L3) en séquence de phase positive.

## R E M A R Q U E

#### DOMMAGE DU MOTEUR

Si le réglage du couple de freinage est trop élevé, le moteur s’arrête avant la fin du temps de freinage et le moteur subit un échauffement indésirable qui peut être source de dommages. Un réglage élevé du couple de freinage peut également entraîner des courants de crête jusqu’au démarreur direct en ligne sollicité pendant l’arrêt du moteur.

- Une configuration soigneuse est nécessaire pour garantir le fonctionnement sûr du démarreur progressif et du moteur.

- S’assurer que des fusibles de protection installés dans le circuit de dérivation du moteur sont sélectionnés de manière adéquate.

## R E M A R Q U E

#### RISQUE DE SURCHAUFFE

Le freinage provoque un échauffement plus rapide du moteur que la vitesse calculée par le modèle thermique moteur.

- Installer une thermistance de moteur ou prévoir un délai de redémarrage suffisant (à définir au paramètre 5-16 Tempo redémarrage).

<span id="page-71"></span>

![](_img/p0071-02.png){width=68px}

### Fonctionnement

![](_img/p0071-04.png){width=324px}

**Illustration 36: Exemple de durée de freinage**

![](_img/p0071-06.png){width=513px}

#### Réglage des paramètres :

- Paramètre 2-9 Mode d’arrêt : régler sur Freinage DC.

- Paramètre 2-10 Temps d’arrêt : cela correspond au temps total de freinage (1) et doit être plus long que le temps de freinage (à définir au paramètre 2-16 Durée frein. DC) afin de permettre à l’étape de préfreinage de réduire la vitesse du moteur à environ 70 %. Si le temps d’arrêt est trop court, le freinage ne sera pas optimal et le moteur s’arrêtera en roue libre.

- Paramètre 2-15 Couple frein. DC : régler selon les besoins pour ralentir la charge. Si son réglage est trop bas, le moteur ne s’arrêtera pas complètement et passera en roue libre après la fin de la période de freinage.

- Paramètre 2-16 Durée frein. DC : régler ce paramètre sur environ 1 quart du temps d’arrêt programmé. Cela définit la durée de l’étape de freinage total (2).

### 9.9.5 Freinage progress

Pour les applications à forte inertie et/ou à charge variable nécessitant une puissance de freinage maximale, le démarreur progressif peut être configuré pour le freinage progressif.

Le démarreur progressif utilise un relais inverseur pour commander les contacteurs de marche avant et de freinage. Pendant le freinage, le démarreur progressif inverse la séquence des phases vers le moteur et fournit un courant réduit, ralentissant doucement la charge.

Lorsque la vitesse du moteur s’approche de zéro, le capteur de vitesse nulle (A2) arrête le démarreur progressif et ouvre le contacteur de freinage (K2).

Le freinage progressif peut être utilisé avec des réglages de moteur tant primaires que secondaires et doit être configuré séparément pour chacun de ces réglages.

Réglage des paramètres :

- Paramètre 2-9 Mode d’arrêt : régler sur Freinage progress.

- Paramètre 2-17 Limite cour frein. : régler selon les besoins pour ralentir la charge.

- Paramètre 2-18 Tempo frein. prog : contrôle le temps qu’attend le démarreur progressif après la réception d’un signal d’arrêt avant de commencer à fournir du courant de freinage au moteur. Régler pour laisser le temps à K1 et à K2 de commuter.

- Paramètre 7-1 Fonction entrée A : régler sur Capteur vit nulle.

- Paramètre 8-1 Fonction relais A : régler sur Relais frein. prog.

<span id="page-72"></span>

![](_img/p0072-03.png){width=68px}

![](_img/p0072-04.png){width=381px}

**Illustration 37: Exemple de câblage pour freinage progressif**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Alimentation triphasée</td><td>5</td><td>Entrée programmable A</td></tr>
<tr><td>2</td><td>Bornes du moteur</td><td>K1</td><td>Contacteur secteur (marche)</td></tr>
<tr><td>3</td><td>Sortie relais A</td><td>K2</td><td>Contacteur secteur (frein)</td></tr>
<tr><td>4</td><td>Alimentation bobine K1/K2</td><td>A2</td><td>Capteur de vitesse nulle</td></tr>
</table>
</div>

## 9.10 Nettoyage pompe

Le démarreur progressif peut effectuer un nettoyage de la pompe avant le démarrage progressif du moteur. Cela peut aider à déloger les débris de la roue.

Le nettoyage de la pompe démarre le moteur en marche arrière, puis en marche avant, puis l’arrête. Le nettoyage de la pompe peut être configuré pour répéter le processus jusqu’à 5 fois. Après le nombre de cycles de nettoyage spécifié, le démarreur progressif effectue le démarrage progressif programmé.

Le nettoyage de la pompe est contrôlé par l’entrée de démarrage/arrêt (START, COM+). Régler une entrée programmable sur « Nettoyage pompe » (voir le paramètre 7-1 Fonction entrée A pour plus de détails). S’assurer que l’entrée est fermée lorsque le signal de démarrage est appliqué.

<span id="page-73"></span>

![](_img/p0073-02.png){width=68px}

### Manuel d’utilisation

![](_img/p0073-04.png){width=411px}

**Illustration 38: Nettoyage pompe**

- 1 Paramètre 11-1 Couple impuls. AR 5 Paramètre 11-6 Tps arrêt pompe 2 Paramètre 11-2 Tps impuls. AR 6 Cycle de nettoyage 3 Paramètre 11-3 Limite courant marche avant 7 Paramètre 11-7 Nb Cycle nett pompe 4 Paramètre 11-4 Tps marche avant 8 Démarrage progressif programmé

## 9.11 Exploitation en sens inverse

Le démarreur progressif peut commander un contacteur inverseur pour faire fonctionner le moteur en sens inverse. Lorsque l’inversion est sélectionnée, le démarreur progressif effectue un démarrage progressif en utilisant la séquence de phases opposée à celle du fonctionnement normal.

L’inversion est commandée par l’entrée de démarrage/arrêt (START, COM+). Régler une entrée programmable sur « Direction AR » (paramètre 7-1 Fonction entrée A) et régler une sortie sur « Contac. Inverseur » (paramètre 8-1 Fonction relais A).

L’entrée doit être fermée lorsque le signal de démarrage est appliqué. Le démarreur progressif maintient le relais inversé dans le même état jusqu’à la fin du cycle de démarrage/d’arrêt.

L’exemple suivant est une installation simple, mais de nombreuses configurations différentes sont possibles en fonction des exigences de l’application. Contacter un fournisseur local pour obtenir une note d’application présentant d’autres options d’installation.

## R E M A R Q U E

Le premier démarrage après le changement de direction se fera à courant constant.

## R E M A R Q U E

Si une protection de la séquence de phases est requise, installer le contacteur inverseur du côté de la sortie (moteur) du démarreur progressif.

<span id="page-74"></span>

![](_img/p0074-03.png){width=68px}

![](_img/p0074-04.png){width=381px}

**Illustration 39: Schéma de raccordement**

- 1 Alimentation triphasée 5 Alimentation bobine K1/K2 2 Bornes du moteur K1 Contacteur de marche avant 3 Entrée programmable A (réglage = Direction AR) K2 Contacteur inverseur 4 Sortie relais A (réglage = Contac. Inverseur)

## 9.12 Exploitation en jogging

La fonction de jogging fait tourner le moteur à vitesse réduite pour permettre l’alignement de la charge ou dans le cadre d’une maintenance. Le moteur peut tourner en jogging en marche avant ou inversée.

Le jogging n’est disponible que lorsque le démarreur progressif est commandé via les entrées digitales (paramètre 1-1 Origine commande réglé sur Entrée logique). Pour faire tourner le moteur en jogging, régler une entrée programmable sur « Impulsion AV » ou « Impulsion AR » (voir le paramètre 7-1 Fonction entrée A pour plus de détails). S'assurer que l’entrée est fermée lorsque le signal de démarrage est appliqué.

## R E M A R Q U E

#### REFROIDISSEMENT RÉDUIT DU MOTEUR

Le fonctionnement en vitesse lente ne convient pas à une exploitation continue en raison du refroidissement réduit du moteur.

Le jogging provoque un échauffement plus rapide du moteur que la vitesse calculée par le modèle thermique moteur.

- Installer une thermistance de moteur ou prévoir un délai de redémarrage suffisant (à définir au paramètre 5-16 Tempo redémarrage).

Le couple maximal disponible en jogging vers l’avant correspond à environ 50-75 % du FLT du moteur, en fonction du moteur. Lorsque le moteur tourne en jogging inversé, le couple est d’environ 25-50 % du FLT.

Le paramètre 2-8 Couple impuls. et le paramètre 3-10 Couple impuls.-2 commandent le couple de jogging maximal disponible appliqué au moteur par le démarreur progressif.

<span id="page-75"></span>

![](_img/p0075-02.png){width=68px}

### Fonctionnement

## R E M A R Q U E

Le réglage du couple au-dessus de 50 % peut accroître les vibrations de l’arbre.

![](_img/p0075-06.png){width=303px}

**Illustration 40: Couple disponible en jogging**

![](_img/p0075-08.png){width=552px}

## 9.13 Exploitation en triangle intérieur

En cas de raccordement en triangle intérieur, saisir la valeur du courant de pleine charge pour le paramètre 1-2 I nom. moteur. Le démarreur progressif détecte automatiquement si le moteur est raccordé en ligne ou en triangle intérieur et calcule le bon niveau de courant du triangle intérieur.

Les fonctions de contrôle progressif, de jogging, de freinage et de contrôle biphasé ne sont pas prises en charge lorsque le démarreur progressif est raccordé en triangle intérieur (6 fils). Si ces fonctions sont programmées alors que le démarreur progressif est raccordé en triangle intérieur, son comportement est le suivant :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Démarrage par contrôle progressif</td><td>Le démarreur progressif effectue un démarrage par courant constant.</td></tr>
<tr><td>Arrêt par contrôle pro-gressif</td><td>Le démarreur progressif effectue un arrêt progressif par TVR si le temps d’arrêt défini au paramè-<br>tre 2-10 Temps d’arrêt est supérieur à 0 s. Si le temps d’arrêt défini au paramètre 2-10 Temps d’arrêt est réglé sur 0 s, le démarreur progressif effectue un arrêt en roue libre.</td></tr>
<tr><td>Jogging</td><td>Le démarreur progressif émet un avertissement avec le message d’erreur Opt. non acceptée.</td></tr>
<tr><td>Freinage DC</td><td>Le démarreur progressif effectue un arrêt en roue libre.</td></tr>
<tr><td>Freinage progressif</td><td>Le démarreur progressif effectue un arrêt en roue libre.</td></tr>
<tr><td>Contrôle 2 ph.</td><td>Le démarreur progressif s’arrête et affiche le message d’erreur Lx-Tx en court-circuit.</td></tr>
</table>
</div>

## R E M A R Q U E

Lorsqu’il est raccordé en triangle intérieur, le démarreur progressif ne détecte pas de perte de phase sur T2 pendant le fonctionnement.

<span id="page-76"></span>

![](_img/p0076-01.png){width=68px}

### Manuel d’utilisation

### Fonctionnement

## R E M A R Q U E

Si le démarreur progressif ne détecte pas correctement le raccordement du moteur, utiliser le paramètre 20-6 Raccordement mot.

## 9.14 Réglages secondaires du moteur

Le démarreur progressif peut être programmé avec deux profils de démarrage et d’arrêt distincts. Cela permet au démarreur progressif de commander le moteur dans deux configurations de démarrage et d’arrêt différentes. Les réglages secondaires du moteur sont idéaux pour les moteurs (Dahlander) à double enroulement, pour les applications à moteurs multiples et pour les situations dans lesquelles le moteur peut démarrer dans deux conditions différentes (comme les convoyeurs chargés et déchargés). Les réglages secondaires du moteur peuvent également être utilisés dans des applications en service/en attente.

## R E M A R Q U E

Pour les applications en service/en attente, régler le paramètre 6-17 Surchauf. moteur sur Journal uniquement et installer une protection contre la température pour chaque moteur.

Pour utiliser les réglages secondaires du moteur, régler une entrée programmable sur Sélection moteur. L’entrée doit être fermée lorsqu’une commande de démarrage est donnée (voir le paramètre 7-1 Fonction entrée A et le paramètre 7-5 Fonction entrée B). Le démarreur progressif vérifie quels réglages du moteur sont utilisés au démarrage et utilise ces mêmes réglages pour le cycle de démarrage/arrêt complet.

Le démarreur progressif utilise les réglages secondaires du moteur pour contrôler le démarrage lorsque celui-ci est commandé via une entrée programmable (voir le paramètre 7-1 Fonction entrée A et le paramètre 7-5 Fonction entrée B).

<span id="page-77"></span>

![](_img/p0077-03.png){width=68px}
