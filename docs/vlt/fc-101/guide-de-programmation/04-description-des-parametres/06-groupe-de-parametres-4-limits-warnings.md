# 4.6 Groupe de paramètres 4- Limits/Warnings

## 4.6.1 4-1* Limites moteur

Définir les limites de courant et de vitesse du moteur ainsi que la réaction du variateur lorsque les limites sont dépassées.

#### 4-10 Motor Speed Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2] Both directions</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Sélectionner le ou les sens de vitesse du moteur souhaités. Utiliser ce paramètre pour éviter une inversion non souhaitée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Clockwise</td><td><strong>REMARQUE</strong><br>Le réglage du paramètre 4-10 Motor Speed Direction a une incidence sur le paramètre 1-73 Flying Start.<br>Seul un fonctionnement en sens horaire est autorisé.</td></tr>
<tr><td>[2]*</td><td>Both directions</td><td>Le fonctionnement en sens horaire et antihoraire est permis.</td></tr>
</table>
</div>

#### 4-12 Motor Speed Low Limit [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–500.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite minimale pour la vitesse du moteur. La vitesse moteur limite basse peut être réglée pour correspondre à la fréquence de sortie minimale de l’arbre moteur. La vitesse limite basse ne doit pas dépasser le réglage du paramètre 4-14 Motor Speed High Limit [Hz].

#### 4-14 Motor Speed High Limit [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.1–500.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite maximale pour la vitesse du moteur. Elle peut être réglée pour correspondre à la vitesse de moteur maximale recommandée. La vitesse moteur limite haute doit dépasser la valeur du paramètre 4-12 Motor Speed Low Limit [Hz]. La vitesse moteur limite haute ne peut pas être supérieure au paramètre 4-19 Max Output Frequency.

#### 4-18 Current Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>110%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–1000%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-76"></span>

Saisir la limite de courant pour le fonctionnement en mode moteur et générateur. Le paramètre 4-18 Current Limit est modifié automatiquement si le courant nominal du moteur (paramètre 1-24 Motor Current) est mis à jour.

#### 4-19 Max Output Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–500.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Saisir la valeur de fréquence de sortie maximale, qui définit la limite absolue de la fréquence de sortie du variateur pour améliorer la sécurité dans les applications où il est nécessaire d’éviter une vitesse excessive imprévue. Cette limite absolue s’applique à toutes les configurations, indépendamment du réglage du paramètre 1-00 Configuration Mode.

Lorsque le paramètre 1-10 Motor Construction est réglé sur l’une des options activant la construction de moteur PM, la limite maximale du paramètre 4-19 Max Output Frequency peut être limitée par le réglage du paramètre 1-40 Back EMF at 1000 RPM afin d’éviter une FCEM trop élevée qui pourrait endommager le variateur. Si le paramètre 4-19 Max Output Frequency est inférieur au paramètre 4-14 Motor Speed High Limit [Hz], la valeur du paramètre 4-14 Motor Speed High Limit [Hz] est réglé automatiquement à la même valeur que le paramètre 4-19 Max Output Frequency.

## 4.6.2 4-4* Adj. Warnings 2

#### 4-40 Warning Freq. Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–500.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir une limite inférieure pour la plage de fréquences. Lorsque la vitesse du moteur tombe au-dessous de cette limite, l’affichage indique _SPEED LOW_ . Le bit d’avertissement 10 est réglé au paramètre 16-94 Ext. Status Word. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du LCP ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

#### 4-41 Warning Freq. High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–500.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir une limite supérieure pour la plage de fréquences. Lorsque la vitesse du moteur tombe au-dessous de cette limite, l’affichage indique _SPEED HIGH_ . Le bit d’avertissement 9 est réglé au paramètre 16-94 Ext. Status Word. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du LCP ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

## 4.6.3 4-5* Adj. Warnings

Définir les limites d’avertissement réglables pour le courant. Les avertissements sont affichés sur l’écran, la sortie programmée ou le bus de terrain.

<span id="page-77"></span>

#### 4-50 Warning Current Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 A</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–500.00 A)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur ILOW. Lorsque le courant du moteur tombe sous cette limite, un bit est défini dans le mot d’état. Cette valeur peut également être programmée pour générer un signal sur la sortie digitale ou sur la sortie relais.

#### 4-51 Warning Current High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–500.00 A)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur IHIGH. Lorsque le courant du moteur dépasse cette limite, un bit du mot d’état est défini. Cette valeur peut également être programmée pour générer un signal sur la sortie digitale ou sur la sortie relais.

#### 4-54 Warning Reference Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-4999.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite inférieure de référence. Lorsque la référence réelle chute au-dessous de cette limite, l’affichage indique RefLow. Le bit d’avertissement 20 est réglé au paramètre 16-94 Ext. Status Word. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du LCP ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

#### 4-55 Warning Reference High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-4999.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir une limite supérieure pour la plage de référence. Lorsque la référence réelle dépasse cette limite, l’affichage indique _Reference High_ . Le bit d’avertissement 19 est réglé au paramètre 16-94 Ext. Status Word. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du LCP ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

#### 4-56 Warning Feedback Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-4999.000 ProcessCtrlUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000 ProcessCtrlUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-78"></span>

Utiliser ce paramètre pour définir une limite inférieure pour la plage de retour. Lorsque le signal de retour tombe sous cette limite, l’affichage indique _Feedback Low_ . Le bit d’avertissement 6 est réglé au paramètre 16-94 Ext. Status Word. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du LCP ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

#### 4-57 Warning Feedback High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4999.000 ProcessCtrlUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000 ProcessCtrlUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir une limite supérieure pour la plage de retour. Lorsque le signal de retour dépasse cette limite, l’affichage indique _Feedback High_ . Le bit d’avertissement 5 est réglé au paramètre 16-94 Ext. Status Word. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du LCP ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

#### 4-58 Missing Motor Phase Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Trip 10s</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

La fonction détecte l’absence de phase moteur lorsque le moteur tourne. Afficher les alarmes 30, 31, 32 en cas d’absence de phase moteur. Activer cette fonction pour protéger l’application et le moteur contre les dysfonctionnements en cas d’absence de phase moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Aucune alarme ne s’affiche en cas d’absence de phase moteur.</td></tr>
<tr><td>[1]*</td><td>Trip 10 s</td><td>Le variateur effectue une analyse pendant 10 s pour détecter une absence de phase moteur. En cas de détection d’absence de phase moteur, le variateur s’arrête.</td></tr>
<tr><td>[6]</td><td>Trip 1s 3 ph detec.</td><td>Le variateur effectue une analyse pendant 1 s pour détecter l’absence de trois phases moteur. En cas de détection d’absence de trois phases moteur, le variateur s’arrête.</td></tr>
</table>
</div>

## 4.6.4 4-6* Speed Bypass

Définir les zones de bipasse de la vitesse des rampes. Trois plages de fréquences peuvent être écartées.

#### 4-61 Bypass Speed From [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–500.0 Hz), tableau [3]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir les limites inférieures des fréquences à éviter. Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système.

<span id="page-79"></span>

#### 4-63 Bypass Speed To [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–500.0 Hz), tableau [3]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système. Saisir les limites supérieures des fréquences à éviter.

#### 4-64 Semi-Auto Bypass Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser le réglage de la vitesse de bipasse semi-automatique pour faciliter la programmation des fréquences à ignorer suite à des résonances dans le système.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Cette fonction est désactivée.</td></tr>
<tr><td>[1]</td><td>Enable</td><td>Si cette option est sélectionnée, les plages de vitesse sont automatiquement balayées pour identifier les bandes de résonance.</td></tr>
</table>
</div>

#### Réglage de la vitesse de bipasse semi-automatique

**1.** Arrêter le moteur.

**REMARQUE**

Régler les temps de rampe au paramètre 3-41 Ramp 1 Ramp Up Time et au paramètre 3-42 Ramp 1 Ramp Down Time.

**2.** Sélectionner [1] Enabled au paramètre 4-64 Semi-Auto Bypass Set-up.

**3.** Appuyer sur [ _Hand On_ ] pour démarrer la recherche des bandes de fréquence à l’origine des résonances. Le moteur accélère conformément à la rampe définie.

**REMARQUE**

Le réglage par défaut du paramètre 5-12 Terminal 27 Digital Input de l’entrée digitale de la borne 27 est [2] Coast inverse. S’il n’y a pas une tension de 24 V sur la borne 27, [ _Hand On_ ] ne fait pas démarrer le moteur. Dans ce cas, connecter la borne 12 à la borne 27.

**4.** Lors du passage d’une bande de résonance à une autre, appuyer sur [ _OK_ ] sur le LCP au moment de quitter la bande. La fréquence réelle est enregistrée en tant que 1<sup>er</sup> élément au paramètre 4-63 Bypass Speed To [Hz] (tableau). Répéter cette procédure pour chaque bande de résonance identifiée à l’accélération (réglage possible pour 3 bandes maximum).

**5.** Une fois la vitesse maximale atteinte, le moteur amorce automatiquement la rampe de décélération. Répéter cette procédure lorsque la vitesse quitte les bandes de résonance au cours de la décélération. Les fréquences réelles enregistrées lorsque la touche [ _OK_ ] est actionnée sont enregistrées au paramètre 4-61 Bypass Speed From [Hz].

**6.** Lorsque le moteur a décéléré jusqu’à l’arrêt, appuyer sur [ _OK_ ]. Le paramètre 4-64 Semi-Auto Bypass Set-up revient automatiquement sur Off. Le variateur reste en mode Hand on jusqu’à l’activation de la touche [ _Off_ ] ou [ _Auto On_ ].

<span id="page-80"></span>

- Ü Si les fréquences d’une bande de résonance spécifique ne sont pas enregistrées dans l’ordre correct (les valeurs mémorisées dans le paramètre 4-63 Bypass Speed To [Hz] sont supérieures à celles du paramètre 4-61 Bypass Speed From [Hz]), ou si elles ne présentent pas les mêmes numéros d’enregistrement pour le paramètre 4-61 Bypass Speed From [Hz] et le paramètre 4-63 Bypass Speed To [Hz], tous les enregistrements sont annulés et le message suivant s’affiche : _Les zones de vitesse collectées se chevauchent ou ne sont pas déterminées. Appuyer sur [Cancel] pour annuler_ .
