# 8 Dépannage

## 8.1 Présentation

Lorsque le circuit de défaut du variateur identifie une condition de défaut ou un défaut en suspens, un événement qui se produit dans le variateur est signalé par des voyants LED sur le panneau de commande. Les types d’événement dans les Variateurs de fréquence iC2Micro incluent un avertissement ou un défaut.

## 8.2 Défauts

Un défaut entraîne un arrêt du variateur (fonctionnement interrompu). Le variateur compte 3 conditions d’arrêt affichées sur la ligne 1.

##### Arrêt (redémarrage automatique)

Le variateur est conçu pour redémarrer automatiquement après correction du défaut. Le nombre de tentatives de réarmement automatique peut être continu ou limité à un nombre programmé de tentatives. Si le nombre sélectionné de tentatives de réarmement automatique est dépassé, la condition d’arrêt se transforme en arrêt (reset).

##### Arrêt (reset)

Requiert la réinitialisation du variateur avant le fonctionnement après la correction d’un défaut. Pour réinitialiser le variateur manuellement, appuyer sur le bouton _Arrêt/Reset_ ou utiliser une entrée digitale ou un ordre de bus de terrain.

##### Alarme verrouillée (disque>réseau)

Déconnecter l’alimentation d’entrée CA du réseau au variateur assez longtemps pour que l’écran devienne noir. Éliminer la condition de défaut et remettre sous tension. Après la mise sous tension, l’indication de défaut passe à l’arrêt (reset) et permet le reset manuel, digital ou par bus de terrain.

## 8.3 Avertissements

Pendant un avertissement, le variateur reste opérationnel, même si l’avertissement clignote tant que la condition persiste. Le variateur peut cependant réduire la condition d’avertissement. Par exemple, si l’avertissement affiché était l’avertissement 12, Limite de couple, le variateur réduirait la vitesse afin de compenser la condition de surcourant. Parfois, si la condition n’est pas corrigée ou s’aggrave, une condition de défaut est activée et le variateur cesse la sortie vers les bornes du moteur.

## 8.4 Messages d’avertissement/de défaut

Les LED à l’avant du variateur et un code sur l’affichage signalent un avertissement ou un défaut.

**Tableau 69: Indication LED**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>WARN</td><td>Allumé en permanence en cas d’avertissement.</td></tr>
<tr><td>READY</td><td>Allumé en permanence lorsque le variateur est prêt.</td></tr>
<tr><td>FAULT</td><td>Clignote en cas d’erreur.</td></tr>
</table>
</div>

Un avertissement indique une condition qui demande une attention particulière ou une tendance qui peut éventuellement exiger une intervention. Un avertissement reste actif jusqu’à ce que la cause en soit éliminée. Dans certaines circonstances, le fonctionnement du moteur peut continuer.

Un défaut déclenche un arrêt. L’arrêt coupe l’alimentation du moteur. Il peut être réinitialisé une fois la condition éliminée en appuyant sur le bouton _Arrêt/Reset_ ou via une entrée digitale (voir P 9.4.1 Réglage de l’entrée digitale). L’événement à l’origine d’un défaut ne peut pas endommager le variateur, ni provoquer de conditions dangereuses. Pour reprendre l’exploitation, les défauts doivent être réinitialisés une fois leur cause éliminée.

Le reset peut se faire de 3 façons :

- Appuyer sur le bouton _Arrêt/Reset_ .

<span id="page-261"></span>

- Via une entrée digitale.

- Via la communication série/le bus de terrain optionnel.

**REMARQUE**

Après un reset manuel en appuyant sur le bouton _Arrêt/Reset_ , appuyer sur le bouton _Démarrer_ pour redémarrer le moteur.

Un avertissement précède un défaut.

Une alarme verrouillée se produit en cas de défaut qui peut endommager le variateur ou les équipements raccordés. L’alimentation du moteur est coupée. Une alarme verrouillée ne peut être réinitialisée qu’après que la condition a été supprimée par un cycle de puissance. Une fois que le problème a été résolu, seul le défaut continue de clignoter jusqu’à la réinitialisation du variateur.

Les mots de défaut, d’avertissement et d’état élargi peuvent être lus à des fins de diagnostics par l’intermédiaire du bus de terrain ou du bus de terrain optionnel.

## 8.5 Événements d’avertissement et de défaut

**Tableau 70: Résumé des événements d’avertissement et de défaut**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Défaut</strong></th><th><strong>Alarme verrou illée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>2</td><td>Déf.zéro signal</td><td>X</td><td>X</td><td>–</td><td>Le signal sur la borne 33 ou 34 équivaut à moins de 50 % de<br>la valeur définie aux paramètres P 9.5.2.3 Ech.min.U/born.33,<br>P 9.5.2.5 Ech.min.I/born.33, P 9.5.3.3 Ech.min.U/born.34, et P 9.5.3.5 Ech.min.I/born.34.</td></tr>
<tr><td>3</td><td>Pas de moteur</td><td>X</td><td>X</td><td>–</td><td>Aucun moteur n’a été connecté à la sortie du variateur.</td></tr>
<tr><td>4</td><td>Perte de phase réseau<sup>(1)(1)</sup></td><td>X</td><td>X</td><td>X</td><td>Absence de l’une des phases côté alimentation ou déséquilibre trop important de la tension. Vérifier la tension d’alimentation.</td></tr>
<tr><td>7</td><td>Surtension CC<sup>(1)</sup></td><td>X</td><td>X</td><td>–</td><td>La tension du bus CC dépasse la limite.</td></tr>
<tr><td>8</td><td>Soustension CC<sup>(1)</sup></td><td>X</td><td>X</td><td>–</td><td>La tension du bus CC est inférieure à la limite d’avertissement tension basse.</td></tr>
<tr><td>9</td><td>Surcharge onduleur</td><td>X</td><td>X</td><td>–</td><td>Durée trop longue de charge supérieure à 100 %.</td></tr>
<tr><td>10</td><td>Surtempérature moteur ETR</td><td>X</td><td>X</td><td>–</td><td>Le moteur est trop chaud en raison d’une charge de plus de 100 % trop longue.</td></tr>
<tr><td>11</td><td>Surtempérature ther-mistance moteur</td><td>X</td><td>X</td><td>–</td><td>La thermistance ou la liaison de la thermistance est interrom-pue, ou le moteur est trop chaud.</td></tr>
<tr><td>12</td><td>Limite de couple</td><td>X</td><td>X</td><td>–</td><td>Le couple dépasse la valeur définie au P 5.10.1 Limite couple moteur ou au P 5.10.2 Limite couple régénérateur.</td></tr>
<tr><td>13</td><td>Surcourant</td><td>X</td><td>X</td><td>X</td><td>La limite de courant de pointe de l’onduleur est dépassée. Si ce défaut survient lors de la mise sous tension, vérifier si les câbles de puissance ne sont pas connectés par erreur aux bornes du moteur.</td></tr>
<tr><td>14</td><td>Défaut terre</td><td>X</td><td>X</td><td>X</td><td>Présence de fuite à la terre d’une phase de sortie.</td></tr>
<tr><td>16</td><td>Court-circuit</td><td>–</td><td>X</td><td>X</td><td>Court-circuit dans le moteur ou aux bornes du moteur.</td></tr>
<tr><td>17</td><td>Tempo. mot ctrl</td><td>X</td><td>X</td><td>–</td><td>Pas de communication avec le variateur.</td></tr>
<tr><td>18</td><td>Échec au démar.</td><td>–</td><td>X</td><td>–</td><td>Peut être provoqué par un moteur bloqué.</td></tr>
</table>
</div>

<span id="page-262"></span>

**Tableau 70: Résumé des événements d’avertissement et de défaut -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Défaut</strong></th><th><strong>Alarme verrou illée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>25</td><td>Court-circuit rés. frein.</td><td>–</td><td>X</td><td>X</td><td>Court-circuit résistance de freinage et fonction de freinage dé-connectée.</td></tr>
<tr><td>26</td><td>Frein surcharge</td><td>X</td><td>X</td><td>–</td><td>La puissance transmise à la résistance de freinage lors des 120 dernières s dépasse la limite. Corrections possibles : Réduire l’énergie de freinage en diminuant la vitesse ou en allongeant le temps de rampe.</td></tr>
<tr><td>27</td><td>Court-circuit IGBT frein/hacheur de freinage</td><td>–</td><td>X</td><td>X</td><td>Transistor de freinage court-circuité et fonction de freinage dé-connectée.</td></tr>
<tr><td>28</td><td>Contrôle freinage</td><td>–</td><td>X</td><td>X</td><td>La résistance de freinage n’est pas connectée/ne marche pas.</td></tr>
<tr><td>30</td><td>Perte de phase U</td><td>–</td><td>X</td><td>X</td><td>Phase moteur U absente. Vérifier la phase.</td></tr>
<tr><td>31</td><td>Perte de phase V</td><td>–</td><td>X</td><td>X</td><td>Phase moteur V absente. Vérifier la phase.</td></tr>
<tr><td>32</td><td>Perte de phase W</td><td>–</td><td>X</td><td>X</td><td>Phase moteur W absente. Vérifier la phase.</td></tr>
<tr><td>36</td><td>Défaut réseau</td><td>X</td><td>X</td><td>–</td><td>Cet avertissement/ce défaut n’est actif que si la tension d’alimentation du variateur est inférieure à la valeur définie au P 2.3.7 Limite perte de puissance du contrôleur, et si le P 2.3.6 Action perte de puissance n’est PAS réglé sur [0] Pas de fonc-tion.</td></tr>
<tr><td>38</td><td>Défaut interne</td><td>–</td><td>X</td><td>X</td><td>Contacter le fournisseur local.</td></tr>
<tr><td>40</td><td>Surcharge T15</td><td>X</td><td>–</td><td>–</td><td>Vérifier la charge connectée à la borne 15 ou supprimer le court-circuit.</td></tr>
<tr><td>46</td><td>Défaut de tension de commande de gâchette</td><td>–</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>47</td><td>Alim. 24 V bas.</td><td>X</td><td>X</td><td>X</td><td>L’alimentation 24 V CC peut être surchargée.</td></tr>
<tr><td>50</td><td>L’étalonnage AMA a échoué</td><td>–</td><td>X</td><td>–</td><td>Une erreur d’étalonnage s’est produite.</td></tr>
<tr><td>51</td><td>AMA, vérifier Unom et Inom</td><td>–</td><td>X</td><td>–</td><td>Configuration erronée pour la tension et/ou le courant du mo-teur.</td></tr>
<tr><td>52</td><td>AMA Inom bas</td><td>–</td><td>X</td><td>–</td><td>Le courant du moteur est trop bas. Vérifier les réglages.</td></tr>
<tr><td>53</td><td>AMA gros moteur</td><td>–</td><td>X</td><td>–</td><td>La puissance du moteur est trop importante pour que l’AMA puisse fonctionner.</td></tr>
<tr><td>54</td><td>AMA petit moteur</td><td>–</td><td>X</td><td>–</td><td>La puissance du moteur est trop faible pour que l’AMA puisse fonctionner.</td></tr>
<tr><td>55</td><td>Plage de paramètres AMA</td><td>–</td><td>X</td><td>–</td><td>Les valeurs des paramètres du moteur sont hors de la plage ad-missible. L’AMA ne fonctionne pas.</td></tr>
<tr><td>56</td><td>AMA interrompue</td><td>–</td><td>X</td><td>–</td><td>L’AMA est interrompue.</td></tr>
<tr><td>57</td><td>Dépas. tps AMA</td><td>–</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>58</td><td>AMA interne</td><td>–</td><td>X</td><td>–</td><td>Contacter le fournisseur local.</td></tr>
<tr><td>59</td><td>Limite de courant</td><td>X</td><td>X</td><td>–</td><td>Le variateur est en surcharge.</td></tr>
<tr><td>60</td><td>Verrouillage externe</td><td>–</td><td>X</td><td>–</td><td>Fonction de verrouillage externe activée.</td></tr>
</table>
</div>

![](_img/p0262-03.png){width=701px}

<span id="page-263"></span>

**Tableau 70: Résumé des événements d’avertissement et de défaut -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Défaut</strong></th><th><strong>Alarme verrou illée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>61</td><td>Erreur retour</td><td>X</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>63</td><td>Frein mécanique bas</td><td>–</td><td>X</td><td>–</td><td>Le courant du moteur réel n’a pas dépassé le courant d’activation du frein au cours de l’intervalle « Temporisation du démarrage ».</td></tr>
<tr><td>69</td><td>T carte puis.</td><td>X</td><td>X</td><td>X</td><td>La température de déclenchement de la carte de puissance a dépassé la limite supérieure.</td></tr>
<tr><td>80</td><td>Init. variateur</td><td>–</td><td>X</td><td>–</td><td>Tous les réglages des paramètres sont initialisés aux réglages par défaut.</td></tr>
<tr><td>87</td><td>Freinage CC auto</td><td>X</td><td>–</td><td>–</td><td>Se produit sur un réseau IT lorsque le variateur lâche le mo-teur et que la tension CC est supérieure à 830 V sur les unités 400 V ou à 425 V sur les unités 200 V. Le moteur consomme de l’énergie sur le bus CC. Cette fonction peut être activée/désacti-vée au P 2.3.13 Freinage CC auto.</td></tr>
<tr><td>95</td><td>Détection perte de charge</td><td>X</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>99</td><td>Rotor bloqué</td><td>–</td><td>X</td><td>–</td><td>Le rotor est bloqué.</td></tr>
<tr><td>126</td><td>Moteur en rotation</td><td>–</td><td>X</td><td>–</td><td>Le moteur PM tourne lors de l’AMA.</td></tr>
<tr><td>127</td><td>FCEM trop élevée</td><td>X</td><td>–</td><td>–</td><td>La FCEM du moteur PM est trop élevée avant le démarrage.</td></tr>
<tr><td>Err. 89</td><td>Paramètre en lecture seule</td><td>–</td><td>–</td><td>–</td><td>Impossible de modifier les paramètres.</td></tr>
<tr><td>Err. 95</td><td>Pas en fonction.</td><td>–</td><td>–</td><td>–</td><td>Les paramètres ne peuvent être modifiés qu’avec le moteur à l’arrêt.</td></tr>
<tr><td>Err. 96</td><td>Saisie d’un mot de passe erroné</td><td>–</td><td>–</td><td>–</td><td>Se produit lors de l’utilisation d’un mot de passe erroné pour modifier un paramètre protégé par mot de passe.</td></tr>
</table>
</div>

_1) Ces défauts peuvent provenir de perturbations du réseau. L’installation d’un filtre de ligne peut rectifier ce problème._

## 8.6 Mots de défaut, mots d’avertissement et mots d’état élargis

Pour le diagnostic, afficher les mots de défaut, les mots d’avertissement et les mots d’état élargis.

**Tableau 71: Description du mot de défaut, du mot d’avertissement et du mot d’état élargi**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot de défaut</strong></th><th><strong>Mot de défaut 2</strong></th><th><strong>Mot de défaut 3</strong></th><th><strong>Mot d’avertisse ment</strong></th><th><strong>Mot d’avertisse ment 2</strong></th><th><strong>Mot d’état élargi</strong></th><th><strong>Mot d’état élargi 2</strong></th></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Test frei-nage</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Marche rampe</td><td>Inactif</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>T carte puis.</td><td>Défaut de tension de commande de gâchette</td><td>Réservé</td><td>T carte puis.</td><td>Réservé</td><td>Adaptation AMA</td><td>Local/dis-tant</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Défaut terre</td><td>Réservé</td><td>Réservé</td><td>Défaut terre</td><td>Réservé</td><td>Démarrage CW/CCW</td><td>Réservé</td></tr>
</table>
</div>

![](_img/p0263-08.png){width=720px}

<span id="page-264"></span>

**Tableau 71: Description du mot de défaut, du mot d’avertissement et du mot d’état élargi -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot de défaut</strong></th><th><strong>Mot de défaut 2</strong></th><th><strong>Mot de défaut 3</strong></th><th><strong>Mot d’avertisse ment</strong></th><th><strong>Mot d’avertisse ment 2</strong></th><th><strong>Mot d’état élargi</strong></th><th><strong>Mot d’état élargi 2</strong></th></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Ralentisse-ment</td><td>Réservé</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Dép.tps.mot ctrl</td><td>Réservé</td><td>Réservé</td><td>Dép.tps.mot ctrl</td><td>Réservé</td><td>Rattrapage</td><td>Réservé</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Surcourant</td><td>Réservé</td><td>Réservé</td><td>Surcourant</td><td>Réservé</td><td>Sign.retour ht</td><td>Réservé</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Limite de couple</td><td>Réservé</td><td>Réservé</td><td>Limite de couple</td><td>Réservé</td><td>Sign.retour bs</td><td>Réservé</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Surt.therm. mot.</td><td>Réservé</td><td>Réservé</td><td>Surt.therm. mot.</td><td>Réservé</td><td>Courant de sortie haut</td><td>Comm.pret e</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Surch. ETR mot.</td><td>Charge per-due</td><td>Pas de mo-teur</td><td>Surch. ETR mot.</td><td>Charge per-due</td><td>Courant de sortie bas</td><td>Variateur prêt</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Surcharge onduleur</td><td>Réservé</td><td>Réservé</td><td>Surcharge onduleur</td><td>Réservé</td><td>Fréq. sortie haute</td><td>Arrêt rapide</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>Sous-ten-sion CC</td><td>Échec au démar.</td><td>Réservé</td><td>Sous-ten-sion CC</td><td>Réservé</td><td>Fréq. sortie basse</td><td>Freinage CC</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>Surtension CC</td><td>Réservé</td><td>Réservé</td><td>Surtension CC</td><td>Réservé</td><td>Contrôle freinage OK</td><td>Arrêt</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Court-cir-cuit</td><td>Verrouillage externe</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Freinage max.</td><td>Réservé</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Freinage</td><td>Réservé</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Perte phase s.</td><td>Réservé</td><td>Réservé</td><td>Perte phase s.</td><td>Réservé</td><td>Réservé</td><td>Sortie gelée</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>AMA pas OK</td><td>Réservé</td><td>Réservé</td><td>Pas de mo-teur</td><td>Freinage CC auto</td><td>OVC active</td><td>Réservé</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Défaut zéro signal</td><td>Défaut terre DESAT</td><td>Réservé</td><td>Défaut zéro signal</td><td>Réservé</td><td>Frein CA</td><td>Jogging</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Défaut in-terne</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Surcharge résistance de freinage</td><td>Réservé</td><td>Réservé</td><td>Limite puis-sance résis-tance frei-nage</td><td>Réservé</td><td>Réservé</td><td>Démarrage</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>Perte de phase U</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Référence haute</td><td>Réservé</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>Perte de phase V</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Surcharge T27</td><td>Référence basse</td><td>Retard dé-mar.</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>Perte de phase W</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Réservé</td><td>Rotor blo-qué</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-265"></span>

**Tableau 71: Description du mot de défaut, du mot d’avertissement et du mot d’état élargi -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot de défaut</strong></th><th><strong>Mot de défaut 2</strong></th><th><strong>Mot de défaut 3</strong></th><th><strong>Mot d’avertisse ment</strong></th><th><strong>Mot d’avertisse ment 2</strong></th><th><strong>Mot d’état élargi</strong></th><th><strong>Mot d’état élargi 2</strong></th></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>Alim. 24 V basse</td><td>Réservé</td><td>Réservé</td><td>Alim. 24 V basse</td><td>Réservé</td><td>Réservé</td><td>Fonctionne-ment</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Défaut ré-seau</td><td>Réservé</td><td>Réservé</td><td>Défaut ré-seau</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Réservé</td><td>Limite de courant</td><td>Réservé</td><td>Limite de courant</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Résistance de freinage</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Démar. IGBT frein/hach.frein.</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Réservé</td><td>Erreur re-tour</td><td>Réservé</td><td>Erreur re-tour</td><td>Réservé</td><td>Réservé</td><td>Démarr. vo-lée actif</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Init. varia-teur</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>FCEM trop élevée</td><td>Réservé</td><td>Avertisse-ment net-toyage ra-diateur</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Frein méca. bas</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Base don-nées occu-pée</td><td>Réservé</td></tr>
</table>
</div>

## 8.7 Liste des défauts et avertissements

### AVERTISSEMENT/DÉFAUT 2, Déf.zéro signal

##### Cause

Cet avertissement ou ce défaut n’apparaît que s’il a été programmé au P 9.5.6.2 Fonction/Tempo60. Le signal sur l’une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d’un câblage rompu ou d’un dispositif défectueux qui envoie le signal.

##### Dépannage

- Vérifier les connexions de toutes les bornes d’entrées analogiques. Bornes de la carte de commande 33 et 34 pour les signaux, borne 35 commune.

- Vérifier que la programmation du variateur et les réglages du commutateur correspondent au type de signal analogique.

- Effectuer un test de signal des bornes d’entrée.

### AVERTISSEMENT/DÉFAUT 4, Perte phase réseau

##### Cause

Une phase manque du côté de l’alimentation ou le déséquilibre de la tension réseau est trop élevé. Ce message apparaît aussi en cas de défaut dans le redresseur d’entrée. Les options sont programmées au P 1.3.1 Fonction déséquilibre réseau.

<span id="page-266"></span>

##### Dépannage

- Contrôler la tension et les courants d’alimentation vers le variateur.

### AVERTISSEMENT/DÉFAUT 7, Surtension CC

##### Cause

Si la tension du bus CC dépasse la limite, le variateur s’arrête au bout d’un moment.

##### Dépannage

- Prolonger le temps de rampe.

- Modifier le type de rampe.

### AVERTISSEMENT/DÉFAUT 8, Soustension CC

##### Cause

Si la tension (CC) du bus CC chute en dessous de la limite de sous-tension, le variateur s’arrête après un retard défini. Le retard est fonction de la taille de l’unité.

##### Dépannage

- Contrôler que la tension d’alimentation correspond à la tension du variateur.

- Effectuer un test de la tension d’entrée.

- Effectuer le test du circuit de faible charge.

### AVERTISSEMENT/DÉFAUT 9, Surcharge onduleur

##### Cause

Le variateur est sur le point de s’arrêter en raison d’une surcharge (courant trop élevé pendant trop longtemps). Le compteur de la protection thermique électronique de l’onduleur émet un avertissement à 90 % et s’arrête à 100 % avec un DÉFAUT. Le variateur ne peut être remis à zéro tant que le compteur n’est pas inférieur à 0 %.

Le défaut survient lorsque le variateur présente une surcharge de plus de 100 % pendant trop longtemps.

##### Dépannage

- Comparer le courant de sortie indiqué sur le panneau de commande avec le courant nominal du variateur.

- Comparer le courant de sortie indiqué sur le panneau de commande avec le courant du moteur mesuré.

- Afficher la charge thermique du variateur sur le panneau de commande et contrôler la valeur. Si la valeur dépasse le courant continu nominal du variateur, le compteur augmente. Si la valeur est inférieure au courant continu nominal du variateur, le compteur diminue.

### AVERTISSEMENT/DÉFAUT 10, Surch.ETR mot.

##### Cause

La protection thermique électronique (ETR) signale que le moteur est trop chaud. Sélectionner, au P 4.6.7 Protect. thermique mot., si le variateur doit émettre un avertissement ou un défaut lorsque le compteur a atteint 100 %. Le défaut survient lors d’une surcharge de moteur à plus de 100 % pendant trop longtemps.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que le courant du moteur défini dans le P 4.2.2.3 Courant nominal est exact.

<span id="page-267"></span>

- S’assurer que les données du moteur dans les paramètres P 4.2.2.1 Puissance nominale à P 4.2.2.5 Vitesse nominale sont correctement réglées.

- L’exécution d’une AMA au P 4.2.1.3 Mode AMA adapte plus précisément le variateur au moteur et réduit la charge thermique.

### AVERTISSEMENT/DÉFAUT 11, Surt.therm.mot

##### Cause

Vérifier si la thermistance n’est pas déconnectée. Choisir si le variateur émet un avertissement ou un défaut au P 4.6.7 Protect. thermique mot.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- En cas d’utilisation de la borne 33 ou 34, vérifier que la thermistance est correctement connectée entre la borne 33 ou 34 (entrée de tension analogique) et la borne 32 (alimentation +10 V). Vérifier aussi que le commutateur de la borne 33 ou 34 est réglé sur tension. Vérifier que P 4.6.8 Source thermistance est sur la borne 33 ou 34.

- En cas d’utilisation des bornes 13, 14 ou 18 (entrées digitales), vérifier que la thermistance est correctement connectée entre la borne d’entrée digitale utilisée (seulement PNP entrée digitale) et la borne 32. Sélectionner la borne à utiliser au P 4.6.8 Source thermistance.

### AVERTISSEMENT/DÉFAUT 12, Limite couple

##### Cause

Le couple a dépassé la valeur du P 5.10.1 Limite couple moteur ou du P 5.10.2 Limite couple régénérateur. P 5.10.6 Délais Al./C.limit peut être utilisé pour modifier cela en passant d’une condition d’avertissement uniquement à un avertissement suivi d’un défaut.

##### Dépannage

- Si la limite de couple moteur est dépassée pendant l’accélération, rallonger la rampe d’accélération.

- Si la limite du couple générateur est dépassée pendant la rampe de décélération, rallonger le temps de rampe de décélération.

- Si une limite de couple est atteinte pendant le fonctionnement, augmenter la limite de couple. S’assurer que le système peut fonctionner en toute sécurité à un couple plus élevé.

- Examiner l’application pour chercher d’éventuels appels de courant excessifs sur le moteur.

### AVERTISSEMENT/DÉFAUT 13, Surcourant

##### Cause

La limite de courant de pointe de l’onduleur (environ 200 % du courant nominal) est dépassée. L’avertissement dure environ 5 s, après quoi le variateur s’arrête et émet un défaut. Ce défaut peut résulter d’une charge dynamique ou d’une accélération rapide avec des charges à forte inertie.

##### Dépannage

- Couper l’alimentation et vérifier si l’arbre moteur peut tourner.

- Vérifier que la taille du moteur correspond au variateur.

- Vérifier que les données du moteur sont correctes dans les paramètres P 4.2.2.1 Puissance nominale à P 4.2.2.5 Vitesse nominale.

<span id="page-268"></span>

### DÉFAUT 14, Défaut terre (masse)

##### Cause

Il y a une décharge des phases en sortie vers la terre, dans le câble entre le variateur et le moteur ou dans le moteur lui-même.

##### Dépannage

- Mettre le variateur hors tension et éliminer le défaut de terre.

- Mesurer la résistance à la terre, aux câbles du moteur et au moteur à l’aide d’un mégohmmètre pour vérifier les défauts de mise à la terre dans le moteur.

### DÉFAUT 16, Court-circuit

##### Cause

Il y a un court-circuit dans le moteur ou le câblage du moteur.

##### Dépannage

- l

**AVERTISSEMENT**

##### HAUTE TENSION

Les variateurs de fréquence contiennent des hautes tensions lorsqu’ils sont reliés à l’alimentation réseau CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner des blessures graves, voire mortelles.

- L’installation, le démarrage et la maintenance doivent uniquement être effectués par du personnel qualifié.

Déconnecter la tension avant de commencer.

- Mettre le variateur hors tension et réparer le court-circuit.

### AVERTISSEMENT/DÉFAUT 17, Tempo. mot ctrl

##### Cause

Pas de communication avec le variateur. L’avertissement est uniquement actif si P 5.2.16 Réponse chien de garde N’EST PAS réglé sur [0] Inactif. Si P 5.2.16 Réponse chien de garde a été réglé sur [5] Arrêt et alarme, un avertissement apparaît et le variateur suit la rampe de décélération jusqu’à ce qu’il s’arrête, en émettant un défaut.

##### Dépannage

- Vérifier les connexions sur le câble de communication série.

- Augmenter P 5.2.17 Temporisation chien de garde.

- Vérifier le fonctionnement de l’équipement de communication.

- Vérifier que l’installation a été effectuée conformément aux exigences CEM.

### DÉFAUT 18, Échec au démar.

##### Cause

La vitesse ne peut pas dépasser la valeur définie au P 5.6.7 Vit. max. démar. [Hz] pendant le démarrage dans le temps de démarrage défini au P 5.6.8 Tps max. démar. avant arrêt. Ce défaut peut être provoqué par un moteur bloqué.

<span id="page-269"></span>

##### Dépannage

- Vérifier si le moteur est bloqué.

- Vérifier si la vitesse max. de démarrage est réglée sur une valeur supérieure à la vitesse de travail après la rampe d’accélération.

- Vérifier si le temps max. de démarrage avant arrêt est réglé sur une valeur inférieure au temps de rampe d’accélération normal.

### DÉFAUT 25, Court-circuit résistance de freinage

##### Cause

La résistance de freinage est contrôlée pendant le démarrage. En cas de court-circuit, la fonction de freinage est désactivée et le défaut est émis. Le variateur s’arrête.

##### Dépannage

- Mettre le variateur hors tension et vérifier la connexion de la résistance de freinage.

### AVERTISSEMENT/DÉFAUT 26, Limite puissance résistance freinage

##### Cause

La puissance transmise à la résistance de freinage est calculée comme une valeur moyenne portant sur les 120 dernières secondes de fonctionnement. Le calcul s’appuie sur la tension du bus CC et sur la valeur de la résistance de freinage définie au P 3.3.2 Valeur de résistance de freinage. L’avertissement est actif lorsque la puissance de freinage dissipée est supérieure à la valeur définie au P 3.3.3 Limite puissance résistance freinage. Le variateur s’arrête si l’avertissement persiste pendant 1 200 s.

##### Dépannage

- Réduire l’énergie de freinage en diminuant la vitesse ou en allongeant le temps de rampe.

### DÉFAUT 27, Court-circuit IGBT frein/hacheur de frein

##### Cause

Le transistor de freinage est contrôlé pendant le démarrage. En cas de court-circuit, la fonction de freinage est désactivée et un défaut est émis. Le variateur s’arrête.

##### Dépannage

- Mettre le variateur hors tension et ôter la résistance de freinage.

### DÉFAUT 28, Test frein

##### Cause

La résistance de freinage n’est pas connectée ou ne marche pas.

##### Dépannage

- Vérifier si la résistance de freinage est connectée ou si elle est trop grosse pour le variateur.

### DÉFAUT 30, Phase U abs.

##### Cause

La phase U moteur entre le variateur et le moteur est absente.

##### Dépannage

- Arrêter le variateur et contrôler la phase U moteur.

<span id="page-270"></span>

### DÉFAUT 31, Phase V abs.

##### Cause

La phase V moteur entre le variateur et le moteur est absente.

##### Dépannage

- Arrêter le variateur et contrôler la phase V moteur.

### DÉFAUT 32, Phase W abs.

##### Cause

La phase W moteur entre le variateur et le moteur est absente.

##### Dépannage

- Arrêter le variateur et contrôler la phase W moteur.

### AVERTISSEMENT/DÉFAUT 36, Défaut réseau

##### Cause

Cet avertissement/défaut n’est actif que si la tension d’alimentation du variateur est perdue et si le P 2.3.7 Limite perte de puissance du contrôleur n’est pas réglé sur [0] Pas de fonction.

##### Dépannage

- Vérifier les fusibles correspondant au variateur et l’alimentation réseau sur l’unité.

### DÉFAUT 38, Défaut interne

##### Cause

Lorsqu’une erreur interne se produit, un numéro de code s’affiche.

##### Dépannage

- Consulter le Tableau 72 pour connaître les causes et les solutions possibles aux différents défauts internes. Si le défaut persiste, contacter le fournisseur Danfoss ou le service technique pour obtenir de l’aide.

**Tableau 72: Liste des erreurs internes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nº défaut</strong></th><th><strong>Cause</strong></th><th><strong>Solution</strong></th></tr>
<tr><td>140-142</td><td>Erreur des données EEPROM de la carte de puissance.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version.</td></tr>
<tr><td>176</td><td>Le micrologiciel du variateur ne corres-pond pas au variateur.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version.</td></tr>
<tr><td>256</td><td>Erreur de somme de contrôle mémoire Flash ROM.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version.</td></tr>
<tr><td>2304</td><td>Incompatibilité du micrologiciel entre la carte de commande et la carte de puis-sance.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version.</td></tr>
<tr><td>2560</td><td>Erreur de communication entre la carte de commande et la carte de puissance.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version. Si le défaut apparaît à nouveau, vérifier la connexion entre la carte de commande et la carte de puissance.</td></tr>
</table>
</div>

<span id="page-271"></span>

**Tableau 72: Liste des erreurs internes -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nº défaut</strong></th><th><strong>Cause</strong></th><th><strong>Solution</strong></th></tr>
<tr><td>3840</td><td>Erreur de la version flash série.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version.</td></tr>
<tr><td>4608</td><td>Erreur de puissance du variateur.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version. Si le défaut apparaît à nouveau, contac-ter un fournisseur Danfoss.</td></tr>
<tr><td>Autres</td><td>Autres défauts internes.</td><td>Mettre le variateur hors/sous tension. Si le défaut appa-raît à nouveau, contacter un fournisseur Danfoss.</td></tr>
</table>
</div>

### AVERTISSEMENT 40, Surcharge borne sortie digitale 15

##### Dépannage

- Vérifier la charge connectée à la borne 15 ou supprimer le raccordement en court-circuit.

- Vérifier les paramètres P 9.4.1.1 Mode E/S digitales et P 9.4.2.1 Mode T15.

### DÉFAUT 46, Tension de commande de gâchette

##### Cause

L’alimentation de la commande de gâchette sur la carte de puissance est hors plage. Elle est générée par l’alimentation du mode de commutation (SMPS) de la carte de puissance.

##### Dépannage

- Rechercher une éventuelle carte de puissance défectueuse.

### AVERTISSEMENT/DÉFAUT 47, Alim. 24 V bas

##### Cause

La tension 24 V CC est mesurée sur la carte de commande. Ce défaut survient lorsque la tension détectée à la borne 12 est inférieure à 18 V.

##### Dépannage

- Rechercher une éventuelle carte de commande défectueuse.

### DÉFAUT 50, Étalonnage AMA échoué

##### Dépannage

- Contacter le fournisseur Danfoss ou le service technique.

### DÉFAUT 51, AMA Unom et Inom

##### Cause

Les réglages de la tension, du courant et de la puissance du moteur sont erronés.

##### Dépannage

- Vérifier les réglages des paramètres P 4.2.2.1 Puissance nominale à P 4.2.2.5 Vitesse nominale.

<span id="page-272"></span>

### DÉFAUT 52, AMA Inom bas

##### Cause

Le courant du moteur est trop bas.

##### Dépannage

- Vérifier les paramètres dans P 4.2.2.3 Courant nominal.

### DÉFAUT 53, AMA gros moteur

##### Cause

Le moteur est trop gros pour réaliser l’AMA.

### DÉFAUT 54, AMA petit moteur

##### Cause

Le moteur utilisé est trop petit pour réaliser l’AMA.

### DÉFAUT 55, Plage de paramètres AMA

##### Cause

L’AMA ne peut pas fonctionner, car les valeurs des paramètres du moteur sont hors de la plage admissible.

### DÉFAUT 56, AMA interrompue

##### Cause

L’AMA est interrompue manuellement.

### DÉFAUT 57, Dépas. tps AMA

##### Dépannage

- Essayer de relancer l’AMA. Des tentatives successives peuvent surchauffer le moteur.

### DÉFAUT 58, AMA interne

##### Dépannage

- Contacter le fournisseur Danfoss.

### AVERTISSEMENT/DÉFAUT 59, Limite de courant

##### Cause

Le courant est supérieur à la valeur du P 2.7.1 Limite de courant de sortie %.

##### Dépannage

- S’assurer que les données du moteur dans les paramètres P 4.2.2.1 Puissance nominale à P 4.2.2.5 Vitesse nominale sont correctement réglées.

- Augmenter la limite de courant si nécessaire. S’assurer que le système peut fonctionner de manière sûre à une limite supérieure.

<span id="page-273"></span>

### DÉFAUT 60, Verrouillage externe

##### Cause

Un signal d’entrée digitale indique une condition de défaut externe au variateur. Un verrouillage externe a ordonné au variateur de s’arrêter.

##### Dépannage

- Supprimer la condition de défaut externe.

- Pour reprendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage ext.

- Réinitialiser le variateur.

### DÉFAUT 63, Frein mécanique bas

##### Cause

Le courant moteur n’a pas dépassé le courant d’activation du frein au cours de la temporisation du démarrage.

### AVERTISSEMENT/DÉFAUT 69, T carte puis.

##### Cause

La température de déclenchement de la carte de puissance a dépassé la limite supérieure.

##### Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Vérifier le fonctionnement du ventilateur.

- Examiner la carte de puissance.

### DÉFAUT 80, Variateur initialisé à val. défaut

##### Cause

Les réglages des paramètres sont initialisés aux réglages par défaut après un reset manuel.

##### Dépannage

- Pour corriger le défaut, réinitialiser l’unité.

### AVERTISSEMENT 87, Freinage CC auto

##### Cause

Se produit sur le réseau IT lorsque le variateur lâche le moteur et que la tension CC est supérieure à 830 V sur les unités 400 V ou à 425 V sur les unités 200 V. Le moteur consomme de l’énergie sur le bus CC. Cette fonction peut être activée/désactivée au P 2.3.13 Freinage CC auto.

### AVERTISSEMENT/DÉFAUT 95, Charge perdue détectée

##### Cause

Le couple est inférieur au niveau de couple défini pour une absence de charge, ce qui indique une détection de perte de charge. P 5.2.9 Fonction perte de charge est réglé sur défaut.

##### Dépannage

- Réparer le système.

- Réinitialiser le variateur une fois le défaut corrigé.

<span id="page-274"></span>

### DÉFAUT 99, Rotor bloqué

##### Cause

Le rotor est verrouillé. Il n’est activé que pour le contrôle de moteur PM.

##### Dépannage

- Vérifier si l’arbre moteur est verrouillé.

- Vérifier si le courant de démarrage déclenche la limite de courant définie au P 2.1.5 Limite de courant de sortie.

- Vérifier si cela augmente la valeur du P 4.6.15 Sync. tps détect° rotor bloqué [s].

### DÉFAUT 126, Moteur en rotation

##### Cause

Pendant le démarrage de l’AMA, le moteur tourne. Cela n’est valide que pour les moteurs PM.

##### Dépannage

- Vérifier si le moteur tourne avant de commencer l’AMA.

### AVERTISSEMENT 127, FCEM trop élevée

##### Cause

Cet avertissement s’applique uniquement aux moteurs PM. Lorsque la FCEM est supérieure à 90 % x Uinvmax (seuil de surtension) et ne revient pas à un niveau normal au bout de 5 s, cet avertissement apparaît. L’avertissement reste jusqu’à ce que la FCEM revienne à un niveau normal.

<span id="page-275"></span>
