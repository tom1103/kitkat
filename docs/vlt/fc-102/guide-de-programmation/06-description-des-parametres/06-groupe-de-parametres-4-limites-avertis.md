# 6.6 Groupe de paramètres 4- Limites/avertis.

## 6.6.1 4-1* Limites moteur

Définir les limites de couple, courant et vitesse du moteur ainsi que la réaction du variateur lorsque les limites sont dépassées. Une limite peut générer un message sur l’affichage. Un avertissement génère toujours un message sur l’affichage ou le bus de terrain. Une fonction de surveillance peut entraîner un avertissement ou une alarme qui provoque l’arrêt du variateur et l’apparition d’un message d’alarme.

#### 4-10 Sens de rotation du moteur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[2] Les deux sens</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

<span id="page-139"></span>

Type de données :

Uint8 Changement pendant Faux l’exploitation :

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Sélectionner les sens de vitesse du moteur souhaités. Utiliser ce paramètre pour éviter une inversion non souhaitée. Lorsque le paramètre 1-00 Mode Config. est réglé sur [3] Process, le paramètre 4-10 Sens de rotation du moteur est réglé sur [0] Sens horaire par défaut. Le réglage du paramètre 4-10 Sens de rotation du moteur ne limite pas les options du paramètre 4-13 Vit.mot., limite supér. [tr/ min].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Sens horaire</td><td>La référence est réglée sur la rotation en sens horaire. L’entrée d’inversion (borne 19 par défaut) doit être ouverte.</td></tr>
<tr><td>[2]*</td><td>Les deux sens</td><td>Permet au moteur de tourner dans les deux sens.</td></tr>
</table>
</div>

#### 4-11 Vit. mot., limite infér. [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à réglage dans par. 4-13 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite minimale pour la vitesse du moteur. Cette limite peut être réglée pour correspondre à la vitesse minimale du moteur recommandée par le fabricant. La limite inférieure de la vitesse du moteur ne doit pas dépasser la vitesse définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min].

#### 4-12 Vitesse moteur limite basse [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à réglage dans par. 4-14 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite minimale pour la vitesse du moteur. La vitesse moteur limite basse peut être réglée pour correspondre à la fréquence de sortie minimale de l’arbre moteur. La limite basse de vitesse du moteur ne doit pas dépasser le réglage du paramètre 4-14 Vitesse moteur limite haute [Hz].

#### 4-13 Vit. mot., limite supér. [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, réglage dans par. 4-11 à 60000 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-140"></span>

Saisir la limite maximale pour la vitesse du moteur. Cette limite peut être réglée pour correspondre à la vitesse nominale du moteur maximale recommandée par le fabricant. La limite haute de la vitesse du moteur doit dépasser le réglage défini dans le paramètre 4-11 Vit. mot., limite infér. [tr/min].

4-14 Vitesse moteur limite haute [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, réglage dans par. 4-12 à réglage dans par. 4-19</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite maximale pour la vitesse du moteur en Hz. Le paramètre 4-14 Vitesse moteur limite haute [Hz] peut être réglé pour correspondre à la vitesse maximale du moteur recommandée par le fabricant. La limite haute de vitesse du moteur doit dépasser la valeur du paramètre 4-12 Vitesse moteur limite basse [Hz]. La fréquence de sortie ne doit pas dépasser 10 % de la fréquence de commutation (paramètre 14-01 Fréq. commut.).

#### 4-16 Mode moteur limite couple

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 1000,0 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Lors de la modification du paramètre 4-16 Mode moteur limite couple lorsque le paramètre 1-00 Mode Config. est réglé sur [0] Boucle ouverte, le paramètre 1-66 Courant min. à faible vitesse est à nouveau automatiquement ajusté.

**REMARQUE**

Lorsque le paramètre 1-00 Mode Config. est réglé sur [0] Boucle ouverte, le paramètre 1-66 Courant min. à faible vitesse est automatiquement réajusté.

**REMARQUE**

La limite de couple réagit au couple réel non filtré, y compris aux à-coups de couple. Il ne s’agit pas du couple indiqué par le LCP ou le bus de terrain, qui lui est un couple filtré.

Cette fonction limite le couple sur l’arbre afin de protéger l’installation mécanique.

#### 4-17 Mode générateur limite couple

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 1000,0 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Cette fonction limite le couple sur l’arbre afin de protéger l’installation mécanique.

<span id="page-141"></span>

#### 4-18 Limite courant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1,0 à 1000,0 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Si [20] ATEX ETR est sélectionné au paramètre 1-90 Protect. thermique mot., régler le paramètre 4-18 Limite courant à 150 %.

Il s’agit d’une véritable fonction de limite de courant qui continue de s’exécuter dans la plage hypersynchrone. Cependant, en raison de l’affaiblissement de champ, le couple moteur baisse en conséquence à la limite du courant, lorsque la tension cesse d’augmenter audessus de la vitesse synchronisée du moteur.

#### 4-19 Frq.sort.lim.hte

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 590 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

La fréquence de sortie maximale ne doit pas dépasser 10 % de la fréquence de commutation de l’onduleur (paramètre 14-01 Fréq. commut.).

Applique une limite ultime sur la fréquence de sortie afin d’améliorer la sécurité de l’application lorsqu’une vitesse excessive doit être évitée. Cette limite est définitive dans toutes les configurations (indépendamment du réglage du paramètre 1-00 Mode Config.

## 6.6.2 4-4* Speed Monitor

#### 4-46 Motor Protection Current Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 A</td><td>Type de paramètre :</td><td>Plage, 0 à 10000,00 A</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Régler le courant du moteur de pointe auquel le variateur désactive le PWM pour protéger le moteur.

#### 4-47 Motor Protection Reaction Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 us</td><td>Type de paramètre :</td><td>Plage, 0,1 à 100 us</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-7</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

![](../_img/p0141-19.png){width=720px}

<span id="page-142"></span>

Durée maximale pendant laquelle le courant de pointe du moteur peut dépasser la limite de courant de protection du moteur avant que le variateur ne désactive le PWM pour protéger le moteur.

#### 4-49 Motor Check Time Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] As fast as possible</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’intervalle de temps pendant lequel les connexions entre le moteur et le variateur sont vérifiées lorsque le moteur est arrêté. Le contrôle du moteur est effectué à un intervalle spécifié, sauf si le moteur est démarré entre-temps.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>As fast as possible</td><td>La constante de temps du moteur (x10) est utilisée comme intervalle de temps pour vérifier le moteur.</td></tr>
<tr><td>[5]</td><td>Every 1 hour</td><td></td></tr>
<tr><td>[10]</td><td>Every 2 hours</td><td></td></tr>
<tr><td>[15]</td><td>Every 12 hours</td><td></td></tr>
<tr><td>[20]</td><td>Every 24 hours</td><td></td></tr>
</table>
</div>

## 6.6.3 4-5* Rég.Avertis.

Utiliser ces paramètres pour ajuster les limites d’avertissement pour le courant, la vitesse, la référence et le signal de retour. Les avertissements sont affichés sur le LCP et peuvent être programmés comme sorties ou lus via un bus de terrain dans le mot d’état élargi.

![](../_img/p0142-08.png){width=682px}

*Illustration 48: Avertissements réglables*

#### 4-50 Avertis. courant bas

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 A</td><td>Type de paramètre :</td><td>Plage, 0 à réglage au par. 4-51</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur IBAS. Lorsque le courant du moteur tombe en dessous de cette limite, _Courant bas_ apparaît. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

<span id="page-143"></span>

#### 4-51 Avertis. courant haut

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, réglage dans par. 4-50 à réglage dans par. 16-37</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur IHAUT. Lorsque le courant du moteur dépasse cette limite, _Courant haut_ apparaît. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29.

#### 4-52 Avertis. vitesse basse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à réglage au par.<br>4-53 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur nBAS. Lorsque la vitesse du moteur dépasse cette limite, _Vit. basse_ apparaît. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-53 Avertis. vitesse haute

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, réglage au par. 4-52 à 60000 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur nHAUT. Lorsque la vitesse du moteur dépasse cette valeur, _Vit. haute_ apparaît. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-54 Avertis. référence basse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-999999,999</td><td>Type de paramètre :</td><td>Plage, -999999,999-réglage dans par. 4-55</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite inférieure de référence. Lorsque la référence réelle chute au-dessous de cette limite, l’affichage indique Réfbasse. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-55 Avertis. référence haute

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>999999,999</td><td>Type de paramètre :</td><td>Plage, réglage dans par. 4-54 à 999999.999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
</table>
</div>

<span id="page-144"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite de référence supérieure. Lorsque la référence réelle dépasse cette limite, l’affichage indique Réfhaute. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-56 Avertis.retour bas

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-999999,99ProcessCtrlUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 WarningFeedbackHigh à réglage dans par. 4-57</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite inférieure du signal de retour. Lorsque le signal de retour descend en dessous de cette limite, l’affichage indique Retourbas. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-57 Avertis.retour haut

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>999999,99 ProcessCtrlUnit</td><td>Type de paramètre :</td><td>Plage, par. 4-56 à 999999.999 ProcessCtrlUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite supérieure du signal de retour. Lorsque le signal de retour dépasse cette limite, l’affichage indique Retourhaut. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-58 Surv. phase mot.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La fonction détecte l’absence de phase moteur lorsque le moteur tourne. Affiche les alarmes 30, 31, 32 en cas d’absence de phase moteur. Activer cette fonction pour protéger l’application et le moteur contre les dysfonctionnements en cas d’absence de phase moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Le variateur n’émet pas d’alarme d’absence de phase moteur.</td></tr>
<tr><td>[1]</td><td>Alarme 100 ms</td><td>Le variateur effectue une analyse pendant 100 ms pour détecter l’absence de phase moteur. En cas de détection d’absence<br>de phase moteur, le variateur s’arrête. Cette sélection est recommandée lorsque le moteur fonctionne à une vitesse supérieure ou égale à 10 Hz.</td></tr>
</table>
</div>

<span id="page-145"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Alarme 1000 ms</td><td>Le variateur effectue une analyse pendant 1 000 ms pour détecter l’absence de phase moteur. En cas de détection d’absence<br>de phase moteur, le variateur s’arrête. Cette sélection est recommandée lorsque le moteur fonctionne à une vitesse lente supérieure ou égale à 1 Hz.</td></tr>
<tr><td>[5]</td><td>Motor check</td><td><strong>REMARQUE</strong><br>Le moteur reprend automatiquement son fonctionnement lorsque le moteur est reconnecté.<br>Cette option permet de déconnecter le moteur à l’aide d’un interrupteur secteur sans émettre d’alarme. Le variateur passe<br>en roue libre et reprend automatiquement le fonctionnement lorsque le moteur est rebranché.</td></tr>
</table>
</div>

Le tableau suivant détaille la détection de la fonction d’absence de phase moteur pour différents principes de contrôle du moteur :

**Tableau 18: Absence de phase moteur pour différents principes de contrôle du moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Fonction Absence de phase moteur</strong></th><th><strong>U/f</strong></th><th><strong>VVC+</strong></th><th><strong>Flux boucle ouverte</strong></th><th><strong>Flux boucle fermée</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td colspan="4">Pas de fonction</td></tr>
<tr><td>[1]</td><td>Alarme 100 ms</td><td>Détecte 1 phase manquante</td><td>Détecte 1 phase manquante</td><td>Détecte 1-3 phases</td><td>Détecte 1-3 phases</td></tr>
<tr><td>[2]</td><td>Alarme 1000 ms</td><td>Détecte 1 phase manquante</td><td>Détecte 1 phase manquante</td><td>Détecte 1 phase manquante</td><td>N/A</td></tr>
<tr><td>[3]</td><td>Trip 100 ms 3-phase limit</td><td colspan="3">N/A<sup>(1)</sup></td><td>Détecte 1-3 phases</td></tr>
<tr><td>[5]</td><td>Motor check (service switch)</td><td colspan="4">Roue libre si le moteur est déconnecté ou démarrage automatique lorsque le moteur est reconnecté.</td></tr>
</table>
</div>

_1) Lorsque le paramètre 4-59 Motor Check at Start est réglé sur_ [1] Actif _, la détection triphasée est activée pour le contrôle moteur U/f et VVC+._

#### 4-59 Motor Check at Start

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le réglage de ce paramètre pendant le fonctionnement du moteur n’aura aucun effet jusqu’au prochain démarrage du moteur.

Cette fonction détecte l’absence de phase moteur avant chaque démarrage. Affiche l’ _alarme 30_ , l’ _alarme 31_ , l’ _alarme 32_ en cas d’absence de phases moteur. Dans ces cas-là, le variateur s’arrête et une alarme est émise. La fonction a été mise au point pour éviter le désengagement d’un frein mécanique en cas d’absence de phases moteur, dans les applications de levage par exemple.

<span id="page-146"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td><strong>ATTENTION</strong><br>RISQUE D’ENDOMMAGEMENT DU MOTEUR<br>L’utilisation de cette option peut causer des dommages au moteur.<br>Le variateur n’émet pas d’alarme d’absence de phase moteur.</td></tr>
<tr><td>[1]</td><td>Actif</td><td>Avant chaque démarrage, le variateur vérifie si les trois phases moteur sont présentes. Le contrôle s’effectue sans mouvement de l’arbre. La fonction permet également une détection triphasée en mode U/f et VVC+. Voir la description dans le paramètre 4-58 Surv. phase mot.</td></tr>
</table>
</div>

Le tableau suivant détaille le contrôle du moteur au démarrage pour différents principes de contrôle du moteur :

**Tableau 19: Contrôle du moteur au démarrage pour différents principes de contrôle du moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Motor Check At Start</strong></th><th><strong>U/f</strong></th><th><strong>VVC+</strong></th><th><strong>Flux boucle ouverte</strong></th><th><strong>Flux boucle fermée</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td>Pas de fonction.</td><td rowspan="2" colspan="3">N/A</td></tr>
<tr><td>[1]</td><td>Actif</td><td></td></tr>
</table>
</div>

## 6.6.4 4-6* Bipasse vit.

Sur certains systèmes, il faut éviter certaines fréquences ou vitesses de sortie afin de limiter les problèmes de résonance. Un max. de 4 plages de fréquence ou vitesse peut être évité.

#### 4-60 Bipasse vitesse de [tr/mn]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à réglage dans par. 4-13 tr/min, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système. Saisir les limites inférieures des fréquences à éviter.

#### 4-61 Bipasse vitesse de [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à réglage dans par. 4-14 Hz, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sur certains systèmes, il faut éviter certaines fréquences ou vitesses de sortie afin de limiter les problèmes de résonance. Saisir les limites inférieures des fréquences à éviter.

<span id="page-147"></span>

#### 4-62 Bipasse vitesse à [tr:mn]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à réglage dans par. 4-13 tr/min, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système. Saisir les limites supérieures des fréquences à éviter.

#### 4-63 Bipasse vitesse à [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à réglage dans par. 4-14 Hz, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sur certains systèmes, il faut éviter certaines fréquences ou vitesses de sortie afin de limiter les problèmes de résonance. Saisir les limites supérieures des fréquences à éviter.

#### 4-64 Régl. bipasse semi-auto

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Pas de fonction.</td></tr>
<tr><td>[1]</td><td>Activé</td><td>Démarre le process de bipasse semi-automatique qui facilite la programmation des fréquences à ignorer suite à des résonances dans le système.</td></tr>
</table>
</div>

## 6.6.5 Réglage de vitesse de bipasse semi-automatique

Utiliser le réglage de la vitesse de bipasse semi-automatique pour faciliter la programmation des fréquences à ignorer suite à des résonances dans le système.

##### Procédure

1. Arrêter le moteur.

2. Sélectionner [1] Activé dans le paramètre 4-64 Régl. bipasse semi-auto.

3. Appuyer sur [Hand On] sur le LCP pour démarrer la recherche des bandes de fréquence à l’origine des résonances. Le moteur accélère conformément à la rampe définie.

4. Lors du passage d’une bande de résonance à une autre, appuyer sur [OK] sur le LCP au moment de quitter la bande. La fréquence réelle est enregistrée en tant que 1er élément au paramètre 4-62 Bipasse vitesse à [tr:mn] ou au paramètre 4-63 Bipasse vitesse à [Hz] (tableau). Répéter cette étape pour chaque bande de résonance identifiée à l’accélération (réglage possible pour quatre bandes maximum).

<span id="page-148"></span>

-  Une fois la vitesse maximale atteinte, le moteur amorce automatiquement la rampe de décélération.

5. Répéter la procédure précédente lorsque la vitesse quitte les bandes de résonance au cours de la décélération. Les fréquences réelles enregistrées lorsque la touche [OK] est actionnée sont enregistrées au paramètre 4-60 Bipasse vitesse de[tr/mn] ou au paramètre 4-61 Bipasse vitesse de [Hz].

6. Lorsque le moteur a décéléré jusqu’à l’arrêt, appuyer sur [OK].

   -  Le paramètre 4-64 Régl. bipasse semi-auto revient automatiquement sur Inactif. Le variateur reste en mode Hand on jusqu’à l’activation de la touche [Off] ou [Auto On] sur le LCP. Si les fréquences d’une bande de résonance donnée ne sont pas enregistrées dans le bon ordre, tous les enregistrements sont effacés et le message suivant apparaît : _Chevauchement des zones de vitesse collectées ou détermination incomplète. Appuyer sur [Cancel] pour annuler_ . Un enregistrement dans le mauvais ordre survient lorsque les valeurs de fréquence enregistrées au paramètre 4-62 Bipasse vitesse à [tr:mn] sont supérieures aux valeurs figurant au paramètre 4-60 Bipasse vitesse de[tr/mn], ou si le nombre d’enregistrements n’est pas le même dans Bipasse de et dans Bipasse à.
