# Manuel d'utilisation

```{admonition} Document d'origine
:class: note

- **Gamme** : iC2
- **Type** : Manuel
- **Langue** : Français
- **Pages** : 2
- **PDF officiel Danfoss** : <https://assets.danfoss.com/documents/latest/600731/document.pdf>
```

## Manuel d'utilisation

<span id="page-1"></span>

## *130R1215*

![](_img/p0001-03.png){width=504px}

##### M00330

AQ379331704297fr-010601Manuel d’utilisation

## Variateurs de fréquence iC2-Micro

### 1 Présentation

Ce manuel d’utilisation contient les informations nécessaires à l’installation et à la mise en service du variateur par du personnel qualifié. Lire et suivre les consignes pour utiliser le variateur en toute sécurité et de manière professionnelle.

Ne pas jeter d’équipement contenant des composants électriques avec les ordures ménagères. Un tel équipement doit être collecté séparément conformément à la législation locale en vigueur.

### 2 Sécurité

Faire particulièrement attention aux consignes de sécurité et aux avertissements d’ordre général afin d’éviter tout risque de décès, de blessures graves et de dégâts matériels.

**AVERTISSEMENT**

##### HAUTE TENSION

Les variateurs contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation réseau CA, à l’alimentation CC ou à la répartition de la charge.

 Pour éviter tout choc électrique, le variateur IP20 doit être installé dans une armoire ou avec un kit de conversion IP21. **DÉMARRAGE IMPRÉVU**

Le moteur peut démarrer à tout moment à partir du panneau de commande, des entrées E/S, du bus de terrain ou de MyDrive® Insight, lorsque le variateur est relié à l’alimentation de réseau CA, à l’alimentation CC ou aux bornes de répartition de charge.

**TEMPS DE DÉCHARGE**

Le variateur contient des condensateurs de bus CC qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints.

 Arrêter le moteur, couper le réseau CA et les moteurs à aimant permanent. Supprimer les alimentations du bus CC, y compris les batteries de secours, les alimentations UPS et les connexions du bus CC à d’autres variateurs.  Attendre que les condensateurs soient complètement déchargés et le vérifier par une mesure avant de procéder à un entretien ou à une réparation.

 Le temps d’attente minimum est de 4 minutes pour les variateurs MA01c–MA02c et MA01a–MA03a et de 15 minutes pour les variateurs MA04a–MA05a.

##### COURANT DE FUITE

Les courants de fuite du variateur dépassent 3,5 mA. S’assurer que la taille minimale du conducteur de terre est conforme aux réglementations de sécurité locales relatives aux équipements à courant de contact élevé.

### 3 Installation

#### 3.1 Encombrement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td rowspan="2">Taille du boîtier de pro-tection</td><td colspan="3">Hauteur<br>[mm (po)]</td><td colspan="2">Largeur<br>[mm (po)]</td><td>Profondeur [mm (po)]<sup>(1)</sup></td><td>Trous de fixation [mm (po)]</td><td rowspan="9">W Ø A w<br>D<br>hH e30bv012.10</td></tr>
<tr><td>H</td><td>H1<sup>(2)</sup></td><td>h</td><td>L</td><td>l</td><td>P</td><td>A</td></tr>
<tr><td>MA01c</td><td>150 (5,9)</td><td>216 (8,5)</td><td>140,4 (5,5)</td><td>70 (2,8)</td><td>55 (2,2)</td><td>143 (5,6)</td><td>4,5 (0,18)</td></tr>
<tr><td>MA02c</td><td>176 (6,9)</td><td>232,2 (9,1)</td><td>150,5 (5,9)</td><td>75 (3,0)</td><td>59 (2,3)</td><td>157 (6,2)</td><td>4,5 (0,18)</td></tr>
<tr><td>MA01a</td><td>150 (5,9)</td><td>202,5 (8,0)</td><td>140,4 (5,5)</td><td>70 (2,8)</td><td>55 (2,2)</td><td>158 (6,2)</td><td>4,5 (0,18)</td></tr>
<tr><td>MA02a</td><td>186 (7,3)</td><td>240 (9,4)</td><td>176,4 (6,9)</td><td>75 (3,0)</td><td>59 (2,3)</td><td>175 (6,9)</td><td>4,5 (0,18)</td></tr>
<tr><td>MA03a</td><td>238,5 (9,4)</td><td>291 (11,5)</td><td>226 (8,9)</td><td>90 (3,5)</td><td>69 (2,7)</td><td>200 (7,9)</td><td>5,5 (0,22)</td></tr>
<tr><td>MA04a</td><td>292 (11,5)</td><td>365,5 (14,4)</td><td>272,4 (10,7)</td><td>125 (4,9)</td><td>97 (3,8)</td><td>244,5 (9,6)</td><td>7,0 (0,28)</td></tr>
<tr><td>MA05a</td><td>335 (13,2)</td><td>396,5 (15,6)</td><td>315 (12,4)</td><td>165 (6,5)</td><td>140 (5,5)</td><td>248 (9,8)</td><td>7,0 (0,28)</td></tr>
</table>
</div>

_1) Le potentiomètre sur le panneau de commande local dépasse de 6,5 mm (0,26 pouces) du variateur._

_2) plaque de connexion à la terre incluse._

|3.2 Dégagement|||
|---|---|---|
|**Taille du boîtier de protection**|**Dégagement minimum [température maximum : 50 °C (122 °F)]**||
|Toutes les tailles de boîtier|En haut et en bas : 100 mm (3,9 po)||
|MA01a–MA05a, MA02c|Côtés : 0 mm (0 po)||
|MA01c (refroidissement naturel)|Côtés : 0 mm (0po)pour 40 °C (104 °F), 10 mm (0,39po) etplus|pour 50 °C (122 °F)|
|3.3 Raccordement au réseau<br>l Raccorder les fils de terre à la born<br>l Connecter le moteur aux bornes U|et au moteur<br>e PE.<br>, V et W.|**bv011.10**|
|l Raccorder l'alimentation secteur a<br>(monophasée) et serrer.|ux bornes L1/L, L2 et L3/N (triphasée) ou L1/L et L3/Ne30||

![](_img/p0001-29.png){width=163px}

- Pour connaître le couple de serrage maximum requis, voir à l’arrière de la protection borniers.

#### 3.4 Répartition de la charge/frein

**Répartition de la charge** -UDC et +UDC/+BR **Freinage** -BR et +UDC/+BR  Pour les variateurs MA01a, MA02a et MA03a, câble avec connecteur recommandé (Réceptacles et languettes FASTON totalement isolés Ultra-Pod, 521366-2, TE Connectivity).  Pour les autres tailles de boîtier, raccorder les câbles sur la borne correspondante et serrer. Pour connaître le couple de serrage maximum requis, voir à l’arrière de la protection borniers.

 Pour plus d’informations, contacter Danfoss ou se reporter au Manuel de configuration du variateur.

**REMARQUE**

Noter la présence possible d’un niveau de tension aux bornes +UDC/+BR et -UDC pouvant atteindre 850 V CC. Non protégé contre les courts-circuits.

#### 3.5 Bornes de commande

l Toutes les bornes des câbles de commande sont placées sous la protection borniers à l’avant du variateur.

l Voir à l’arrière de la protection borniers la disposition des bornes de commande et des commutateurs.

![](_img/p0001-39.png){width=474px}

**Illustration 1: Dégagement de la Illustration 2: Vue d’ensemble des bornes de commande en configuration PNP protection borniers à l'aide d'un et réglage d’usine (mode de commande de vitesse) tournevis**

#### 3.6 Port RJ45 et commutateur de terminaison RS-485

![](_img/p0001-42.png){width=487px}

**REMARQUE**

 Le port RJ45 prend en charge jusqu’à 3 m (9,8 pi) de câble blindé CAT5e, qui n’est **PAS** utilisé pour connecter directement le variateur à un PC. Le non-respect de cette consigne endommagera le PC.

 Le commutateur de terminaison RS-485 doit être réglé sur **ON** si le variateur se trouve à l’extrémité du bus de terrain.  Ne pas actionner le commutateur de terminaison RS-485 lorsque le variateur est sous tension.

### 4 Programmation

#### 4.1 Panneau de commande

![](_img/p0001-48.png){width=508px}

*Tableau 1: Voyants d’état et de fonctionnement*

*Tableau 2: Voyant de fonctionnement*

**ST2 Inactif Actif Clignotement Clignotement rapide** Process actuel<sup>(1)</sup> Proc. 1 Proc. 2 Proc. 1 Proc. 2 Programmationprocess<sup>(2)</sup> Proc. 1 Proc. 2 Proc. 2 Proc. 1 _1) Sélectionner le process actif au paramètre_ P6.6.1 Process actif _._

_2) Sélectionner la programmation process au paramètre_ P6.6.2 Programmation process _._

#### 4.2 Fonctionnement avec le panneau de commande

Après la mise sous tension du variateur, appuyer sur le bouton [ _Home/Menu_ ] pour basculer entre l’affichage d’état et le menu

principal. Utiliser les boutons [ _Haut/Bas_ ] pour sélectionner les éléments, puis appuyer sur le bouton [ _OK_ ] pour valider.

![](_img/p0001-54.png){width=456px}

#### 4.3 Adaptation automatique au moteur (AMA)

l Grâce à l’exécution d’une AMA en mode VVC+, le variateur construit un modèle mathématique du moteur afin d’optimiser la compatibilité entre le variateur et le moteur et d’améliorer ainsi la performance de contrôle du moteur.

l Il est parfois impossible d’effectuer une version complète du test sur certains moteurs. Dans ce cas, sélectionner [2] Activer AMA réduite au paramètre P 4.2.1.3 Mode AMA.

l L’AMA se termine en 5 minutes. Pour de meilleurs résultats, exécuter la procédure suivante sur un moteur froid.

1. Régler les données du moteur conformément à la plaque signalétique du moteur.

2. Si nécessaire, définir la longueur du câble moteur dans le paramètre P 4.2.1.4 Longueur câble moteur.

3. Définir [1] Activer AMA complète ou [2] Activer AMA réduite pour le paramètre P 4.2.1.3 Mode AMA. L’écran principal affiche _Démarrage de l’AMA_ .

4. Appuyer sur le bouton [ _Start_ ]. Le test s’effectue automatiquement, puis l’écran principal indique qu’il est terminé.

5. Une fois l’AMA terminée, appuyer sur n’importe quel bouton pour quitter et revenir au mode de fonctionnement normal.

|Démarrage de l’AMA|||AMA active||AMA terminée<br>e3|
|---|---|---|---|---|---|
|5 Dépa<br>**Tableau 4:**|nnage<br>Résumé des événements d’avertissement et|||**de défaut**||
|**Numéro**|**Description**|**Avertisse**<br>**ment**|**Défaut**|**Alarme**<br>**verrouil**<br>**lée**|**Cause**|
|2|Déf.zéro signal|X|X|–|Le signal sur la borne 33 ou 34 équivaut à moins de 50 %<br>de la valeur définie aux paramètresP 9.5.2.3 Ech.min.U/<br>born.33,P 9.5.2.5 Ech.min.I/born.33,P 9.5.3.3 Ech.min.U/<br>born.34, etP 9.5.3.5 Ech.min.I/born.34.|
|3|Pas de moteur|X|X|–|Aucun moteur n’a été connecté à la sortie du variateur.|
|4|Perte phase secteur(1)<sup>(1)</sup>|X|X|X|Absence de l’une des phases côté alimentation ou dés-<br>équilibre trop important de la tension. Vérifier la tension<br>d’alimentation.|
|7|Surtension CC<sup>(1)</sup>|X|X|–|La tension du bus CC dépasse la limite.|

<span id="page-2"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse ment</strong></th><th><strong>Défaut</strong></th><th><strong>Alarme verrouil lée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>8</td><td>Sous-tension CC<sup>(1)</sup></td><td>X</td><td>X</td><td>–</td><td>La tension du bus CC est inférieure à la limite d’avertissement tension basse.</td></tr>
<tr><td>9</td><td>Surcharge onduleur</td><td>X</td><td>X</td><td>–</td><td>Durée trop longue de charge supérieure à 100 %.</td></tr>
<tr><td>10</td><td>Surtempérature mo-teur ETR</td><td>X</td><td>X</td><td>–</td><td>Le moteur est trop chaud en raison d’une charge de plus de 100 % trop longue.</td></tr>
<tr><td>11</td><td>Surtempérature ther-mistance moteur</td><td>X</td><td>X</td><td>–</td><td>La thermistance ou la liaison de la thermistance est inter-rompue, ou le moteur est trop chaud.</td></tr>
<tr><td>12</td><td>Limite de couple</td><td>X</td><td>X</td><td>–</td><td>Le couple dépasse la valeur définie au P 5.10.1 Limite couple moteur ou au P 5.10.2 Limite couple régénérateur.</td></tr>
<tr><td>13</td><td>Surcourant</td><td>X</td><td>X</td><td>X</td><td>La limite de courant de pointe de l’onduleur est dépassée. Si ce défaut survient lors de la mise sous tension, vérifier si les câbles de puissance ne sont pas connectés par erreur aux bornes du moteur.</td></tr>
<tr><td>14</td><td>Défaut terre</td><td>X</td><td>X</td><td>X</td><td>Présence de fuite à la terre d’une phase de sortie.</td></tr>
<tr><td>16</td><td>Court-circuit</td><td>–</td><td>X</td><td>X</td><td>Court-circuit dans le moteur ou aux bornes du moteur.</td></tr>
<tr><td>17</td><td>Tempo. mot ctrl</td><td>X</td><td>X</td><td>–</td><td>Pas de communication avec le variateur.</td></tr>
<tr><td>18</td><td>Échec au démar.</td><td>–</td><td>X</td><td>–</td><td>Peut être provoqué par un moteur bloqué.</td></tr>
<tr><td>25</td><td>Court-circuit rés. frein.</td><td>–</td><td>X</td><td>X</td><td>Court-circuit résistance de freinage et fonction de freinage déconnectée.</td></tr>
<tr><td>26</td><td>Frein surcharge</td><td>X</td><td>X</td><td>–</td><td>La puissance transmise à la résistance de freinage lors des 120 dernières s dépasse la limite. Corrections possibles : Réduire l’énergie de freinage en diminuant la vitesse ou en allongeant le temps de rampe.</td></tr>
<tr><td>27</td><td>Court-circuit IGBT frein/hacheur de frei-nage</td><td>–</td><td>X</td><td>X</td><td>Transistor de freinage court-circuité et fonction de frei-nage déconnectée.</td></tr>
<tr><td>28</td><td>Contrôle freinage</td><td>–</td><td>X</td><td>X</td><td>La résistance de freinage n’est pas connectée/ne marche pas.</td></tr>
<tr><td>30</td><td>Perte de phase U</td><td>–</td><td>X</td><td>X</td><td>Phase moteur U absente. Vérifier la phase.</td></tr>
<tr><td>31</td><td>Perte de phase V</td><td>–</td><td>X</td><td>X</td><td>Phase moteur V absente. Vérifier la phase.</td></tr>
<tr><td>32</td><td>Perte de phase W</td><td>–</td><td>X</td><td>X</td><td>Phase moteur W absente. Vérifier la phase.</td></tr>
<tr><td>36</td><td>Panne secteur</td><td>X</td><td>X</td><td>–</td><td>Cet avertissement/ce défaut n’est actif que si la tension d’alimentation du variateur est inférieure à la valeur défi-nie au P 2.3.7 Limite perte de puissance du contrôleur, et si le P 2.3.6 Action perte de puissance n’est PAS réglé sur [0] Pas de fonction.</td></tr>
<tr><td>38</td><td>Défaut interne</td><td>–</td><td>X</td><td>X</td><td>Contacter le fournisseur local.</td></tr>
<tr><td>40</td><td>Surcharge T15</td><td>X</td><td>–</td><td>–</td><td>Vérifier la charge connectée à la borne 15 ou supprimer le court-circuit.</td></tr>
<tr><td>46</td><td>Défaut de tension de commande de gâ-chette</td><td>–</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>47</td><td>Alim. 24 V bas.</td><td>X</td><td>X</td><td>X</td><td>L’alimentation 24 V CC peut être surchargée.</td></tr>
<tr><td>50</td><td>L’étalonnage AMA a échoué</td><td>–</td><td>X</td><td>–</td><td>Une erreur d’étalonnage s’est produite.</td></tr>
<tr><td>51</td><td>AMA, vérifier Unom et Inom</td><td>–</td><td>X</td><td>–</td><td>Configuration erronée pour la tension et/ou le courant du moteur.</td></tr>
<tr><td>52</td><td>AMA Inom bas</td><td>–</td><td>X</td><td>–</td><td>Le courant du moteur est trop bas. Vérifier les réglages.</td></tr>
<tr><td>53</td><td>AMA gros moteur</td><td>–</td><td>X</td><td>–</td><td>La puissance du moteur est trop importante pour que l’AMA puisse fonctionner.</td></tr>
<tr><td>54</td><td>AMA petit moteur</td><td>–</td><td>X</td><td>–</td><td>La puissance du moteur est trop faible pour que l’AMA puisse fonctionner.</td></tr>
<tr><td>55</td><td>Plage de paramètres AMA</td><td>–</td><td>X</td><td>–</td><td>Les valeurs des paramètres du moteur sont hors de la plage admissible. L’AMA ne fonctionne pas.</td></tr>
<tr><td>56</td><td>AMA interrompue</td><td>–</td><td>X</td><td>–</td><td>L’AMA est interrompue.</td></tr>
<tr><td>57</td><td>Dépas. tps AMA</td><td>–</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>58</td><td>AMA interne</td><td>–</td><td>X</td><td>–</td><td>Contacter le fournisseur local.</td></tr>
<tr><td>59</td><td>Limite de courant</td><td>X</td><td>X</td><td>–</td><td>Le variateur est en surcharge.</td></tr>
<tr><td>60</td><td>Verrouillage externe</td><td>–</td><td>X</td><td>–</td><td>Fonction de verrouillage externe activée.</td></tr>
<tr><td>61</td><td>Erreur retour</td><td>X</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>63</td><td>Frein mécanique bas</td><td>–</td><td>X</td><td>–</td><td>Le courant du moteur réel n’a pas dépassé le courant d’activation du frein au cours de l’intervalle « Temporisa-tion du démarrage ».</td></tr>
<tr><td>69</td><td>T carte puis.</td><td>X</td><td>X</td><td>X</td><td>La température de déclenchement de la carte de puis-sance a dépassé la limite supérieure.</td></tr>
<tr><td>80</td><td>Init. variateur</td><td>–</td><td>X</td><td>–</td><td>Tous les réglages des paramètres sont initialisés aux ré-glages par défaut.</td></tr>
<tr><td>87</td><td>Freinage CC auto</td><td>X</td><td>–</td><td>–</td><td>Se produit sur un réseau IT lorsque le variateur lâche le moteur et que la tension CC est supérieure à 830 V sur les unités 400 V ou à 425 V sur les unités 200 V. Le moteur consomme de l’énergie sur le bus CC. Cette fonction peut être activée/désactivée au P 2.3.13 Freinage CC auto.</td></tr>
<tr><td>95</td><td>Détection perte de charge</td><td>X</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>99</td><td>Rotor bloqué</td><td>–</td><td>X</td><td>–</td><td>Le rotor est bloqué.</td></tr>
<tr><td>126</td><td>Moteur en rotation</td><td>–</td><td>X</td><td>–</td><td>Le moteur PM tourne lors de l’AMA.</td></tr>
<tr><td>127</td><td>FCEM trop élevée</td><td>X</td><td>–</td><td>–</td><td>La FCEM du moteur PM est trop élevée avant le démar-rage.</td></tr>
<tr><td>Err. 89</td><td>Paramètre en lecture seule</td><td>–</td><td>–</td><td>–</td><td>Impossible de modifier les paramètres.</td></tr>
<tr><td>Err. 95</td><td>Pas en fonction.</td><td>–</td><td>–</td><td>–</td><td>Les paramètres ne peuvent être modifiés qu’avec le mo-teur à l’arrêt.</td></tr>
<tr><td>Err. 96</td><td>Saisie d’un mot de passe erroné</td><td>–</td><td>–</td><td>–</td><td>Se produit lors de l’utilisation d’un mot de passe erroné pour modifier un paramètre protégé par mot de passe.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Variateur de fréquence</td><td>02A4</td><td>04A8</td></tr>
<tr><td>Sortie d’arbre typique [kW (HP)]</td><td>0,37 (0,5)</td><td>1,1 (1,5)</td></tr>
<tr><td>Taille du boîtier de protection</td><td>MA01c</td><td>MA02c</td></tr>
<tr><td colspan="3"><strong>Courant de sortie</strong></td></tr>
<tr><td>Continu (3 x 200-240 V CA) [A]</td><td>2,4</td><td>4,8</td></tr>
<tr><td>Intermittent (3 x 200-240 V CA) [A]</td><td>3,6</td><td>7,2</td></tr>
<tr><td><strong>Section maximum du câble</strong> (secteur, moteur) [mm<sup>2</sup>/AWG]</td><td colspan="2">4/10</td></tr>
<tr><td colspan="3"><strong>Courant d’entrée maximum</strong></td></tr>
<tr><td>Continu (1 x 100-120 V) [A]</td><td>11,6</td><td>25,6</td></tr>
<tr><td>Intermittent (1 x 100-120 V) [A]</td><td>17,4</td><td>38,4</td></tr>
<tr><td>Type de filtre CEM</td><td colspan="2">C4</td></tr>
</table>
</div>

### 6 Spécifications

||||**Humidité relative**||5 à 95 %, sans condensation pendant le fonctionnement.|
|---|---|---|---|---|---|
|**Tableau 5: Alimentation réseau 1 x 100-120 V CA (surcharge normale de 150 % pendant 1 minute)**|||**Altitude** (1)||Sans déclassement : 1 000 m (3 280 pi). Avec déclassement : 1 000 m (3 280 pi) à|
|Variateur de fréquence<br>Sortie d’arbre typique [kW (HP)]<br>Taille du boîtier de protection<br>**Courant de sortie**|02A4<br>0,37 (0,5)<br>MA01c|04A8<br>1,1 (1,5)<br>MA02c|**Degré de contamina-**<br>**tion**|Stockage<br>Transport<br>Fonctionne-<br>ment|4 000 m (13 123 pi), déclasser le courant de sortie de 1 % tous les 100 m (328 pi).<br>CEI 60721-3-1, Classe 1C2 (gaz agressifs), Classe 1S11 (poussière/sable).<br>CEI 60721-3-2, Classe 2C2 (gaz agressifs), Classe 2S5 (poussière/sable).<br>CEI 60721-3-3, Classe C4 (gaz agressifs), Classe 3S6 (poussière/sable).|
|Continu (3 x 200-240 V CA) [A]|2,4|4,8|**Conditions méca-**|Stockage|CEI 60721-3-1, Classe 1M11.|
|Intermittent (3 x 200-240 V CA) [A]|3,6|7,2|**niques**|Transport|CEI 60721-3-2, Classe 2M4.|
|**Section maximum du câble** (secteur,<br>moteur) [mm 2 /AWG]||4/10||Exploitation|CEI 60721-3-3, Classe 3M11.|

_1) En ce qui concerne la conformité à la norme CEI 61800-5-1, l’altitude maximale par défaut est de 2 000 m (6 562 pi). Si le site d’installation se trouve à une altitude comprise entre 2 000 m (6 562 pi) et 4 000 m (13 123 pi), contacter Danfoss pour plus d’informations._

|**Courant d’entrée maximum**||||
|---|---|---|---|
|Continu (1 x 100-120 V) [A]<br>Intermittent (1 x 100-120 V) [A]|11,6<br>17,4|25,6<br>38,4|8 Compatibilité CEM et longueur du câble moteur|
|Type de filtre CEM||C4|l Le variateur avec filtre CEM intégré respecte les limites d’émissions rayonnées C2.|
|**Tableau 6: Alimentation réseau 1 x 200-240 V CA (surcharge normale de 150 % pendant 1 minute)**|||l Le variateur équipé d’un filtre CEM non intégré répond aux exigences C4 d’émissions conduites/rayonnées.|

l Le variateur est conçu pour fonctionner avec des performances optimales dans les longueurs de câble moteur maximales définies dans Tableau 11.

|Variateur de fréquence||02A2||04A2||06A8||09A6||||||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Sortie d’arbre typique [kW (HP)]||0,37 (0,5)||0,75 (1,0)||1,5 (2,0)||2,2 (3,0)||||||||||||||
|Taille du boîtier de protection||MA01c||MA01c||MA02c||MA02a|||**Tableau 10: Compatibilité CEM Longueur du câble moteur**|||||||||||
|**Courant de sortie**|||||||||||**Variateur avec filtre CEM intégré**||||**Longueur max. du câble moteur (blindé), à 4 kHz**|||||||
|Continu (3 x 200-240 V CA) [A]||2,2||4,2||6,8||9,6|||||||**C1 (conduite)**||||**C2 (conduite)**|||
|Intermittent (3 x 200-240 V CA) [A]||3,3||6,3||10,2||14,4|||1x200-240 V||||5 m (16,4 pi)||||–|||
|**Section maximum du câble** (secteur,<br>moteur) [mm 2 /AWG]||||||4/10|||||**Tableau 11: Longueur maximale du câble moteur**<br>3 x 400-480 V||||–||||15 m (49,2 pi)|||
|**Courant d’entrée maximum**<br>Continu (1 x 200-240 V) [A]<br>Intermittent (1 x 200-240 V) [A]||6,1<br>8,3||11,6<br>15,6||18,7<br>26,4||26,4<br>37|||**Longueur max. du câble moteur (blindé)**<br>50 m (164 pi)||||||**Longueur max. du câble moteur (non blindé)**<br>75 m (246 pi)|||||
|Type de filtre CEM||||||C1/C4|||||9 Fusibles et disjoncteurs|||||||||||
|**Tableau 7: Alimentation réseau 3 x 200-240 V CA (surcharge normale 150 % pendant 1 minute)**|||||||||||**Tableau 12: Fusibles et disjoncteurs**|||||||||||
|Variateur de fréquence||02A4|04A2|07A8|11A0|15A2|24A2|31A0||46A2|**iC2-Micro**|**Hors armoire**|||||**Installé dans une armoire**|||||
|Sortie d’arbre typique [kW (HP)]||0,37 (0,5) 0,75 (1,0) 1,5 (2,0)|||2,2 (3,0)|3,7 (5,0)|5,5 (7,5)|7,5 (10)||11 (15)||**Fusibles UL**||||**Fusibles CE**|**Disjoncteur**|**Disjoncteur**||**Taille de l’armoire**|**Volume**|
|Taille du boîtier de protection<br>**Courant de sortie**<br>Continu (3 x 200-240 V CA) [A]||MA01a<br>2,4|MA01a<br>4,2|MA02a<br>7,8|MA03a<br>11|MA03a<br>15,2|MA04a<br>24,2|MA04a<br>31||MA05a<br>46,2|**kW (HP)**|**RK1**|**T**|**J**|**CC**|**gG**|**UL**<br>**ABB MS165**<br>**Seuil de dé-**<br>**clenchement**|**CE**<br>**Eaton Ni-**<br>**veau de dé-**<br>**clenchement**||**de test**<br>**[hauteur x largeur x**<br>**profondeur]**<br>**[mm (po)]**|**mini-**<br>**mum de**<br>**l’armoire**<br>**[L]**|
|Intermittent (3 x 200-240 V CA) [A]||3,6|6,3|11,7|16,5|22,8|36,3|46,5||69,3|||||||**maximal**|**maximum**||||
|**Section maximum du câble** (secteur,<br>moteur) [mm 2 /AWG]<br>**Courant d’entrée maximum**||||4/10||||16/6|||SCCR minimal<br>Courant de court-cir-<br>cuit maximal|5 kA<br>–|5 kA<br>100 kA|||1 kA/3 kA (1) (1)<br>5 kA|5 kA<br>65 kA (2)|1 kA/3 kA (1)<br>5 kA||||
|Continu (3 x 200-240 V) [A]||3,8|6,7|12,5|17,7|24,3|33|42||42|**1 x 100-120 V CA**|||||||||||
|Intermittent (3 x 200-240 V) [A]||5,7|8,3|18,8|26,6|35,3|49,5|63||63|0,37 (0,5)|25 A||||25 A|25 A|PKZM4-25||500 x 400 x 260|52|
|Type de filtre CEM||||||C4|||||1,1 (1,5)|35 A||||50 A|42 A|PKZM4-50||(19,7 x 15,7 x 10,2)||
|**Tableau 8: Alimentation réseau 3 x 380-480 V CA (surcharge normale de 150 % pendant 1 minute), MA01a–MA02a**|||||||||||**1 x 200-240 V CA**<br>0,37-0,75 (0,5-1,0)|25 A||||25 A|25 A|PKZM4-25||500 x 400 x 260|52|
|Variateur de fréquence|01A2||02A2|03A7||05A3|07A2||09A0||1,5 (2,0)|35 A||||35 A|32 A|PKZM4-32||(19,7 x 15,7 x 10,2)||
|Sortie d’arbre typique [kW (HP)]|0,37 (0,5)||0,75 (1,0)|1,5 (2,0)||2,2 (3,0)|3,0 (4,0)||4,0 (5,5)||2,2 (3,0)|40 A||||50 A|42 A|PKZM4-50||||
|Taille du boîtier de protection|MA01aMA01aMA01aMA02aMA02aMA02a||||||||||**3 x 200-240 V CA**|||||||||||
|**Courant de sortie**|||||||||||0,37-0,75 (0,5-1,0)|15 A||||16 A|16 A|PKZM0-16||500 x 400 x 260|52|
|Continu (3 x 380-440 V) [A]|1,2||2,2|3,7||5,3|7,2||9,0||1,5 (2,0)|30 A||||32 A|32 A|PKZM4-32||(19,7 x 15,7 x 10,2)||
|Intermittent (3 x 380-440 V) [A]|1,8||3,3|5,6||8,0|10,8||13,7||2,2-3,7 (3,0-5,0)|40 A||||40 A|42 A|PKZM4-40||||
|Continu (3 x 440-480 V) [A]|1,1||2,1|3,4||4,8|6,3||8,2||5,5-7,5 (7,5-10)|60 A||||63 A|65 A|PKZM4-63||800 x 400 x 300|96|
|Intermittent (3 x 440-480 V) [A]|1,7||3,2|5,1||7,2|9,5||12,3||11 (15)|60 A||||63 A (80 A (3) (3) )|80 A|NZMN1-A80||(31,5 x 15,7 x 11,8)||
|**Section maximum du câble** (sec-<br>teur, moteur) [mm 2 /AWG]||||||4/10|||||**3x380-480 V**<br>0,37-1,5 (0,5-2,0)|15 A||||16 A|16 A|PKZM0-16||500 x 400 x 260|52|
|**Courant d’entrée maximum**|||||||||||2,2-4,0 (3,0-5,5)|30 A||||32 A|32 A|PKZM4-32||(19,7 x 15,7 x 10,2)||
|Continu (3 x 380-440 V) [A]|1,9||3,5|5,9||8,5|11,5||14,4||5,5-7,5 (7,5-10)|40 A||||40 A|42 A|PKZM4-40||||
|Intermittent (3 x 380-440 V) [A]|2,6||4,7|8,7||12,6|16,8||20,2||11-15 (15-20)|60 A||||63 A|65 A|PKZM4-63||800 x 400 x 300|96|
|Continu (3 x 440-480 V) [A]<br>Intermittent (3 x 440-480 V) [A]|1,7<br>2,3||3,0<br>4,0|5,1<br>7,5||7,3<br>10,8|9,9<br>14,4||12,4<br>17,5||18,5-22 (25-30)|60 A||||63 A (80 A (3) )|80 A|NZMN1-A80||(31,5 x 15,7 x 11,8)||
|Type de filtre CEM||||||C2/C4|||||1) La valeur nominale est de 1 kA pour un courant d’entrée continu maximal allant jusqu’à 16 A et de 3 kA pour un courant d’entrée continu maximal<br>supérieur à 16 A.|||||||||||

_2) Les dimensionnements puissance du variateur jusqu’à 15 kW (20 HP) sont de 65 kA lorsqu’ils sont protégés par un CMC de type E, et ceux de 18,5 kW (25 HP) et 22 kW (30 HP) sont de 50 kA lorsqu’ils sont protégés par un CMC de type E._

|**Tableau 9: Alimentation réseau 3 x 380-480 V CA (surcharge normale de 150 % pendant 1 minute), MA03a–MA05a**||||||||||||||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

|**Tableau 10: Compatibilité CEM**||**Longueur**|**du câble moteur**|||||
|---|---|---|---|---|---|---|---|
|**Variateur avec filtre CE**|**M intégré**||**Longueur max. du**|**câble moteur (blindé), à 4 kHz**||||
||||**C1 (conduite)**||**C2 (conduite)**|||
|1x200-240 V|||5 m (16,4 pi)||–|||
|3 x 400-480 V|||–||15 m (4|9,2pi)||
|**Tableau 11: Longueur**|**maximale du câble**||**moteur**|||||
|**Longueur max. du câble moteur (blindé)**||||**Longueur max. du câble moteur (non blindé)**||||
|50 m (164pi)||||75 m (246pi)||||
|9 Fusibles et di<br>**Tableau 12: Fusibles e**<br>|sjonct<br>**t disjon**<br>|eurs<br>**cteurs**<br>||||||
|**iC2-Micro**|**Hors armoire**|||**Installé dans**|**une armoire**|||
||**Fusibles UL**||**Fusibles CE**|**Disjoncteur**<br>**UL**|**Disjoncteur**<br>**CE**|**Taille de l’armoire**<br>**de test**<br>|**Volume**<br>**mini-**<br>|
|**kW (HP)**|**RK1**|**T**<br>**J**<br>**CC**|**gG**|**ABB MS165**<br>**Seuil de dé-**<br>**clenchement**<br>**maximal**|**Eaton Ni-**<br>**veau de dé-**<br>**clenchement**<br>**maximum**|**[hauteur x largeur x**<br>**profondeur]**<br>**[mm (po)]**|**mum de**<br>**l’armoire**<br>**[L]**|
|SCCR minimal|5 kA|5 kA|1 kA/3 kA(1)<sup>(1)</sup>|5 kA|1 kA/3 kA<sup>(1)</sup>|||
|Courant de court-cir-<br>cuit maximal|–|100 kA|5 kA|65 kA<sup>(2)</sup>|5 kA|||
|**1 x 100-120 V CA**||||||||
|0,37 (0,5)|25 A||25 A|25 A|PKZM4-25|500 x 400 x 260<br>|52|
|1,1 (1,5)|35 A||50 A|42 A|PKZM4-50|(19,7 x 15,7 x 10,2)||
|**1 x 200-240 V CA**||||||||
|0,37-0,75 (0,5-1,0)|25 A||25 A|25 A|PKZM4-25|500 x 400 x 260<br>|52|
|1,5 (2,0)|35 A||35 A|32 A|PKZM4-32|(19,7 x 15,7 x 10,2)||
|2,2 (3,0)|40 A||50 A|42 A|PKZM4-50|||
|**3 x 200-240 V CA**||||||||
|0,37-0,75 (0,5-1,0)|15 A||16 A|16 A|PKZM0-16|500 x 400 x 260|52|
|1,5 (2,0)|30 A||32 A|32 A|PKZM4-32|(19,7 x 15,7 x 10,2)||
|2,2-3,7 (3,0-5,0)|40 A||40 A|42 A|PKZM4-40|||
|5,5-7,5 (7,5-10)|60 A||63 A|65 A|PKZM4-63|800 x 400 x 300<br>|96|
|11 (15)|60 A||63 A (80 A(3)<sup>(3)</sup>)|80 A|NZMN1-A80|(31,5 x 15,7 x 11,8)||
|**3x380-480 V**||||||||
|0,37-1,5 (0,5-2,0)|15 A||16 A|16 A|PKZM0-16|500 x 400 x 260|52|
|2,2-4,0 (3,0-5,5)|30 A||32 A|32 A|PKZM4-32|(19,7 x 15,7 x 10,2)||
|5,5-7,5 (7,5-10)|40 A||40 A|42 A|PKZM4-40|||
|11-15 (15-20)|60 A||63 A|65 A|PKZM4-63|800 x 400 x 300<br>|96|
|18,5-22 (25-30)|60 A||63 A (80 A<sup>(3)</sup>)|80 A|NZMN1-A80|(31,5 x 15,7 x 11,8)||
|_1) La valeur nominale est d_|_e 1 kA pou_|_r un courant d_|_’entrée continu maxim_|_al allant jusqu’à 16_|_A et de 3 kA pour u_|_n courant d’entrée continu_|_maximal_|

_3) En cas d’utilisation d’un fusible de 80 A, le variateur doit être installé dans une armoire._

|Variateur de fréquence|12A0|15A5|23A0|31A0|37A0|43A0|
|---|---|---|---|---|---|---|
|Sortie d’arbre typique [kW]|5,5 (7,5)|7,5 (10)|11 (15)|15 (20)|18,5 (25)|22 (30)|
|Taille du boîtier de protection|MA03aMA03aMA04aMA04aMA05aMA05a||||||
|**Courant de sortie**|||||||
|Continu (3 x 380-440 V) [A]|12|15,5|23|31|37|43|
|Intermittent (3 x 380-440 V) [A]|18|23,5|34,5|46,5|55,5|64,5|
|Continu (3 x 440-480 V) [A]|11|14|21|27|34|40|
|Intermittent (3 x 440-480 V) [A]|16,5|21,3|31,5|40,5|51|60|
|**Section maximum du câble**(sec-<br>teur, moteur) [mm<sup>2</sup>/AWG]||4/10|||16/6||
|**Courant d’entrée maximum**|||||||
|Continu (3 x 380-440 V) [A]|19,2|24,8|33|42|34,7|41,2|
|Intermittent (3 x 380-440 V) [A]|27,4|36,3|47,5|60|49|57,6|
|Continu (3 x 440-480 V) [A]|16,6|21,4|29|36|31,5|37,5|
|Intermittent (3 x 440-480 V) [A]|23,6|30,1|41|52|44|53|
|Type de filtre CEM||||C2/C4|||
|7 Conditions ambiantes<br>|||||||
|**Classe de protection**|IP20/|Type ouvert (kit|de conversion IP21/Type 1||en option).||
|**Température de fonctionnement**<br>**Température durant le stockage/tr**<br>**port**|-20 °C<br>**ans-**<br>-25 °C|...+55 °C (-4 °F..<br>...+65/+70 °C (-|.+131 °F), -10<br>13 °F...+149/|°C...+50 °C (+1<br>+158 °F).|4 °F...+131 °F) sans déclassement.||

### 10 Documentation technique

Scanner le QR Code pour accéder à d’autres documents techniques concernant le variateur. Ou, après avoir scanné le QR code, cliquer sur **Global English** (anglais international) sur le site Internet pour sélectionner le site Internet de votre région, et rechercher **Variateurs de fréquence iC2-Micro** pour trouver les documents dans votre langue.

###### Danfoss A/S

Ulsnaes 1, DK-6300 Graasten                                                                                                                                                       drives.danfoss.com

![](_img/p0002-14.png){width=104px}

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.
