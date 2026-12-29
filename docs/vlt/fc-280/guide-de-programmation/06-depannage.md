# 6 Dépannage

## 6.1 Avertissements et alarmes

Lorsque le disjoncteur du variateur de fréquence détecte une condition de panne ou une panne en suspens, un avertissement ou une alarme est émis. Si l'écran clignote sur le LCP, cela indique une condition d'alarme ou d'avertissement et le code associé s'affiche sur la ligne 2. Un avertissement précède parfois l'alarme.

### 6.1.1 Alarmes

Une alarme entraîne un arrêt verrouillé du variateur de fréquence (opération interrompue). Le variateur de fréquence compte 3 conditions d'arrêt affichées sur la ligne 1 :

#### Arrêt (redémarrage auto)

Le variateur de fréquence est programmé pour redémarrer automatiquement après correction de la panne. Le nombre de tentatives de reset automatique peut être continu ou limité à un nombre programmé de tentatives. Si le nombre sélectionné de tentatives de reset automatique est dépassé, la condition d'arrêt se transforme en arrêt (reset).

#### Arrêt (reset)

Requiert la réinitialisation du variateur de fréquence avant le fonctionnement après la correction d'une panne. Pour réinitialiser le variateur de fréquence manuellement, appuyer sur [Reset] ou utiliser une entrée numérique ou un ordre de bus de terrain. Sur le NLCP, Arrêt et Reset correspondent à la même touche, [Off/Reset]. Si la touche [Off/Reset] est utilisée pour réinitialiser le variateur de fréquence, appuyer sur [Start] pour lancer un ordre d'exécution en mode Hand on ou Auto on.

#### Alarme verrouillée (disque>secteur)

Déconnecter l'alimentation d'entrée CA du secteur au variateur de fréquence assez longtemps pour que l'écran devienne noir. Éliminer la condition de défaut et remettre sous tension. Après la mise sous tension, l'indication de défaut passe à l'arrêt (reset) et permet la réinitialisation manuelle, numérique ou par bus de terrain.

l'envoi vers les bornes du moteur. La ligne 1 identifie l'avertissement en langage clair et la ligne 2 identifie le numéro d'avertissement.

### 6.1.3 Messages d'alarme/avertissement

Les voyants à l'avant du variateur de fréquence et un code sur l'affichage signalent un avertissement ou une alarme.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Avertissement</td><td>Jaune</td></tr>
<tr><td>Alarme</td><td>Rouge clignotant</td></tr>
</table>
</div>

**Tableau 6.1 Indication LED**

Un avertissement indique une condition qui demande une attention particulière ou une tendance qui peut éventuellement exiger une intervention. Un avertissement reste actif jusqu'à ce que la cause en soit éliminée. Dans certaines circonstances, le fonctionnement du moteur peut continuer.

Une alarme déclenche un arrêt. Le déclenchement coupe l'alimentation du moteur. Il peut être réinitialisé une fois la condition éliminée en appuyant sur la touche [Reset] ou via une entrée digitale (groupe de paramètres 5-1* Entrées digitales). L'événement à l'origine d'une alarme ne peut pas endommager le variateur de fréquence ni provoquer de conditions dangereuses. Pour reprendre l'exploitation, les alarmes doivent être remises à zéro une fois leur cause éliminée.

Le reset peut se faire de 3 façons :

- appuyer sur [Reset] ;

- via une entrée digitale ;

- via la communication série/le bus de terrain optionnel.

**AVIS!**

**Après un reset manuel à l'aide de la touche [Reset], il faut appuyer sur la touche [Auto On] pour redémarrer le moteur.**

### 6.1.2 Avertis.

Un avertissement précède une alarme.

Pendant un avertissement, le variateur de fréquence reste opérationnel, même si l'avertissement clignote tant que la condition persiste. Le variateur de fréquence peut cependant réduire la condition d'avertissement. Par exemple, si l'avertissement affiché était alarme 12, Limite de couple, le variateur de fréquence réduirait la vitesse afin de compenser la condition de surcourant. Parfois, si la condition n'est pas corrigée ou s'aggrave, une condition d'alarme est activée et le variateur de fréquence cesse

Une alarme verrouillée se produit en cas d'alarme qui peut endommager le variateur de fréquence ou les équipements raccordés. L'alimentation du moteur est coupée. Une alarme verrouillée ne peut être réinitialisée qu'après que la condition a été supprimée par un cycle de mise hors tension puis sous tension. Une fois que le problème a été résolu, seule l'alarme continue de clignoter jusqu'à la réinitialisation du variateur de fréquence.

<span id="page-135"></span>

Les mots d'alarme, d'avertissement et d'état élargi peuvent être lus à des fins diagnostiques par l'intermédiaire du bus de terrain ou du bus de terrain optionnel.

### 6.1.4 Liste des codes d'alarme/avertissement

Un (X) dans le Tableau 6.2 indique que l'avertissement ou l'alarme se sont produits.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N°</strong></th><th><strong>Description</strong></th><th><strong>Avertis-sement</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouillée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>2</td><td>Déf zéro signal</td><td>X</td><td>X</td><td>–</td><td>Le signal sur la borne 53 ou 54 équivaut à moins de<br>50 % de la valeur déﬁnie aux paramétre 6-10 Terminal 53 Low Voltage, paramétre 6-20 Terminal 54 Low Voltage et paramétre 6-22 Terminal 54 Low Current.</td></tr>
<tr><td>3</td><td>Pas de moteur</td><td>X</td><td>–</td><td>–</td><td>Aucun moteur n'a été connecté à la sortie du variateur de fréquence.</td></tr>
<tr><td>4</td><td>Perte phase secteur<sup>1)</sup></td><td>X</td><td>X</td><td>X</td><td>Absence de l'une des phases secteur ou ﬂuctuations trop importantes de la tension. Vériﬁer la tension d'alimen-tation.</td></tr>
<tr><td>7</td><td>Surtension CC<sup>1)</sup></td><td>X</td><td>X</td><td>–</td><td>La tension du circuit intermédiaire dépasse la limite.</td></tr>
<tr><td>8</td><td>Sous-tension CC<sup>1)</sup></td><td>X</td><td>X</td><td>–</td><td>La tension du circuit intermédiaire est inférieure à la limite d'avertissement basse tension.</td></tr>
<tr><td>9</td><td>Surcharge var.</td><td>X</td><td>X</td><td>–</td><td>Durée trop longue de charge supérieure à 100 %.</td></tr>
<tr><td>10</td><td>Surchauﬀe ETR mot.</td><td>X</td><td>X</td><td>–</td><td>Le moteur est trop chaud en raison d'une charge de plus de 100 % trop longue.</td></tr>
<tr><td>11</td><td>Surchauﬀe therm. mot.</td><td>X</td><td>X</td><td>–</td><td>La thermistance ou la liaison de la thermistance sont interrompues, ou le moteur est trop chaud.</td></tr>
<tr><td>12</td><td>Limite de couple</td><td>X</td><td>X</td><td>–</td><td>Le couple dépasse la valeur déﬁnie au<br>paramétre 4-16 Torque Limit Motor Mode ou au<br>paramétre 4-17 Torque Limit Generator Mode.</td></tr>
<tr><td>13</td><td>Surcourant</td><td>X</td><td>X</td><td>X</td><td>La limite de courant de pointe de l'onduleur est dépassée. Si cette alarme survient lors de la mise sous tension, vériﬁer si les câbles de puissance ne sont pas connectés par erreur aux bornes du moteur.</td></tr>
<tr><td>14</td><td>Défaut terre</td><td>–</td><td>X</td><td>X</td><td>Présence fuite à la masse d'une phase de sortie.</td></tr>
<tr><td>16</td><td>Court-circuit</td><td>–</td><td>X</td><td>X</td><td>Court-circuit dans le moteur ou aux bornes du moteur.</td></tr>
<tr><td>17</td><td>Dépas. tps mot de contrôle</td><td>X</td><td>X</td><td>–</td><td>Absence de communication avec le variateur de fréquence.</td></tr>
<tr><td>25</td><td>Résist. frein.</td><td>–</td><td>X</td><td>X</td><td>Résistance de freinage court-circuitée et fonction de freinage déconnectée.</td></tr>
<tr><td>26</td><td>Frein surcharge</td><td>X</td><td>X</td><td>–</td><td>La puissance transmise à la résistance de freinage lors des 120 dernières s dépasse la limite. Corrections possibles : Réduire l'énergie de freinage en diminuant la vitesse ou en allongeant le temps de rampe.</td></tr>
<tr><td>27</td><td>Court-circuit IGBT frein/hacheur de frein</td><td>–</td><td>X</td><td>X</td><td>Transistor de freinage court-circuité et fonction de freinage déconnectée.</td></tr>
<tr><td>28</td><td>Test frein</td><td>–</td><td>X</td><td>–</td><td>La résistance de freinage n'est pas connectée/ne marche pas.</td></tr>
<tr><td>30</td><td>Phase U abs.</td><td>–</td><td>X</td><td>X</td><td>Phase U moteur absente. Vériﬁer la phase.</td></tr>
<tr><td>31</td><td>Phase V abs.</td><td>–</td><td>X</td><td>X</td><td>Phase V moteur absente. Vériﬁer la phase.</td></tr>
<tr><td>32</td><td>Phase W abs.</td><td>–</td><td>X</td><td>X</td><td>Phase W moteur absente. Vériﬁer la phase.</td></tr>
<tr><td>34</td><td>Défaut com.bus</td><td>X</td><td>X</td><td>–</td><td>Des erreurs de communication PROFIBUS ont eu lieu.</td></tr>
<tr><td>35</td><td>Erreur option</td><td>–</td><td>X</td><td>–</td><td>Le bus de terrain détecte des erreurs internes.</td></tr>
</table>
</div>

<span id="page-136"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N°</strong></th><th><strong>Description</strong></th><th><strong>Avertis-sement</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouillée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>36</td><td>Défaut secteur</td><td>X</td><td>X</td><td>–</td><td>Cet avertissement/alarme n'est actif que si la tension d'alimentation du variateur de fréquence est inférieure à la valeur du paramétre 14-11 Mains Fault Voltage Level et si le paramétre 14-10 Mains Failure N'est PAS réglé sur [0] Pas de fonction.</td></tr>
<tr><td>38</td><td>Erreur interne</td><td>–</td><td>X</td><td>X</td><td>Contacter le fournisseur Danfoss local.</td></tr>
<tr><td>40</td><td>Surcharge T27</td><td>X</td><td>–</td><td>–</td><td>Vériﬁer la charge connectée à la borne 27 ou supprimer le raccordement en court-circuit.</td></tr>
<tr><td>46</td><td>Panne tension commande de grille</td><td>–</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>47</td><td>Alim. 24 V bas</td><td>X</td><td>X</td><td>X</td><td>L'alimentation 24 V CC peut être surchargée.</td></tr>
<tr><td>49</td><td>Vitesse limite</td><td>–</td><td>X</td><td>–</td><td>La vitesse du moteur est inférieure à la limite spéciﬁée au paramétre 1-87 Arrêt vit. basse [Hz].</td></tr>
<tr><td>50</td><td>AMA calibrage échoué</td><td>–</td><td>X</td><td>–</td><td>Une erreur s'est produite.</td></tr>
<tr><td>51</td><td>AMA U et Inom</td><td>–</td><td>X</td><td>–</td><td>Conﬁguration erronée pour tension et/ou courant du moteur.</td></tr>
<tr><td>52</td><td>AMA I nom. bas</td><td>–</td><td>X</td><td>–</td><td>Le courant moteur est trop bas. Vériﬁer les réglages.</td></tr>
<tr><td>53</td><td>AMAgrosmoteur</td><td>–</td><td>X</td><td>–</td><td>La puissance du moteur est trop importante pour que l'AMA puisse fonctionner.</td></tr>
<tr><td>54</td><td>AMA-petit mot</td><td>–</td><td>X</td><td>–</td><td>La puissance du moteur est trop faible pour que l'AMA puisse fonctionner.</td></tr>
<tr><td>55</td><td>AMA hors gam.</td><td>–</td><td>X</td><td>–</td><td>Les valeurs des paramètres du moteur sont hors de la plage admissible. L'AMA ne fonctionne pas.</td></tr>
<tr><td>56</td><td>AMA interromp.</td><td>–</td><td>X</td><td>–</td><td>L'AMA est interrompue.</td></tr>
<tr><td>57</td><td>Dépas. tps AMA</td><td>–</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>58</td><td>AMA déf. Int.</td><td>–</td><td>X</td><td>–</td><td>Contacter Danfoss.</td></tr>
<tr><td>59</td><td>Limite de courant</td><td>X</td><td>X</td><td>–</td><td>Variateur de fréquence en surcharge.</td></tr>
<tr><td>60</td><td>Verrouillage ext.</td><td>–</td><td>X</td><td>–</td><td>Fonction de blocage externe activée.</td></tr>
<tr><td>61</td><td>Perte codeur</td><td>X</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>63</td><td>Frein mécanique bas</td><td>–</td><td>X</td><td>–</td><td>Le courant moteur eﬀectif n'a pas dépassé le courant d'activation du frein au cours de la temporisation du démarrage.</td></tr>
<tr><td>65</td><td>Temp. carte ctrl</td><td>X</td><td>X</td><td>X</td><td>La température de déclenchement de la carte de commande a dépassé la limite supérieure.</td></tr>
<tr><td>67</td><td>Modif. option</td><td>–</td><td>X</td><td>–</td><td>Une nouvelle option est détectée ou une option installée est enlevée.</td></tr>
<tr><td>68</td><td>Safe Torque Oﬀ<sup>2)</sup></td><td>X</td><td>X</td><td>–</td><td>La fonction STO est activée. Si la fonction STO est en mode de redémarrage manuel (par défaut), pour reprendre le fonctionnement normal, appliquer 24 V CC aux bornes 37 et 38, puis créer un signal de reset (via le bus de terrain, une E/S digitale ou la touche [Reset]/[Oﬀ/Reset]). Si la fonction STO est en mode de redémarrage automatique, l'application de 24 V CC aux bornes 37 et 38 ramène automatiquement le variateur de fréquence en fonctionnement normal.</td></tr>
<tr><td>69</td><td>T° carte puis.</td><td>X</td><td>X</td><td>X</td><td>La température de déclenchement de la carte de puissance a dépassé la limite supérieure.</td></tr>
<tr><td>80</td><td>Variateur initialisé à val. défaut</td><td>–</td><td>X</td><td>–</td><td>Tous les réglages des paramètres sont initialisés aux réglages d'usine par défaut.</td></tr>
</table>
</div>

<span id="page-137"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N°</strong></th><th><strong>Description</strong></th><th><strong>Avertis-sement</strong></th><th><strong>Alarme</strong></th><th><strong>Alarme verrouillée</strong></th><th><strong>Cause</strong></th></tr>
<tr><td>87</td><td>Freinage CC auto</td><td>X</td><td>–</td><td>–</td><td>Se produit sur le secteur IT lorsque le variateur de fréquence lâche le moteur et que la tension CC est supérieure à 830 V sur les unités 400 V ou à 425 V sur les unités 200 V. Le moteur consomme de l'énergie sur le circuit intermédiaire. Cette fonction peut être activée ou désactivée au paramétre 0-07 Auto DC Braking.</td></tr>
<tr><td>88</td><td>Détection option</td><td>–</td><td>X</td><td>X</td><td>L'option est retirée avec succès.</td></tr>
<tr><td>95</td><td>Courroie cassée</td><td>X</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>99</td><td>Rotor verrouillé</td><td>–</td><td>X</td><td>–</td><td>Le rotor est bloqué.</td></tr>
<tr><td>120</td><td>Défait de contrôle de position</td><td>–</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>126</td><td>Moteur en rotation</td><td>–</td><td>X</td><td>–</td><td>Le moteur PM tourne lors de l'AMA.</td></tr>
<tr><td>127</td><td>Tension FCEM trop élevée</td><td>X</td><td>–</td><td>–</td><td>La FCEM du moteur PM est trop élevée avant le démarrage.</td></tr>
<tr><td>188</td><td>STO défaut interne<sup>2)</sup></td><td>–</td><td>X</td><td>–</td><td>L'alimentation 24 V CC est connectée à une seule des 2 bornes STO (37 et 38) ou une panne est détectée dans les canaux STO. S'assurer que les deux bornes sont alimentées par l'alimentation 24 V CC et que l'écart entre les signaux aux 2 bornes est inférieur à 12 ms. Si la panne a toujours lieu, contacter le fournisseur local Danfoss.</td></tr>
<tr><td>nw run</td><td>Pas en fonction.</td><td>–</td><td>–</td><td>–</td><td>Les paramètres ne peuvent être modiﬁés qu'avec le moteur à l'arrêt.</td></tr>
<tr><td>Err.</td><td>Saisie d'un mot de passe erroné</td><td>–</td><td>–</td><td>–</td><td>Se produit lors de l'utilisation d'un mot de passe erroné pour modiﬁer un paramètre protégé par mot de passe.</td></tr>
</table>
</div>

**Tableau 6.2 Liste des codes d'avertissements et alarmes**

1) Ces pannes peuvent provenir de perturbations du secteur. L'installation d'un filtre de ligne Danfoss peut rectifier ce problème.

2) Cette alarme ne peut pas être réinitialisée automatiquement via le paramétre 14-20 Reset Mode.

Pour le diagnostic, afficher les mots d'alarme, d'avertissement et d'état élargi.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>prédéﬁnie</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot d'alarme (paramétre 1 6-90 Alarm Word)</strong></th><th><strong>Mot d'alarme 2 (paramétre 1 6-91 Alarm Word 2)</strong></th><th><strong>Mot d'alarme 3 (paramétre 16-97 Alarm Word 3)</strong></th><th><strong>Mot d'aver-tissement (paramétre 1 6-92 Warning Word)</strong></th><th><strong>Mot d'aver-tissement 2 (paramétre 1 6-93 Warnin g Word 2)</strong></th><th><strong>Mot d'état élargi (paramétre 1 6-94 Ext. Status Word)</strong></th><th><strong>Mot d'état élargi 2 (paramétre 16-95 Ext. Status Word 2)</strong></th></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Test frein</td><td>Réservé</td><td>STO function fault</td><td>Réservé</td><td>Réservé</td><td>Marche rampe</td><td>Inactif</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>T° carte puis.</td><td>Panne tension commande de grille</td><td>MM alarm</td><td>T° carte puis.</td><td>Réservé</td><td>Adaptation AMA</td><td>Mode manuel/automatique</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Défaut de mise à la terre</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Démarrage SH/SAH</td><td>Proﬁbus OFF1 actif</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Ctrl T° carte</td><td>Réservé</td><td>Réservé</td><td>Ctrl T° carte</td><td>Réservé</td><td>Ralentis-sement</td><td>Proﬁbus OFF2 actif</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Dép.tps.mot ctrl</td><td>Réservé</td><td>Réservé</td><td>Dép.tps.mot ctrl</td><td>Réservé</td><td>Rattrapage</td><td>Proﬁbus OFF3 actif</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Surcourant</td><td>Réservé</td><td>Réservé</td><td>Surcourant</td><td>Réservé</td><td>Sign.retour ht</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-138"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>prédéﬁnie</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot d'alarme (paramétre 1 6-90 Alarm Word)</strong></th><th><strong>Mot d'alarme 2 (paramétre 1 6-91 Alarm Word 2)</strong></th><th><strong>Mot d'alarme 3 (paramétre 16-97 Alarm Word 3)</strong></th><th><strong>Mot d'aver-tissement (paramétre 1 6-92 Warning Word)</strong></th><th><strong>Mot d'aver-tissement 2 (paramétre 1 6-93 Warnin g Word 2)</strong></th><th><strong>Mot d'état élargi (paramétre 1 6-94 Ext. Status Word)</strong></th><th><strong>Mot d'état élargi 2 (paramétre 16-95 Ext. Status Word 2)</strong></th></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Limite de couple</td><td>Réservé</td><td>Réservé</td><td>Limite de couple</td><td>Réservé</td><td>Sign.retour bs</td><td>Réservé</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Surt.therm.m ot.</td><td>Réservé</td><td>Réservé</td><td>Surt.therm.m ot.</td><td>Réservé</td><td>Courant de sortie haut</td><td>Commande prête</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Surch.ETR mot.</td><td>Courroie cassée</td><td>Réservé</td><td>Surch.ETR mot.</td><td>Courroie cassée</td><td>Courant de sortie bas</td><td>Variateur de fréquence prêt</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Surch.ondule ur</td><td>Réservé</td><td>Réservé</td><td>Surch.ondule ur</td><td>Réservé</td><td>Fréq. sortie haute</td><td>Arrêt rapide</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>Sous-tension CC</td><td>Échec au démar.</td><td>Réservé</td><td>Sous-tension CC</td><td>Réservé</td><td>Fréq. sortie basse</td><td>Freinage CC</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>Surtension CC</td><td>Vitesse limite</td><td>Réservé</td><td>Surtension CC</td><td>Réservé</td><td>Contrôle freinage OK</td><td>Arrêt</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Court-circuit</td><td>Verrouillage ext.</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Freinage max.</td><td>Réservé</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Freinage</td><td>Demande de gel</td></tr>
<tr><td>14</td><td>00004000</td><td>1638 4</td><td>Perte phase s.</td><td>Réservé</td><td>Réservé</td><td>Perte phase s.</td><td>Réservé</td><td>Réservé</td><td>Gel sortie</td></tr>
<tr><td>15</td><td>00008000</td><td>3276 8</td><td>AMA pas OK</td><td>Réservé</td><td>Réservé</td><td>Pas de moteur</td><td>Freinage CC auto</td><td>OVC active</td><td>Demande de jogging</td></tr>
<tr><td>16</td><td>00010000</td><td>6553 6</td><td>Déf zéro signal</td><td>Réservé</td><td>Réservé</td><td>Déf zéro signal</td><td>Réservé</td><td>Frein CA</td><td>Jogging</td></tr>
<tr><td>17</td><td>00020000</td><td>1310 72</td><td>Erreur interne</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Démarr. demandé</td></tr>
<tr><td>18</td><td>00040000</td><td>2621 44</td><td>Frein surcharge</td><td>Réservé</td><td>Réservé</td><td>Limite puissance résistance freinage</td><td>Réservé</td><td>Réservé</td><td>Démarrage</td></tr>
<tr><td>19</td><td>00080000</td><td>5242 88</td><td>Phase U abs.</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Référence élevée</td><td>Réservé</td></tr>
<tr><td>20</td><td>00100000</td><td>1048 576</td><td>Phase V abs.</td><td>Détection option</td><td>Réservé</td><td>Réservé</td><td>Surcharge T27</td><td>Référence basse</td><td>Retard démar.</td></tr>
<tr><td>21</td><td>00200000</td><td>2097 152</td><td>Phase W abs.</td><td>Erreur option</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Veille</td></tr>
<tr><td>22</td><td>00400000</td><td>4194 304</td><td>Défaut com.bus</td><td>Rotor verrouillé</td><td>Réservé</td><td>Défaut com.bus</td><td>Module mémoire</td><td>Réservé</td><td>Augment. de veille</td></tr>
<tr><td>23</td><td>00800000</td><td>8388 608</td><td>Alim. 24 V bas</td><td>Défaut de contrôle de position</td><td>Réservé</td><td>Alim. 24 V bas</td><td>Réservé</td><td>Réservé</td><td>Fonctionne</td></tr>
<tr><td>24</td><td>01000000</td><td>1677 7216</td><td>Défaut secteur</td><td>Réservé</td><td>Réservé</td><td>Défaut secteur</td><td>Réservé</td><td>Réservé</td><td>Bipasse</td></tr>
<tr><td>25</td><td>02000000</td><td>3355 4432</td><td>Réservé</td><td>Limite de courant</td><td>Réservé</td><td>Limite de courant</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>26</td><td>04000000</td><td>6710 8864</td><td>Résistance de freinage</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Verrouillage ext.</td></tr>
<tr><td>27</td><td>08000000</td><td>1342 1772 8</td><td>Frein IGBT</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-139"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>prédéﬁnie</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot d'alarme (paramétre 1 6-90 Alarm Word)</strong></th><th><strong>Mot d'alarme 2 (paramétre 1 6-91 Alarm Word 2)</strong></th><th><strong>Mot d'alarme 3 (paramétre 16-97 Alarm Word 3)</strong></th><th><strong>Mot d'aver-tissement (paramétre 1 6-92 Warning Word)</strong></th><th><strong>Mot d'aver-tissement 2 (paramétre 1 6-93 Warnin g Word 2)</strong></th><th><strong>Mot d'état élargi (paramétre 1 6-94 Ext. Status Word)</strong></th><th><strong>Mot d'état élargi 2 (paramétre 16-95 Ext. Status Word 2)</strong></th></tr>
<tr><td>28</td><td>10000000</td><td>2684 3545 6</td><td>Modif. option</td><td>Réservé</td><td>Réservé</td><td>Perte codeur</td><td>Réservé</td><td>Réservé</td><td>Démar. volée actif</td></tr>
<tr><td>29</td><td>20000000</td><td>5368 7091 2</td><td>Variateur de fréquence initialisé</td><td>Perte codeur</td><td>Réservé</td><td>Réservé</td><td>Tension FCEM trop élevée</td><td>Réservé</td><td>Avertissement nettoyage radiateur</td></tr>
<tr><td>30</td><td>40000000</td><td>1073 7418 24</td><td>Safe Torque Oﬀ</td><td>Réservé</td><td>Réservé</td><td>Safe Torque Oﬀ</td><td>Réservé</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>31</td><td>80000000</td><td>2147 4836 48</td><td>Frein méca. bas</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Réservé</td><td>Base données occupée</td><td>Réservé</td></tr>
</table>
</div>

**Tableau 6.3 Description du mot d'alarme, du mot d'avertissement et du mot d'état élargi**

#### AVERTISSEMENT/ALARME 2, Déf zéro signal

Cet avertissement ou cette alarme s'affichent uniquement s'ils ont été programmés au paramétre 6-01 Fonction/ Tempo60. Le signal sur l'une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d'un câblage rompu ou d'un dispositif défectueux qui envoie le signal.

#### Dépannage

- Vérifier les connexions de toutes les bornes d'entrées analogiques. Bornes de la carte de commande 53 et 54 pour les signaux, borne 55 commune.

- Vérifier que la programmation du variateur de fréquence et les réglages du commutateur correspondent au type de signal analogique.

- Effectuer un test de signal des bornes d'entrée.

#### AVERTISSEMENT/ALARME 4, Perte phase secteur

Une phase manque du côté de l'alimentation ou le déséquilibre de la tension secteur est trop élevé. Ce message apparaît aussi en cas de panne du redresseur d'entrée. Les options sont programmées au par. paramétre 14-12 Fonct.sur désiqui.réseau.

#### Dépannage

- Vérifier la tension d'alimentation et les courants d'alimentation du variateur de fréquence.

#### AVERTISSEMENT/ALARME 7, Surtension CC

Si la tension du circuit intermédiaire est supérieure à la limite, le variateur de fréquence s'arrête au bout d'un moment.

#### Dépannage

- Prolonger le temps de rampe.

- Modifier le type de rampe.

#### AVERTISSEMENT/ALARME 8, Sous-tension CC

Si la tension du circuit intermédiaire (CC) chute en dessous de la limite de sous-tension, le variateur de fréquence s'arrête après un délai défini. La durée est fonction de la taille de l'unité.

#### Dépannage

- Vérifier si la tension d'alimentation correspond bien à la tension du variateur de fréquence.

- Effectuer un test de la tension d'entrée.

- Effectuer le test du circuit de faible charge.

#### AVERTISSEMENT/ALARME 9, Surcharge onduleur

Le variateur de fréquence est sur le point de s'arrêter en raison d'une surcharge (courant trop élevé pendant trop longtemps). Le compteur de la protection thermique électronique de l'onduleur émet un avertissement à 90 % et s'arrête à 100 % avec une alarme. Le variateur de fréquence ne peut pas être remis à zéro tant que le compteur n'est pas inférieur à 0 %.

L’erreur vient du fait que la surcharge du variateur de fréquence est supérieure à 100 % pendant une durée trop longue.

#### Dépannage

- Comparer le courant de sortie indiqué sur le LCP avec le courant nominal du variateur de fréquence.

- Comparer le courant de sortie indiqué sur le LCP avec le courant du moteur mesuré.

<span id="page-140"></span>

- Afficher la charge thermique du variateur de fréquence sur le LCP et contrôler la valeur. Si la valeur dépasse le courant nominal continu du variateur de fréquence, le compteur augmente. Si la valeur est inférieure au courant continu nominal du variateur de fréquence, le compteur diminue.

#### AVERTISSEMENT/ALARME 10, Température surcharge moteur

La protection thermique électronique (ETR) signale que le moteur est trop chaud. Choisir au paramétre 1-90 Protect. thermique mot. si le variateur de fréquence doit émettre un avertissement ou une alarme lorsque le compteur a atteint 100 %. La panne survient lors d'une surcharge de moteur à plus de 100 % pendant trop longtemps.

#### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que le courant du moteur réglé dans le paramétre 1-24 Courant moteur est correct.

- Veiller à ce que les données du moteur dans les paramètres 1-20 à 1-25 soient correctement réglées.

- L'exécution d'une AMA au paramétre 1-29 Adaptation auto. au moteur (AMA) adapte plus précisément le variateur de fréquence au moteur et réduit la charge thermique.

**AVERTISSEMENT/ALARME 11, Surchauffe therm. mot.** Vérifier si la thermistance n'est pas déconnectée. Choisir au paramétre 1-90 Protect. thermique mot. si le variateur de fréquence doit émettre un avertissement ou une alarme.

#### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- En cas d'utilisation de la borne 53 ou 54, vérifier que la thermistance est correctement connectée entre la borne 53 ou 54 (entrée de tension analogique) et la borne 50 (alimentation +10 V). Vérifier aussi que le commutateur de la borne 53 ou 54 est réglé sur tension. Vérifier que le paramétre 1-93 Thermistor Source sélectionne la borne 53 ou 54.

- En cas d'utilisation des bornes 18, 19, 32 ou 33 (entrées digitales), vérifier que la thermistance est correctement connectée entre la borne d'entrée digitale utilisée (seulement PNP entrée digitale) et la borne 50. Sélectionner la borne à utiliser au paramétre 1-93 Thermistor Source.

#### AVERTISSEMENT/ALARME 12, Limite de couple

Le couple a dépassé la valeur du paramétre 4-16 Mode moteur limite couple ou du paramétre 4-17 Mode générateur limite couple. Le Paramétre 14-25 Délais Al./C.limit ? peut être utilisé pour modifier cela en passant d'une condition d'avertissement uniquement à un avertissement suivi d'une alarme.

#### Dépannage

- Si la limite du couple du moteur est dépassée pendant la rampe d'accélération, rallonger le temps de rampe d'accélération.

- Si la limite du couple générateur est dépassée pendant la rampe de décélération, rallonger le temps de rampe de décélération.

- Si la limite de couple est atteinte pendant le fonctionnement, augmenter la limite de couple. S'assurer que le système peut fonctionner de manière sûre à un couple plus élevé.

- Examiner l'application pour chercher d'éventuels appels de courant excessifs sur le moteur.

#### AVERTISSEMENT/ALARME 13, Surcourant

La limite de courant de pointe de l'onduleur (environ 200 % du courant nominal) est dépassée. L'avertissement dure environ 5 s, après quoi le variateur de fréquence s'arrête et émet une alarme. Cette panne peut résulter d'une charge dynamique ou d'une accélération rapide avec des charges à forte inertie.

#### Dépannage

- Couper l'alimentation et vérifier si l'arbre moteur peut tourner.

- Vérifier que la taille du moteur correspond au variateur de fréquence.

- Vérifier que les données du moteur sont correctes aux paramètres 1-20 à 1-25.

#### ALARME 14, Défaut terre (masse)

Présence d'un courant des phases de sortie à la masse, dans le câble entre le variateur de fréquence et le moteur ou dans le moteur lui-même.

#### Dépannage

- Mettre le variateur de fréquence hors tension et réparer le défaut de mise à la terre.

- Rechercher les défauts de mise à la terre dans le moteur en mesurant la résistance à la terre des fils du moteur et du moteur à l'aide d'un mégohmmètre.

#### ALARME 16, Court-circuit

Il y a un court-circuit dans le moteur ou le câblage du moteur.

- Mettre le variateur de fréquence hors tension et remédier au court-circuit.

<span id="page-141"></span>

**AVERTISSEMENT/ALARME 17, Dépas. tps mot de contrôle** Absence de communication avec le variateur de fréquence. L'avertissement est uniquement actif si le paramétre 8-04 Mot de ctrl.Fonct.dépas.tps N'est PAS réglé sur [0] Inactif.

Si le paramétre 8-04 Mot de ctrl.Fonct.dépas.tps a été positionné sur [5] Arrêt et alarme, un avertissement apparaît. Le variateur de fréquence décélère alors jusqu'à l'arrêt, en émettant une alarme. Le Paramétre 8-03 Ctrl.Action dépas.tps pourrait être augmenté.

#### ALARME 28, Test frein

La résistance de freinage n'est pas connectée ou ne marche pas.

#### Dépannage

- Vérifier si la résistance de freinage est raccordée ou si elle est trop grosse pour le variateur de fréquence.

#### ALARME 30, Phase U moteur absente

La phase U moteur entre le variateur de fréquence et le moteur est absente.

#### Dépannage

- Vérifier les connexions sur le câble de communication série.

- Augmenter le paramétre 8-03 Mot de ctrl.Action dépas.tps.

- Vérifier le fonctionnement de l'équipement de communication.

- Vérifier si l'installation est conforme aux exigences CEM.

#### ALARME 25, Court-circuit résistance de freinage

La résistance de freinage est contrôlée pendant le démarrage. En cas de court-circuit, la fonction de freinage est désactivée et l'alarme est émise. Le variateur de fréquence est arrêté.

#### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la connexion de la résistance de freinage.

#### AVERTISSEMENT/ALARME 26, Limite puissance résistance freinage

La puissance transmise à la résistance de freinage est calculée comme une valeur moyenne portant sur les 120 dernières secondes de fonctionnement. Le calcul s'appuie sur la tension de circuit intermédiaire et sur la valeur de la résistance de freinage définie au paramétre 2-11 Brake Resistor (ohm). L'avertissement est actif lorsque la puissance de freinage dégagée est supérieure à la valeur définie au paramétre 2-12 Brake Power Limit (kW). Le variateur de fréquence disjoncte si l'avertissement dure 1200 s.

#### Dépannage

- Réduire l'énergie de freinage en diminuant la vitesse ou en allongeant le temps de rampe.

#### ALARME 27, Court-circuit IGBT frein/hacheur de frein

Le transistor de freinage est contrôlé pendant le démarrage. En cas de court-circuit, la fonction de freinage est désactivé et une alarme est émise. Le variateur de fréquence est arrêté.

#### Dépannage

- Mettre le variateur de fréquence hors tension et retirer la résistance de freinage.

#### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la phase U moteur.

#### ALARME 31, Phase V moteur absente

La phase V moteur entre le variateur de fréquence et le moteur est absente.

#### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la phase V moteur.

#### ALARME 32, Phase W moteur absente

La phase W moteur entre le variateur de fréquence et le moteur est absente.

#### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la phase W moteur.

#### AVERTISSEMENT/ALARME 34, Défaut communication bus

Le bus de terrain sur la carte d'option de communication ne fonctionne pas.

#### ALARME 35, Erreur option

Une alarme d'option est reçue. L'alarme est spécifique à l'option. La cause la plus vraisemblable de l'alarme est un défaut de démarrage ou de communication.

#### AVERTISSEMENT/ALARME 36, Défaut secteur

Cet avertissement/alarme n'est actif que si la tension d'alimentation du variateur est perdue et si le paramétre 14-10 Panne secteur n'est pas réglé sur [0] Pas de fonction.

#### Dépannage

- Vérifier les fusibles vers le variateur de fréquence et l'alimentation électrique vers l'unité.

#### ALARME 38, Erreur interne

Lorsqu'une erreur interne se produit, un numéro de code s'affiche.

#### Dépannage

Consulter le Tableau 6.4 pour connaître les causes et les solutions possibles aux différents défauts internes. Si le défaut persiste, contacter le fournisseur Danfoss ou le service technique pour obtenir de l'aide.

<span id="page-142"></span>

|**N° erreur**|**Cause**|**Solution**<br>i|**N° erreur**<br>**Cause**<br>**Solution**<br>|
|---|---|---|---|
|140–142|Erreur des données<br>EEPROM de la carte<br>de puissance|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|Autre<br>Autres erreurs<br>internes<br>Soumettre le variateur de<br>fréquence à un cycle de<br>puissance. Si l'alarme apparaît à<br>nouveau, contacter un|
||Le microprogramme||fournisseur Danfoss.|
|176|du variateur de<br>fréquence ne<br>correspond pas au<br>variateur de<br>fréquence.|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|**Tableau 6.4 Liste des erreurs internes**<br>**AVERTISSEMENT 40, Surcharge borne sortie digitale 27**<br>Vérifier la charge connectée à la borne 27 ou supprimer le|
|256|Erreur de somme de<br>contrôle mémoire<br>Flash ROM|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|raccordement en court-circuit. Vérifier les<br>paramétre 5-00 Mode E/S digitaletparamétre 5-01 Mode<br>born.27.<br>**ALARME 46, Alim. carte puissance**|
|2304|Incompatibilité du<br>microprogramme<br>entre la carte de<br>commande et la<br>carte de puissance.|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|L'alimentation de la commande de gâchette sur la carte de<br>puissance est hors plage. Elle est générée par l'alimen-<br>tation du mode de commutation (SMPS) de la carte de<br>puissance.<br>**Dépannage**|
|2560|Erreur de communi-<br>cation entre la carte<br>de commande et la<br>carte de puissance.|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version. Si l'alarme persiste,<br>vérifier la connexion entre la<br>carte de commande et la carte<br>de puissance.|**•**<br>Rechercher une éventuelle carte de puissance<br>défectueuse.<br>**AVERTISSEMENT 47, Alim. 24 V bas**<br>La tension 24 V CC est mesurée sur la carte de commande.<br>Cette alarme survient lorsque la tension détectée à la<br>borne 12 est inférieure à 18 V.|
|3840|Erreur de la version<br>flash série|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|**Dépannage**<br>**•**<br>Rechercher une éventuelle carte de commande<br>défectueuse.<br>**AVERTISSEMENT 49 Vitesse limite**|
|4608|Erreur de puissance<br>du variateur de<br>fréquence|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version. Si l'alarme apparaît à<br>nouveau, contacter un<br>fournisseur Danfoss.|**,**<br>Si la vitesse est inférieure à la limite spécifiée au<br>paramétre 1-87 Arrêt vit. basse [Hz](sauf lors du démarrage<br>ou de l'arrêt) pendant plus de 2 s, le variateur de<br>fréquence se déclenche avec cette alarme.<br>**ALARME 50, AMA échouée**<br>|
|||La version matérielle de<br>l'option ou la variante du bus|Une erreur s'est produite. Contacter un fournisseur Danfoss<br>ou le service technique Danfoss.|
|5632|Erreur de la version<br>matérielle en option|<br>de terrain n'est pas compatible<br>avec le logiciel du variateur de<br>fréquence.|**ALARME 51, AMA U et Inom**<br>Les réglages de la tension, du courant et de la puissance<br>du moteur sont erronés.|
|5888|Erreur de la version<br>logicielle en option|La version logicielle de l'option<br>ou la variante du bus de terrain<br>n'est pas compatible avec le<br>logiciel du variateur de<br>fréquence. Modifier le logiciel|**Dépannage**<br>**•**<br>Vérifier les réglages desparamètres 1-20 à 1-25.<br>**ALARME 52, AMA I nom. bas**<br>Le courant moteur est trop bas.|
|||du bus de terrain ou le logiciel|**Dépannage**|
|||du variateur de fréquence.|**•**<br>Vérifier le réglage duparamétre 1-24 Motor|
|6144|L'option n'est pas<br>prise en charge|Vérifier si le produit prend en<br>charge cette option.|Current.<br>**ALARME 53, AMA moteur trop gros**|
|6400|Erreur de<br>combinaison<br>d'options|Supprimer l'option.|<br>Le moteur est trop gros pour que l'AMA puisse fonctionner.<br>**ALARME 54, AMA moteur trop petit**<br>Le moteur utilisé est trop petit pour réaliser l'AMA.|

<span id="page-143"></span>

#### ALARME 55, AMA hors gamme

Les valeurs des paramètres du moteur sont hors de la plage admissible. L'AMA ne fonctionne pas.

#### ALARME 56, AMA interrompue par l'utilisateur

L'AMA est interrompue manuellement.

#### ALARME 57, AMA défaut interne

Essayer de relancer l'AMA. Des tentatives successives peuvent surchauffer le moteur.

#### ALARME 58, AMA défaut interne

Contacter un fournisseur Danfoss.

#### AVERTISSEMENT 59, Limite de courant

Le courant est supérieur à la valeur programmée au paramétre 4-18 Limite courant.

#### Dépannage

- Veiller à ce que les données du moteur dans les paramètres 1-20 à 1-25 soient correctement réglées.

- Augmenter éventuellement la limite de courant.

- **•** S'assurer que le système peut fonctionner de manière sûre à une limite supérieure.

#### AVERTISSEMENT 60, Verrouillage ext.

Un signal d'entrée digitale indique une condition de panne extérieure au variateur de fréquence. Un verrouillage externe a ordonné au variateur de fréquence de s'arrêter.

#### Dépannage

- Supprimer la condition de panne externe.

- Pour reprendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage ext.

- Réinitialiser le variateur de fréquence.

#### AVERTISSEMENT/ALARME 61, Erreur du signal de retour

Erreur entre la vitesse calculée et la mesure de vitesse provenant du dispositif de retour.

#### Dépannage

- Vérifier les réglages Avertissement/Alarme/ Désactivé au paramétre 4-30 Fonction perte signal de retour moteur.

- L'erreur acceptable est définie au paramétre 4-31 Erreur vitesse signal de retour moteur.

- Le temps de perte du signal de retour acceptable est défini au paramétre 4-32 Fonction tempo. signal de retour moteur.

#### ALARME 63, Frein mécanique bas

Le courant moteur effectif n'a pas dépassé le courant d'activation du frein au cours de la temporisation du démarrage.

#### AVERTISSEMENT/ALARME 65, Surtempérature carte de commande

La température de déclenchement de la carte de commande a dépassé la limite supérieure.

#### Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Vérifier le fonctionnement du ventilateur.

- Vérifier la carte de commande.

#### ALARME 67, La configuration du module d'option a

#### changé

Une ou plusieurs options ont été ajoutées ou supprimées depuis la dernière mise hors tension. Vérifier que le changement de configuration est intentionnel et réinitialiser l'unité.

#### AVERTISSEMENT/ALARME 68, Safe Torque Off

La fonction Safe Torque Off (STO) est activée. Si la fonction STO est en mode de redémarrage manuel (par défaut), pour reprendre le fonctionnement normal, appliquer 24 V CC aux bornes 37 et 38, puis créer un signal de reset (via le bus de terrain, une E/S digitale ou la touche [Reset]/[Off/ Reset]). Si la fonction STO est en mode de redémarrage automatique, l'application de 24 V CC aux bornes 37 et 38 ramène automatiquement le variateur de fréquence en fonctionnement normal.

#### AVERTISSEMENT/ALARME 69, Température carte de puissance

La température de déclenchement de la carte de puissance a dépassé la limite supérieure.

#### Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Vérifier le fonctionnement du ventilateur.

- Examiner la carte de puissance.

#### ALARME 80, Variateur initialisé à val. défaut

Les réglages de paramètres sont initialisés aux réglages par défaut après une réinitialisation manuelle.

#### Dépannage

- Réinitialiser l'unité pour supprimer l'alarme.

#### AVERTISSEMENT 87, Freinage CC auto

Se produit sur le secteur IT lorsque le variateur de fréquence lâche le moteur et que la tension CC est supérieure à 830 V sur les unités 400 V ou à 425 V sur les unités 200 V. Le moteur consomme de l'énergie sur le circuit intermédiaire. Cette fonction peut être activée ou désactivée au paramétre 0-07 Auto DC Braking.

#### ALARME 88, Détection option

Une nouvelle configuration d'option a été détectée. Régler le paramétre 14-89 Option Detection sur [1] Enable Option Change, et effectuer un cycle de puissance du variateur de fréquence pour accepter la nouvelle configuration.

#### ALARME 95, Courroie cassée

Le couple est inférieur au niveau de couple défini pour une absence de charge indiquant une courroie cassée. Le Paramétre 22-60 Fonct.courroi.cassée est réglé pour émettre une alarme.

<span id="page-144"></span>

#### Dépannage

- Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

#### ALARME 99, Rotor verrouillé

Le rotor est bloqué. Il n'est activé que pour le contrôle de moteur PM.

#### Dépannage

- Vérifier si l'arbre du moteur est verrouillé.

- Vérifier si le courant de démarrage déclenche la limite de courant définie au paramétre 4-18 Current Limit.

- Vérifier si cela augmente la valeur du paramétre 30-23 Locked Rotor Detection Time [s].

#### ALARME 126, Moteur en rotation

Pendant le démarrage de l'AMA, le moteur tourne. Cela n'est valide que pour les moteurs PM.

#### Dépannage

- Vérifier si le moteur tourne avant de commencer l'AMA.

#### AVERTISSEMENT 127, Tension FCEM trop élevée

Cet avertissement s'applique uniquement aux moteurs PM. Lorsque la FCEM est supérieure à 90 % x Uinvmax (seuil de surtension) et ne revient pas à un niveau normal au bout de 5 s, cet avertissement apparaît. L'avertissement reste jusqu'à ce que la FCEM revienne à un niveau normal.

#### ALARME 188, STO function fault

L'alimentation 24 V CC est connectée à une seule des 2 bornes STO (37 et 38) ou une panne est détectée dans les canaux STO. S'assurer que les deux bornes sont connectées à l'alimentation 24 V CC et que l'écart entre les signaux aux 2 bornes est inférieur à 12 ms. Si la panne a toujours lieu, contacter le fournisseur local Danfoss.

<span id="page-145"></span>

|**Indice**|
|---|

### Indice

### A

|Abréviations.............................................................................................. 3|
|---|
|Adaptation automatique au moteur........................................ 5, 36|
|Afficheur numérique........................................................................... 14|
|Alarme verrouillée............................................................................. 132|
|AMA........................................................................................... 5, 138, 140|
|Arrêt............................................................................................................. 6|
|Auto on..................................................................................................... 21|
|Avertis. courant haut........................................................................... 54|
|Avertissement courant faible........................................................... 54|

### B

|Borne 42|
|---|
|Mode borne 42................................................................................. 68|
|Borne 53|
|Const.tps.fil.born.53........................................................................ 67|
|Ech.max.U/born.53.......................................................................... 67|
|Ech.min.U/born.53........................................................................... 67|
|Borne 54|
|Const.tps.fil.born.54........................................................................ 68|
|Ech.max.I/born.54............................................................................ 68|
|Ech.max.U/born.54.......................................................................... 68|
|Ech.min.I/born.54............................................................................. 68|
|Ech.min.U/born.54........................................................................... 68|
|Mode borne 54................................................................................. 68|
|Bornes|
|Borne de commande............................................................. 21, 135|
|Borne d'entrée................................................................................ 137|
|Bus de terrain....................................................................................... 133|
|Bus série................................................................................................. 132|

### C

|Carte de commande|
|---|
|Carte de commande..................................................................... 137|
|CEM......................................................................................................... 139|
|Charge thermique......................................................................... 38, 97|
|Commande|
|Borne de commande................................................... 21, 133, 135|
|Câble de commande......................................................................... 9|
|Commande locale................................................................................ 21|
|Communication série..................................................................... 5, 21|
|Compensation de la charge.............................................................. 34|
|Compensation du glissement............................................................ 6|
|Condition d'arrêt................................................................................ 132|
|Configuration de relais....................................................................... 62|
|Couple.................................................................................................... 138|
|Couple [%]............................................................................................... 97|
|Couple de courroie cassée.............................................................. 103|

|Couple de décrochage.......................................................................... 5|
|---|
|Courant de fuite.................................................................................... 13|
|Courant de sortie............................................................................... 137|
|Courant frein CC.................................................................................... 44|
|Courant nominal................................................................................ 138|
|Courant nominal du moteur............................................................... 4|
|Court-circuit......................................................................................... 138|
|Cycle de puissance................................................................................. 6|
|Cycle d'utilisation intermittent........................................................... 6|

### D

|Défaut phase........................................................................................ 137|
|---|
|Démarrage.............................................................................................. 22|
|Démarrage imprévu..................................................................... 12, 90|
|Déséquilibre tension......................................................................... 137|
|Détection de courroie cassée........................................................ 102|

### E

|Entrée impulsions................................................................................. 65|
|---|
|Entrées|
|Entrée analogique.................................................................... 5, 137|
|Entrée digitale.......................................................................... 56, 138|
|Mode E/S digital............................................................................... 56|
|ETR......................................................................................................... 5, 97|

### F

|Frein|
|---|
|Limite puissance résistance freinage..................................... 139|
|Puissance de freinage....................................................................... 5|
|Résistance de freinage...................................................................... 5|
|Fusible.................................................................................................... 139|

### G

|Gel sortie.................................................................................................... 4<br>H|
|---|
|Hand on.................................................................................................... 21|
|Haute tension......................................................................................... 12|
|Homologation et certification............................................................ 4|

### I

|Initialisation|
|---|
|Procédure............................................................................................ 22|
|Procédure manuelle........................................................................ 22<br>J|
|Jogging....................................................................................................... 4|
|Journal d'alarmes................................................................................. 20|

<span id="page-146"></span>

### L

|LCP.................................................................................................. 4, 6, 132|
|---|
|LED.......................................................................................................... 132|
|Liste des avertissements et alarmes............................................ 135|

### M

|Marche/arrêt............................................................................................. 9|
|---|
|Menu principal............................................................................... 18, 20|
|Menu rapide.................................................................................... 16, 20|
|Mode d'exploitation............................................................................ 26|
|Mode E/S digital.................................................................................... 56|
|Moteur<br>Courant................................................................................................ 24|
|Courant moteur................................................................ 20, 36, 140|
|Données....................................................................................... 23, 24|
|Données du moteur............................................................ 138, 141|
|Haute tension FCEM..................................................................... 142|
|Magnétisation moteur à vitesse nulle...................................... 38|
|en rotation....................................................................................... 142|
|Pôle du moteur................................................................................. 37|
|Principe Contrôle Moteur.............................................................. 34|
|Protection thermique du moteur................................................. 4|
|Puiss. moteur................................................................................... 140|
|Puissance moteur............................................................................. 20|
|Sens de vitesse du moteur............................................................ 52|
|Tension moteur................................................................................. 35|

### N

|Norme et conformité de la fonction STO....................................... 4|
|---|

### O

|Option communication................................................................... 139|
|---|

### P

|Réglage par défaut..................................................................... 22, 110|
|---|
|Répartition de la charge.............................................................. 12, 90|
|Reset......................................................................... 20, 21, 23, 137, 141|
|Résistance du rotor.............................................................................. 37|
|Résistance du stator............................................................................. 37|
|Retard démar.......................................................................................... 40|
|Roue libre................................................................................................... 4|

### S

|Secteur|
|---|
|Alimentation secteur......................................................................... 6|
|Tension................................................................................................. 20|
|Sécurité.................................................................................................... 13|
|Signal analogique.............................................................................. 137|
|Signal d'entrée.................................................................................... 141|
|SIL2............................................................................................................... 4|
|SILCL de SIL2............................................................................................. 4|
|Sortie analogique.................................................................................... 5|
|Structure du menu............................................................................... 21|
|Surchauffe............................................................................................. 138|
|Surtempérature.................................................................................. 138|

### T

|Temps de décharge............................................................................. 13|
|---|
|Temps frein CC....................................................................................... 44|
|Tension d'alimentation.................................................................... 139|
|Thermistance............................................................................................ 6|
|Touche de navigation........................................................... 15, 20, 21|
|Touche d'exploitation.................................................................. 15, 20|
|Touche Menu.................................................................................. 15, 20|
|Tps de veille min................................................................................. 102|

|Panne|
|---|

|Mémoire des défauts...................................................................... 20|
|---|
|Personnel qualifié................................................................................. 12|
|Programmation..................................................................... 20, 21, 137|
|Protection thermique............................................................................ 4|

### R

|Rattrapage.............................................................................................. 57|
|---|
|RCD............................................................................................................... 6|
|Réactance de fuite stator............................................................ 36, 37|
|Réactance principale.................................................................... 36, 37|
|Référence................................................................................................. 20|
|Référence d'impulsions......................................................................... 5|
|Référence du potentiomètre............................................................ 10|
|Référence locale.................................................................................... 26|
|Référence prédéfinie........................................................................... 47|

### V

|Vitesse freinage CC............................................................................... 44|
|---|
|Vitesse moteur nominale................................................................... 36|
|Vitesse moteur synchrone................................................................... 4|
|Vitesse nominale du moteur............................................................... 4|
|Vitesse veille [Hz]................................................................................ 102|
|VVC+............................................................................................................ 7|

### Z

|Zéro signal............................................................................................... 67|
|---|

<span id="page-147"></span>

<span id="page-148"></span>

![](_img/p0148-00.png){width=140px}

**Danfoss VLT Drives Danfoss VLT Drives Danfoss AG, VLT® Antriebstechnik** 1 bis Av. Jean d’Alembert, A. Gossetlaan 28, Parkstrasse 6 78990 Elancourt 1702 Groot-Bijgaarden CH-4402 Frenkendorf France Belgique Tél.: +41 61 906 11 11 Tél.: +33 (0) 1 30 62 50 00 Tél.: +32 (0) 2 525 0711 Telefax: +41 61 906 11 21 Fax.: +33 (0) 1 30 62 50 26 Fax.: +32 (0) 2 525 07 57 www.danfoss.ch e-mail: Variateurs.vlt@danfoss.fr e-mail: drives@danfoss.be www.drives.danfoss.fr www.danfoss.be/drives/fr

Danfoss décline toute responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures ou autres documentations écrites. Dans un souci constant d'amélioration, Danfoss se réserve le droit d'apporter sans préavis toutes modifications à ses produits, y compris ceux se trouvant déjà en commande, sous réserve, toutefois, que ces modifications n'affectent pas les caractéristiques déjà arrêtées en accord avec le client. Toutes les marques de fabrique de cette documentation sont la propriété des sociétés correspondantes. Danfoss et le logotype Danfoss sont des marques de fabrique de Danfoss A/S. Tous droits réservés.

Danfoss A/S Ulsnaes 1 DK-6300 Graasten [vlt-drives.danfoss.com](http://vlt-drives.danfoss.com)
