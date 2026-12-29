# 8 Maintenance, diagnostics et dépannage

## 8.1 Maintenance et service

Dans des conditions de fonctionnement normal et avec des profils de charge normaux, le variateur de fréquence ne nécessite aucune maintenance tout au long de sa durée de vie. Pour éviter pannes, dangers et dommages en raison de connexions trop serrées au niveau de la borne, de présence de poussière, etc., examiner le variateur de fréquence à intervalles réguliers en fonction des conditions d'exploitation. Remplacer les pièces usées ou endommagées par des pièces de rechange d'origine ou standard. Pour le service et l'assistance, contacter le fournisseur local Danfoss.

## AVERTISSEMENTDÉMARRAGE IMPRÉVU

**Lorsque le variateur de fréquence est connecté au secteur CA, à l’alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération d'entretien ou de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré par un commutateur externe, un ordre du bus série, un signal de référence d'entrée, à partir du LCP, par commande à distance à l'aide du Logiciel de programmation MCT 10 ou suite à la suppression d'une condition de panne.**

**Pour éviter un démarrage imprévu du moteur :**

- **Déconnecter le variateur de fréquence du secteur.**

- **Activer la touche [Off/Reset] sur le LCP avant de programmer les paramètres.**

- **Câbler et assembler entièrement le variateur de fréquence, le moteur et tous les équipements entraînés avant de connecter le variateur de fréquence au secteur CA, à l'alimentation CC ou en répartition de la charge.**

## 8.2 Types d'avertissement et d'alarme

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type d'aver-tissement et d'alarme</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Avertissement</td><td>Un avertissement signale une condition de fonctionnement anormal qui génère une alarme. Un avertissement s'arrête lorsque la condition anormale est supprimée.</td></tr>
<tr><td>Alarme</td><td>Une alarme signale une erreur qui nécessite une attention particulière immédiatement. La panne déclenche toujours un arrêt ou une alarme verrouillée. Réinitialiser le variateur après une alarme.<br>Réinitialiser le variateur de l’une des 4 manières suivantes :<br><strong>•</strong> <sup>appuyer sur [Reset]/[Oﬀ/Reset]</sup><br><strong>•</strong> <sup>ordre de réinitialisation via une entrée</sup> digitale<br><strong>•</strong> <sup>ordre de réinitialisation via la communication</sup> série<br><strong>•</strong> <sup>reset automatique.</sup></td></tr>
</table>
</div>

##### Déclenchement

En cas de déclenchement, le variateur cesse de fonctionner afin d’éviter tout endommagement du variateur et des autres équipements. Lors d’un déclenchement, le moteur s’arrête en roue libre. La logique du variateur continue à fonctionner et à surveiller l’état du variateur. Une fois que la cause de la panne est supprimée, le variateur peut être réinitialisé.

##### Alarme verrouillée

En cas d’ alarme verrouillée, le variateur cesse de fonctionner afin d’éviter tout endommagement du variateur et des autres équipements. Lors d’une alarme verrouillée, le moteur s’arrête en roue libre. La logique du variateur continue à fonctionner et à surveiller l’état du variateur. Le variateur lance une alarme verrouillée seulement lorsque des fautes graves susceptibles d’endommager le variateur ou d’autres équipements se produisent. Une fois les pannes réparées, lancer un cycle de puissance avant de réinitialiser le variateur.

<span id="page-56"></span>

## 8.3 Affichage d'avertissement et d'alarme

![](_img/p0056-04.png){width=297px}

**Illustration 8.1 Affichage d'avertissement**

Une alarme ou une alarme verrouillée s'affiche sur l'écran avec le numéro d'alarme.

![](_img/p0056-07.png){width=302px}

**Illustration 8.2 Alarme/alarme verrouillée**

Outre le texte et le code d'alarme sur l'écran du variateur de fréquence, 3 voyants d'état sont présents. Le voyant d'avertissement est jaune pendant un avertissement. Le voyant d'alarme est rouge et clignote pendant une alarme.

![](_img/p0056-10.png){width=291px}

**Illustration 8.3 Voyants d’état**

<span id="page-57"></span>

## 8.4 Liste des avertissements et alarmes

### 8.4.1 Liste des codes d'alarme/avertissement

Un (X) dans le Tableau 8.1 indique que l'avertissement ou l'alarme s'est produit(e).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N°</strong></th><th><strong>Description</strong></th><th><strong>Avertis-sement</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouillée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>2</td><td>Déf.zéro signal</td><td>X</td><td>X</td><td>–</td><td>Le signal sur la borne 53 ou 54 équivaut à moins de<br>50 % de la valeur déﬁnie au paramétre 6-10 Ech.min.U/born.53, au paramétre 6-20 Ech.min.U/born.54 et au paramétre 6-22 Ech.min.I/born.54.</td></tr>
<tr><td>3</td><td>Pas de moteur</td><td>X</td><td>–</td><td>–</td><td>Aucun moteur n'a été connecté à la sortie du variateur de fréquence.</td></tr>
<tr><td>4</td><td>Perte phase secteur<sup>1)</sup></td><td>X</td><td>X</td><td>X</td><td>Absence de l'une des phases secteur ou ﬂuctuations trop importantes de la tension. Vériﬁer la tension d’alimen-tation.</td></tr>
<tr><td>7</td><td>DC overvoltage<sup>1)</sup></td><td>X</td><td>X</td><td>–</td><td>La tension du circuit intermédiaire dépasse la limite.</td></tr>
<tr><td>8</td><td>DC undervoltage<sup>1)</sup></td><td>X</td><td>X</td><td>–</td><td>La tension du circuit intermédiaire est inférieure à la limite d'avertissement basse tension.</td></tr>
<tr><td>9</td><td>Inverter overloaded</td><td>X</td><td>X</td><td>–</td><td>Durée trop longue de charge supérieure à 100 %.</td></tr>
<tr><td>10</td><td>Motor ETR overtemperature</td><td>X</td><td>X</td><td>–</td><td>Le moteur est trop chaud en raison d'une charge de plus de 100 % trop longue.</td></tr>
<tr><td>11</td><td>Motor thermistor overtempe-rature</td><td>X</td><td>X</td><td>–</td><td>La thermistance ou la liaison de la thermistance sont interrompues, ou le moteur est trop chaud.</td></tr>
<tr><td>12</td><td>Torque limit</td><td>X</td><td>X</td><td>–</td><td>Le couple dépasse la valeur déﬁnie au<br>paramétre 4-16 Mode moteur limite couple ou au paramétre 4-17 Mode générateur limite couple.</td></tr>
<tr><td>13</td><td>Overcurrent</td><td>X</td><td>X</td><td>X</td><td>La limite de courant de pointe de l’onduleur est dépassée. Si cette alarme survient lors de la mise sous tension, vériﬁer si les câbles de puissance ne sont pas connectés par erreur aux bornes du moteur.</td></tr>
<tr><td>14</td><td>Ground fault</td><td>–</td><td>X</td><td>X</td><td>Présence fuite à la masse d’une phase de sortie.</td></tr>
<tr><td>16</td><td>Short circuit</td><td>–</td><td>X</td><td>X</td><td>Court-circuit dans le moteur ou aux bornes du moteur.</td></tr>
<tr><td>17</td><td>Control word timeout</td><td>X</td><td>X</td><td>–</td><td>Absence de communication avec le variateur de fréquence.</td></tr>
<tr><td>25</td><td>Brake resistor short-circuited</td><td>–</td><td>X</td><td>X</td><td>Résistance de freinage court-circuitée et fonction de freinage déconnectée.</td></tr>
<tr><td>26</td><td>Brake overload</td><td>X</td><td>X</td><td>–</td><td>La puissance transmise à la résistance de freinage lors des 120 dernières s dépasse la limite. Corrections possibles : réduire l'énergie de freinage en diminuant la vitesse ou en allongeant le temps de rampe.</td></tr>
<tr><td>27</td><td>Brake IGBT/brake chopper short-circuited</td><td>–</td><td>X</td><td>X</td><td>Transistor de freinage court-circuité et fonction de freinage déconnectée.</td></tr>
<tr><td>28</td><td>Brake check</td><td>–</td><td>X</td><td>–</td><td>La résistance de freinage n'est pas connectée/ne marche pas.</td></tr>
<tr><td>30</td><td>U phase loss</td><td>–</td><td>X</td><td>X</td><td>Phase U moteur absente. Vériﬁer la phase.</td></tr>
<tr><td>31</td><td>V phase loss</td><td>–</td><td>X</td><td>X</td><td>Phase V moteur absente. Vériﬁer la phase.</td></tr>
<tr><td>32</td><td>W phase loss</td><td>–</td><td>X</td><td>X</td><td>Phase W moteur absente. Vériﬁer la phase.</td></tr>
<tr><td>34</td><td>Fieldbus fault</td><td>X</td><td>X</td><td>–</td><td>Des erreurs de communication PROFIBUS ont eu lieu.</td></tr>
<tr><td>35</td><td>Option fault</td><td>–</td><td>X</td><td>–</td><td>Le bus de terrain détecte des erreurs internes.</td></tr>
</table>
</div>

<span id="page-58"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N°</strong></th><th><strong>Description</strong></th><th><strong>Avertis-sement</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouillée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>36</td><td>Panne secteur</td><td>X</td><td>X</td><td>–</td><td>Cet avertissement/alarme n'est actif que si la tension d'alimentation du variateur de fréquence est inférieure à la valeur du paramétre 14-11 Tension secteur si panne secteur et si le paramétre 14-10 Panne secteur n'est PAS réglé sur [0] Pas de fonction.</td></tr>
<tr><td>38</td><td>Internal fault</td><td>–</td><td>X</td><td>X</td><td>Contacter le fournisseur Danfoss local.</td></tr>
<tr><td>40</td><td>Overload T27</td><td>X</td><td>–</td><td>–</td><td>Vériﬁer la charge connectée à la borne 27 ou supprimer le raccordement en court-circuit.</td></tr>
<tr><td>46</td><td>Alim. carte puis.</td><td>–</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>47</td><td>24 V supply low</td><td>X</td><td>X</td><td>X</td><td>L’alimentation 24 V CC peut être surchargée.</td></tr>
<tr><td>49</td><td>Speed limit</td><td>–</td><td>X</td><td>–</td><td>La vitesse du moteur est inférieure à la limite spéciﬁée au paramétre 1-87 Arrêt vit. basse [Hz].</td></tr>
<tr><td>50</td><td>AMA calibration failed</td><td>–</td><td>X</td><td>–</td><td>Une erreur d'étalonnage s'est produite.</td></tr>
<tr><td>51</td><td>AMA check Unom and Inom</td><td>–</td><td>X</td><td>–</td><td>Conﬁguration erronée pour tension et/ou courant du moteur.</td></tr>
<tr><td>52</td><td>AMA low Inom</td><td>–</td><td>X</td><td>–</td><td>Le courant moteur est trop bas. Vériﬁer les réglages.</td></tr>
<tr><td>53</td><td>AMA big motor</td><td>–</td><td>X</td><td>–</td><td>La puissance du moteur est trop importante pour que l'AMA puisse fonctionner.</td></tr>
<tr><td>54</td><td>AMA small motor</td><td>–</td><td>X</td><td>–</td><td>La puissance du moteur est trop faible pour que l'AMA puisse fonctionner.</td></tr>
<tr><td>55</td><td>AMA parameter range</td><td>–</td><td>X</td><td>–</td><td>Les valeurs des paramètres du moteur sont hors de la plage admissible. L'AMA ne fonctionne pas.</td></tr>
<tr><td>56</td><td>AMA interrupt</td><td>–</td><td>X</td><td>–</td><td>L’AMA est interrompue.</td></tr>
<tr><td>57</td><td>AMA timeout</td><td>–</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>58</td><td>AMA internal</td><td>–</td><td>X</td><td>–</td><td>Contacter Danfoss.</td></tr>
<tr><td>59</td><td>Current limit</td><td>X</td><td>X</td><td>–</td><td>Variateur de fréquence en surcharge.</td></tr>
<tr><td>60</td><td>External interlock</td><td>–</td><td>X</td><td>–</td><td>Fonction de blocage externe activée.</td></tr>
<tr><td>61</td><td>Encoder loss (Perte codeur)</td><td>X</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>63</td><td>Frein méca. bas</td><td>–</td><td>X</td><td>–</td><td>Le courant moteur eﬀectif n'a pas dépassé le courant d'activation du frein au cours de la temporisation du démarrage.</td></tr>
<tr><td>65</td><td>Control card temp</td><td>X</td><td>X</td><td>X</td><td>La température de déclenchement de la carte de commande a dépassé la limite supérieure.</td></tr>
<tr><td>67</td><td>Option change</td><td>–</td><td>X</td><td>–</td><td>Une nouvelle option est détectée ou une option installée est enlevée.</td></tr>
<tr><td>68</td><td>Safe Torque Oﬀ<sup>2)</sup></td><td>X</td><td>X</td><td>–</td><td>La fonction STO est activée. Si la fonction STO est en mode de redémarrage manuel (par défaut), pour reprendre le fonctionnement normal, appliquer 24 V CC aux bornes 37 et 38, puis créer un signal de reset (via le bus de terrain, une E/S digitale ou la touche [Reset]/[Oﬀ/Reset]). Si la fonction STO est en mode de redémarrage automatique, l'application de 24 V CC aux bornes 37 et 38 ramène automatiquement le variateur de fréquence en fonctionnement normal.</td></tr>
<tr><td>69</td><td>Power card temp</td><td>X</td><td>X</td><td>X</td><td>La température de déclenchement de la carte de puissance a dépassé la limite supérieure.</td></tr>
<tr><td>80</td><td>Drive initialized to default value</td><td>–</td><td>X</td><td>–</td><td>Tous les réglages des paramètres sont initialisés aux réglages par défaut.</td></tr>
</table>
</div>

<span id="page-59"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N°</strong></th><th><strong>Description</strong></th><th><strong>Avertis-sement</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouillée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>87</td><td>Freinage CC auto</td><td>X</td><td>–</td><td>–</td><td>Se produit sur le secteur IT lorsque le variateur de fréquence lâche le moteur et que la tension CC est supérieure à 830 V sur les unités 400 V ou à 425 V sur les unités 200 V. Le moteur consomme de l'énergie sur le circuit intermédiaire. Cette fonction peut être activée ou désactivée au paramétre 0-07 Freinage CC auto IT.</td></tr>
<tr><td>88</td><td>Option detection</td><td>–</td><td>X</td><td>X</td><td>L'option est retirée avec succès.</td></tr>
<tr><td>95</td><td>Broken belt</td><td>X</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>99</td><td>Rotor verrouillé</td><td>–</td><td>X</td><td>–</td><td>Le rotor est bloqué.</td></tr>
<tr><td>120</td><td>Position control fault</td><td>–</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>126</td><td>Motor rotating</td><td>–</td><td>X</td><td>–</td><td>Le moteur PM tourne lors de l'AMA.</td></tr>
<tr><td>127</td><td>Back EMF too high</td><td>X</td><td>–</td><td>–</td><td>La FCEM du moteur PM est trop élevée avant le démarrage.</td></tr>
<tr><td>188</td><td>STO internal fault<sup>2)</sup></td><td>–</td><td>X</td><td>–</td><td>L'alimentation 24 V CC est connectée à une seule des 2 bornes STO (37 et 38) ou une panne est détectée dans les canaux STO. S'assurer que les deux bornes sont alimentées par l'alimentation 24 V CC et que l'écart entre les signaux aux 2 bornes est inférieur à 12 ms. Si la panne a toujours lieu, contacter le fournisseur local Danfoss.</td></tr>
<tr><td>nw run</td><td>Pas en fonction.</td><td>–</td><td>–</td><td>–</td><td>Les paramètres ne peuvent être modiﬁés qu'avec le moteur à l'arrêt.</td></tr>
<tr><td>Err.</td><td>Saisie d'un mot de passe erroné</td><td>–</td><td>–</td><td>–</td><td>Se produit lors de l'utilisation d'un mot de passe erroné pour modiﬁer un paramètre protégé par mot de passe.</td></tr>
</table>
</div>

**Tableau 8.1 Liste des codes d'avertissements et alarmes**

1) Ces pannes peuvent provenir de perturbations du secteur. L'installation d'un filtre de ligne Danfoss peut rectifier ce problème.

2) Cette alarme ne peut pas être réinitialisée automatiquement via le paramétre 14-20 Mode reset.

Pour le diagnostic, afficher les mots d'alarme, d'avertissement et d'état élargi.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot d'alarme (paramétre 16-90 Mot d'alarme)</strong></th><th><strong>Mot d'alarme 2 (paramétre 16-91 Mot d'alarme 2)</strong></th><th><strong>Mot d'alarme 3 (paramétre 16-97 Alar m Word 3)</strong></th><th><strong>Mot d'avertis-sement (paramétre 16-9 2 Mot avertis.)</strong></th><th><strong>Mot d'avertis-sement 2 (paramétre 16-93 Mot d'avertis-sement 2)</strong></th><th><strong>Mot d'état élargi (paramétre 16-94 Mot état élargi)</strong></th><th><strong>Mot d'état élargi 2 (paramétre 16-9 5 Mot état élargi 2)</strong></th></tr>
<tr><td>0</td><td>000000 01</td><td>1</td><td>Brake check</td><td>Réservé</td><td>STO function fault</td><td>Réservé</td><td>Réservé</td><td>Rampe en cours</td><td>Oﬀ</td></tr>
<tr><td>1</td><td>000000 02</td><td>2</td><td>Pwr. card temp</td><td>Alim. carte puis.</td><td>MM alarm</td><td>Pwr. card temp</td><td>Réservé</td><td>Adaptation AMA</td><td>Manuel/automatique</td></tr>
<tr><td>2</td><td>000000 04</td><td>4</td><td>Earth fault</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Démarrage CW/CCW</td><td>Proﬁbus OFF1 actif</td></tr>
<tr><td>3</td><td>000000 08</td><td>8</td><td>Temp. carte ctrl.</td><td>Réservé</td><td>Réservé</td><td>Temp. carte ctrl.</td><td>Réservé</td><td>Ralentissement</td><td>Proﬁbus OFF2 actif</td></tr>
<tr><td>4</td><td>000000 10</td><td>16</td><td>Dép.tps.mot ctrl</td><td>Réservé</td><td>Réservé</td><td>Dép.tps.mot ctrl</td><td>Réservé</td><td>Rattrapage</td><td>Proﬁbus OFF3 actif</td></tr>
<tr><td>5</td><td>000000 20</td><td>32</td><td>Overcurrent</td><td>Réservé</td><td>Réservé</td><td>Overcurrent</td><td>Réservé</td><td>Avertis.retour haut</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-60"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot d'alarme (paramétre 16-90 Mot d'alarme)</strong></th><th><strong>Mot d'alarme 2 (paramétre 16-91 Mot d'alarme 2)</strong></th><th><strong>Mot d'alarme 3 (paramétre 16-97 Alar m Word 3)</strong></th><th><strong>Mot d'avertis-sement (paramétre 16-9 2 Mot avertis.)</strong></th><th><strong>Mot d'avertis-sement 2 (paramétre 16-93 Mot d'avertis-sement 2)</strong></th><th><strong>Mot d'état élargi (paramétre 16-94 Mot état élargi)</strong></th><th><strong>Mot d'état élargi 2 (paramétre 16-9 5 Mot état élargi 2)</strong></th></tr>
<tr><td>6</td><td>000000 40</td><td>64</td><td>Torque limit</td><td>Réservé</td><td>Réservé</td><td>Torque limit</td><td>Réservé</td><td>Avertis.retour bas</td><td>Réservé</td></tr>
<tr><td>7</td><td>000000 80</td><td>128</td><td>Surt.therm.mot.</td><td>Réservé</td><td>Réservé</td><td>Surt.therm.mot.</td><td>Réservé</td><td>Courant de sortie haut</td><td>Comm.prete</td></tr>
<tr><td>8</td><td>000001 00</td><td>256</td><td>Motor ETR over</td><td>Broken belt</td><td>Réservé</td><td>Motor ETR over</td><td>Courroie cassée</td><td>Courant de sortie bas</td><td>Variateur de fréquence prêt</td></tr>
<tr><td>9</td><td>000002 00</td><td>512</td><td>Inverter overld.</td><td>Réservé</td><td>Réservé</td><td>Inverter overld.</td><td>Réservé</td><td>Fréq. sortie haute</td><td>Arrêt rapide</td></tr>
<tr><td>10</td><td>000004 00</td><td>1024</td><td>Sous-tension CC</td><td>Start failed</td><td>Réservé</td><td>Sous-tension CC</td><td>Réservé</td><td>Fréq. sortie basse</td><td>Frein-CC</td></tr>
<tr><td>11</td><td>000008 00</td><td>2048</td><td>DC overvolt.</td><td>Speed limit</td><td>Réservé</td><td>DC overvolt.</td><td>Réservé</td><td>Contrôle freinage OK</td><td>Arrêt</td></tr>
<tr><td>12</td><td>000010 00</td><td>4096</td><td>Short circuit</td><td>External interlock</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Freinage max.</td><td>Réservé</td></tr>
<tr><td>13</td><td>000020 00</td><td>8192</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Freinage</td><td>Demande gel sortie</td></tr>
<tr><td>14</td><td>000040 00</td><td>16384</td><td>Perte phase s.</td><td>Réservé</td><td>Réservé</td><td>Perte phase s.</td><td>Réservé</td><td>Réservé</td><td>Gel sortie</td></tr>
<tr><td>15</td><td>000080 00</td><td>32768</td><td>AMA pas OK</td><td>Réservé</td><td>Réservé</td><td>Pas de moteur</td><td>Freinage CC auto</td><td>OVC active</td><td>Demande de jogging</td></tr>
<tr><td>16</td><td>000100 00</td><td>65536</td><td>Déf.zéro signal</td><td>Réservé</td><td>Réservé</td><td>Déf.zéro signal</td><td>Réservé</td><td>Frein CA</td><td>Jogging</td></tr>
<tr><td>17</td><td>000200 00</td><td>131072</td><td>Internal fault</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Démarr. demandé</td></tr>
<tr><td>18</td><td>000400 00</td><td>262144</td><td>Brake overload</td><td>Réservé</td><td>Réservé</td><td>Limite puissance résistance freinage</td><td>Réservé</td><td>Réservé</td><td>Démarrage</td></tr>
<tr><td>19</td><td>000800 00</td><td>524288</td><td>U phase loss</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Référence haute</td><td>Réservé</td></tr>
<tr><td>20</td><td>001000 00</td><td>1048576</td><td>V phase loss</td><td>Option detection</td><td>Réservé</td><td>Réservé</td><td>Overload T27</td><td>Référence basse</td><td>Retard démar.</td></tr>
<tr><td>21</td><td>002000 00</td><td>2097152</td><td>W phase loss</td><td>Option fault</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Veille</td></tr>
<tr><td>22</td><td>004000 00</td><td>4194304</td><td>Fieldbus fault</td><td>Rotor verrouillé</td><td>Réservé</td><td>Fieldbus fault</td><td>Module de mémoire</td><td>Réservé</td><td>Augm. veille</td></tr>
<tr><td>23</td><td>008000 00</td><td>8388608</td><td>Alim. 24 V bas</td><td>Position ctrl. fault</td><td>Réservé</td><td>Alim. 24 V bas</td><td>Réservé</td><td>Réservé</td><td>En fonction</td></tr>
<tr><td>24</td><td>010000 00</td><td>16777216</td><td>Panne secteur</td><td>Réservé</td><td>Réservé</td><td>Panne secteur</td><td>Réservé</td><td>Réservé</td><td>Bipasse</td></tr>
<tr><td>25</td><td>020000 00</td><td>33554432</td><td>Réservé</td><td>Current limit</td><td>Réservé</td><td>Current limit</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>26</td><td>040000 00</td><td>67108864</td><td>Résistance de freinage</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>External interlock</td></tr>
<tr><td>27</td><td>080000 00</td><td>13421772 8</td><td>Brake IGBT</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>28</td><td>100000 00</td><td>26843545 6</td><td>Option change</td><td>Réservé</td><td>Réservé</td><td>Encoder loss (Perte codeur)</td><td>Réservé</td><td>Réservé</td><td>Démarr. volée actif</td></tr>
</table>
</div>

<span id="page-61"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot d'alarme (paramétre 16-90 Mot d'alarme)</strong></th><th><strong>Mot d'alarme 2 (paramétre 16-91 Mot d'alarme 2)</strong></th><th><strong>Mot d'alarme 3 (paramétre 16-97 Alar m Word 3)</strong></th><th><strong>Mot d'avertis-sement (paramétre 16-9 2 Mot avertis.)</strong></th><th><strong>Mot d'avertis-sement 2 (paramétre 16-93 Mot d'avertis-sement 2)</strong></th><th><strong>Mot d'état élargi (paramétre 16-94 Mot état élargi)</strong></th><th><strong>Mot d'état élargi 2 (paramétre 16-9 5 Mot état élargi 2)</strong></th></tr>
<tr><td>29</td><td>200000 00</td><td>53687091 2</td><td>Variateur de fréquence initialisé</td><td>Encoder loss (Perte codeur)</td><td>Réservé</td><td>Réservé</td><td>Back EMF too high</td><td>Réservé</td><td>Avertissement nettoyage radiateur</td></tr>
<tr><td>30</td><td>400000 00</td><td>10737418 24</td><td>Safe Torque Oﬀ</td><td>Réservé</td><td>Réservé</td><td>Safe Torque Oﬀ</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>31</td><td>800000 00</td><td>21474836 48</td><td>Frein méca. bas</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Base données occupée</td><td>Réservé</td></tr>
</table>
</div>

**Tableau 8.2 Description du mot d'alarme, du mot d'avertissement et du mot d'état élargi**

**8 8**

<span id="page-62"></span>

## 8.5 Dépannage

|**Symptôme**|**Cause possible**|**Test**|**Solution**|
|---|---|---|---|
||Arrêt LCP|Vérifier si la touche [Off] a été<br>enfoncée.|Appuyer sur [Auto On] ou [Hand On]<br>(selon le mode d'exploitation) pour<br>faire fonctionner le moteur.|
||Signal de démarrage absent (veille)|Vérifier que le<br>paramétre 5-10 E.digit.born.18est bien<br>réglé pour la borne 18 (utiliser le<br>réglage par défaut).|Appliquer un signal de démarrage<br>valide pour démarrer le moteur.|
|Moteur ne<br>fonctionnant pas|Signal de roue libre du moteur actif<br>(roue libre)|Vérifier que leparamétre 5-12 Terminal<br>27 Digital Inputest bien réglé pour la<br>borne 27 (utiliser le réglage par<br>défaut).|Appliquer 24 V à la borne 27 ou<br>programmer cette borne sur[0]<br>Inactif.|
||Source du signal de référence<br>erronée|Vérifier les points suivants :<br>**•** <sup>Le signal de référence est local,</sup><br>distant ou une référence bus ?<br>**•** <sup>Référence prédéfinie active ?</sup><br>**•** <sup>Connexion des bornes correcte ?</sup><br>**•** <sup>Mise à l'échelle des bornes</sup><br>correcte ?<br>**•** <sup>Signal de référence disponible ?</sup>|Programmer les réglages corrects.<br>Régler la référence prédéfinie active<br>dans legroupe de paramètres 3-1*<br>Consignes.Vérifier que le câblage est<br>correct. Vérifier la mise à l’échelle des<br>bornes. Vérifier le signal de référence.|
|L t t|Limite de rotation du moteur|Vérifier que leparamétre 4-10 Sens de<br>rotation du moteurest correctement<br>programmé.|Programmer les réglages corrects.|
|e moeur ourne<br>dans le mauvais<br>sens|Signal d'inversion actif|Vérifier si un ordre d’inversion est<br>programmé pour la borne augroupe<br>de paramètres 5-1* Entrées digitales.|Désactiver le signal d’inversion.|
||Connexion des phases moteur<br>incorrecte|Changer leparamétre 1-06 Clockwise<br>Direction.||
|Moteur n’atteignant<br>as la vitesse|Les limites de fréquence sont mal<br>réglées|Vérifier les limites de sortie au<br>paramétre 4-14 Vitesse moteur limite<br>haute [Hz]et au<br>paramétre 4-19 Frq.sort.lim.hte.|Programmer des limites correctes.|
|p<br>maximale|Signal d'entrée de référence<br>incorrectement mis à l'échelle|Vérifier la mise à l'échelle du signal<br>d'entrée de référence dans legroupe<br>de paramètres 6-0* Mode E/S ana.et le<br>groupe de paramètres 3-1* Consignes.|Programmer les réglages corrects.|
|La vitesse du<br>moteur est instable|Réglages des paramètres éventuel-<br>lement incorrects|Vérifier les réglages de tous les<br>paramètres du moteur, y compris tous<br>les réglages de compensation du<br>moteur. Pour le fonctionnement en<br>boucle fermée, contrôler les réglages<br>du PID.|Vérifier les réglages dugroupe de<br>paramètres 6-0* Mode E/S ana.|
|Le moteur tourne<br>de façon irrégulière|Surmagnétisation possible|Rechercher les réglages incorrects du<br>moteur dans tous les paramètres du<br>moteur.|Vérifier les réglages du moteur dans<br>lesgroupes de paramètres 1-2* Motor<br>Data, 1-3* Données mot. av. Iet1-5*<br>Load indep. setting.|
|Le moteur ne freine<br>pas|Éventuels réglages incorrects au<br>niveau des paramètres de freinage.<br>Rampes de décélération peut-être<br>trop courtes.|Vérifier les paramètres de freinage.<br>Vérifier les réglages du temps de<br>rampe.|Vérifier lesgroupes de paramètres 2-0*<br>Frein-CCet3-0* Limites de réf.|

<span id="page-63"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Symptôme</strong></th><th><strong>Cause possible</strong></th><th><strong>Test</strong></th><th><strong>Solution</strong></th></tr>
<tr><td rowspan="3">Fusibles d'alimen-tation ouverts ou déclenchement du disjoncteur</td><td>Court-circuit entre phases</td><td>Court-circuit entre phases du moteur ou du panneau. Rechercher de possibles courts-circuits sur les phases du moteur et du panneau.</td><td>Éliminer les courts-circuits détectés.</td></tr>
<tr><td>Surcharge moteur</td><td>Le moteur est en surcharge pour l’application.</td><td>Eﬀectuer le test de démarrage et vériﬁer que le courant du moteur ﬁgure dans les spéciﬁcations. Si le courant du moteur dépasse le courant de pleine charge de la plaque signalétique, le moteur ne peut fonctionner qu'avec une charge réduite. Examiner les spéciﬁcations pour l’application.</td></tr>
<tr><td>Connexions desserrées</td><td>Procéder à une vériﬁcation avant le démarrage pour rechercher les éventuelles connexions desserrées.</td><td>Serrer les connexions desserrées.</td></tr>
<tr><td rowspan="2">Déséquilibre du courant secteur supérieur à 3 %</td><td>Problème lié à l'alimentation secteur (voir la description de l'alarme 4, Perte phase s.).</td><td>Décaler les ﬁls de l'alimentation d'entrée d'une position sur le variateur de fréquence : A vers B, B vers C, C vers A.</td><td>Si le déséquilibre de la colonne suit le ﬁl, il s'agit d'un problème de puissance. Contrôler l'alimentation secteur.</td></tr>
<tr><td>Problème lié au variateur de fréquence</td><td>Décaler les ﬁls de l'alimentation d'entrée d'une position sur le variateur de fréquence : A vers B, B vers C, C vers A.</td><td>Si le déséquilibre de colonne reste sur la même borne d'entrée, il s'agit d'un problème dans l'unité. Contacter le fournisseur.</td></tr>
<tr><td rowspan="2">Déséquilibre du courant du moteur supérieur à 3 %</td><td>Problème avec le moteur ou le ﬁl du moteur</td><td>Décaler les ﬁls du moteur de sortie d'une position : U vers V, V vers W, W vers U.</td><td>Si le déséquilibre de la colonne suit le ﬁl, le problème se trouve dans le moteur ou le câblage du moteur. Vériﬁer le moteur et le câblage du moteur.</td></tr>
<tr><td>Problème lié au variateur de fréquence</td><td>Décaler les ﬁls du moteur de sortie d'une position : U vers V, V vers W, W vers U.</td><td>Si le déséquilibre de la colonne reste sur la même borne de sortie, il existe un problème dans l’unité. Contacter le fournisseur.</td></tr>
<tr><td rowspan="3">Bruit acoustique ou vibration (p. ex. une lame de ventilateur fait du bruit ou transmet des vibrations à certaines fréquences)</td><td rowspan="3">Résonances, p. ex. dans le moteur/système de ventilateur</td><td>Fréquences critiques de bipasse à l'aide des paramètres du groupe de paramètres 4-6* Bipasse vit.</td><td rowspan="3">Vériﬁer si le bruit et/ou la vibration ont été réduits à une limite acceptable.</td></tr>
<tr><td>Désactiver la surmodulation au paramétre 14-03 Overmodulation.</td></tr>
<tr><td>Augmenter l'atténuation des résonances au<br>paramétre 1-64 Resonance Dampening.</td></tr>
</table>
</div>

**Tableau 8.3 Dépannage**

<span id="page-64"></span>
