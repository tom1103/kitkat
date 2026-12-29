# 7.2 Descriptions des avertissements et des alarmes

## AVERTISSEMENT 1, 10 V bas

#### Cause

La tension de la carte de commande est inférieure à 10 V à partir de la borne 50. Réduire la charge de la borne 50, puisque l’alimentation 10 V est surchargée. Maximum 15 mA ou minimum 590 Ω.

Un court-circuit dans un potentiomètre connecté ou un câblage incorrect du potentiomètre peut être à l’origine de ce problème.

#### Dépannage

- Retirer le câble de la borne 50.

- Si l’avertissement s’efface, le problème vient du câblage. Si l’avertissement persiste, remplacer la carte de commande.

## Avertissement/alarme 2, Déf.zéro signal

#### Cause

Cet avertissement ou cette alarme apparaît uniquement s’il/si elle est programmé(e) au paramètre 6-01 Fonction/Tempo60. Le signal sur l’une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d’un câblage rompu ou d’un dispositif défectueux qui envoie le signal.

<span id="page-735"></span>

#### Dépannage

- Vérifier les connexions de toutes les bornes d’entrées analogiques.

   - a. Bornes de la carte de commande 53 et 54 pour les signaux, borne 55 commune.

   - b. Bornes 11 et 12 du VLT<sup>®</sup> General Purpose I/O MCB 101 pour les signaux, borne 10 commune.

   - c. Bornes 1 et 3 et 5 du VLT<sup>®</sup> Analog I/O Option MCB 109 pour les signaux, bornes 2, 4 et 6 communes.

- Vérifier que la programmation du variateur et les réglages du commutateur correspondent au type de signal analogique.

- Effectuer un test de signal des bornes d’entrée.

## AVERTISSEMENT/ALARME 3, 0 moteur conn.

#### Cause

Aucun moteur n’est connecté à la sortie du variateur.

#### Dépannage

- Vérifier la connexion des câbles entre le variateur et le moteur.

## AVERTISSEMENT/ALARME 4, Perte phase s.

#### Cause

Il manque une phase du côté de l’alimentation ou le déséquilibre de la tension réseau est trop élevé. Ce message apparaît aussi en cas de défaut dans le redresseur d’entrée. Les options sont programmées au paramètre 14-12 Fonct.sur désiqui.réseau.

#### Dépannage

- Contrôler la tension et les courants d’alimentation vers le variateur.

## Avertissement 5, Tens.DC Bus Hte

#### Cause

La tension du bus CC est plus élevée que la limite d’avertissement de haute tension. La limite dépend de la tension nominale du variateur. L’unité est encore active.

## Avertissement 6, Tens.CCbus bas

#### Cause

La tension du bus CC est inférieure à la limite d’avertissement de basse tension. La limite dépend de la tension nominale du variateur. L’unité est encore active.

## AVERTISSEMENT/ALARME 7, Surtension CC

#### Cause

Si la tension du bus CC dépasse la limite, le variateur s’arrête au bout d’un moment.

#### Dépannage

- Prolonger le temps de rampe.

- Modifier le type de rampe.

<span id="page-736"></span>

## AVERTISSEMENT/ALARME 8, Soustension CC

#### Cause

Si la tension du bus CC chute en dessous de la limite de sous-tension, le variateur s’arrête après un retard défini. Le retard est fonction de la taille de l’unité.

#### Dépannage

- Vérifier que la tension d’alimentation correspond à la tension du variateur.

- Effectuer un test de la tension d’entrée.

- Effectuer le test du circuit de faible charge.

## AVERTISSEMENT/ALARME 9, Surch.onduleur

#### Cause

Le variateur est sur le point de s’arrêter en raison d’une surcharge (courant trop élevé pendant trop longtemps). Le compteur de la protection thermique électronique de l’onduleur émet un avertissement à 90 % et s’arrête à 100 % avec une alarme. Le variateur ne peut être réinitialisé tant que le compteur n’est pas inférieur à 90 %.

Le défaut survient lorsque le variateur présente une surcharge de plus de 100 % pendant trop longtemps.

#### Dépannage

- Comparer le courant de sortie indiqué sur le LCP avec le courant nominal du variateur.

- Comparer le courant de sortie indiqué sur le LCP avec le courant du moteur mesuré.

- Afficher la charge thermique du variateur sur le LCP et contrôler la valeur. Si la valeur dépasse le courant continu nominal du variateur, le compteur augmente. Si la valeur est inférieure au courant continu nominal du variateur, le compteur diminue.

## AVERTISSEMENT/ALARME 10, Surch.ETR mot.

#### Cause

La protection thermique électronique (ETR) signale que le moteur est trop chaud. Sélectionner, au paramètre 1-90 Protect. thermique mot., si le variateur émet un avertissement ou une alarme lorsque le compteur a atteint 100 %. Le défaut survient lors d’une surcharge de moteur à plus de 100 % pendant trop longtemps.

#### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que le courant du moteur réglé au paramètre 1-24 Courant moteur est correct.

- Vérifier que les données du moteur dans les paramètres 1-20 à 1-25 sont correctement réglées.

- L’exécution d’une AMA au paramètre 1-29 Adaptation auto. au moteur (AMA) adapte plus précisément le variateur au moteur et réduit la charge thermique.

## AVERTISSEMENT/ALARME 11, Surt.therm.mot

#### Cause

Vérifier que la thermistance n’est pas déconnectée. Sélectionner si le variateur émet un avertissement ou une alarme au paramètre 1-90 Protect. thermique mot.

#### Dépannage

- Vérifier si le moteur est en surchauffe.

<span id="page-737"></span>

- l

   - Vérifier si le moteur est en surcharge mécanique.

- En cas d’utilisation de la borne 53 ou 54, vérifier que la thermistance est correctement connectée entre la borne 53 ou 54 (entrée de tension analogique) et la borne 50 (alimentation +10 V). Vérifier aussi que le commutateur de la borne 53 ou 54 est réglé sur tension. Vérifier que le paramètre 1-93 Source Thermistance sélectionne la borne 53 ou 54.

- En cas d’utilisation des bornes 18, 19, 31, 32 ou 33 (entrées digitales), vérifier que la thermistance est correctement connectée entre la borne d’entrée digitale utilisée (seulement PNP entrée digitale) et la borne 50. Sélectionner la borne à utiliser au paramètre 1-93 Source Thermistance.

## AVERTISSEMENT/ALARME 12, Limite couple

#### Cause

Le couple est supérieur à la valeur du paramètre 4-16 Mode moteur limite couple ou du paramètre 4-17 Mode générateur limite couple. Le paramètre 14-25 Délais Al./C.limit ? peut être utilisé pour modifier cela en passant d’une condition d’avertissement uniquement à un avertissement suivi d’une alarme.

#### Dépannage

- Si la limite de couple moteur est dépassée pendant l’accélération, rallonger la rampe d’accélération.

- Si la limite du couple générateur est dépassée pendant la rampe de décélération, rallonger le temps de rampe de décélération.

- Si la limite de couple est atteinte pendant le fonctionnement, augmenter la limite de couple. S’assurer que le système peut fonctionner en toute sécurité à un couple plus élevé.

- Examiner l’application pour chercher d’éventuels appels de courant excessifs sur le moteur.

## AVERTISSEMENT/ALARME 13, Surcourant

#### Cause

La limite de courant de pointe de l’onduleur (environ 200 % du courant nominal) est dépassée. L’avertissement dure environ 1,5 s, après quoi le variateur s’arrête et émet une alarme. Cette panne peut résulter d’une charge dynamique ou d’une accélération rapide avec des charges à forte inertie. Si l’accélération pendant la rampe d’accélération est rapide, la panne peut également se produire après une sauvegarde cinétique. Si la commande étendue du frein mécanique est sélectionnée, un arrêt peut être réinitialisé manuellement.

#### Dépannage

- Couper l’alimentation et vérifier si l’arbre moteur peut tourner.

- Vérifier que la taille du moteur correspond au variateur.

- Vérifier que les données du moteur sont correctes aux paramètres 1-20 à 1-25.

## ALARME 14, Défaut terre

#### Cause

Présence de courant entre la phase de sortie et la terre, soit dans le câble entre le variateur et le moteur, soit dans le moteur lui-même. Les capteurs de courant détectent le défaut de terre en mesurant le courant qui sort du variateur et le courant qui arrive dans le variateur depuis le moteur. Un défaut de terre est émis si l’écart entre les deux courants est trop important. Le courant sortant du variateur doit être identique à celui qui y entre.

#### Dépannage

- Mettre le variateur hors tension et réparer le défaut de terre.

- Rechercher les défauts de terre dans le moteur en mesurant la résistance à la terre des câbles moteur et du moteur à l’aide d’un mégohmmètre.

<span id="page-738"></span>

- Réinitialiser tout décalage potentiel dans les trois capteurs de courant du variateur. Effectuer une initialisation manuelle ou une AMA complète. Cette méthode est plus pertinente après modification de la carte de puissance.

## Alarme 15, HW incomp.

#### Cause

Une option installée n’est pas compatible avec le matériel ou le logiciel actuel de la carte de commande.

#### Dépannage

- Noter la valeur des paramètres suivants et contacter .

   - a. Paramètre 15-40 Type. FC

   - b. Paramètre 15-41 Partie puiss.

   - c. Paramètre 15-42 Tension

   - d. Paramètre 15-43 Version logicielle

   - e. Paramètre 15-45 Code composé var

   - f. Paramètre 15-49 N°logic.carte ctrl.

   - g. Paramètre 15-50 N°logic.carte puis

   - h. Paramètre 15-60 Option montée

   - i. Paramètre 15-61 Version logicielle option (pour chaque emplacement d’option)

## ALARME 16, Court-circuit

#### Cause

Il y a un court-circuit dans le moteur ou le câblage du moteur.

#### Dépannage

**REMARQUE**

#### TENSION DANGEREUSE

Les variateurs de fréquence contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

l L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

- Débrancher le courant avant d’intervenir.

- Mettre le variateur hors tension et réparer le court-circuit.

## AVERTISSEMENT/ALARME 17, Dép.tps.mot ctrl

#### Cause

Pas de communication avec le variateur. L’avertissement est actif uniquement lorsque le paramètre 8-04 Contrôle Fonct.dépas.tps n’est PAS réglé sur [0] Inactif.

Si le paramètre 8-04 Contrôle Fonct.dépas.tps est réglé sur [5] Arrêt et alarme, un avertissement apparaît. Le variateur effectue alors une rampe de décélération jusqu’à l’arrêt et émet une alarme.

#### Dépannage

- Vérifier les connexions sur le câble de communication série.

<span id="page-739"></span>

- Augmenter le paramètre 8-03 Ctrl.Action dépas.tps.

- Vérifier le fonctionnement de l’équipement de communication.

- Vérifier que l’installation est conforme aux exigences CEM.

## AVERTISSEMENT/ALARME 20, Err. entrée t°

#### Cause

La température détectée par le VLT® Sensor Input Option MCB 114 dépasse la limite.

Cet avertissement/alarme est actif uniquement lorsque [5] Arrêt et alarme est sélectionné au paramètre 35-06 Fonct° alarme capteur de t °.

#### Dépannage

- Vérifier également les réglages des paramètres suivants :

   - a. Groupe de paramètres 35-1* Entrée temp.X48/4

   - b. Groupe de paramètres 35-2* Entrée temp.X48/7

   - c. Groupe de paramètres 35-3* Entrée t° X48/10

- Vérifier la température de retour à partir des paramètres suivants :

   - a. Paramètre 18-37 Entrée temp.X48/4

   - b. Paramètre 18-38 Entrée temp.X48/7

   - c. Paramètre 18-39 Entrée t° X48/10

## Avertissement/Alarme 21, Erreur par.

#### Cause

Le paramètre est en dehors de la plage. Le numéro du paramètre est affiché à l’écran.

#### Dépannage

- Régler le paramètre concerné sur une valeur valide.

## AVERTISSEMENT/ALARME 22, Hoist Mechanical Brake

#### Cause

La valeur de cet avertissement/alarme indique le type d’avertissement/alarme.

- 0 = réf. de couple non atteinte avant temporisation (paramètre 2-27 Torque Ramp Up Time).

- 1 = retour de freinage attendu non reçu avant temporisation (paramètre 2-23 Activate Brake Delay, paramètre 2-25 Brake Release Time).

## AVERTISSEMENT 23, Ventil. int.

#### Cause

La fonction d’avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L’avertissement du ventilateur peut être désactivé au paramètre 14-53 Surveillance ventilateur en sélectionnant [0] Désactivé.

Les variateurs équipés de ventilateurs CC comportent un capteur de retour monté dans le ventilateur. Si le ventilateur reçoit un ordre de marche et qu’il n’y a pas de retour du capteur, cet avertissement apparaît. Pour les variateurs équipés de ventilateurs CA, la tension en direction du ventilateur est contrôlée.

#### Dépannage

- Effectuer un cycle de puissance pour que le ventilateur fonctionne correctement.

<span id="page-740"></span>

- Effectuer un cycle de puissance sur le variateur et vérifier que le ventilateur fonctionne brièvement au démarrage.

- Vérifier les capteurs sur la carte de commande.

## Avertissement 24, Ventil. ext.

#### Cause

La fonction d’avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L’avertissement du ventilateur peut être désactivé au paramètre 14-53 Surveillance ventilateur en sélectionnant [0] Désactivé.

Les variateurs équipés de ventilateurs CC comportent un capteur de retour monté dans le ventilateur. Si le ventilateur reçoit un ordre de marche et qu’il n’y a pas de retour du capteur, cet avertissement apparaît. Pour les variateurs équipés de ventilateurs CA, la tension en direction du ventilateur est contrôlée.

#### Dépannage

- Vérifier que le ventilateur fonctionne correctement.

- Effectuer un cycle de puissance sur le variateur et vérifier que le ventilateur fonctionne brièvement au démarrage.

- Vérifier les capteurs sur le radiateur.

## AVERTISSEMENT 25, Court-circuit résistance de freinage

#### Cause

La résistance de freinage est contrôlée en cours de fonctionnement. En cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur continue de fonctionner, mais sans la fonction de freinage.

#### Dépannage

- Mettre le variateur hors tension et remplacer la résistance de freinage (voir le paramètre 2-15 Contrôle freinage).

## AVERTISSEMENT/ALARME 26, Limite puissance résistance freinage

#### Cause

La puissance transmise à la résistance de freinage est calculée comme une valeur moyenne portant sur les 120 dernières secondes de fonctionnement. Le calcul se base sur la tension du bus CC et sur la valeur de la résistance de freinage définie dans le paramètre 2-16 Courant max. frein CA. L’avertissement est actif lorsque la puissance de freinage dissipée est supérieure à 90 % de la puissance de la résistance de freinage. Si [2] Alarme est sélectionné au paramètre 2-13 Frein Res Therm, le variateur s’arrête une fois que la puissance de freinage dissipée atteint 100 %.

#### Dépannage

- Réduire l’énergie de freinage en diminuant la vitesse ou en allongeant le temps de rampe.

## AVERTISSEMENT/ALARME 27, Brake Chopper Fault

#### Cause

La résistance de freinage est contrôlée en cours de fonctionnement. En cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur est toujours opérationnel mais puisque le transistor de freinage a été court-circuité, une puissance élevée sera transmise à la résistance de freinage même si elle est inactive.

#### Dépannage

- Mettre le variateur hors tension et retirer la résistance de freinage.

<span id="page-741"></span>

## AVERTISSEMENT/ALARME 28, Échec test frein

#### Cause

La résistance de freinage n’est pas connectée ou ne marche pas.

#### Dépannage

- Vérifier le paramètre 2-15 Contrôle freinage.

## ALARME 29, Heat Sink Temp

#### Cause

La température maximale du radiateur est dépassée. L’erreur de température n’est pas réinitialisée tant que la température ne tombe pas en dessous d’une température de radiateur définie. Les points d’arrêt et de réinitialisation diffèrent selon la puissance du variateur.

#### Dépannage

Vérifier les conditions suivantes :

- La température ambiante est trop élevée.

- Les câbles du moteur sont trop longs.

- Le dégagement pour le débit d’air au-dessus et en dessous du variateur est inapproprié.

- Le débit d’air est entravé autour du variateur.

- Le ventilateur du radiateur est endommagé.

- Le radiateur est sale.

## ALARME 30, Phase U abs.

#### Cause

**REMARQUE**

#### TENSION DANGEREUSE

Les variateurs de fréquence contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

l L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

La phase moteur U entre le variateur et le moteur est absente.

#### Dépannage

- Mettre le variateur hors tension et vérifier la phase moteur U.

<span id="page-742"></span>

## ALARME 31, Phase V abs.

#### Cause

**REMARQUE**

#### TENSION DANGEREUSE

Les variateurs de fréquence contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

l L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

La phase moteur V entre le variateur et le moteur est absente.

#### Dépannage

- Mettre le variateur hors tension et vérifier la phase moteur V.

## ALARME 32, Phase W abs.

#### Cause

**REMARQUE**

#### TENSION DANGEREUSE

Les variateurs de fréquence contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

l L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

La phase moteur W entre le variateur et le moteur est absente.

#### Dépannage

- Mettre le variateur hors tension et vérifier la phase moteur W.

## ALARME 33, Erreur charge

#### Cause

Trop de mises sous tension se sont produites dans une courte période.

#### Dépannage

- Laisser l’unité refroidir jusqu’à la température de fonctionnement.

- Vérifier les pannes potentielles de mise à la terre du bus CC.

## AVERTISSEMENT/ALARME 34, Défaut com.bus

#### Cause

Le bus de terrain sur la carte d’option communication ne fonctionne pas.

#### Dépannage

- Vérifier la carte d’option communication du bus de terrain.

<span id="page-743"></span>

## ALARME 35, Erreur option

#### Cause

Le bus de terrain ou l’option B détecte des erreurs internes.

#### Dépannage

- Contacter le fournisseur local.

## AVERTISSEMENT/ALARME 36, Panne secteur

#### Cause

Cet avertissement/alarme est uniquement actif si la tension d’alimentation du variateur est perdue et si le paramètre 14-10 Panne secteur n’est pas réglé sur [0] Pas de fonction.

#### Dépannage

- Vérifier les fusibles correspondant au variateur et l’alimentation réseau sur l’unité.

## ALARME 38, Erreur interne

#### Cause

Lorsqu’une erreur interne se produit, un numéro de code s’affiche.

**Tableau 85: Liste des erreurs internes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° défaut</strong></th><th><strong>Cause</strong></th><th><strong>Solution</strong></th></tr>
<tr><td>0</td><td>Impossible d’initialiser le port série.</td><td>Contacter le fournisseur Danfoss ou le service technique Danfoss.</td></tr>
<tr><td>256-258</td><td>Les données EEPROM de puissance sont incor-rectes ou obsolètes.</td><td>Remplacer la carte de puissance.</td></tr>
<tr><td>512-519</td><td>Erreur interne.</td><td>Contacter le fournisseur Danfoss ou le service technique Danfoss.</td></tr>
<tr><td>783</td><td>Valeur du paramètre hors limites min./max.</td><td>Régler la valeur du paramètre pour qu’elle corresponde aux li-mites.</td></tr>
<tr><td>1024-1284</td><td>Erreur interne.</td><td>Contacter le fournisseur Danfoss ou le service technique Danfoss.</td></tr>
<tr><td>1299</td><td>Logiciel option A trop ancien.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version.</td></tr>
<tr><td>1300</td><td>Logiciel option B trop ancien.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version.</td></tr>
<tr><td>1302</td><td>Logiciel option C1 trop ancien.</td><td>Mettre à jour le logiciel du variateur en passant à la toute dernière version.</td></tr>
<tr><td>1315</td><td>Logiciel option A non pris en charge/non auto-risé.</td><td>La version logicielle de l’option ou la variante du bus de terrain n’est pas compatible avec le logiciel du variateur.</td></tr>
<tr><td>1316</td><td>Logiciel option B non pris en charge/non auto-risé.</td><td>La version logicielle de l’option ou la variante du bus de terrain n’est pas compatible avec le logiciel du variateur.</td></tr>
<tr><td>1318</td><td>Logiciel option C1 non pris en charge/non auto-risé.</td><td>La version logicielle de l’option ou la variante du bus de terrain n’est pas compatible avec le logiciel du variateur.</td></tr>
<tr><td>1379-2819</td><td>Erreur interne.</td><td>Contacter le fournisseur Danfoss ou le service technique Danfoss.</td></tr>
<tr><td>1792</td><td>Réinitialisation matérielle du processeur de si-gnal numérique.</td><td></td></tr>
</table>
</div>

<span id="page-744"></span>

**Tableau 85: Liste des erreurs internes -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° défaut</strong></th><th><strong>Cause</strong></th><th><strong>Solution</strong></th></tr>
<tr><td>1793</td><td>Paramètres dérivés du moteur non transférés cor-rectement au processeur de signal numérique.</td><td></td></tr>
<tr><td>1794</td><td>Données de puissance non transférées correcte-ment au processeur de signal numérique lors de la mise sous tension.</td><td></td></tr>
<tr><td>1795</td><td>Le processeur de signal numérique a reçu trop de télégrammes SPI inconnus. Le variateur de fré-quence utilise aussi ce code de défaut si le MCO ne s’allume pas correctement.</td><td>Vérifier si la protection CEM est défaillante et si mise à la terre est inappropriée.</td></tr>
<tr><td>1796</td><td>Erreur copie RAM.</td><td></td></tr>
<tr><td>2561</td><td></td><td>Remplacer la carte de commande.</td></tr>
<tr><td>2820</td><td>Dépassement de pile LCP.</td><td></td></tr>
<tr><td>2821</td><td>Dépassement port série.</td><td></td></tr>
<tr><td>2822</td><td>Dépassement port USB</td><td></td></tr>
<tr><td>3072-5122</td><td>Valeur de paramètre hors limites.</td><td>Régler la valeur du paramètre pour qu’elle corresponde aux li-mites.</td></tr>
<tr><td>5123</td><td>Option A : matériel incompatible avec celui de la carte de commande.</td><td>Changer le matériel du bus de terrain ou de la carte de com-mande.</td></tr>
<tr><td>5124</td><td>Option B : matériel incompatible avec celui de la carte de commande.</td><td>Changer le matériel du bus de terrain ou de la carte de com-mande.</td></tr>
<tr><td>5125</td><td>Option C0 : matériel incompatible avec celui de la carte de commande.</td><td>Changer le matériel du bus de terrain ou de la carte de com-mande.</td></tr>
<tr><td>5126</td><td>Option C1 : matériel incompatible avec celui de la carte de commande.</td><td>Changer le matériel du bus de terrain ou de la carte de com-mande.</td></tr>
<tr><td>5376-6231</td><td>Erreur interne.</td><td>Contacter le fournisseur Danfoss ou le service technique Danfoss.</td></tr>
</table>
</div>

#### Dépannage

- Consulter le tableau ci-dessus pour connaître les causes et les solutions possibles aux différentes erreurs internes. Si le défaut persiste, contacter le fournisseur ou le service technique pour obtenir de l’aide.

## ALARME 39, Capteur radiatr

#### Cause

Pas de retour du capteur de température du radiateur. Le signal du capteur thermique IGBT n’est pas disponible sur la carte de puissance.

#### Dépannage

- Contrôler le câble plat entre la carte de puissance et la carte de commande de gâchette.

- Rechercher une éventuelle carte de puissance défectueuse.

- Rechercher une éventuelle carte de commande de gâchette défectueuse.

## AVERTISSEMENT 40, Surcharge T27

#### Dépannage

- Vérifier la charge connectée à la borne 27 ou supprimer le raccordement en court-circuit.

<span id="page-745"></span>

- Vérifier le paramètre 5-00 Mode E/S digital et le paramètre 5-01 Mode born.27.

## AVERTISSEMENT 41, Surcharge T29

#### Dépannage

- Vérifier la charge connectée à la borne 29 ou supprimer le raccordement en court-circuit.

- Vérifier le paramètre 5-00 Mode E/S digital et le paramètre 5-02 Mode born.29.

## AVERTISSEMENT 42, Surcharge X30/6-7

#### Dépannage, X30/6

- Vérifier la charge connectée à la borne ou supprimer le raccordement en court-circuit.

- Vérifier le paramètre 5-32 S.digit.born. X30/6 (MCB 101) (VLT® General Purpose I/O MCB 101).

#### Dépannage, X30/7

- Vérifier la charge connectée à la borne ou supprimer le raccordement en court-circuit.

- Vérifier le paramètre 5-33 S.digit.born. X30/7 (MCB 101) (VLT® General Purpose I/O MCB 101).

## AVERTISSEMENT 43, Alim. ext.

#### Cause

Le VLT® Extended Relay Option MCB 113 est monté sans alimentation 24 V CC. Sélectionner l’une des options dans la liste de dépannage.

#### Dépannage

- Connecter une alimentation externe 24 V CC.

- Spécifier qu’aucune alimentation externe n’est utilisée en réglant le paramètre 14-80 Option alimentée par 24 V CC externe sur [0] Non. Une modification du paramètre 14-80 Option alimentée par 24 V CC externe nécessite un cycle de puissance.

## ALARME 45, Défaut terre 2

#### Cause

Un défaut de terre s’est produit.

#### Dépannage

- S’assurer que la mise à la terre est correcte et rechercher d’éventuelles connexions desserrées.

- Vérifier que la taille des câbles est adaptée.

- Examiner les câbles du moteur pour chercher d’éventuels courts-circuits ou courants de fuite.

## ALARME 46, Alim. carte puis.

#### Cause

Alimentation de la carte de puissance hors plage. Autre raison potentielle : ventilateur de radiateur défectueux. Il existe 3 alimentations générées par l’alimentation du mode de commutation (SMPS) de la carte de puissance :

- 24 V

- 5 V

- ± 18 V

Lorsque l’alimentation est fournie par le VLT® 24 V DC Supply MCB 107, seules les alimentations 24 V et 5 V sont surveillées. Lorsqu’elles sont alimentées par une tension réseau triphasée, les trois alimentations sont surveillées.

<span id="page-746"></span>

#### Dépannage

- Rechercher une éventuelle carte de puissance défectueuse.

- Rechercher une éventuelle carte de commande défectueuse.

- Rechercher une éventuelle carte option défectueuse.

- Si une alimentation 24 V CC est utilisée, vérifier qu’elle est correcte.

- Rechercher un éventuel ventilateur de radiateur défectueux.

## ALARME 47, Alim.24 V bas

#### Cause

La tension 24 V CC est mesurée sur la carte de commande. Cela se produit lorsque la tension détectée à la borne 12 est inférieure à 18 V.

#### Dépannage

- Vérifier la carte de commande et la charge connectée.

## ALARME 48, Alim 1,8 V bas

#### Cause

L’alimentation 1,8 V CC utilisée sur la carte de commande se situe en dehors des limites admises. L’alimentation est mesurée sur la carte de commande.

#### Dépannage

- Rechercher une éventuelle carte de commande défectueuse.

- Si une option est installée, rechercher une éventuelle surtension.

## AVERTISSEMENT 49, LIMITE VIT.

#### Cause

L’avertissement s’affiche lorsque la vitesse ne se trouve pas dans la plage spécifiée dans le paramètre 4-12 Vitesse moteur limite basse [Hz] et dans le paramètre 4-14 Vitesse moteur limite haute [Hz].

#### Dépannage

- Vérifier si le système a fonctionné en dehors de la plage de vitesse.

- Vérifier que le paramètre 4-12 Vitesse moteur limite basse [Hz] et le paramètre 4-14 Vitesse moteur limite haute [Hz] sont correctement réglés.

## ALARME 50, Étalonnage AMA

#### Cause

Une erreur d’étalonnage s’est produite.

#### Dépannage

- Contacter un fournisseur ou le service technique .

## ALARME 51, AMA Vérif. Unom et Inom

#### Cause

Les réglages de la tension, du courant et de la puissance du moteur sont erronés.

<span id="page-747"></span>

#### Dépannage

- Vérifier les réglages du paramètre 1-20 au paramètre 1-25.

## ALARME 52, AMA I nom. bas

#### Cause

Le courant du moteur est trop bas.

#### Dépannage

- Vérifier le réglage du paramètre 1-24 Courant moteur.

## ALARME 53, AMA Moteur trop gros

#### Cause

Le moteur est trop gros pour réaliser l’AMA.

#### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Données moteur.

## ALARME 54, AMA Moteur trop petit

#### Cause

Le moteur utilisé est trop petit pour réaliser l’AMA.

#### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Données moteur.

## ALARME 55, AMA hors gam.

#### Cause

L’AMA ne peut pas fonctionner, car les valeurs des paramètres du moteur ne sont pas dans la plage admissible.

#### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Données moteur.

## ALARME 56, Interrup. AMA

#### Cause

L’AMA est interrompue manuellement.

#### Dépannage

- Redémarrer l’étalonnage AMA.

## ALARME 57, AMA dépas.tps

#### Cause

Temporisation de l’AMA.

#### Dépannage

- Essayer de relancer l’AMA. Des tentatives successives peuvent surchauffer le moteur.

<span id="page-748"></span>

## ALARME 58, AMA déf. Int.

#### Cause

Une erreur interne de l’AMA se produit.

#### Dépannage

- Contacter un fournisseur local.

## AVERTISSEMENT 59, Limite courant

#### Cause

Le courant est supérieur à la valeur du paramètre 4-18 Limite courant.

#### Dépannage

- Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

- Augmenter la limite de courant si nécessaire. S’assurer que le système peut fonctionner de manière sûre à une limite supérieure.

## ALARME 60, Verrouillage ext.

#### Cause

Un signal d’entrée digitale indique une condition de défaut externe au variateur. Un verrouillage externe a ordonné au variateur de s’arrêter.

#### Dépannage

- Supprimer la condition de défaut externe.

- Pour reprendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage ext.

- Réinitialiser le variateur.

## AVERTISSEMENT/ALARME 61, Err. traînée

#### Cause

Erreur entre la vitesse calculée et la mesure de vitesse provenant du dispositif de retour.

#### Dépannage

- Vérifier les réglages pour l’avertissement/l’alarme/la désactivation dans le paramètre 4-30 Motor Feedback Loss Function.

- Définir l’erreur acceptable au paramètre 4-31 Motor Feedback Speed Error.

- Définir le temps de perte du signal de retour acceptable au paramètre 4-32 Motor Feedback Loss Timeout.

## AVERTISSEMENT/ALARME 62, Lim.fréq. sortie

#### Cause du mode Flux

Si la fréquence de sortie atteint la valeur définie au paramètre 4-19 Frq.sort.lim.hte, le variateur émet un avertissement. L’avertissement cesse lorsque la sortie descend sous la limite maximale. Si le variateur ne peut pas limiter la fréquence, il s’arrête et émet une alarme. Cela peut se produire dans le mode flux si le variateur perd le contrôle du moteur.

#### Dépannage du mode Flux

- Rechercher les causes possibles dans l’application. Le couple résistant peut être trop important pour entraîner le moteur à une vitesse élevée.

<span id="page-749"></span>

- Augmenter la limite de fréquence de sortie. S’assurer que le système peut fonctionner de manière sûre à une fréquence de sortie supérieure.

#### Cause du mode VVC TCL

La limite de fréquence de sortie est atteinte et la référence de couple est déclassée. Si le système est conçu pour réduire la vitesse au moyen de la fonction de vitesse limite, l’avertissement signifie uniquement que la vitesse limite est active.

#### Dépannage du mode VVC TCL

- La vitesse du système dépasse la vitesse limite. Dans ce cas, régler la vitesse du système ou la vitesse limite.

- Si la fonction de vitesse limite est utilisée pour commander la vitesse du système, l’avertissement peut être ignoré.

## ALARME 63, Frein méca. bas

#### Cause

Le courant réel du moteur n’a pas dépassé le courant d’activation du frein au cours du retard du démarrage.

## AVERTISSEMENT 64, LIMITE TENSION

#### Cause

La combinaison charge et vitesse exige une tension du moteur supérieure à la tension du bus CC réelle.

#### Dépannage

- Vérifier si l’entrée réseau n’est pas assez élevée.

- Vérifier si la fréquence de sortie est nettement supérieure à la fréquence nominale du moteur.

## AVERTISSEMENT/ALARME 65, Ctrl T° carte

#### Cause

La température de désactivation de la carte de commande a dépassé la limite supérieure.

#### Dépannage

- Vérifier que la température ambiante de fonctionnement respecte bien les limites définies.

- Vérifier le fonctionnement du ventilateur.

- Vérifier la carte de commande.

## Avertissement 66, Temp rad. basse

#### Cause

Le variateur est trop froid pour fonctionner. Cet avertissement se base sur le capteur de température du module IGBT.

#### Dépannage

- Augmenter la température ambiante de l’unité.

- Fournir une faible quantité de courant au variateur chaque fois que le moteur est arrêté en réglant le paramètre 2-00 I maintien/ préchauff.CC sur 5 % et le paramètre 1-80 Fonction à l’arrêt.

## ALARME 67, Modif. option

#### Cause

Une ou plusieurs options ont été ajoutées ou supprimées depuis la dernière mise hors tension.

<span id="page-750"></span>

#### Dépannage

- Vérifier que le changement de configuration est intentionnel et réinitialiser l’unité.

## ALARME 68, Arrêt sécurité

#### Cause

La fonction Safe Torque Off (STO) a été activée.

#### Dépannage

- Pour reprendre le fonctionnement normal, appliquer 24 V CC à la borne 37, puis envoyer un signal de réinitialisation via le bus, une E/S digitale ou en appuyant sur [Reset].

## ALARME 69, T° carte puis.

#### Cause

La température interne a dépassé les limites de fonctionnement autorisées.

#### Dépannage

- Vérifier que la température ambiante de fonctionnement respecte bien les limites définies.

- Rechercher d’éventuels filtres bouchés.

- Vérifier le fonctionnement du ventilateur.

- Vérifier la carte de puissance.

## ALARME 70, ConfigFCprohibé

#### Cause

La carte de commande et la carte de puissance sont incompatibles.

#### Dépannage

- Contacter le fournisseur avec le code de type indiqué sur la plaque signalétique de l’unité et les références des cartes pour vérifier la compatibilité.

## ALARME 71, Arrêt de sécu PTC 1

#### Cause

Étant donné que le moteur est trop chaud, le VLT® PTC Thermistor Card MCB 112 a activé Safe Torque Off (STO).

#### Dépannage

- Une fois que la température du moteur atteint un niveau acceptable et que l’entrée digitale provenant du MCB 112 est désactivée, réaliser l’une des opérations suivantes :

   - envoyer un signal de reset via le bus ou l’E/S digitale ;

   - appuyer sur [Reset].

## ALARME 72, Panne danger

#### Cause

Safe Torque Off (STO) avec alarme verrouillée. Une combinaison inattendue d’ordres STO s’est produite.

#### Dépannage

- Le VLT® PTC Thermistor Card MCB 112 active la borne X44/10, mais la fonction STO n’est pas activée.

<span id="page-751"></span>

- Le MCB 112 est le seul dispositif utilisant la fonction STO (spécifié via [4] Alarme PTC 1 ou [5] Avertissement PTC 12 au paramètre 5-19 Arrêt de sécurité borne 37). La fonction STO est activée, mais X44/10 ne l’est pas.

## AVERTISSEMENT 73, Arrêt redém. auto

## Cause

La fonction STO est activée.

## Dépannage

- Avec l’activation du redémarrage automatique, le moteur peut démarrer à la suppression de la panne.

## AVERTISSEMENT 76, Config alim.

## Cause

Le nombre requis d’unités d’alimentation ne correspond pas au nombre détecté d’unités d’alimentation actives.

## Dépannage

- Lors du remplacement d’un module variateur, cet avertissement peut se produire si les données spécifiques à la puissance dans la carte de puissance du module ne correspondent pas au reste du variateur. Confirmer que la pièce détachée et sa carte de puissance ont le bon code produit.

## AVERTISSEMENT 77, M puiss. réduit

## Cause

Le variateur fonctionne en puissance réduite (c’est-à-dire à un niveau inférieur au nombre autorisé de sections d’onduleur). L’avertissement est émis et reste actif lors du cycle de puissance du variateur avec moins d’onduleurs.

## ALARME 79, ConfigPSprohib

## Cause

Code produit incorrect ou absence de la carte de mise à l’échelle. Le connecteur MK102 n’a pas pu être installé sur la carte de puissance.

## ALARME 80, Drive Initialized to Default Value

## Cause

Les réglages des paramètres sont initialisés aux réglages par défaut après un reset manuel.

## Dépannage

- Réinitialiser l’unité pour supprimer l’alarme.

## ALARME 81, CSIV corrompu

## Cause

Erreurs de syntaxe dans le fichier CSIV.

## ALARME 82, Err.par. CSIV

## Cause

Échec CSIV pour lancer un paramètre.

<span id="page-752"></span>

## ALARME 88, Option Detection

## Cause

Une nouvelle configuration d’option a été détectée.

## Dépannage

- Régler le paramètre 14-89 Option Detection sur [1] Enable Option Change et effectuer un cycle de puissance sur le variateur pour accepter la nouvelle configuration.

## AVERTISSEMENT/ALARME 90, Surv. codeur

## Cause

Une défaillance du signal de retour est détectée par l’option B.

## ALARME 91, Analog Input 54 Wrong Settings

## Dépannage

- Désactiver le commutateur S202 (entrée tension) en présence d’un capteur KTY connecté à la borne d’entrée analogique 54.

## AVERTISSEMENT/ALARME 92, Abs. de débit

## Cause

Un état d’absence de débit a été détecté dans le système. Le paramètre 22-23 Fonct. abs débit est réglé sur alarme.

## Dépannage

- Dépanner le système et réinitialiser le variateur une fois le défaut corrigé.

## AVERTISSEMENT/ALARME 93, Pompe à sec

## Cause

Une condition d’absence de débit dans le système alors que le variateur fonctionne à grande vitesse peut indiquer une pompe à sec. Le paramètre 22-26 Fonct.pompe à sec est réglé sur avertissement ou alarme.

## Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

## AVERTISSEMENT/ALARME 94, Fin de courbe

## Cause

Le retour est inférieur à la consigne. Cela peut indiquer une fuite dans le système. Le paramètre 22-50 Fonction fin de courbe est réglé sur avertissement ou alarme.

## Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

<span id="page-753"></span>

## AVERTISSEMENT/ALARME 95, Courroie cassée

## Cause

Le couple est inférieur au niveau de couple défini pour une absence de charge indiquant une courroie cassée. Le paramètre 22-60 Fonct.courroi.cassée est réglé pour émettre une alarme.

## Dépannage

- Réparer le système et réinitialiser le variateur une fois la panne corrigée.

## AVERTISSEMENT 96, Démar. retardé

## Cause

Le démarrage du moteur a été retardé en raison de la protection contre les cycles courts. Le paramètre 22-76 Tps entre 2 démarrages est activé.

## Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

## AVERTISSEMENT 97, Arrêt retardé

## Cause

L’arrêt du moteur a été retardé en raison de la protection contre les cycles courts. Le paramètre 22-76 Tps entre 2 démarrages est activé.

## Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

## AVERTISSEMENT 98, Déf.horloge

## Cause

L’heure n’est pas réglée ou l’horloge RTC est en panne.

## Dépannage

- Réinitialiser l’horloge au paramètre 0-70 Régler date&heure.

## ALARME 99, Rotor verrouill

## Cause

Le rotor est verrouillé. Il n’est activé que pour le contrôle de moteur PM.

## Dépannage

- Vérifier si l’arbre moteur est verrouillé.

- Vérifier si le courant de démarrage déclenche la limite de courant définie au paramètre 4-18 Limite courant.

- Vérifier si cela augmente la valeur du paramètre 30-23 Tps détect° rotor bloqué [s].

<span id="page-754"></span>

## AVERTISSEMENT/ALARME 104, Mixing Fan Fault

## Cause

Le ventilateur ne fonctionne pas. La surveillance du ventilateur contrôle que le ventilateur tourne à la mise sous tension ou à chaque fois que le ventilateur de mélange est activé. L’erreur liée au ventilateur de mélange peut être configurée comme un avertissement ou une alarme au paramètre 14-53 Surveillance ventilateur.

## Dépannage

- Effectuer un cycle de puissance sur le variateur pour déterminer si l’avertissement/alarme revient.

## AVERTISSEMENT/ALARME 122, Mot. Rotat. Unexp.

## Cause

Le variateur réalise une fonction qui nécessite l’arrêt du moteur, par exemple, maintien CC pour moteurs PM.

## ALARME 144, Inrush Supply

## Cause

Une tension d’alimentation sur la carte de précharge/inrush est hors plage.

## Dépannage

- Voir la valeur rapportée du résultat du champ des bits pour plus de détails.

   - a. Bit 2 : Vcc élevé

   - b. Bit 3 : Vcc bas

   - c. Bit 4 : Vdd élevé

   - d. Bit 5 : Vdd bas

## ALARME 145, External SCR Disable

## Cause

L’alarme indique un déséquilibre de la tension du condensateur du bus CC de la série.

## AVERTISSEMENT/ALARME 146, Mains Voltage

## Cause

La tension réseau n’est pas dans la plage de fonctionnement valide.

## Dépannage

- Voir les valeurs rapportées suivantes pour plus de détails.

   - a. Tension trop basse : 0 = R-S, 1 = S-T, 2 = T-R

   - b. Tension trop élevée : 3 = R-S, 4 = S-T, 5 = T-R

## AVERTISSEMENT/ALARME 147, Mains Frequency

## Cause

La fréquence réseau n’est pas dans la plage de fonctionnement valide.

<span id="page-755"></span>

## Dépannage

- Les valeurs rapportées suivantes fournissent plus de détails :

   - a. 0 : fréquence trop basse

   - b. 1 : fréquence trop élevée

## AVERTISSEMENT/ALARME 148, System Temp

## Cause

Au moins une mesure de la température du système est trop élevée.

## AVERTISSEMENT/ALARME 154, Surcharge s.dig.

## Cause

Surcharge d’une sortie digitale.

## AVERTISSEMENT 163, ATEX ETR Cur.Lim.Warning

## Cause

Le variateur a dépassé la courbe caractéristique pendant plus de 50 s. L’avertissement est activé à 83 % et désactivé à 65 % de la surcharge thermique autorisée.

## Alarme 164, ATEX ETR Cur.Lim.Alarm

## Cause

Un fonctionnement au-dessus de la courbe caractéristique pendant plus de 60 s au cours d’une période de 600 s a activé l’alarme et le variateur s’arrête.

## AVERTISSEMENT 165, ATEX ETR Freq.Lim.Warning

## Cause

Le variateur a fonctionné plus de 50 s en dessous de la fréquence minimale autorisée (paramètre 1-98 ATEX ETR Interpol. Points.Freq.).

## ALARME 166, ATEX ETR Freq.Lim.Alarm

## Cause

Le variateur a fonctionné plus de 60 s au cours d’une période de 600 s en dessous de la fréquence minimale autorisée (paramètre 1-98 ATEX ETR Interpol. Points. Freq.).

## AVERTISSEMENT 200, M incendie actif

Le mode incendie a été activé.

## Dépannage

- L’avertissement s’efface lorsque le mode incendie est supprimé.

- Voir les données du mode incendie dans le journal des alarmes.

## AVERTISSEMENT 201, M incend. a été actif

## Dépannage

- Effectuer un cycle de puissance sur l’unité pour supprimer l’avertissement. Voir les données du mode incendie dans le journal des alarmes.

<span id="page-756"></span>

## AVERTISSEMENT 202, Hors lim.incendi

## Cause

Le mode incendie a supprimé une ou plusieurs alarmes annulant la garantie.

## Dépannage

- Effectuer un cycle de puissance sur l’unité pour supprimer l’avertissement.

- Voir les données du mode incendie dans le journal des alarmes.

## AVERTISSEMENT 202, Hors lim.incendi

En cas de fonctionnement en mode incendie, une ou plusieurs conditions d’alarme ont été ignorées alors qu’elles auraient normalement dû arrêter l’unité. Le fonctionnement dans cette condition annule la garantie de l’unité.

## Dépannage

- Effectuer un cycle de puissance sur l’unité pour supprimer cet avertissement. Voir les données du mode incendie dans le journal des alarmes.

## AVERTISSEMENT 203, Moteur manqnt

## Cause

Une situation de sous-charge de plusieurs moteurs est détectée. Cet avertissement indique qu’un moteur est manquant.

## Dépannage

- Vérifier que le système fonctionne correctement.

## AVERTISSEMENT 204, Rotor verrouill

## Cause

Une condition de surcharge est détectée pour un variateur utilisant plusieurs moteurs. Cet avertissement indique un rotor bloqué.

## Dépannage

- Vérifier que le moteur fonctionne correctement.

## AVERTISSEMENT 220, Configuration File Version not Supported

## Cause

Le variateur ne prend pas en charge la version de fichier de configuration actuelle. La personnalisation est annulée.

## ALARME 243, Frein IGBT

## Cause

L’alarme ne concerne que les systèmes multi-variateurs. Elle est équivalente à l’alarme 27, Brake chopper fault. La valeur rapportée dans le journal des alarmes indique le module variateur à l’origine de l’alarme. Ce défaut d’IGBT peut être causé par l’un des points suivants :

- Le fusible CC a grillé.

- Le cavalier de frein n’est pas en position.

- Le commutateur Klixon s’est ouvert en raison d’une surchauffe de la résistance de freinage.

- Indication du module variateur à l’origine de l’alarme :

- 1 = module variateur gauche.

- 2 = deuxième module variateur en partant de la gauche.

<span id="page-757"></span>

- 3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules).

- 4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules).

## ALARME 244, Temp. radiateur

## Cause

La température maximum du radiateur a été dépassée. L’erreur de température ne peut pas être réinitialisée tant que la température ne tombe pas en dessous de la température de radiateur définie. Les points d’arrêt et de réinitialisation diffèrent selon la puissance. Cette alarme équivaut à l’alarme 29, Power module temp.

## Dépannage

- Vérifier les points suivants :

   - a. la température ambiante est trop élevée ;

   - b. les câbles moteur sont trop longs ;

   - c. le dégagement pour le débit d’air au-dessus ou en dessous du variateur de fréquence est inapproprié ;

   - d. le débit d’air est entravé autour de l’unité ;

   - e. Le ventilateur du radiateur est endommagé.

   - f. Le radiateur est sale.

## ALARME 245, Capteur radiatr

## Cause

Pas de retour du capteur de température du radiateur. Ce signal du capteur thermique IGBT n’est pas disponible sur la carte de puissance. Cette alarme équivaut à l’alarme 39, Capteur radiatr.

La valeur rapportée dans le journal des alarmes indique le module de puissance à l’origine de l’alarme :

- 1 = module variateur gauche.

- 2 = deuxième module variateur en partant de la gauche.

- 3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules).

- 4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules).

## Dépannage

- Vérifier la carte de puissance.

- Vérifier la carte de commande de gâchette.

- Contrôler le câble plat entre la carte de puissance et la carte de commande de gâchette.

## ALARME 246, Alim. carte puis.

## Cause

Alimentation de la carte de puissance hors plage. L’alarme ne concerne que les systèmes multi-variateurs. Elle est équivalente à l’alarme 46, Alim. carte puis.

La valeur rapportée dans le journal des alarmes indique le module de puissance à l’origine de l’alarme :

- 1 = module variateur gauche.

- 2 = deuxième module variateur en partant de la gauche.

- 3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules).

- 4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules).

<span id="page-758"></span>

## ALARME 247, T° carte puis.

## Cause

L’alarme ne concerne que les systèmes multi-variateurs. Elle est équivalente à l’alarme 69, Alim. carte puis.

La valeur rapportée dans le journal des alarmes indique le module de puissance à l’origine de l’alarme :

- 1 = module variateur gauche.

- 2 = deuxième module variateur en partant de la gauche.

- 3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules).

- 4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules).

## ALARME 248, ConfigPSprohib

## Cause

L’alarme ne concerne que les systèmes multi-variateurs. Elle est équivalente à l’alarme 79, ConfigPSprohib.

La valeur rapportée dans le journal des alarmes indique le module de puissance à l’origine de l’alarme :

- 1 = module variateur gauche.

- 2 = deuxième module variateur en partant de la gauche.

- 3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules).

- 4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules).

## Dépannage

- Vérifier les cartes de mise à l’échelle du courant sur la MDCIC

## AVERTISSEMENT 249, T° basse redres

## Cause

La température du radiateur du redresseur est trop basse, ce qui indique que le capteur de température peut être détecté.

## AVERTISSEMENT 250, Nouvelle pièce

## Cause

Un composant du système variateur a été remplacé.

## Dépannage

- Saisir le numéro de série et le code de type pour annuler l’état d’alarme verrouillée après un cycle de puissance.

## AVERTISSEMENT 251, Nouv. code type

## Cause

La carte de puissance ou d’autres composants ont été remplacés, et le code de type a changé.

## Dépannage

- Réinitialiser le variateur pour un fonctionnement normal.

<span id="page-759"></span>

## ALARME 421, FPC Temp

## Cause

Une panne causée par le capteur de température intégré est détectée sur la carte de puissance du ventilateur. Les valeurs rapportées identifient la carte de puissance du ventilateur qui a détecté le défaut.

## Dépannage

- Vérifier le câblage.

- Vérifier le capteur de température intégré.

- Remplacer la carte de puissance du ventilateur.

## ALARME 423, FPC Updating

## Cause

L’alarme est générée lorsque la carte de puissance du ventilateur signale un PUD non valide. La carte de commande tente de mettre à jour le PUD. Une alarme peut en résulter en fonction de la mise à jour. Voir l’alarme 424, FPC Update Successful et l’alarme 425, FPC Update Failure.

## ALARME 424, FPC Update Successful

## Cause

Cette alarme est générée lorsque la carte de commande a bien mis à jour le PUD de la carte de puissance du ventilateur.

## Dépannage

- Appuyer sur [Reset] pour arrêter l’alarme.

## ALARME 425, FPC Update Failure

## Cause

Cette alarme est générée après l’échec de mise à jour du PUD de la carte de puissance du ventilateur par la carte de commande.

## Dépannage

- Vérifier le câblage de la carte de puissance du ventilateur.

- Remplacer la carte de puissance du ventilateur.

- Contacter le fournisseur.

## ALARME 426, FPC Config

## Cause

Le nombre de cartes de puissance de ventilateur détectées ne correspond pas au nombre de cartes de puissance de ventilateur configurées. Voir, dans le _groupe de paramètres 15-6* Identif.Option_ , le nombre de cartes de puissance de ventilateur configurées.

## Dépannage

- Vérifier le câblage de la carte de puissance du ventilateur.

- Remplacer la carte de puissance du ventilateur.

## ALARME 427, FPC Supply

## Cause

Défauts de tension d’alimentation (5 V, 24 V ou 48 V) détectés sur la carte de puissance du ventilateur.

<span id="page-760"></span>

## Dépannage

- Vérifier le câblage de la carte de puissance du ventilateur.

- Remplacer la carte de puissance du ventilateur.

## ALARME 432, Inrush Mode Error

## Cause

Une carte de précharge/inrush active a signalé le mauvais mode. La valeur rapportée indique quelle carte de précharge/inrush a signalé l’alarme.

## Dépannage

- Vérifier le câblage de la carte de précharge/inrush.

- Remplacer la carte de précharge/inrush.

## Avertissement 500, Motor Stator Winding Warning 2

## Cause

L’enroulement du stator a atteint l’état orange. Un défaut grave peut se produire bientôt dans le moteur.

## Dépannage

- Vérifier les enroulements du stator.

## Avertissement 501, Load Envelope Warning 2

## Cause

La charge de l’application a atteint l’état jaune.

## Dépannage

- Rechercher la cause profonde de l’augmentation de la charge du moteur.

## Avertissement 502, Vibration Monitoring Warning 2

## Cause

Une augmentation considérable des vibrations du moteur est détectée. Les niveaux de vibrations ont atteint l’état orange.

## Dépannage

- Rechercher la cause profonde des vibrations importantes.

## Avertissement 506, Load Envelope Low Warning 2

La charge de l’application a atteint la limite inférieure de l’état orange.

## Dépannage

- Rechercher la cause profonde de la diminution de la charge du moteur, puis vérifier la charge spécifiée pour l’application

## ALARME 510, Motor Stator Winding Alarm

## Cause

L’enroulement du stator a atteint l’état rouge. Un défaut grave est détecté dans le moteur.

## Dépannage

- Vérifier l’enroulement du stator du moteur.

<span id="page-761"></span>

## AVERTISSEMENT 510, Motor Stator Winding Warning 1

## Cause

L’enroulement du stator a atteint l’état jaune. Un défaut précoce est détecté dans le moteur.

## Dépannage

- Vérifier l’enroulement du stator du moteur.

## ALARME 511, Load Envelope Alarm

## Cause

La charge de l’application a atteint l’état rouge.

## Dépannage

- Vérifier la cause profonde de la surcharge ou de la sous-charge excessive.

## AVERTISSEMENT 511, Load Envelope Warning 1

Dépannage de l’avertissement 511, Load Envelope Warning 1

## Cause

La charge de l’application a atteint l’état jaune.

## Dépannage

- Rechercher la cause profonde à l’origine d’une charge moteur élevée.

## Alarme 512, Sensor 1 Monitoring Alarm

## Cause

Il y a une quantité excessive de vibrations du moteur sur le capteur 1. Les niveaux de vibration ont atteint l’état rouge.

## Dépannage

- Rechercher la cause profonde des vibrations excessives. Avant la mise en service de la surveillance conditionnelle, s’assurer de respecter la norme ISO10816 relative aux machines.

## Avertissement 512, Sensor 1 Monitoring Warning 1

## Cause

Une augmentation de la valeur du capteur 1 est détectée. Les niveaux de valeur du capteur 1 ont atteint l’état jaune.

## Dépannage

- Rechercher la cause profonde de l’augmentation des valeurs.

## Alarme 513, Sensor 2 Monitoring Warning 1

## Cause

Il y a une quantité excessive de vibrations du moteur sur le capteur 2. Les niveaux de vibration ont atteint l’état rouge.

## Dépannage

- Rechercher la cause profonde des vibrations excessives. Avant la mise en service de la surveillance conditionnelle, s’assurer de respecter la norme ISO10816 relative aux machines.

<span id="page-762"></span>

## Avertissement 513, Sensor 2 Monitoring Warning 1

## Cause

Une augmentation de la valeur du capteur 2 est détectée. Les niveaux de valeur du capteur 2 ont atteint l’état jaune.

## Dépannage

- Rechercher la cause profonde de l’augmentation des valeurs.

## Alarme 514, Sensor 3 Monitoring Alarm

## Cause

Il y a une quantité excessive de vibrations du moteur sur le capteur 3. Les niveaux de vibration ont atteint l’état rouge.

## Dépannage

- Rechercher la cause profonde des vibrations excessives. Avant la mise en service de la surveillance conditionnelle, s’assurer de respecter la norme ISO10816 relative aux machines.

## Avertissement 514, Sensor 3 Monitoring Warning 1

## Cause

Une augmentation de la valeur du capteur 3 est détectée. Les niveaux de valeur du capteur 3 ont atteint l’état jaune.

## Dépannage

- Rechercher la cause profonde de l’augmentation des valeurs.

## Alarme 515, Sensor 4 Monitoring Alarm

## Cause

Il y a une quantité excessive de vibrations du moteur sur le capteur 4. Les niveaux de vibration ont atteint l’état rouge.

## Dépannage

- Rechercher la cause profonde des vibrations excessives. Avant la mise en service de la surveillance conditionnelle, s’assurer de respecter la norme ISO10816 relative aux machines.

## Avertissement 515, Sensor 4 Monitoring Warning 1

## Cause

Une augmentation de la valeur du capteur 4 est détectée. Les niveaux de valeur du capteur 4 ont atteint l’état jaune.

## Dépannage

- Rechercher la cause profonde de l’augmentation des valeurs.

## Alarme 516, Load Envelope Low Alarm

La charge de l’application a atteint un état de niveau bas rouge.

## Dépannage

- Rechercher la cause profonde de la diminution de la charge du moteur, puis vérifier la charge spécifiée pour l’application.

## Avertissement 516, Load Envelope Low Warning 1

La charge de l’application a atteint un état de niveau bas jaune.

<span id="page-763"></span>

## Dépannage

l Rechercher la cause profonde de la diminution de la charge du moteur, puis vérifier la charge spécifiée pour l’application.

## Avertissement 520, Stator Thld At Max/Min

## Cause

Le stator dans la surveillance conditionnelle est à sa limite minimale ou maximale.

## Dépannage

- Vérifier les valeurs de seuil maximum ou minimum du _groupe de paramètres 46-** CBM Adv Thresholds_ au _groupe de paramètres 46-2* Stator_ et régler les valeurs si nécessaire.

- Acquitter la génération en réglant le paramètre 45-46 Threshold Limit sur  [0] Limite OK.

## Avertissement 521, Load Thld At Max/Min

## Cause

Le seuil de charge dans la surveillance conditionnelle est son niveau minimum ou maximum.

## Dépannage

- Vérifier les valeurs de seuil maximum ou minimum du _groupe de paramètres 46-** CBM Adv Thresholds_ au _groupe de paramètres 46-3* Load_ et régler les valeurs si nécessaire.

- Acquitter la génération en réglant le paramètre 45-46 Threshold Limit sur  [0] Limite OK.

## Avertissement 522, Sensor 1 Thld At Max/Min

## Cause

Le seuil du capteur 1 dans la surveillance conditionnelle est à la valeur minimale ou maximale de la fonction Sensor 1.

## Dépannage

- Vérifier les valeurs de seuil maximum ou minimum du _groupe de paramètres 46-** CBM Adv Thresholds_ au _groupe de paramètres 46-4* Sensor 1_ et régler les valeurs si nécessaire.

- Acquitter la génération en réglant le paramètre 45-46 Threshold Limit sur  [0] Limite OK.

## Avertissement 523, Sensor 2 Thld At Max/Min

## Cause

Le seuil du capteur 2 dans la surveillance conditionnelle est à la valeur minimale ou maximale de la fonction Sensor 2.

## Dépannage

- Vérifier les valeurs de seuil maximum ou minimum du _groupe de paramètres 46-** CBM Adv Thresholds_ au _groupe de paramètres 46-5* Sensor 2_ et régler les valeurs si nécessaire.

- Acquitter la génération en réglant le paramètre 45-46 Threshold Limit sur  [0] Limite OK.

## Avertissement 524, Sensor 3 Thld At Max/Min

## Cause

Le seuil du capteur 3 dans la surveillance conditionnelle est à la valeur minimale ou maximale de la fonction Sensor 3.

<span id="page-764"></span>

## Dépannage

- Vérifier les valeurs de seuil maximum ou minimum du _groupe de paramètres 46-** CBM Adv Thresholds_ au _groupe de paramètres 46-6* Sensor 3_ et régler les valeurs si nécessaire.

- Acquitter la génération en réglant le paramètre 45-46 Threshold Limit sur  [0] Limite OK.

## Avertissement 525, Sensor 4 Thld At Max/Min

## Cause

Le seuil du capteur 4 dans la surveillance conditionnelle est à la valeur minimale ou maximale de la fonction Sensor 4.

## Dépannage

- Vérifier les valeurs de seuil maximum ou minimum du _groupe de paramètres 46-** CBM Adv Thresholds_ au _groupe de paramètres 46-7* Sensor 4_ et régler les valeurs si nécessaire.

- Acquitter la génération en réglant le paramètre 45-46 Threshold Limit sur  [0] Limite OK.

## Alarme 550, Sensor 1 Low Monitoring Alarm

La valeur mesurée sur le capteur 1 est très faible et a atteint l’état rouge bas.

## Dépannage

- Rechercher la cause profonde de la valeur au niveau bas rouge. Par exemple, perte de connexion aux entrées analogiques ou communication de données incorrecte sur les capteurs de bus de terrain.

## Avertissement 550, Sensor 1 Low Monitoring Warning 1

La valeur mesurée sur le capteur 1 est très faible et a atteint l’état jaune bas.

## Dépannage

- Rechercher la cause profonde de la valeur au niveau bas rouge. Par exemple, perte de connexion aux entrées analogiques ou communication de données incorrecte sur les capteurs de bus de terrain.

## Alarme 551, Sensor 2 Low Monitoring Alarm

La valeur mesurée sur le capteur 2 est très faible et a atteint l’état rouge bas.

## Dépannage

- Rechercher la cause profonde de la valeur au niveau bas rouge. Par exemple, perte de connexion aux entrées analogiques ou communication de données incorrecte sur les capteurs de bus de terrain.

## Avertissement 551, Sensor 2 Low Monitoring Warning 1

La valeur mesurée sur le capteur 2 est très faible et a atteint l’état jaune bas.

## Dépannage

- Rechercher la cause profonde de la valeur au niveau bas rouge. Par exemple, perte de connexion aux entrées analogiques ou communication de données incorrecte sur les capteurs de bus de terrain.

## Alarme 552, Sensor 3 Low Monitoring Alarm

La valeur mesurée sur le capteur 3 est très faible et a atteint l’état rouge bas.

## Dépannage

- Rechercher la cause profonde de la valeur au niveau bas rouge. Par exemple, perte de connexion aux entrées analogiques ou communication de données incorrecte sur les capteurs de bus de terrain.

<span id="page-765"></span>

## Avertissement 552, Sensor 3 Low Monitoring Warning 1

La valeur mesurée sur le capteur 3 est très faible et a atteint l’état jaune bas.

## Dépannage

- Rechercher la cause profonde de la valeur au niveau bas rouge. Par exemple, perte de connexion aux entrées analogiques ou communication de données incorrecte sur les capteurs de bus de terrain.

## Alarme 553, Sensor 4 Low Monitoring Alarm

La valeur mesurée sur le capteur 4 est très faible et a atteint l’état rouge bas.

## Dépannage

- Rechercher la cause profonde de la valeur au niveau bas rouge. Par exemple, perte de connexion aux entrées analogiques ou communication de données incorrecte sur les capteurs de bus de terrain.

## Avertissement 553, Sensor 4 Low Monitoring Warning 1

La valeur mesurée sur le capteur 4 est très faible et a atteint l’état jaune bas.

## Dépannage

- Rechercher la cause profonde de la valeur au niveau bas rouge. Par exemple, perte de connexion aux entrées analogiques ou communication de données incorrecte sur les capteurs de bus de terrain.

<span id="page-766"></span>

<span id="page-767"></span>

<span id="page-768"></span>

![](../_img/p0768-00.png){width=131px}

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.

*130R0310*
