# 7.9.2 Entrées/sorties digitales (indice de menu 9.4)

## 7.9.2.1 Réglage de l’entrée digitale (indice de menu 9.4.1)

### P 9.4.1.1 Mode E/S digitale

E/S digitale : Sélectionner [0] PNP pour agir sur les impulsions directionnelles positives. Le PNP est ramené à GND. Sélectionner [1] NPN pour agir sur les impulsions directionnelles négatives. Le NPN est réglé sur +24 V dans le variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [PNP]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>500</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>PNP</td><td>Action sur les impulsions directionnelles positives (0). Les systèmes PNP sont ramenés à la terre (GND).</td></tr>
<tr><td>1</td><td>NPN</td><td>Action sur les impulsions directionnelles négatives (1). Les systèmes NPN sont réglés sur +24 V (interne au variateur de fréquence).</td></tr>
</table>
</div>

### P 9.4.1.2 Entrée DIG T13

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>8 [Démarrage]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>510</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Pas de réaction aux signaux transmis à la borne.</td></tr>
<tr><td>1</td><td>Reset</td><td>Réinitialise le variateur de fréquence après une défaut/un arrêt. Certains défauts ne peuvent pas être réinitialisés.</td></tr>
<tr><td>2</td><td>Roue libre inversée</td><td>Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence laisse le moteur en mode libre. Logique 0 ⇒ arrêt en roue libre.</td></tr>
</table>
</div>

<span id="page-219"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Roue libre NF</td><td>Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur en fonctionnement libre, puis le variateur est réinitialisé. Logique 0 ⇒ arrêt en roue libre. Logique 1 à logique 0 ⇒ reset.</td></tr>
<tr><td>4</td><td>Arrêt rapide (contact NF)</td><td>Entrée inversée (NF). Génère un arrêt en fonction du temps de rampe d’arrêt rapide défini au P 5.7.7 Temps rampe arrêt rapide. Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement libre. Logique 0 ⇒ Arrêt rapide.</td></tr>
<tr><td>5</td><td>Frein-CC NF</td><td>Entrée inversée pour freinage par injection de courant continu (NF). Arrête le moteur par injection de courant CC durant un certain temps. Voir les paramètres P 5.7.4 Courant frein CC % à P 5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la valeur du P 5.7.3 Temps de freinage CC diffère de 0. Logique 0 ⇒ Freinage CC.</td></tr>
<tr><td>6</td><td>Arrêt NF</td><td>Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est réalisé en fonction du temps de rampe sélectionné (P 5.5.4.3 Temps de décél. rampe 1 et P 5.5.4.10 Temps de décél. rampe 2). <strong>Remarque :</strong> Lorsque le variateur atteint la limite de couple et qu’il a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même. Pour garantir que le variateur de fréquence s’arrête, configurer une sortie digitale sur [27] Limite couple &amp; arrêt et connecter cette sortie digitale à une entrée digitale configurée comme roue libre.</td></tr>
<tr><td>8</td><td>Démarrage</td><td>Sélectionner Démarrage pour un ordre de démarrage/d’arrêt. Logique 1 = démarrage, logique 0 = arrêt.</td></tr>
<tr><td>9</td><td>Impulsion démarrage</td><td>Le moteur démarre lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>10</td><td>Inversion</td><td>Changer le sens de rotation de l’arbre moteur. Sélectionner logique 1 pour inverser. Le signal d’inversion change seulement le sens de rotation. Il n’active pas la fonction au démarrage. Sélectionner les deux sens dans le P 5.8.1 Sens de rotation. La fonction n’est pas active en boucle fermée process.</td></tr>
<tr><td>11</td><td>Démarrage avec inversion</td><td>Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil. Aucun signal de démarrage n’est autorisé en même temps.</td></tr>
<tr><td>12</td><td>Marche sens horaire</td><td>Libère le mouvement antihoraire et autorise le sens horaire.</td></tr>
<tr><td>13</td><td>Marche sens antihoraire</td><td>Libère le mouvement horaire et autorise le sens antihoraire.</td></tr>
<tr><td>14</td><td>Jogging</td><td>À utiliser pour activer la vitesse de jogging. Voir P 5.9.2 Réf. jogging 1.</td></tr>
<tr><td>15</td><td>Réf. prédéfinie active</td><td>Passe de consigne externe à référence prédéfinie et inversement. Il est supposé que [1] Externe/prédéfinie a été sélectionné au P 5.5.3.5 Fonction référence. Logique 0 = référence externe active ; logique 1 = l’une des références prédéfinies est activée.</td></tr>
<tr><td>16</td><td>Réf. prédéfinie bit 0</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 64.</td></tr>
<tr><td>17</td><td>Réf. prédéfinie bit 1</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 64.</td></tr>
</table>
</div>

![](../../_img/p0219-02.png){width=720px}

<span id="page-220"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>18</td><td>Réf. prédéfinie bit 2</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 64.</td></tr>
<tr><td>19</td><td>Référence gelée</td><td>Geler la référence réelle qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En<br>cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2) dans la plage de P 5.5.3.3 Référence maximale.</td></tr>
<tr><td>20</td><td>Sortie gelée</td><td>Geler la fréquence du moteur réelle (Hz) qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2) dans la plage 0-P 4.2.2.4 Fréquence nominale.<br><strong>Remarque :</strong> Lorsque [20] Sortie gelée est actif, il n’est pas possible d’arrêter le variateur de fréquence en réglant le signal sur [8] Démarrage sur bas. Arrêter le variateur de fréquence via une borne programmée pour [2] Lâchage ou [3] Roue libre NF.</td></tr>
<tr><td>21</td><td>Accélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de décél. rampe 2.</td></tr>
<tr><td>22</td><td>Décélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de décél. rampe 2.</td></tr>
<tr><td>23</td><td>Sélect.proc.bit 0</td><td>Sélectionner [23] Sélect.proc.bit 0 pour choisir l’un des deux process. Régler le P 6.6.1 Process actif sur [9] Multi process.</td></tr>
<tr><td>25</td><td>Démarrage et roue libre</td><td>Sélectionner [25] Démarrage et roue libre pour un ordre de démarrage ou un arrêt en roue libre. Logique 1=démarrage, logique 0=arrêt en roue libre.</td></tr>
<tr><td>28</td><td>Rattrapage</td><td>Augmenter la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
<tr><td>29</td><td>Ralentis.</td><td>Réduire la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
</table>
</div>

![](../../_img/p0220-02.png){width=701px}

<span id="page-221"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>34</td><td>Bit rampe 0</td><td>Permet de sélectionner l’une des 2 rampes disponibles.</td></tr>
<tr><td>45</td><td>Démarrage par impulsion inversé</td><td>Le moteur démarre en sens inverse lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>51</td><td>Verrouillage externe</td><td>Cette fonction permet d’attribuer un défaut externe au variateur de fréquence. Ce défaut est traité comme un défaut généré en interne.</td></tr>
<tr><td>55</td><td>Augmenter pot. dig.</td><td>Signal d’augmentation transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>56</td><td>Diminuer pot. dig.</td><td>Signal de diminution transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>57</td><td>Effacer pot. dig.</td><td>Efface la référence du potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>60</td><td>Compteur A (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC A.</td></tr>
<tr><td>61</td><td>Compteur A (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC A.</td></tr>
<tr><td>62</td><td>Reset compteur A</td><td>Entrée servant à la réinitialisation du compteur A.</td></tr>
<tr><td>63</td><td>Compteur B (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC B.</td></tr>
<tr><td>64</td><td>Compteur B (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC B.</td></tr>
<tr><td>65</td><td>Reset compteur B</td><td>Entrée servant à la réinitialisation du compteur B.</td></tr>
<tr><td>101</td><td>Veille</td><td>L’application d’un signal place le variateur de fréquence en mode veille.</td></tr>
</table>
</div>

**Tableau 64: Bit de réf. prédéfinie**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit de réf. prédéfinie</strong></th><th><strong>2</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Réf. prédéfinie 0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>Réf. prédéfinie 1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>Réf. prédéfinie 2</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>Réf. prédéfinie 3</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>Réf. prédéfinie 4</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td>Réf. prédéfinie 5</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>Réf. prédéfinie 6</td><td>1</td><td>1</td><td>0</td></tr>
<tr><td>Réf. prédéfinie 7</td><td>1</td><td>1</td><td>1</td></tr>
</table>
</div>

**Tableau 65: Arrêt/rattrapage**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Arrêt</strong></th><th><strong>Rattrapage</strong></th></tr>
<tr><td>Vitesse stable</td><td>0</td><td>0</td></tr>
<tr><td>Valeur de réduction (en %)</td><td>1</td><td>0</td></tr>
</table>
</div>

<span id="page-222"></span>

**Tableau 65: Arrêt/rattrapage -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Arrêt</strong></th><th><strong>Rattrapage</strong></th></tr>
<tr><td>Valeur d’augmentation (en %)</td><td>0</td><td>1</td></tr>
<tr><td>Valeur de réduction (en %)</td><td>1</td><td>1</td></tr>
</table>
</div>

### P 9.4.1.3 Entrée DIG T14

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 [Inversion]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>511</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Pas de réaction aux signaux transmis à la borne.</td></tr>
<tr><td>1</td><td>Reset</td><td>Réinitialise le variateur de fréquence après une défaut/un arrêt. Certains défauts ne peuvent pas être réinitialisés.</td></tr>
<tr><td>2</td><td>Roue libre inversée</td><td>Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence laisse le moteur en mode libre. Logique 0 ⇒ arrêt en roue libre.</td></tr>
<tr><td>3</td><td>Roue libre NF</td><td>Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur en fonctionnement libre, puis le variateur est réinitialisé. Logique 0 ⇒ arrêt en roue libre. Logique 1 à logique 0 ⇒ reset.</td></tr>
<tr><td>4</td><td>Arrêt rapide (contact NF)</td><td>Entrée inversée (NF). Génère un arrêt en fonction du temps de rampe d’arrêt rapide défini au P 5.7.7 Temps rampe arrêt rapide. Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement libre. Logique 0 ⇒ Arrêt rapide.</td></tr>
<tr><td>5</td><td>Frein-CC NF</td><td>Entrée inversée pour freinage par injection de courant continu (NF). Arrête le moteur par injection de courant CC durant un certain temps. Voir les paramètres P 5.7.4 Courant frein CC à P 5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la valeur du P 5.7.3 Temps de freinage CC diffère de 0. Logique 0 ⇒ Freinage CC.</td></tr>
<tr><td>6</td><td>Arrêt NF</td><td>Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est réalisé en fonction du temps de rampe sélectionné (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2). <strong>Remarque :</strong> Lorsque le variateur atteint la limite de couple et qu’il a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même. Pour garantir que le variateur de fréquence s’arrête, configurer une sortie digitale sur [27] Limite couple &amp; arrêt et connecter cette sortie digitale à une entrée digitale configurée comme roue libre.</td></tr>
<tr><td>8</td><td>Démarrage</td><td>Sélectionner Démarrage pour un ordre de démarrage/d’arrêt. Logique 1 = démarrage, logique 0 = arrêt.</td></tr>
</table>
</div>

<span id="page-223"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>9</td><td>Impulsion démarrage</td><td>Le moteur démarre lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>10</td><td>Inversion</td><td>Changer le sens de rotation de l’arbre moteur. Sélectionner logique 1 pour inverser. Le signal d’inversion change seulement le sens de rotation. Il n’active pas la fonction au démarrage. Sélectionner les deux sens dans le P 5.8.1 Sens de rotation. La fonction n’est pas active en boucle fermée process.</td></tr>
<tr><td>11</td><td>Démarrage avec inversion</td><td>Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil. Aucun signal de démarrage n’est autorisé en même temps.</td></tr>
<tr><td>12</td><td>Marche sens horaire</td><td>Libère le mouvement antihoraire et autorise le sens horaire.</td></tr>
<tr><td>13</td><td>Marche sens antihoraire</td><td>Libère le mouvement horaire et autorise le sens antihoraire.</td></tr>
<tr><td>14</td><td>Jogging</td><td>À utiliser pour activer la vitesse de jogging. Voir P 5.9.2 Réf. jogging 1.</td></tr>
<tr><td>15</td><td>Réf. prédéfinie active</td><td>Passe de consigne externe à référence prédéfinie et inversement. Il est supposé que [1] Externe/prédéfinie a été sélectionné au P 5.5.3.5 Fonction référence. Logique 0 = référence externe active ; Logique 1 = l’une des huit références prédéfinies est activée.</td></tr>
<tr><td>16</td><td>Réf. prédéfinie bit 0</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 64.</td></tr>
<tr><td>17</td><td>Réf. prédéfinie bit 1</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 64.</td></tr>
<tr><td>18</td><td>Réf. prédéfinie bit 2</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 64.</td></tr>
<tr><td>19</td><td>Référence gelée</td><td>Geler la référence réelle qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En<br>cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2) dans la plage 0-P 5.5.3.3 Référence maximale.</td></tr>
<tr><td>20</td><td>Sortie gelée</td><td>Geler la fréquence du moteur réelle (Hz) qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2) dans la plage 0-P 4.2.2.4 Fréquence nominale.<br><strong>Remarque :</strong> Lorsque [20] Sortie gelée est actif, il n’est pas possible d’arrêter le variateur de fréquence en réglant le signal sur [8] Démarrage sur bas. Arrêter le variateur de fréquence via une borne programmée pour [2] Lâchage ou [3] Roue libre NF.</td></tr>
</table>
</div>

<span id="page-224"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>21</td><td>Accélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de décél. rampe 2. Voir Tableau 65.</td></tr>
<tr><td>22</td><td>Décélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de décél. rampe 2. Voir Tableau 65.</td></tr>
<tr><td>23</td><td>Sélect.proc.bit 0</td><td>Sélectionner [23] Sélect.proc.bit 0 pour choisir l’un des deux process. Régler le P 6.6.1 Process actif sur [9] Multi process.</td></tr>
<tr><td>25</td><td>Démarrage et roue libre</td><td>Sélectionner [25] Démarrage et roue libre pour un ordre de démarrage ou un arrêt en roue libre. Logique 1=démarrage, logique 0=arrêt en roue libre.</td></tr>
<tr><td>28</td><td>Rattrapage</td><td>Augmenter la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
<tr><td>29</td><td>Ralentis.</td><td>Réduire la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
<tr><td>34</td><td>Bit rampe 0</td><td>Permet de sélectionner l’une des 2 rampes disponibles.</td></tr>
<tr><td>45</td><td>Démarrage par impulsion inversé</td><td>Le moteur démarre en sens inverse lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>51</td><td>Verrouillage externe</td><td>Cette fonction permet d’attribuer un défaut externe au variateur de fréquence. Ce défaut est traité comme un défaut généré en interne.</td></tr>
<tr><td>55</td><td>Augmenter pot. dig.</td><td>Signal d’augmentation transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>56</td><td>Diminuer pot. dig.</td><td>Signal de diminution transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>57</td><td>Effacer pot. dig.</td><td>Efface la référence du potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>60</td><td>Compteur A (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC A.</td></tr>
</table>
</div>

![](../../_img/p0224-02.png){width=701px}

<span id="page-225"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>61</td><td>Compteur A (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC A.</td></tr>
<tr><td>62</td><td>Reset compteur A</td><td>Entrée servant à la réinitialisation du compteur A.</td></tr>
<tr><td>63</td><td>Compteur B (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC B.</td></tr>
<tr><td>64</td><td>Compteur B (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC B.</td></tr>
<tr><td>65</td><td>Reset compteur B</td><td>Entrée servant à la réinitialisation du compteur B.</td></tr>
<tr><td>101</td><td>Veille</td><td>L’application d’un signal place le variateur de fréquence en mode veille.</td></tr>
</table>
</div>

### P 9.4.1.4 Entrée DIG T15

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Reset]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>512</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Pas de réaction aux signaux transmis à la borne.</td></tr>
<tr><td>1</td><td>Reset</td><td>Réinitialise le variateur de fréquence après une défaut/un arrêt. Certains défauts ne peuvent pas être réinitialisés.</td></tr>
<tr><td>2</td><td>Roue libre inversée</td><td>Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence laisse le moteur en mode libre. Logique 0 ⇒ arrêt en roue libre.</td></tr>
<tr><td>3</td><td>Roue libre NF</td><td>Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur en fonctionnement libre, puis le variateur est réinitialisé. Logique 0 ⇒ arrêt en roue libre. Logique 1 à logique 0 ⇒ reset.</td></tr>
<tr><td>4</td><td>Arrêt rapide (contact NF)</td><td>Entrée inversée (NF). Génère un arrêt en fonction du temps de rampe d’arrêt rapide défini au P 5.7.7 Temps rampe arrêt rapide. Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement libre. Logique 0 ⇒ Arrêt rapide.<br><strong>Remarque :</strong> Lorsque le variateur atteint la limite de couple et qu’il a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même. Pour garantir que le variateur de fréquence s’arrête, configurer une sortie digitale sur [27] Limite couple &amp; arrêt et connecter cette sortie digitale à une entrée digitale configurée comme roue libre.</td></tr>
<tr><td>5</td><td>Frein-CC NF</td><td>Entrée inversée pour freinage par injection de courant continu (NF). Arrête le moteur par injection de courant CC durant un certain temps. Voir les paramètres P 5.7.4 Courant frein CC % à P 5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la valeur du P 5.7.3 Temps de freinage CC diffère de 0. Logique 0 ⇒ Freinage CC.</td></tr>
</table>
</div>

<span id="page-226"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>6</td><td>Arrêt NF</td><td>Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est réalisé en fonction du temps de rampe sélectionné (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2). <strong>Remarque :</strong> Lorsque le variateur atteint la limite de couple et qu’il a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même. Pour garantir que le variateur de fréquence s’arrête, configurer une sortie digitale sur [27] Limite couple &amp; arrêt et connecter cette sortie digitale à une entrée digitale configurée comme roue libre.</td></tr>
<tr><td>8</td><td>Démarrage</td><td>Sélectionner Démarrage pour un ordre de démarrage/d’arrêt. Logique 1 = démarrage, logique 0 = arrêt.</td></tr>
<tr><td>9</td><td>Impulsion démarrage</td><td>Le moteur démarre lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>10</td><td>Inversion</td><td>Changer le sens de rotation de l’arbre moteur. Sélectionner logique 1 pour inverser. Le signal d’inversion change seulement le sens de rotation. Il n’active pas la fonction au démarrage. Sélectionner les deux sens dans le P 5.8.1 Sens de rotation. La fonction n’est pas active en boucle fermée process.</td></tr>
<tr><td>11</td><td>Démarrage avec inversion</td><td>Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil. Aucun signal de démarrage n’est autorisé en même temps.</td></tr>
<tr><td>12</td><td>Marche sens horaire</td><td>Libère le mouvement antihoraire et autorise le sens horaire.</td></tr>
<tr><td>13</td><td>Marche sens antihoraire</td><td>Libère le mouvement horaire et autorise le sens antihoraire.</td></tr>
<tr><td>14</td><td>Jogging</td><td>À utiliser pour activer la vitesse de jogging. Voir P 5.9.2 Réf. jogging 1.</td></tr>
<tr><td>15</td><td>Réf. prédéfinie active</td><td>Passe de consigne externe à référence prédéfinie et inversement. Il est supposé que [1] Externe/prédéfinie a été sélectionné au P 5.5.3.5 Fonction référence. Logique 0 = référence externe active ; Logique 1 = l’une des huit références prédéfinies est activée.</td></tr>
<tr><td>16</td><td>Réf. prédéfinie bit 0</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 64.</td></tr>
<tr><td>17</td><td>Réf. prédéfinie bit 1</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 64.</td></tr>
<tr><td>18</td><td>Réf. prédéfinie bit 2</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 64.</td></tr>
<tr><td>19</td><td>Référence gelée</td><td>Geler la référence réelle qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En<br>cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps décél. rampe 2) dans la plage 0-P 5.5.3.3 Référence maximale.</td></tr>
</table>
</div>

<span id="page-227"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>20</td><td>Sortie gelée</td><td>Geler la fréquence du moteur réelle (Hz) qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2) dans la plage 0-P 4.2.2.4 Fréquence nominale.<br><strong>Remarque :</strong> Lorsque [20] Sortie gelée est actif, il n’est pas possible d’arrêter le variateur de fréquence en réglant le signal sur [8] Démarrage sur bas. Arrêter le variateur de fréquence via une borne programmée pour [2] Lâchage ou [3] Roue libre NF.</td></tr>
<tr><td>21</td><td>Accélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de décél. rampe 2. Voir Tableau 65.</td></tr>
<tr><td>22</td><td>Décélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de décél. rampe 2. Voir Tableau 65.</td></tr>
<tr><td>23</td><td>Sélect.proc.bit 0</td><td>Sélectionner [23] Sélect.proc.bit 0 pour choisir l’un des deux process. Régler le P 6.6.1 Process actif sur [9] Multi process.</td></tr>
<tr><td>25</td><td>Démarrage et roue libre</td><td>Sélectionner [25] Démarrage et roue libre pour un ordre de démarrage ou un arrêt en roue libre. Logique 1=démarrage, logique 0=arrêt en roue libre.</td></tr>
<tr><td>28</td><td>Rattrapage</td><td>Augmenter la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
<tr><td>29</td><td>Ralentis.</td><td>Réduire la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
<tr><td>34</td><td>Bit rampe 0</td><td>Permet de sélectionner l’une des 2 rampes disponibles.</td></tr>
<tr><td>45</td><td>Démarrage par impulsion inversé</td><td>Le moteur démarre en sens inverse lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>51</td><td>Verrouillage externe</td><td>Cette fonction permet d’attribuer un défaut externe au variateur de fréquence. Ce défaut est traité comme un défaut généré en interne.</td></tr>
</table>
</div>

![](../../_img/p0227-02.png){width=720px}

<span id="page-228"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>55</td><td>Augmenter pot. dig.</td><td>Signal d’augmentation transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>56</td><td>Diminuer pot. dig.</td><td>Signal de diminution transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>57</td><td>Effacer pot. dig.</td><td>Efface la référence du potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>60</td><td>Compteur A (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC A.</td></tr>
<tr><td>61</td><td>Compteur A (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC A.</td></tr>
<tr><td>62</td><td>Reset compteur A</td><td>Entrée servant à la réinitialisation du compteur A.</td></tr>
<tr><td>63</td><td>Compteur B (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC B.</td></tr>
<tr><td>64</td><td>Compteur B (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC B.</td></tr>
<tr><td>65</td><td>Reset compteur B</td><td>Entrée servant à la réinitialisation du compteur B.</td></tr>
<tr><td>101</td><td>Veille</td><td>L’application d’un signal place le variateur de fréquence en mode veille.</td></tr>
</table>
</div>

## P 9.4.1.5 Entrée DIG T17

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>14 [Jogging]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>513</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Pas de réaction aux signaux transmis à la borne.</td></tr>
<tr><td>1</td><td>Reset</td><td>Réinitialise le variateur de fréquence après une défaut/un arrêt. Certains défauts ne peuvent pas être réinitialisés.</td></tr>
<tr><td>2</td><td>Roue libre inversée</td><td>Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence laisse le moteur en mode libre. Logique 0 ⇒ arrêt en roue libre.</td></tr>
<tr><td>3</td><td>Roue libre NF</td><td>Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur en fonctionnement libre, puis le variateur est réinitialisé. Logique 0 ⇒ arrêt en roue libre. Logique 1 à logique 0 ⇒ reset.</td></tr>
</table>
</div>

<span id="page-229"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>4</td><td>Arrêt rapide (contact NF)</td><td>Entrée inversée (NF). Génère un arrêt en fonction du temps de rampe d’arrêt rapide défini au P 5.7.7 Temps rampe arrêt rapide. Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement libre. Logique 0 ⇒ Arrêt rapide.<br><strong>Remarque :</strong> Lorsque le variateur atteint la limite de couple et qu’il a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même. Pour garantir que le variateur de fréquence s’arrête, configurer une sortie digitale sur [27] Limite couple &amp; arrêt et connecter cette sortie digitale à une entrée digitale configurée comme roue libre.</td></tr>
<tr><td>5</td><td>Frein-CC NF</td><td>Entrée inversée pour freinage par injection de courant continu (NF). Arrête le moteur par injection de courant CC durant un certain temps. Voir les paramètres P 5.7.4 Courant frein CC % à P 5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la valeur du P 5.7.3 Temps de freinage CC diffère de 0. Logique 0 ⇒ Freinage CC.</td></tr>
<tr><td>6</td><td>Arrêt NF</td><td>Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est réalisé en fonction du temps de rampe sélectionné (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2). <strong>Remarque :</strong> Lorsque le variateur atteint la limite de couple et qu’il a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même. Pour garantir que le variateur de fréquence s’arrête, configurer une sortie digitale sur [27] Limite couple &amp; arrêt et connecter cette sortie digitale à une entrée digitale configurée comme roue libre.</td></tr>
<tr><td>8</td><td>Démarrage</td><td>Sélectionner Démarrage pour un ordre de démarrage/d’arrêt. Logique 1 = démarrage, logique 0 = arrêt.</td></tr>
<tr><td>9</td><td>Impulsion démarrage</td><td>Le moteur démarre lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>10</td><td>Inversion</td><td>Changer le sens de rotation de l’arbre moteur. Sélectionner logique 1 pour inverser. Le signal d’inversion change seulement le sens de rotation. Il n’active pas la fonction au démarrage. Sélectionner les deux sens dans le P 5.8.1 Sens de rotation. La fonction n’est pas active en boucle fermée process.</td></tr>
<tr><td>11</td><td>Démarrage avec inversion</td><td>Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil. Aucun signal de démarrage n’est autorisé en même temps.</td></tr>
<tr><td>12</td><td>Marche sens horaire</td><td>Libère le mouvement antihoraire et autorise le sens horaire.</td></tr>
<tr><td>13</td><td>Marche sens antihoraire</td><td>Libère le mouvement horaire et autorise le sens antihoraire.</td></tr>
<tr><td>14</td><td>Jogging</td><td>À utiliser pour activer la vitesse de jogging.</td></tr>
<tr><td>15</td><td>Réf. prédéfinie active</td><td>Passe de consigne externe à référence prédéfinie et inversement. Il est supposé que [1] Externe/prédéfinie a été sélectionné au P 5.5.3.5 Fonction référence. Logique 0 = référence externe active ; Logique 1 = l’une des huit références prédéfinies est activée.</td></tr>
<tr><td>16</td><td>Réf. prédéfinie bit 0</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 65.</td></tr>
</table>
</div>

<span id="page-230"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>17</td><td>Réf. prédéfinie bit 1</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 65.</td></tr>
<tr><td>18</td><td>Réf. prédéfinie bit 2</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 65.</td></tr>
<tr><td>19</td><td>Référence gelée</td><td>Geler la référence réelle qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En<br>cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2) dans la plage 0- P 5.5.3.3 Référence maximale.</td></tr>
<tr><td>20</td><td>Sortie gelée</td><td>Geler la fréquence du moteur réelle (Hz) qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2) dans la plage 0- P 4.2.2.4 Fréquence nominale.<br><strong>Remarque :</strong> Lorsque [20] Sortie gelée est actif, il n’est pas possible d’arrêter le variateur de fréquence en réglant le signal sur [8] Démarrage sur bas. Arrêter le variateur de fréquence via une borne programmée pour [2] Lâchage ou [3] Roue libre NF.</td></tr>
<tr><td>21</td><td>Accélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2 /P 5.5.4.10 Temps de décél. rampe 2 . Voir Tableau 65.</td></tr>
<tr><td>22</td><td>Décélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de décél. rampe 2. Voir Tableau 65.</td></tr>
<tr><td>23</td><td>Sélect.proc.bit 0</td><td>Sélectionner [23] Sélect.proc.bit 0 pour choisir l’un des deux process. Régler le P 6.6.1 Process actif sur [9] Multi process.</td></tr>
<tr><td>25</td><td>Démarrage et roue libre</td><td>Sélectionner [25] Démarrage et roue libre pour un ordre de démarrage ou un arrêt en roue libre. Logique 1=démarrage, logique 0=arrêt en roue libre.</td></tr>
<tr><td>28</td><td>Rattrapage</td><td>Augmenter la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
</table>
</div>

![](../../_img/p0230-02.png){width=701px}

<span id="page-231"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>29</td><td>Ralentis.</td><td>Réduire la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
<tr><td>34</td><td>Bit rampe 0</td><td>Permet de sélectionner l’une des 2 rampes disponibles.</td></tr>
<tr><td>45</td><td>Démarrage par impulsion inversé</td><td>Le moteur démarre en sens inverse lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>51</td><td>Verrouillage externe</td><td>Cette fonction permet d’attribuer un défaut externe au variateur de fréquence. Ce défaut est traité comme un défaut généré en interne.</td></tr>
<tr><td>55</td><td>Augmenter pot. dig.</td><td>Signal d’augmentation transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>56</td><td>Diminuer pot. dig.</td><td>Signal de diminution transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>57</td><td>Effacer pot. dig.</td><td>Efface la référence du potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>60</td><td>Compteur A (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC A.</td></tr>
<tr><td>61</td><td>Compteur A (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC A.</td></tr>
<tr><td>62</td><td>Reset compteur A</td><td>Entrée servant à la réinitialisation du compteur A.</td></tr>
<tr><td>63</td><td>Compteur B (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC B.</td></tr>
<tr><td>64</td><td>Compteur B (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC B.</td></tr>
<tr><td>65</td><td>Reset compteur B</td><td>Entrée servant à la réinitialisation du compteur B.</td></tr>
<tr><td>101</td><td>Veille</td><td>L’application d’un signal place le variateur de fréquence en mode veille.</td></tr>
</table>
</div>

## P 9.4.1.6 Entrée DIG T18

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>515</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Action sur les impulsions directionnelles positives (0). Les systèmes PNP sont ramenés à la terre (GND).</td></tr>
<tr><td>1</td><td>Reset</td><td>Réinitialise le variateur de fréquence après une défaut/un arrêt. Certains défauts ne peuvent pas être réinitialisés.</td></tr>
</table>
</div>

<span id="page-232"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>2</td><td>Roue libre inversée</td><td>Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence laisse le moteur en mode libre. Logique 0 ⇒ arrêt en roue libre.</td></tr>
<tr><td>3</td><td>Roue libre NF</td><td>Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur en fonctionnement libre, puis le variateur est réinitialisé. Logique 0 ⇒ arrêt en roue libre. Logique 1 à logique 0 ⇒ reset.</td></tr>
<tr><td>4</td><td>Arrêt rapide (contact NF)</td><td>Entrée inversée (NF). Génère un arrêt en fonction du temps de rampe d’arrêt rapide défini au P 5.7.7 Temps rampe arrêt rapide. Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement libre. Logique 0 ⇒ Arrêt rapide.<br><strong>Remarque</strong> : lorsque le variateur de fréquence est à la limite de couple et qu’il a reçu un ordre d’arrêt, il est susceptible de ne pas s’arrêter de lui-même. Pour garantir que le variateur de fréquence s’arrête, configurer une sortie digitale sur [27] Limite couple<br>&amp; arrêt et connecter cette sortie digitale à une entrée digitale configurée comme roue libre.</td></tr>
<tr><td>5</td><td>Frein-CC NF</td><td>Entrée inversée pour freinage par injection de courant continu (NF). Arrête le moteur par injection de courant CC durant un certain temps. Voir les paramètres P 5.7.4 Courant frein CC % à P 5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la valeur du P 5.7.3 Temps de freinage CC diffère de 0. Logique 0 ⇒ Freinage CC.</td></tr>
<tr><td>6</td><td>Arrêt NF</td><td>Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est réalisé en fonction du temps de rampe sélectionné (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2). <strong>Remarque :</strong> Lorsque le variateur atteint la limite de couple et qu’il a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même. Pour garantir que le variateur de fréquence s’arrête, configurer une sortie digitale sur [27] Limite couple &amp; arrêt et connecter cette sortie digitale à une entrée digitale configurée comme roue libre.</td></tr>
<tr><td>8</td><td>Démarrage</td><td>Sélectionner Démarrage pour un ordre de démarrage/d’arrêt. Logique 1 = démarrage, logique 0 = arrêt.</td></tr>
<tr><td>9</td><td>Impulsion démarrage</td><td>Le moteur démarre lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>10</td><td>Inversion</td><td>Changer le sens de rotation de l’arbre moteur. Sélectionner logique 1 pour inverser. Le signal d’inversion change seulement le sens de rotation. Il n’active pas la fonction au démarrage. Sélectionner les deux sens dans le P 5.8.1 Sens de rotation. La fonction n’est pas active en boucle fermée process.</td></tr>
<tr><td>11</td><td>Démarrage avec inversion</td><td>Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil. Aucun signal de démarrage n’est autorisé en même temps.</td></tr>
<tr><td>12</td><td>Marche sens horaire</td><td>Libère le mouvement antihoraire et autorise le sens horaire.</td></tr>
<tr><td>13</td><td>Marche sens antihoraire</td><td>Libère le mouvement horaire et autorise le sens antihoraire.</td></tr>
<tr><td>14</td><td>Jogging</td><td>À utiliser pour activer la vitesse de jogging. Voir P 5.9.2 Réf. jogging 1.</td></tr>
</table>
</div>

![](../../_img/p0232-02.png){width=701px}

<span id="page-233"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>15</td><td>Réf. prédéfinie active</td><td>Passe de consigne externe à référence prédéfinie et inversement. Il est supposé que [1] Externe/prédéfinie a été sélectionné au P 5.5.3.5 Fonction référence. Logique 0 = référence externe active ; Logique 1 = l’une des huit références prédéfinies est activée.</td></tr>
<tr><td>16</td><td>Réf. prédéfinie bit 0</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 65.</td></tr>
<tr><td>17</td><td>Réf. prédéfinie bit 1</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 65.</td></tr>
<tr><td>18</td><td>Réf. prédéfinie bit 2</td><td>Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir l’une des huit références prédéfinies. Voir Tableau 65.</td></tr>
<tr><td>19</td><td>Référence gelée</td><td>Geler la référence réelle qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En<br>cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2) dans la plage 0-P 5.5.3.3 Référence maximale.</td></tr>
<tr><td>20</td><td>Sortie gelée</td><td>Geler la fréquence du moteur réelle (Hz) qui sert de base et de condition préalable à l’utilisation de [21] Accélération et [22] Décélération. En cas d’utilisation de [21] Accélération ou [22] Décélération, le changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2) dans la plage 0-P 4.2.2.4 Fréquence nominale.<br><strong>Remarque :</strong> Lorsque [20] Sortie gelée est actif, il n’est pas possible d’arrêter le variateur de fréquence en réglant le signal sur [8] Démarrage sur bas. Arrêter le variateur de fréquence via une borne programmée pour [2] Lâchage ou [3] Roue libre NF.</td></tr>
<tr><td>21</td><td>Accélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2 /P 5.5.4.10 Temps de décél. rampe 2 . Voir Tableau 65.</td></tr>
<tr><td>22</td><td>Décélération</td><td>Sélectionner [21] Accélération et [22] Décélération pour commander la vitesse d’accélération/de décélération de manière digitale (motopotentiomètre). Pour activer cette fonction, sélectionner [19] Référence gelée ou [20] Sortie gelée. Lorsque Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si l’accélération/la décélération est activée pendant plus de 400 ms, la référence résultante suit le réglage de rampe d’accélération/décélération P 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de décél. rampe 2. Voir Tableau 65.</td></tr>
</table>
</div>

<span id="page-234"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>23</td><td>Sélect.proc.bit 0</td><td>Sélectionner [23] Sélect.proc.bit 0 ou [1] Sélect.proc.bit 1 pour choisir l’un des deux process. Régler le P 6.6.1 Process actif sur [9] Multi process.</td></tr>
<tr><td>25</td><td>Démarrage et roue libre</td><td>Sélectionner [25] Démarrage et roue libre pour un ordre de démarrage ou un arrêt en roue libre. Logique 1=démarrage, logique 0=arrêt en roue libre.</td></tr>
<tr><td>28</td><td>Rattrapage</td><td>Augmenter la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
<tr><td>29</td><td>Ralentis.</td><td>Réduire la valeur de référence en % (relative) définie au P 5.5.3.13 Gel delta progressif haut/bas. Voir Tableau 65.</td></tr>
<tr><td>32</td><td>Entrée impulsions</td><td>Le moteur démarre en sens inverse lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>34</td><td>Bit rampe 0</td><td>Cette fonction permet d’attribuer un défaut externe au variateur de fréquence. Ce défaut est traité comme un défaut généré en interne.</td></tr>
<tr><td>45</td><td>Démarrage par impulsion inversé</td><td>Le moteur démarre en sens inverse lorsqu’une impulsion est appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.</td></tr>
<tr><td>46</td><td>Entrée impulsions PWM</td><td>Pour activer un signal d’impulsion de cycle d’utilisation variable comme référence.</td></tr>
<tr><td>51</td><td>Verrouillage externe</td><td>Cette fonction permet d’attribuer un défaut externe au variateur de fréquence. Ce défaut est traité comme un défaut généré en interne.</td></tr>
<tr><td>55</td><td>Augmenter pot. dig.</td><td>Signal d’augmentation transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>56</td><td>Diminuer pot. dig.</td><td>Signal de diminution transmis vers la fonction Potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>57</td><td>Effacer pot. dig.</td><td>Efface la référence du potentiomètre digital décrite dans le groupe de paramètres 5.13 Potentiomètre digital</td></tr>
<tr><td>60</td><td>Compteur A (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC A.</td></tr>
<tr><td>61</td><td>Compteur A (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC A.</td></tr>
<tr><td>62</td><td>Reset compteur A</td><td>Entrée servant à la réinitialisation du compteur A.</td></tr>
<tr><td>63</td><td>Compteur B (augm.)</td><td>Entrée servant à l’incrémentation du compteur SLC B.</td></tr>
<tr><td>64</td><td>Compteur B (dimin.)</td><td>Entrée servant à la décrémentation du compteur SLC B.</td></tr>
<tr><td>65</td><td>Reset compteur B</td><td>Entrée servant à la réinitialisation du compteur B.</td></tr>
<tr><td>101</td><td>Veille</td><td>L’application d’un signal place le variateur de fréquence en mode veille.</td></tr>
</table>
</div>

<span id="page-235"></span>

![](../../_img/p0235-01.png){width=682px}

*Illustration 85: Durée entre les flancs d’impulsion*

## 7.9.2.2 T15 comme sortie digitale (indice de menu 9.4.2)

## P 9.4.2.1 Mode T15

Sélectionner [0] Entrée pour définir la borne 15 comme une entrée digitale. Sélectionner [1] Sortie pour définir la borne 15 comme une sortie digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Entrée]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>501</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Entrée</td><td>Définit la borne 15 comme une entrée digitale.</td></tr>
<tr><td>1</td><td>Sortie</td><td>Définit la borne 15 comme une sortie digitale.</td></tr>
</table>
</div>

## P 9.4.2.2 Sortie DIG T15

Sélectionner la fonction pour commander la sortie digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>530</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Valeur par défaut de l’ensemble des sorties digitales.</td></tr>
<tr><td>1</td><td>Comm.prete</td><td>La carte de commande est prête.</td></tr>
<tr><td>2</td><td>Variateur prêt</td><td>Le variateur de fréquence est prêt à fonctionner et applique un signal d’alimentation sur la carte de commande.</td></tr>
<tr><td>3</td><td>Var.prêt/mode distant</td><td>Le variateur de fréquence est prêt à fonctionner et est en mode distant.</td></tr>
</table>
</div>

![](../../_img/p0235-13.png){width=720px}

<span id="page-236"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>4</td><td>Attente/pas d’avert.</td><td>Appareil prêt à l’exploitation. Aucun ordre de démarrage ou d’arrêt n’a été donné (démarrage/désactivé). Aucun avertissement n’est actif.</td></tr>
<tr><td>5</td><td>Fonctionnement</td><td>Le moteur fonctionne et le couple à l’arbre est présent.</td></tr>
<tr><td>6</td><td>Fonction./pas d’avert.</td><td>Le moteur fonctionne et il n’y a pas d’avertissements.</td></tr>
<tr><td>7</td><td>F.dans gam/pas avert</td><td>Le moteur fonctionne dans les plages de courant et de vitesse programmées aux paramètres P 4.6.4 Avertis. courant bas à P 4.6.3 Avertis. courant haut. Il n’y a pas d’avertissements.</td></tr>
<tr><td>8</td><td>F.sur réf/pas avert.</td><td>Le moteur fonctionne à la vitesse de référence. Pas d’avertissements.</td></tr>
<tr><td>9</td><td>Défaut</td><td>La sortie est activée par un défaut.</td></tr>
<tr><td>10</td><td>Défaut ou avertissement</td><td>La sortie est activée par un défaut ou un avertissement.</td></tr>
<tr><td>11</td><td>À la limite de couple</td><td>La limite de couple définie au P 5.10.1 Limite couple moteur ou P 5.10.2 Limite couple régénérateur a été dépassée.</td></tr>
<tr><td>12</td><td>Hors gamme courant</td><td>Le courant du moteur est hors de la plage définie au P 2.7.1 Limite de courant de sortie %.</td></tr>
<tr><td>13</td><td>Courant inf. bas</td><td>Le courant du moteur est inférieur à celui défini au P 4.6.4 Avertis. courant bas.</td></tr>
<tr><td>14</td><td>Courant sup. haut</td><td>Le courant du moteur est supérieur à celui défini au P 4.6.3 Avertis. courant haut.</td></tr>
<tr><td>15</td><td>Hors plages de fréquences</td><td>La fréquence de sortie est en dehors de la plage de fréquences.</td></tr>
<tr><td>16</td><td>Vitesse inf. basse</td><td>La fréquence de sortie est inférieure à la valeur définie au P 4.6.2 Avertissement fréq. basse.</td></tr>
<tr><td>17</td><td>Vitesse sup. haute</td><td>La fréquence de sortie est supérieure à la valeur définie au P 4.6.1 Avertissement fréq. haute.</td></tr>
<tr><td>18</td><td>Hors plage retour</td><td>Le signal de retour est hors de la plage définie aux paramètres P 5.2.4 Avertis. retour bas et P 5.2.3 Avertis. retour haut.</td></tr>
<tr><td>19</td><td>Inf.retour bas</td><td>Le retour est en dessous de la limite définie au P 5.2.4 Avertis. retour bas.</td></tr>
<tr><td>20</td><td>Sup.retour haut</td><td>Le retour est au-dessus de la limite définie au P 5.2.3 Avertis. retour haut.</td></tr>
<tr><td>21</td><td>Avertis. thermiq.</td><td>L’avertissement thermique s’allume lorsque la limite de température est dépassée dans le moteur, le variateur de fréquence, la résistance de freinage ou la thermistance.</td></tr>
<tr><td>22</td><td>Prêt,ss avert.therm</td><td>Le variateur de fréquence est prêt à fonctionner et il n’y a pas d’avertissement de surtempérature.</td></tr>
<tr><td>23</td><td>Dist.Prêt,Pas Therm.</td><td>Le variateur de fréquence est prêt à fonctionner et est en mode distant. Il n’y a pas d’avertissement de surtempérature.</td></tr>
<tr><td>24</td><td>Prt, tension OK</td><td>Le variateur de fréquence est prêt à fonctionner et la tension réseau se situe dans la plage spécifiée.</td></tr>
</table>
</div>

<span id="page-237"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>25</td><td>Sens arrière</td><td>Le moteur fonctionne (ou est prêt à fonctionner) dans le sens horaire lorsque le niveau logique est 0 et dans le sens antihoraire lorsque le niveau logique est 1. La sortie change lorsque le signal d’inversion est appliqué.</td></tr>
<tr><td>26</td><td>Bus OK</td><td>Active un échange de données au niveau du port de communication série (absence de temporisation).</td></tr>
<tr><td>27</td><td>Limite couple &amp; arrêt</td><td>À utiliser lors d’un arrêt en roue libre et en condition de limite de couple. Le signal a le niveau logique 0 si le variateur de fréquence, en limite de couple, a reçu un signal d’arrêt.</td></tr>
<tr><td>28</td><td>Frein ss avertis.</td><td>Le frein est actif et il n’y a pas d’avertissements.</td></tr>
<tr><td>29</td><td>Frein prêt sans déf.</td><td>Le frein est prêt à l’exploitation et il n’y a pas de panne.</td></tr>
<tr><td>30</td><td>Défaut frein (IGBT)</td><td>La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT du frein. Cette fonction sert à protéger le variateur de fréquence en cas de défaut sur les modules de freinage. Utiliser la sortie/le relais pour couper la tension réseau du variateur de fréquence.</td></tr>
<tr><td>32</td><td>Commande de frein mécanique</td><td>Permet de piloter un frein mécanique externe.</td></tr>
<tr><td>36</td><td>Mot contrôle bit 11</td><td>Le bit 11 du mot de contrôle commande le relais.</td></tr>
<tr><td>37</td><td>Mot contrôle bit 12</td><td>Le bit 12 du mot de contrôle commande le relais.</td></tr>
<tr><td>40</td><td>Hors plage réf.</td><td>Cette option est active lorsque la vitesse réelle est hors des réglages des paramètres P 5.2.2 Avertis. référence basse à P 5.2.1 Avertis. référence haute.</td></tr>
<tr><td>41</td><td>Inf. réf., bas</td><td>L’option est active lorsque la vitesse réelle est inférieure au réglage de référence de la vitesse.</td></tr>
<tr><td>42</td><td>Sup. réf., haut</td><td>Cette option est active lorsque la vitesse réelle est supérieure au réglage de référence de la vitesse.</td></tr>
<tr><td>45</td><td>Ctrl par bus</td><td>Contrôle la sortie via le bus de terrain. L’état de la sortie est défini au P 9.4.6.1 Ctrl bus sortie dig.&amp;relais. L’état de la sortie est conservé en cas de temporisation du bus de terrain.</td></tr>
<tr><td>46</td><td>Ctrl bus/tempo. : Actif</td><td>Contrôle la sortie via le bus de terrain. L’état de la sortie est défini au P 9.4.6.1 Ctrl bus sortie dig.&amp;relais. En cas de temporisation du bus, l’état de la sortie est réglé sur haut (Actif).</td></tr>
<tr><td>47</td><td>Ctrl bus/tempo. : Inactif</td><td>Contrôle la sortie via le bus de terrain. L’état de la sortie est défini au P 9.4.6.1 Ctrl bus sortie dig.&amp;relais. En cas de temporisation du bus, l’état de la sortie est réglé sur bas (Inactif).</td></tr>
<tr><td>55</td><td>Sortie impulsions</td><td>Utiliser la borne 15 comme sortie impulsions.</td></tr>
<tr><td>56</td><td>Avertissement nettoyage radiateur, haut</td><td>Activé lorsque la température du radiateur n’est pas inférieure à la valeur calculée. La valeur calculée est égale à la valeur maximale du par. P 2.1.9 Température du radiateur moins la valeur actuelle du P 2.1.9 Température du radiateur.</td></tr>
<tr><td>60</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>61</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>62</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
</table>
</div>

![](../../_img/p0237-02.png){width=720px}

<span id="page-238"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>63</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>64</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>65</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>70</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>71</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>72</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>73</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>74</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>75</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>80</td><td>Sortie digitale A</td><td>Voir P 8.4.6.2 Action. La sortie augmente dès que l’action logique avancée [38] Déf. sort. dig. A haut est exécutée. La sortie diminue dès que l’action logique avancée [32] Déf. sort. dig. A bas est exécutée.</td></tr>
<tr><td>81</td><td>Sortie digitale B</td><td>Voir P 8.4.6.2 Action. La sortie augmente dès que l’action logique avancée [39] Déf. sort. dig. B haut est exécutée. La sortie diminue dès que l’action logique avancée [33] Déf. sort. dig. B bas est exécutée.</td></tr>
<tr><td>160</td><td>Pas de défaut</td><td>La sortie est haute en l’absence de défaut.</td></tr>
<tr><td>161</td><td>Fonct. inversé</td><td>La sortie est haute dès lors que le variateur de fréquence fonctionne dans le sens antihoraire (produit logique des bits d’état fonct. ET inversé).</td></tr>
<tr><td>165</td><td>Référence locale act.</td><td>La sortie est haute dès lors que la référence locale est activée.</td></tr>
<tr><td>166</td><td>Réf.dist.active</td><td>La sortie est haute dès lors que la référence distante est activée.</td></tr>
<tr><td>167</td><td>Ordre dém. actif</td><td>La sortie est haute dès lors qu’il existe un ordre de démarrage actif et qu’aucun ordre d’arrêt n’est actif.</td></tr>
<tr><td>168</td><td>Variateur en mode local</td><td>La sortie est haute dès lors que le variateur de fréquence est en mode local.</td></tr>
<tr><td>169</td><td>Variateur en mode distant</td><td>La sortie est haute dès lors que le variateur de fréquence est en mode distant.</td></tr>
<tr><td>193</td><td>Mode veille</td><td>Le variateur de fréquence/système est passé en mode veille.</td></tr>
<tr><td>194</td><td>Fonction perte de charge</td><td>Une perte de charge est détectée.</td></tr>
</table>
</div>

## P 9.4.2.3 T15 DO, retard ON

Saisir la temporisation avant que la sortie digitale ne s’allume.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,01</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-600,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>534</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 9.4.2.4 T15 DO, retard OFF

<span id="page-239"></span>

Saisir la temporisation avant que la sortie digitale ne s’éteigne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,01</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-600,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>535</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.9.2.3 Relais (indice de menu 9.4.3) P 9.4.3.1 Fonction relais

Choisir fonct° pour contrôler les relais sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>540</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Valeur par défaut de l’ensemble des sorties digitales.</td></tr>
<tr><td>1</td><td>Comm.prete</td><td>La carte de commande est prête.</td></tr>
<tr><td>2</td><td>Variateur prêt</td><td>Le variateur de fréquence est prêt à fonctionner et applique un signal d’alimentation sur la carte de commande.</td></tr>
<tr><td>3</td><td>Var.prêt/mode distant</td><td>Le variateur de fréquence est prêt à fonctionner et est en mode distant.</td></tr>
<tr><td>4</td><td>Attente/pas d’avert.</td><td>Appareil prêt à l’exploitation. Aucun ordre de démarrage ou d’arrêt n’a été donné (démarrage/désactivé). Aucun avertissement n’est actif.</td></tr>
<tr><td>5</td><td>Fonctionnement</td><td>Le moteur fonctionne et le couple à l’arbre est présent.</td></tr>
<tr><td>6</td><td>Fonction./pas d’avert.</td><td>Le moteur fonctionne et il n’y a pas d’avertissements.</td></tr>
<tr><td>7</td><td>F.dans gam/pas avert</td><td>Le moteur fonctionne dans les plages de courant et de vitesse programmées aux paramètres P 4.6.4 Avertis. courant bas à P 4.6.3 Avertis. courant haut. Il n’y a pas d’avertissements.</td></tr>
<tr><td>8</td><td>F.sur réf/pas avert.</td><td>Le moteur fonctionne à la vitesse de référence. Pas d’avertissements.</td></tr>
<tr><td>9</td><td>Défaut</td><td>La sortie est activée par un défaut.</td></tr>
<tr><td>10</td><td>Défaut ou avertissement</td><td>La sortie est activée par un défaut ou un avertissement.</td></tr>
<tr><td>11</td><td>À la limite de couple</td><td>La limite de couple définie au P 5.10.1 Limite couple moteur ou P 5.10.2 Limite couple régénérateur a été dépassée.</td></tr>
<tr><td>12</td><td>Hors gamme courant</td><td>Le courant du moteur est hors de la plage définie au P 2.7.1 Limite de courant de sortie %.</td></tr>
<tr><td>13</td><td>Courant inf. bas</td><td>Le courant du moteur est inférieur à celui défini au P 4.6.4 Avertis. courant bas.</td></tr>
</table>
</div>

<span id="page-240"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>14</td><td>Courant sup. haut</td><td>Le courant du moteur est supérieur à celui défini au P 4.6.3 Avertis. courant haut.</td></tr>
<tr><td>15</td><td>Hors plages de fréquences</td><td>La fréquence de sortie est en dehors de la plage de fréquences.</td></tr>
<tr><td>16</td><td>Vitesse inf. basse</td><td>La fréquence de sortie est inférieure à la valeur définie au P 4.6.2 Avertissement fréq. basse.</td></tr>
<tr><td>17</td><td>Vitesse sup. haute</td><td>La fréquence de sortie est supérieure à la valeur définie au P 4.6.1 Avertissement fréq. haute.</td></tr>
<tr><td>18</td><td>Hors plage retour</td><td>Le signal de retour est hors de la plage définie aux paramètres P 5.2.4 Avertis. retour bas et P 5.2.3 Avertis. retour haut.</td></tr>
<tr><td>19</td><td>Inf.retour bas</td><td>Le retour est en dessous de la limite définie au P 5.2.4 Avertis. retour bas.</td></tr>
<tr><td>20</td><td>Sup.retour haut</td><td>Le retour est au-dessus de la limite définie au P 5.2.3 Avertis. retour haut.</td></tr>
<tr><td>21</td><td>Avertis. thermiq.</td><td>L’avertissement thermique s’allume lorsque la limite de température est dépassée dans le moteur, le variateur de fréquence, la résistance de freinage ou la thermistance.</td></tr>
<tr><td>22</td><td>Prêt,ss avert.therm</td><td>Le variateur de fréquence est prêt à fonctionner et il n’y a pas d’avertissement de surtempérature.</td></tr>
<tr><td>23</td><td>Dist.Prêt,Pas Therm.</td><td>Le variateur de fréquence est prêt à fonctionner et est en mode distant. Il n’y a pas d’avertissement de surtempérature.</td></tr>
<tr><td>24</td><td>Prt, tension OK</td><td>Le variateur de fréquence est prêt à fonctionner et la tension réseau se situe dans la plage spécifiée.</td></tr>
<tr><td>25</td><td>Sens arrière</td><td>Le moteur fonctionne (ou est prêt à fonctionner) dans le sens horaire lorsque le niveau logique est 0 et dans le sens antihoraire lorsque le niveau logique est 1. La sortie change lorsque le signal d’inversion est appliqué.</td></tr>
<tr><td>26</td><td>Bus OK</td><td>Active un échange de données au niveau du port de communication série (absence de temporisation).</td></tr>
<tr><td>27</td><td>Limite couple &amp; arrêt</td><td>À utiliser lors d’un arrêt en roue libre et en condition de limite de couple. Le signal a le niveau logique 0 si le variateur de fréquence, en limite de couple, a reçu un signal d’arrêt.</td></tr>
<tr><td>28</td><td>Frein ss avertis.</td><td>Le frein est actif et il n’y a pas d’avertissements.</td></tr>
<tr><td>29</td><td>Frein prêt sans déf.</td><td>Le frein est prêt à l’exploitation et il n’y a pas de panne.</td></tr>
<tr><td>30</td><td>Défaut frein (IGBT)</td><td>La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT du frein. Cette fonction sert à protéger le variateur de fréquence en cas de défaut sur les modules de freinage. Utiliser la sortie/le relais pour couper la tension réseau du variateur de fréquence.</td></tr>
<tr><td>32</td><td>Commande de frein mécanique</td><td>Permet de piloter un frein mécanique externe.</td></tr>
<tr><td>36</td><td>Mot contrôle bit 11</td><td>Le bit 11 du mot de contrôle commande le relais.</td></tr>
<tr><td>37</td><td>Mot contrôle bit 12</td><td>Le bit 12 du mot de contrôle commande le relais.</td></tr>
</table>
</div>

<span id="page-241"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>40</td><td>Hors plage réf.</td><td>Cette option est active lorsque la vitesse réelle est hors des réglages des paramètres P 5.2.2 Avertis. référence basse à P 5.2.1 Avertis. référence haute.</td></tr>
<tr><td>41</td><td>Inf. réf., bas</td><td>L’option est active lorsque la vitesse réelle est inférieure au réglage de référence de la vitesse.</td></tr>
<tr><td>42</td><td>Sup. réf., haut</td><td>Cette option est active lorsque la vitesse réelle est supérieure au réglage de référence de la vitesse.</td></tr>
<tr><td>45</td><td>Ctrl par bus</td><td>Contrôle la sortie via le bus de terrain. L’état de la sortie est défini au P 9.4.6.1 Ctrl bus sortie dig.&amp;relais. L’état de la sortie est conservé en cas de temporisation du bus de terrain.</td></tr>
<tr><td>46</td><td>Ctrl bus/tempo. : Actif</td><td>Contrôle la sortie via le bus de terrain. L’état de la sortie est défini au P 9.4.6.1 Ctrl bus sortie dig.&amp;relais. En cas de temporisation du bus, l’état de la sortie est réglé sur haut (Actif).</td></tr>
<tr><td>47</td><td>Ctrl bus/tempo. : Inactif</td><td>Contrôle la sortie via le bus de terrain. L’état de la sortie est défini au P 9.4.6.1 Ctrl bus sortie dig.&amp;relais. En cas de temporisation du bus, l’état de la sortie est réglé sur bas (Inactif).</td></tr>
<tr><td>55</td><td>Sortie impulsions</td><td>Utiliser la borne 15 comme sortie impulsions.</td></tr>
<tr><td>56</td><td>Avertissement nettoyage radiateur, haut</td><td>Activé lorsque la température du radiateur n’est pas inférieure à la valeur calculée. La valeur calculée est égale à la valeur maximale du par. P 2.1.9 Température du radiateur moins la valeur actuelle du P 2.1.9 Température du radiateur.</td></tr>
<tr><td>60</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>61</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>62</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>63</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>64</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>65</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>70</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>71</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>72</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>73</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>74</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>75</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>80</td><td>Sortie digitale A</td><td>Voir P 8.4.6.2 Action. La sortie augmente dès que l’action logique avancée [38] Déf. sort. dig. A haut est exécutée. La sortie diminue dès que l’action logique avancée [32] Déf. sort. dig. A bas est exécutée.</td></tr>
<tr><td>81</td><td>Sortie digitale B</td><td>Voir P 8.4.6.2 Action. La sortie augmente dès que l’action logique avancée [39] Déf. sort. dig. B haut est exécutée. La sortie diminue dès que l’action logique avancée [33] Déf. sort. dig. B bas est exécutée.</td></tr>
</table>
</div>

![](../../_img/p0241-02.png){width=720px}

<span id="page-242"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>160</td><td>Pas de défaut</td><td>La sortie est haute en l’absence de défaut.</td></tr>
<tr><td>161</td><td>Fonct. inversé</td><td>La sortie est haute dès lors que le variateur de fréquence fonctionne dans le sens antihoraire (produit logique des bits d’état fonct. ET inversé).</td></tr>
<tr><td>165</td><td>Référence locale act.</td><td>La sortie est haute dès lors que la référence locale est activée.</td></tr>
<tr><td>166</td><td>Réf.dist.active</td><td>La sortie est haute dès lors que la référence distante est activée.</td></tr>
<tr><td>167</td><td>Ordre dém. actif</td><td>La sortie est haute dès lors qu’il existe un ordre de démarrage actif et qu’aucun ordre d’arrêt n’est actif.</td></tr>
<tr><td>168</td><td>Variateur en mode local</td><td>La sortie est haute dès lors que le variateur de fréquence est en mode local.</td></tr>
<tr><td>169</td><td>Variateur en mode distant</td><td>La sortie est haute dès lors que le variateur de fréquence est en mode distant.</td></tr>
<tr><td>193</td><td>Mode veille</td><td>Le variateur de fréquence/système est passé en mode veille.</td></tr>
<tr><td>194</td><td>Fonction perte de charge</td><td>Une perte de charge est détectée.</td></tr>
</table>
</div>

## P 9.4.3.2 Relais, retard ON

Saisir le délai d’activation des relais.

|**Valeur par défaut :**||0,01|||**Type de paramètre :**|Plage (0,00-600,00)|
|---|---|---|---|---|---|---|
|**Numéro de**||541|||**Unité :**|s|
|**paramètre :**|||||||
|**Type de données :**||uint16|||**Type d’accès :**|Lecture/écriture|
|Événement<br>sélectionné||||e30bk137.10|||
|Sortie relais|P 9.4.3.2 Relais<br>retard ON||P 9.4.3.3 Relais<br>retard OFF||||
|Événement|||||||
|sélectionné|||||||
|Sortie relais|P 9.4.3.2 Relais<br>retard ON||||||

**Illustration 86: Relais, retard ON**

## P 9.4.3.3 Relais, retard OFF

Saisir le délai de désactivation des relais. Voir P 9.4.3.1 Fonction relais. Si la condition Événement sélectionné est modifiée avant l’expiration d’une temporisation, la sortie relais n’est pas affectée.

**Valeur par défaut :** 0,01 **Type de paramètre :** Plage (0,00-600,00)

<span id="page-243"></span>

![](../../_img/p0243-01.png){width=696px}

**Illustration 87: Relais, retard OFF**

## 7.9.2.4 T18 comme entrée impulsions (indice de menu 9.4.4)

Paramètres d’entrées impulsions servant à définir une fenêtre adaptée à la zone de référence des impulsions (configuration mise à

l’échelle et filtre pour entrées impulsions). Les bornes d’entrée 18 agissent comme des entrées de référence de fréquence. Régler la borne 18 (P 9.4.1.6 Entrée DIG T18) sur [32] Entrée impulsions.

![](../../_img/p0243-06.png){width=682px}

*Illustration 88: Entrée impulsions*

## P 9.4.4.1 F.haut. born.18

Saisir la fréquence haute correspondant à la vitesse de l’arbre moteur max. (c.-à-d. la valeur de référence haute) au P 9.4.4.3 Val.ret./ Réf.haut.born.18

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>32000</td><td><strong>Type de paramètre :</strong></td><td>Plage (1-32000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>556</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint 32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 9.4.4.2 F.bas born.18

Saisir la fréquence basse correspondant à la vitesse de l’arbre moteur min. (c.-à-d. la valeur de référence basse) au P 9.4.4.4 Val.ret./ réf.bas.born.18

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-31999)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>555</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0243-13.png){width=720px}

<span id="page-244"></span>

## P 9.4.4.3 Val.ret./réf.haut.born.18

Saisir la valeur de référence élevée pour la vitesse de l’arbre moteur et la valeur de signal de retour élevée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>558</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 9.4.4.4 Val.ret./réf.bas.born.18

Saisir la valeur de référence basse pour la vitesse de l’arbre moteur et la valeur du signal de retour basse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>557</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 9.4.4.5 Constante tps filtrage T18

Saisir la constante du temps du filtre d’impulsions. Le filtre passe-bas atténue les oscillations du signal de retour provenant de la commande et en réduit l’influence. Cela présente un avantage, par exemple, en cas de forte perturbation du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (1-1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>559</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## Signal d’impulsion de cycle d’utilisation variable en tant qu’entrée

L’entrée impulsion normale a un cycle d’utilisation fixe de 50 %. Pour activer le signal d’impulsion de cycle d’utilisation variable comme référence, la borne 18 doit être réglée sur le signal d’impulsion de cycle d’utilisation variable en tant qu’entrée. P 9.4.1.6 Entrée DIG T18 doit être réglé sur [46] Entrée impulsions PWM. Sélectionner [8] Entrée fréquence 18 pour les paramètres associés à la source de référence P 5.5.3.x. La plage de fréquence de l’entrée impulsion est comprise entre 1 Hz et 1 kHz.

Le paramètre P 9.4.4.6 Polarité PWM T18 permet de sélectionner la polarité du signal d’entrée impulsion. Sélectionner [0] Positif pour les impulsions directionnelles positives. Sélectionner [1] Négatif pour les impulsions directionnelles négatives. P 9.4.4.7 T18 Utilisation élevée est le cycle d’utilisation de l’impulsion correspondant à la valeur de référence haute au P 9.4.4.3 Val.ret./réf.haut.born.18 P 9.4.4.8 T18 Utilisation faible est le cycle d’utilisation de l’impulsion correspondant à la valeur de référence basse au P 9.4.4.4 Val.ret./ réf.bas.born.18 .

## P 9.4.4.6 Polarité PWM T18

Lorsque le signal d’impulsion de cycle d’utilisation variable est défini comme référence, utiliser ce paramètre pour sélectionner la polarité PWM activée. Sélectionner [0] Positif pour les impulsions directionnelles positives. Sélectionner [1] Négatif pour les impulsions directionnelles négatives.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>505</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-245"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Positif</td></tr>
<tr><td>1</td><td>Négatif</td></tr>
</table>
</div>

## P 9.4.4.7 T18 Utilisation élevée

Lorsque le signal d’impulsion de cycle d’utilisation variable est défini comme référence, utiliser ce paramètre pour saisir le taux d’utilisation élevé (%) de l’entrée impulsions PWM qui correspond à la valeur de référence haute au P 9.4.4.3 Val.ret./réf.haut.born.18 .

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5000</td><td><strong>Type de paramètre :</strong></td><td>Plage (100-10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>507</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 9.4.4.8 T18 Utilisation faible

Lorsque le signal d’impulsion de cycle d’utilisation variable est défini comme référence, utiliser ce paramètre pour saisir le taux d’utilisation bas (%) de l’entrée impulsions PWM qui correspond à la valeur de référence basse au P 9.4.4.4 Val.ret./réf.bas.born.18 .

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-9900)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>506</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.9.2.5 T15 comme sortie impulsions (indice de menu 9.4.5)

## P 9.4.5.1 Fréq.puls./S.born.15

Sélectionner la sortie souhaitée à la borne 15.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>560</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td></tr>
<tr><td>45</td><td>Ctrl par bus</td></tr>
<tr><td>48</td><td>Ctrl bus, tempo.</td></tr>
<tr><td>100</td><td>Fréquence de sortie</td></tr>
<tr><td>101</td><td>Référence</td></tr>
<tr><td>102</td><td>Retour</td></tr>
<tr><td>103</td><td>Courant du moteur</td></tr>
<tr><td>104</td><td>Couple rel./limit</td></tr>
<tr><td>105</td><td>Couple rel./nominal</td></tr>
<tr><td>106</td><td>Puissance</td></tr>
</table>
</div>

![](../../_img/p0245-14.png){width=720px}

<span id="page-246"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>107</td><td>Vitesse</td></tr>
<tr><td>109</td><td>Fréquence de sortie maximale</td></tr>
<tr><td>113</td><td>Sortie verr. PID</td></tr>
</table>
</div>

## P 9.4.5.2 Fréq. max. sortie impulsions T15

Régler la fréquence maximale de la borne 15, correspondant à la variable de sortie définie au paramètre 9.4.5.1 Fréq.puls./S.born.15.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5000</td><td><strong>Type de paramètre :</strong></td><td>Plage (4-32000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>562</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.9.2.6 Ctrl par bus (indice de menu 9.4.6)

## P 9.4.6.1 Ctrl bus sortie dig.&relais

Ce paramètre commande l’état des sorties digitales et des relais contrôlés par le bus. Une logique 1 indique que la sortie est haute ou active. Une logique 0 indique que la sortie est basse ou inactive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>590</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

**Tableau 66: Description des bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Nom de bit</strong></th></tr>
<tr><td>bit 0</td><td>Sortie digitale borne 15</td></tr>
<tr><td>Bits 1 à 3</td><td>Réservé</td></tr>
<tr><td>Bit 4</td><td>Borne sortie relais 1</td></tr>
<tr><td>Bits 6 à 23</td><td>Réservé</td></tr>
<tr><td>Bit 24</td><td>Réservé</td></tr>
<tr><td>Bits 26 à 31</td><td>Réservé</td></tr>
</table>
</div>

## P 9.4.6.2 Ctrl bus sortie impulsions T15

Régler la fréquence de sortie transmise à la borne de sortie 15 lorsque la borne est configurée comme [45] Ctrl par bus au P 9.4.5.1 Fréq.puls./S.born.15.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-100,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>593</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

## P 9.4.6.3 Tempo prédéfinie sortie impulsions T15

Régler la fréquence de sortie transmise à la borne de sortie 15 lorsque la borne est configurée comme [48] Bus Ctrl, tempo au P 9.4.5.1 Fréq.puls./S.born.15 et qu’une temporisation est détectée.

<span id="page-247"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-100,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>594</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
