# 6 Comment contrôler le variateur de fréquence

## 6.1 Communication par PDO

Le profil DS 402 des variateurs de fréquence spécifie un certain nombre d'objets de communication (SDO), adaptés à l'échange de données entre un contrôleur de process (p. ex. un PLC) et des variateurs de fréquence. Certains SDO sont définis pour le transfert de données cycliques de sorte que les données de process (PCD) peuvent être transférées du contrôleur à l'esclave et vice versa. Les PDO sont utilisés pour des données cycliques, un sous-ensemble de SDO est défini par mappage PDO.

Les PDO 23 sont des objets de données de process purs pour des applications ne nécessitant pas d'accès aux paramètres cycliques. Le PLC envoie des données de contrôle de process et le variateur de fréquence répond ensuite en transmettant un PPO contenant des données d'état du process. Dans l'interface EtherCAT Danfoss, tous les PDO peuvent être sélectionnés librement. Les deux premiers mots de la zone de données de process (PCD 0 et PCD1) sont réglés sur une valeur par défaut en usine, mais peuvent être modifiés.

![](_img/p0015-07.png){width=299px}

*Illustration 6.1*

## 6.2 Données de process

Utiliser la partie des données de process du PDO pour contrôler et suivre le variateur de fréquence via EtherCAT.

### 6.2.1 Données de contrôle de process

Les données de process transmises du PLC au variateur de fréquence sont définies comme données de contrôle de process (PCD).

Sélectionner les signaux pour la transmission du maître au variateur de fréquence au par. 12-21 Proc./ Ecrit.config.données (demande du maître au variateur de fréquence). Sélectionner les signaux pour la transmission du variateur de fréquence au maître au par. (réponse : FC → maître).

![](_img/p0015-13.png){width=226px}

Tableau 6.1

L'option EtherCAT ne propose qu'un seul PDO : PDO 23. La taille du PDO 23 est souple, elle peut être ajustée de sorte à répondre à toutes les exigences (10 PCD max.). La sélection se fait dans la configuration du maître et est ensuite directement téléchargée sur le variateur de fréquence pendant la période de transition entre l'initialisation et le pré-fonctionnement. Aucun réglage manuel du type de PPO n'est requis dans le variateur de fréquence.

La sélection [1] Télégr. standard 1 équivaut à un PPO 23.

PCD 0 contient un mot de contrôle de 16 bits, où chaque bit contrôle une fonction spécifique du variateur de fréquence, voir le paragraphe 6.3 Profil mot contrôle. PCD 1 contient un point de consigne de vitesse de 16 bits exprimé en pourcentage. Voir le paragraphe 6.2.3 Utilisation des références .

Le contenu des PCD 2 à 9 est programmé aux par. 12-21 Proc./Ecrit.config.données et 12-22 Proc./ Lect.config.données.

### 6.2.2 Données d'état du process

Les données de process transmises depuis le variateur de fréquence contiennent des informations sur l'état actuel du variateur de fréquence.

<span id="page-16"></span>

![](_img/p0016-03.png){width=239px}

PCD 0 contient un mot d'état de 16 bits, où chaque bit contient des informations concernant un état possible du variateur de fréquence.

PCD 1 contient par défaut la valeur de la vitesse actuelle du variateur de fréquence sous forme de pourcentage (voir paragraphe 6.2.3  Utilisation des références ).

Le contenu des PCD 2 à 9 est programmé au par. 12-22 Proc./Lect.config.données.

![](_img/p0016-08.png){width=262px}

![](_img/p0016-09.png){width=70px}

**REMARQUE!**

Si le par. 3-00 Plage de réf. est réglé sur [0] Min - Max, une référence négative est gérée comme étant 0 %.

### 6.2.3 Utilisation des références

L'utilisation des références dans le FC 301/FC 302 est un mécanisme sophistiqué additionnant les références provenant de sources différentes.

Pour plus d'informations sur l'utilisation des références, se reporter au Manuel de configuration du FC 301/FC 302, MG33BXYY.

![](_img/p0016-15.png){width=307px}

Illustration 6.2

Les paramètres de limite de vitesse (4-11 Vit. mot., limite infér. [tr/min] à 4-14 Vitesse moteur limite haute [Hz]) limitent la fréquence de sortie réelle du variateur de fréquence.

Le par. 4-19 Frq.sort.lim.hte définit la vitesse limite finale.

La référence et la MAV ont le format repris dans le Tableau 6.3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>MRV/MAV</td><td>Entier au format hexa</td><td>Entier au format décimal</td></tr>
<tr><td>100%</td><td>4000</td><td>16,384</td></tr>
<tr><td>75%</td><td>3000</td><td>12,288</td></tr>
<tr><td>50%</td><td>2000</td><td>8,192</td></tr>
<tr><td>25%</td><td>1000</td><td>4,096</td></tr>
<tr><td>0%</td><td>0</td><td>0</td></tr>
<tr><td>-25%</td><td>F000</td><td>-4,096</td></tr>
<tr><td>-50%</td><td>E000</td><td>-8,192</td></tr>
<tr><td>-75%</td><td>D000</td><td>-12,288</td></tr>
<tr><td>-100%</td><td>C000</td><td>-16,384</td></tr>
</table>
</div>

Tableau 6.3 Formats de la référence et de la MAV

La référence ou le point de consigne de vitesse (MRV), envoyé via EtherCAT, est toujours transmis au variateur de fréquence en pourcentage, sous forme d'entiers au format hexadécimal (0-4000 hex).

Le réglage du par. 3-00 Plage de réf. détermine la mise à l'échelle de la référence et de la MAV :

**REMARQUE!**

Les nombres négatifs sont formés sous forme de complément de deux.

**REMARQUE!**

Le type de données pour les MRV et MAV est une valeur standardisée à 16 bits qui peut exprimer une plage comprise entre -200 % et +200 % (8001 à 7FFF).

- 1-00 Mode Config. réglé sur [0] Boucle ouverte vitesse.

- 3-00 Plage de réf. réglé sur [0] Min-Max.

- 3-02 Référence minimale réglé sur 100 tr/min.

3-03 Réf. max. réglé sur 3000 tr/min.

<span id="page-17"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="2">MRV/MAV</td><td>Vitesse effective</td></tr>
<tr><td>0%</td><td>0 hex</td><td>100 tr/min</td></tr>
<tr><td>25%</td><td>1000 hex</td><td>825 tr/min</td></tr>
<tr><td>50%</td><td>2000 hex</td><td>1550 tr/min</td></tr>
<tr><td>75%</td><td>3000 hex</td><td>2275 tr/min</td></tr>
<tr><td>100%</td><td>4000 hex</td><td>3000 tr/min</td></tr>
</table>
</div>

Tableau 6.4

### 6.2.4 Fonctionnement du contrôle de process

Au cours du fonctionnement du contrôle de process, le par. 1-00 Mode Config. est réglé sur [3] Process. La plage de référence du par. 3-00 Plage de réf. est toujours [0] Min - Max.

- MRV représente le point de consigne du process.

- MAV exprime le signal de retour effectif du process (plage +/-200 %).

### 6.2.5 Influence des bornes d'entrée digitales sur le mode de contrôle du FC

L'influence des bornes d'entrées digitales sur le contrôle du variateur de fréquence peut être programmée aux par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut.

**REMARQUE!**

Noter que le par. 8-01 Type contrôle annule les réglages des par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut et l'Arrêt roue libre (sécurisé) à la borne 37 annule n'importe quel paramètre.

Chaque signal d'entrée digitale peut être programmé avec un ET ou un OU logique, ou n'avoir pas de rapport au bit correspondant dans le mot de contrôle. De cette manière, une commande de contrôle spécifique, p. ex. arrêt/roue libre, peut être instaurée par le bus de terrain seul, par le bus de terrain ET l'entrée digitale ou le bus de terrain OU la borne d'entrée digitale.

#ATTENTION

Pour contrôler le variateur de fréquence via EtherCAT, le par. 8-50 Sélect.roue libre doit être mis sur [1] Bus ou sur [2] Digital et bus. Régler ensuite le par. 8-01 Type contrôle sur [0] Digital. et mot ctrl. ou [2] Mot contr. seulement.

## 6.3 Profil mot contrôle

Le variateur de fréquence peut être contrôlé selon le profil DS402 ou le profil FC Danfoss. Sélectionner le profil souhaité du mot de contrôle au par. 8-10 Profil mot contrôle. Le choix du profil a seulement un effet sur le contrôle et sur le mot d'état.

Les sections 6.4 Profil de contrôle DS 402 et 6.5 Profil de contrôle FC Danfoss fournissent une description détaillée des données de commande et d'état.

- 6.4 Profil de contrôle DS 402

- 6.4.1 Mot de contrôle selon le profil DSP 402 (par. 8-10 = profil DSP 402)

![](_img/p0017-22.png){width=51px}

![](_img/p0017-23.png){width=262px}

Bit no.: 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 0

Illustration 6.4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit</td><td>Valeur de bit = 0</td><td>Valeur de bit = 1</td></tr>
<tr><td>00</td><td>Mise sous tension</td><td>Mise hors tension</td></tr>
<tr><td>01</td><td>Tension inactive</td><td>Tension active</td></tr>
<tr><td>02</td><td>Arrêt rapide</td><td>Marche</td></tr>
<tr><td>03</td><td>Exploitation inactive</td><td>Exploitation active</td></tr>
<tr><td>04</td><td>Rampe inactive</td><td>Rampe active</td></tr>
<tr><td>05</td><td>Gel</td><td>Marche active</td></tr>
<tr><td>06</td><td>Arrêt rampe</td><td>Démarrage</td></tr>
<tr><td>07</td><td>Pas de fonction</td><td>Reset</td></tr>
<tr><td>08</td><td colspan="2">Réservé</td></tr>
<tr><td>09</td><td colspan="2">Réservé</td></tr>
<tr><td>10</td><td colspan="2">Réservé</td></tr>
<tr><td>11</td><td>Jog 1 OFF</td><td>Jog 1 ON</td></tr>
<tr><td>12</td><td colspan="2">Réservé</td></tr>
<tr><td>13</td><td colspan="2">Sélection de process (LSB)</td></tr>
<tr><td>14</td><td colspan="2">Sélection de process (MSB)</td></tr>
<tr><td>15</td><td>Sens avant</td><td>Inversion</td></tr>
</table>
</div>

Tableau 6.5

Signification des bits de contrôle

Des informations plus détaillées et des exemples d'options de rapports logiques sont fournies au chapitre 10 Dépannage.
Bit 00, Mise hors tension/sous tensionBit 00, Mise hors tension/sous tension Bit 00 = "0" : exécute la transition 2, 6 ou 8. Bit 00 = "1" : exécute la transition 3.

<span id="page-18"></span>

Bit 01, Tension inactive/active

Bit 01 = "0" : exécute la transition 9, 10 ou 12. Bit 01 = "1" : active la tension.
Bit 02, Arrêt rapide/marche

Bit 02= "0" : exécute la transition 7, 10 ou 11. Bit 02 = "1" : arrêt rapide désactivé.
Bit 03, Exploitation inactive/activeBit 03= "0" : exécute la transition 5. Bit 03 = "1" : active l'exploitation.
Bit 04, Arrêt rapide/rampeBit 04= "0" : exécute la transition 7 ou 11, arrêt rapide. Bit 04 = "1" : active la rampe.
Bit 05, Gel fréquence de sortie/marche activeBit 05 = "0" : la fréquence de sortie actuelle est maintenue même si la référence est modifiée.

Bit 05 = "1" : le variateur de fréquence peut à nouveau réguler pour permettre de suivre la référence actuelle.
Bit 06, Arrêt/marche rampe

Bit 06= "0" : le variateur de fréquence fait décélérer le moteur jusqu'à l'arrêt.

Bit 01 = "1" : donne un ordre de démarrage au variateur de fréquence.

######Bit 07, Pas de fonction/reset

Réinitialisation après déclenchement. Bit 07 = "0" : pas de réinitialisation. Bit 07 = "1" : un arrêt est réinitialisé.

######Bit 08, 09 et 10

Réservés pour DSP 402.
Bit 11, Jog 1 OFF/ON

Activation de la vitesse préprogrammée dans le par. 8-90 Vitesse Bus Jog 1 JOG 1 n'est possible que si bit 04 = "0" et bits 00-03 = "1".

######Bit 12
Bit 15, Sens avant/inversionBit 15 = "0" : pas d'inversion. Bit 15 = "1" : inversion.

**REMARQUE!**

Dans le réglage d'usine, l'inversion est réglée sur Entrée dig. au par. 8-54 Sélect.Invers..

### 6.4.2 Mot d'état selon le profil DS 402

![](_img/p0018-25.png){width=317px}

*Illustration 6.5*

![](_img/p0018-26.png){width=311px}

Tableau 6.7

Explication des bits d'état

Réservé à Danfoss.

######Bits 13/14, Sélection de process

Les bits 13 et 14 sont utilisés pour choisir entre les quatre process selon le Tableau 6.6 :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process</td><td>Bit 14</td><td>Bit 13</td></tr>
<tr><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>4</td></tr>
</table>
</div>

Bit 00, Pas prêt/prêt à la mise sous tensionBit 00 = "0" : état inférieur à Prêt à la mise sous tension. Bit 00 = "1" : état au moins égal à Prêt à la mise sous tension.
Bit 01, Mise hors tension/sous tensionBit 00 = "0" : état inférieur à Mis sous tension. Bit 00 = "1" : état au moins égal à Mis sous tension.

Tableau 6.6 Tableau de sélection de process

<span id="page-19"></span>

Bit 02, Exploitation désactivée/activée

Bit 00 = "0" : état inférieur à Exploitation activée. Bit 00 = "1" : état au moins égal à Exploitation activée.
Bit 03, Pas de défaut/déclenchement

Bit 03 = "0" : le variateur de fréquence n'est pas en condition de panne. Bit 03 = "1" : le variateur de fréquence s'est arrêté et doit être réinitialisé pour fonctionner à nouveau.
Bit 04, Tension désactivée/activée

Bit 04 = "0" : bit 01 du mot de contrôle = "1". Bit 04 = "1" : bit 01 du mot de contrôle = "0".
Bit 05, Arrêt rapide/marche

Bit 05 = "0" : bit 02 du mot de contrôle = "1". Bit 05 = "1" : bit 02 du mot de contrôle = "0".

######Bit 14, En fonction/Non lancé

Bit 14 = "0" : le moteur n'est pas en marche. Bit 14 = "1" : le variateur de fréquence a un signal de départ valide ou la fréquence de sortie est supérieure à 0 Hz.

Bit 15, réservé à Danfoss.

|8-10  Profil de contrôle|||
|---|---|---|
|Option:||Fonction:|
|[0]*|Profil FC||
|[7]|CANopen DSP 402||

Profil FC est le profil de contrôle par défaut du variateur de fréquence tandis que CANopen DSP 402 est le profil de contrôle normalisé CiA équipant la machine d'état DSP 402.
Bit 06, Démarrage actif/inactif

Bit 06 = "0" : l'état est différent de Mise sous tension inactive. Bit 06 = "1" : état = Mise sous tension active.
Bit 07, Absence d'avertissement/avertissementBit 07 = "0" : aucune situation d'avertissement. Bit 07 = "1" : apparition d'un avertissement.

Bit 08, réservé à Danfoss :
Bit 09, Distance désactivée/activée

Bit 09 = "0" : le variateur de fréquence a été arrêté au moyen de la touche Stop du LCP ou [Local] a été sélectionné au par. 3-13 Type référence. Bit 09 = "1" : il est possible de commander le variateur de fréquence par le port série.
Bit 10, Point de consigne non atteint/atteintBit 10 = "0" : la vitesse réelle du moteur est différente de la référence de vitesse réglée. Cela peut survenir au moment des accélérations et décélérations de rampe et en cas d'arrêt/marche. Bit 10 = "1" : la vitesse réelle du moteur est égale à la référence de vitesse réglée.
Bit 11, Vitesse limite inactive/active

Bit 11 = "0" : la fréquence de sortie est en dehors de la plage définie aux par. 4-11/4-12 Vit. mot., limite infér. [tr/ min]/[Hz] ou aux par. 4-13/4-14 Vit. mot., limite supér. [tr/ min]/[Hz].

Bit 11 = "1" : la fréquence de sortie est à l'intérieur des limites mentionnées.
Bit 12, réservé pour DSP 402
Bit 13, réservé pour DSP 402

<span id="page-20"></span>

![](_img/p0020-03.png){width=623px}

Illustration 6.6 Machine d'état DSP 402

<span id="page-21"></span>

### 6.4.3 Transitions d'état DSP 402

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Transition</td><td>État</td><td>Mot de contrôle</td><td>Mot d'état</td><td>Action</td></tr>
<tr><td>-</td><td>Condition de démarrage</td><td>0000</td><td>0000</td><td>-</td></tr>
<tr><td>0</td><td>Démarrage ⇒ Pas prêt à la mise sous tension</td><td>0000</td><td>0200</td><td>-</td></tr>
<tr><td>1</td><td>Mise sous tension désactivée ⇒ Mise sous tension désactivée</td><td>0000, 0001</td><td>0240</td><td>-</td></tr>
<tr><td>2</td><td>Pas prêt à la mise sous tension ⇒ Mis sous tension</td><td>0006</td><td>0231</td><td>-</td></tr>
<tr><td>3</td><td>Prêt à la mise sous tension ⇒ Mis sous tension</td><td>0007</td><td>0233</td><td>-</td></tr>
<tr><td>4</td><td>Mis sous tension ⇒ Prêt à la mise sous tension</td><td>000F</td><td>0237</td><td>-</td></tr>
<tr><td>5</td><td>Exploitation activée ⇒ Mis sous tension</td><td>0007</td><td>0233</td><td>Le moteur décélère jusqu'à 0 tr/min grâce au paramètre de rampe de décélération programmé.</td></tr>
<tr><td>6</td><td>Mis sous tension ⇒ Prêt à la mise sous tension</td><td>0006</td><td>0231</td><td>-</td></tr>
<tr><td>7</td><td>Prêt à la mise sous tension ⇒ Mise sous tension inactive</td><td>0001, 0000</td><td>0240</td><td>-</td></tr>
<tr><td>8</td><td>Exploitation active ⇒ Prêt à la mise sous tension</td><td>0006</td><td>0231</td><td>Si le moteur n'est pas freiné et que la partie puissance est immédiatement éteinte, le moteur peut tourner librement.</td></tr>
<tr><td>9</td><td>Exploitation active ⇒ Mise sous tension inactive</td><td>0001, 0000</td><td>0240</td><td>Si le moteur n'est pas freiné et que la partie puissance est immédiatement éteinte, le moteur peut tourner librement.</td></tr>
<tr><td>10</td><td>Mis sous tension ⇒ Mise sous tension inactive</td><td>0001, 0000</td><td>0240</td><td>Si le moteur n'est pas freiné et que la partie puissance est immédiatement éteinte, le moteur peut tourner librement.</td></tr>
<tr><td>11</td><td>Exploitation activée ⇒ Arrêt rapide activé</td><td>0002</td><td>0207</td><td>Le moteur décélère jusqu'à 0 tr/min grâce au paramètre d'arrêt rapide programmé.</td></tr>
<tr><td>11</td><td>Exploitation activée ⇒ Arrêt rapide activé</td><td>0003</td><td>0217</td><td>Le moteur décélère jusqu'à 0 tr/min grâce au paramètre d'arrêt rapide programmé.</td></tr>
<tr><td>12</td><td>Arrêt rapide activé ⇒ Mise sous tension désactivée</td><td>0001, 0000</td><td>0240</td><td>Si le moteur n'est pas freiné et que la partie puissance est immédiatement éteinte, le moteur peut tourner librement.</td></tr>
<tr><td>13</td><td>Tous les états ⇒ Réaction à la panne activée</td><td>xxxx</td><td>023F</td><td>-</td></tr>
<tr><td>14</td><td>Réaction à la panne activée ⇒ Panne</td><td>xxxx</td><td>023F</td><td>-</td></tr>
<tr><td>15</td><td>Panne ⇒ Mise sous tension désactivée</td><td>0000</td><td>0240</td><td>-</td></tr>
<tr><td>16</td><td>Arrête rapide activé ⇒ Exploitation active (non pris en charge)</td><td>-</td><td>-</td><td>-</td></tr>
</table>
</div>

<span id="page-22"></span>

## 6.5 Profil de contrôle FC Danfoss

### 6.5.1 Mot de contrôle conforme au Profil FC (CTW)

Pour sélectionner le protocole FC Danfoss dans le mot de contrôle, le par. 8-10 Profil mot contrôle doit être réglé sur le protocole FC Danfoss [0]. Le mot de contrôle est utilisé pour envoyer des ordres d'un maître (PLC ou PC) à un esclave (variateur de fréquence).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit</td><td>Valeur de bit = 0</td><td>Valeur de bit = 1</td></tr>
<tr><td>00</td><td>Valeur de référence</td><td>Sélection externe lsb</td></tr>
<tr><td>01</td><td>Valeur de référence</td><td>Sélection externe msb</td></tr>
<tr><td>02</td><td>Freinage par injection de courant continu</td><td>Rampe</td></tr>
<tr><td>03</td><td>Roue libre</td><td>Pas de roue libre</td></tr>
<tr><td>04</td><td>Arrêt rapide</td><td>Rampe</td></tr>
<tr><td>05</td><td>Maintien fréquence de sortie</td><td>Utiliser rampe</td></tr>
<tr><td>06</td><td>Arrêt rampe</td><td>Démarrage</td></tr>
<tr><td>07</td><td>Pas de fonction</td><td>Reset</td></tr>
<tr><td>08</td><td>Pas de fonction</td><td>Jogging</td></tr>
<tr><td>09</td><td>Rampe 1</td><td>Rampe 2</td></tr>
<tr><td>10</td><td>Données non valides</td><td>Données valides</td></tr>
<tr><td>11</td><td>Pas de fonction</td><td>Relais 01 actif</td></tr>
<tr><td>12</td><td>Pas de fonction</td><td>Relais 04 actif</td></tr>
<tr><td>13</td><td>Configuration des paramètres</td><td>Sélection lsb</td></tr>
<tr><td>14</td><td>Configuration des paramètres</td><td>Sélection msb</td></tr>
<tr><td>15</td><td>Pas de fonction</td><td>Inversion</td></tr>
</table>
</div>

Bit 02, Freinage par injection de CC

Bit 02 = "0" entraîne le freinage CC et l'arrêt. Le courant de freinage et la durée sont définis aux par. 2-01 Courant frein CC et 2-02 Temps frein CC. Bit 02 = "1" mène à la rampe.
Bit 03, Roue libre

Bit 03 = "0" met immédiatement le moteur du variateur de fréquence en roue libre jusqu'à ce qu'il s'arrête. Bit 03 = "1" signifie que le variateur de fréquence peut lancer le moteur si les autres conditions de démarrage sont remplies.

**REMARQUE!**

Le par. 8-50 Sélect.roue libre permet de sélectionner comment établir la liaison entre le bit 03 et la fonction correspondante d'une entrée digitale.
Bit 04, Arrêt rapide

Bit 04 = "0" entraîne l'arrêt rapide, la décélération du moteur jusqu'à l'arrêt via le par.3-81 Temps rampe arrêt rapide .

Bit 04 = "1" : le variateur de fréquence fait décélérer le moteur jusqu'à l'arrêt via le par. 3-81 Temps rampe arrêt rapide.
Bit 05, Maintien fréquence de sortieBit 05 = "0" : la fréquence actuelle de sortie (en Hz) est gelée. Il est possible de modifier la fréquence de sortie gelée uniquement à l'aide des entrées digitales (5-10 E.digit.born.18 et 5-15 E.digit.born.33) programmées sur Accélération et Décélération. Bit 05 = "1" : utiliser la rampe.

Tableau 6.9

**REMARQUE!**

Signification des bits de contrôle
Bits 00/01 Valeur de référence

Utiliser les bits 00 et 01 pour choisir entre les quatre valeurs de référence préprogrammées au par. 3-10 Réf.prédéfinie selon le Tableau 6.10 :

Si Gel sortie est actif, arrêter le variateur de fréquence avec

- Bit 03, Arrêt en roue libre

- Bit 02, Freinage par injection de CC

- Entrée digitale (5-10 E.digit.born.18 à 5-15 E.digit.born.33) programmée sur Freinage CC, Arrêt roue libre ou Reset et Arrêt roue libre.

**REMARQUE!**

Faire une sélection au par. 8-56 Sélect. réf. par défaut afin d'établir la liaison entre les bits 00/01 et la fonction correspondante des entrées digitales.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit 01</td><td>Bit 00</td><td>Valeur de réf. programmée</td><td>Paramètre</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>[0] 3-10 Réf.prédéfinie</td></tr>
<tr><td>0</td><td>1</td><td>2</td><td>[1] 3-10 Réf.prédéfinie</td></tr>
<tr><td>1</td><td>0</td><td>3</td><td>[2] 3-10 Réf.prédéfinie</td></tr>
<tr><td>1</td><td>1</td><td>4</td><td>[3] 3-10 Réf.prédéfinie</td></tr>
</table>
</div>

######Bit 06, Arrêt/marche rampe

Bit 06 = "0" signifie l'arrêt, la vitesse du moteur suivant la rampe de décélération jusqu'à l'arrêt via le paramètre de descente de rampe choisi.

Bit 06 = "1" signifie que le variateur de fréquence peut démarrer le moteur si les autres conditions de démarrage sont remplies.

<span id="page-23"></span>

**REMARQUE!**

Le par. 8-53 Sélect.dém. permet de sélectionner comment établir la liaison entre le bit 06 et la fonction correspondante d'une entrée digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process</td><td>Bit 14</td><td>Bit 13</td></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>1</td><td>0</td></tr>
<tr><td>4</td><td>1</td><td>1</td></tr>
</table>
</div>

######Bit 07, Reset

Bit 07 = "0" ne cause pas de réinitialisation. Bit 07 = "1" entraîne la réinitialisation après un arrêt. La réinitialisation est activée au début du signal, c'est-à-dire au changement du "0" logique en "1" logique.

######Bit 08, Jogging

Bit 08 = "0" : pas de fonction. Bit 08 = "1" : le par. 3-19 Fréq.Jog. [tr/min] détermine la fréquence de sortie.

Tableau 6.11

**REMARQUE!**

Faire une sélection au par. 8-55 Sélect.proc. afin d'établir la liaison entre les bits 13/14 et la fonction correspondante des entrées digitales.

######Bit 15 Inverse

Bit 15 = "0" : pas d'inversion. Bit 15 = "1" : inversion.

######Bit 09, Choix de rampe 1/2

Bit 09 = "0" : la rampe 1 est active (3-40 Type rampe 1 à 3-47 Rapport rampe S 1 début décél.). Bit 09 = "1" : la rampe 2 (3-50 Type rampe 2 à 3-57 Rapport rampe S 2 début décél.) est active.

######Bit 10, Données non valides/valides

Indique au variateur de fréquence si le mot de contrôle doit être utilisé ou ignoré.

Bit 10 = "0" : le mot de contrôle est ignoré. Bit 10 = "1" : le mot de contrôle est utilisé. Cette fonction est pertinente du fait que le mot de contrôle est toujours contenu dans le message quel que soit le type de télégramme utilisé. L'on peut ainsi désactiver le mot de contrôle si l'on ne souhaite pas l'utiliser pour mettre des paramètres à jour ou les lire.

######Bit 11, Relais 01

Bit 11 = "0", le relais 01 n'est pas activé. Bit 11 = "1", le relais 01 est activé à condition d'avoir sélectionné Mot contrôle bit 11 au par. 5-40 Fonction relais.

######Bit 12, Relais 04

Bit 12 = "0", le relais 04 n'est pas activé. Bit 12 = "1", le relais 04 est activé à condition d'avoir sélectionné Mot contrôle bit 12 au par. 5-40 Fonction relais.

### 6.5.2 Mot d'état selon le profil FC (STW)

Le mot d'état est utilisé pour informer le maître (p. ex. un PC) de l'état de l'esclave (variateur de fréquence).

Se référer à pour un exemple de télégramme de mot d'état utilisant un PPO de type 3.

Explication des bits d'état
Bit 00, Commande non prête/prêteBit 00 = "0" signifie que le variateur de fréquence a disjoncté.

Bit 00 = "1" signifie que le variateur de fréquence est prêt à fonctionner mais que l'étage de puissance n'est pas forcément alimenté (en cas d'alimentation 24 V externe de la commande).
Bit 01, variateur prêtBit 00 = "1" signifie que le variateur de fréquence est prêt à fonctionner.

Bit 01 = "1", le variateur de fréquence est prêt à fonctionner, mais reçoit un ordre de roue libre active via les entrées digitales ou la communication série.

######Bit 02, Arrêt roue libre

######Bits 13/14, Sélection de process

Les bits 13 et 14 sont utilisés pour choisir entre les quatre process de menu selon le Tableau 6.11 :

Bit 02 = "0" signifie que le variateur de fréquence a démarré le moteur.

Bit 02 = "1" signifie que le variateur de fréquence peut démarrer le moteur en présence d'un ordre de démarrage.

Cette fonction n'est possible que lorsque Multi process est sélectionné au par. 0-10 Process actuel.

<span id="page-24"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit</td><td>Bit = 0</td><td>Bit = 1</td></tr>
<tr><td>00</td><td>Commande non prête</td><td>Commande prête</td></tr>
<tr><td>01</td><td>Variateur de fréquence non prêt</td><td>Variateur de fréquence prêt</td></tr>
<tr><td>02</td><td>Roue libre</td><td>Activé</td></tr>
<tr><td>03</td><td>Pas d'erreur</td><td>Alarme</td></tr>
<tr><td>04</td><td>Pas d'erreur</td><td>Erreur (pas de déclenchement)</td></tr>
<tr><td>05</td><td>Réservé</td><td>-</td></tr>
<tr><td>06</td><td>Pas d'erreur</td><td>Alarme verrouillée</td></tr>
<tr><td>07</td><td>Absence d'avertis-sement</td><td>Avertissement</td></tr>
<tr><td>08</td><td>Référence de vitesse</td><td>Vitesse = référence</td></tr>
<tr><td>09</td><td>Commande locale</td><td>Contrôle par bus</td></tr>
<tr><td>10</td><td>Hors limite fréquence</td><td>Limite de fréquence OK</td></tr>
<tr><td>11</td><td>Pas d'exploitation</td><td>Exploitation</td></tr>
<tr><td>12</td><td>Variateur de fréquence OK</td><td>Arrêté, démarrage automatique</td></tr>
<tr><td>13</td><td>Tension OK</td><td>Tension dépassée</td></tr>
<tr><td>14</td><td>Couple OK</td><td>Couple dépassé</td></tr>
<tr><td>15</td><td>Temporisation OK</td><td>Temporisation dépassée</td></tr>
</table>
</div>

Tableau 6.12

######Bit 03, Pas d'erreur/alarme

Bit 03 = "0" : le variateur de fréquence n'est pas en état de panne.

Bit 03 = "1" signifie que le variateur de fréquence s'est arrêté et qu'il a besoin d'un signal de réinitialisation afin de pouvoir rétablir le fonctionnement.
Bit 04, Pas d'erreur/erreur (pas de déclenchement)

Bit 04 = "0" : le variateur de fréquence n'est pas en état de panne.

Bit 04 = "1" signifie que le variateur de fréquence indique une erreur mais ne s'arrête pas.

######Bit 05, Inutilisé

Bit 08 = "1" signifie que la vitesse actuelle du moteur est égale à la référence de vitesse fixée.

######Bit 09, Commande locale/contrôle par bus

Bit 09 = "0" : [Stop/Reset] est activé sur l'unité de commande ou Commande locale est sélectionné au par. 3-13 Type référence. Il n'est pas possible de commander le variateur de fréquence via la communication série. Bit 09 = "1" : il est possible de commander le variateur de fréquence via le bus de terrain/la communication série.

######Bit 10, Hors limite fréquence

Bit 10 = "0" : la fréquence de sortie atteint la valeur du par. 4-11 Vit. mot., limite infér. [tr/min] ou 4-13 Vit. mot., limite supér. [tr/min].

Bit 10 = "1" : la fréquence de sortie est comprise dans les limites mentionnées.

######Bit 11, Pas d'exploitation/exploitation

Bit 11 = "0" : le moteur n'est pas en marche. Bit 11 = "1" : le variateur de fréquence a reçu un signal de démarrage ou la fréquence de sortie est supérieure à 0 Hz.

######Bit 12, Variateur de fréquence OK/arrêté, démarrage automatique

Bit 12 = "0" : le variateur de fréquence n'est pas soumis à une surtempérature temporaire.

Bit 12 = "1" signifie que le variateur de fréquence est arrêté à cause d'une surchauffe mais que l'unité n'a pas disjoncté et qu'elle continuera dès que la surchauffe aura disparu.

######Bit 13, Tension OK/limite dépassée

Bit 13 = "0" : absence d'avertissement de tension. Bit 13 = "1" signifie que la tension CC du circuit intermédiaire des variateurs de fréquence est trop faible ou trop élevée.

Le bit 05 du mot d'état n'est pas utilisé.

######Bit 14, Couple OK/limite dépassée

######Bit 06, Pas d'erreur/alarme verrouillée

Bit 06 = "0" : le variateur de fréquence n'est pas en état de panne.

Bit 06 = "1" : le variateur de fréquence a disjoncté et est verrouillé.
Bit 07, Absence d'avertissement/avertissementBit 07 = "0" : absence d'avertissements. Bit 07 = "1" : apparition d'un avertissement.

######Bit 08, Référence de vitesse/vitesse=référence

Bit 08 = "0" signifie que le moteur tourne mais que la vitesse actuelle est différente de la référence de vitesse réglée. Cela peut notamment être le cas au moment des accélérations et décélérations de rampe et en cas d'arrêt/ marche.

Bit 14 = "0" signifie que le courant du moteur est inférieur à la limite de couple choisie au par. 4-16 Mode moteur limite couple ou 4-17 Mode générateur limite couple. Bit 14 = "1" signifie que les limites de couple aux par. 4-16 Mode moteur limite couple et 4-17 Mode générateur limite couple ont été dépassées.

######Bit 15, Temporisation OK/limite dépassée

Bit 15 = "0" signifie que les temporisations de protection thermique du moteur et de protection thermique du VLT n'ont pas dépassé 100 %.

Bit 15 = "1" : l'une des temporisations a dépassé 100 %.

<span id="page-25"></span>
