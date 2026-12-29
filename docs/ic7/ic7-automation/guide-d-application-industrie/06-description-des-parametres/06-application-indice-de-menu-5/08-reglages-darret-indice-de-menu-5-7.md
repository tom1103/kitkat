# 6.6.8 Réglages d’arrêt (indice de menu 5.7)

## 6.6.8.1 Vue d’ensemble des réglages d’arrêt

### Freinage CC

Le logiciel d’application permet de configurer le freinage CC pour contrôler un moteur à induction.

Par défaut, le freinage CC est désactivé et le paramètre 5.6.2.1 DC Start Time est réglé sur 0.

Les réglages suivants sont configurables :

- Vitesse à laquelle le freinage CC démarre en réglant la vitesse requise avec le paramètre 5.7.2.3 DC Brake Speed.

- Pourcentage du courant de freinage à appliquer au moteur avec le paramètre 5.7.2.2 DC Brake Current.

- Durée pendant laquelle le freinage CC est actif pour une injection de courant de freinage CC avec le paramètre 5.7.2.1 DC Brake Time.

L’illustration suivante représente un cas de figure de freinage CC.

<span id="page-178"></span>

![](../../_img/p0178-02.png){width=683px}

**Illustration 64: Freinage CC et arrêt CC**

### Arrêt CC et retard d’arrêt

En dehors du freinage CC, l’application logicielle permet de configurer l’arrêt CC, qui peut être utilisé à des fins de maintien CC ou de magnétisation. L’arrêt CC est configuré avec les paramètres 5.7.2.5 DS Stop Current % et 5.7.2.4 DC Stop Time. Par défaut, l’arrêt CC est désactivé et le paramètre 5.7.2.4 DC Stop Time est réglé sur 0.

L’arrêt CC est toujours appliqué à vitesse nulle et comme dernière activité avant que le variateur ne commence à tourner en roue libre.

![](../../_img/p0178-07.png){width=683px}

**Illustration 65: Arrêt CC et retard d’arrêt**

Lorsque les deux paramètres 5.7.1.1 Stop Zero Speed Time et 5.7.2.4 DC Stop Time sont réglés sur -1, le paramètre 5.7.1.1 Stop Zero Speed Time a la priorité.

Pour introduire le retard d’arrêt, utilisez le paramètre 5.7.1.1 Stop Zero Speed Time. Par défaut, le retard d’arrêt est désactivé et le paramètre 5.7.1.1 Stop Zero Speed Time est réglé sur 0. Ce paramètre définit la durée entre le moment où la vitesse nulle est atteinte et celui où le variateur arrête la modulation ou poursuit l’arrêt CC. Pendant la durée du retard d’arrêt, le variateur reste en mode marche, module et réagit aux changements de charge.

**REMARQUE :** Lorsque le variateur est configuré pour le freinage CC, le paramètre 5.7.1.1 Stop Zero Speed Time n’a aucun effet.

## 6.6.8.2 Réglages (indice de menu 5.7.1)

### P 5.7.1.1 Temporisation arrêt vitesse nulle

<span id="page-179"></span>

Configurer la durée pendant laquelle la commande du moteur reste active après avoir atteint la vitesse 0. La valeur -1 signifie indéfiniment.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2331</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.1.3 Temps rampe de décélération couple

Configurer le temps de rampe de décélération du couple restant une fois le moteur à l’arrêt.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2336</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.1.4 Niveau de détection de vitesse nulle

Configurer la vitesse en dessous de laquelle on considère que le moteur est à l'arrêt.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,2</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 2)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2339</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.1.5 Temporisation détection de vitesse nulle

Configurer la temporisation pendant laquelle la vitesse doit être inférieure au niveau de détection de la vitesse nulle avant que l’arrêt ne soit détecté.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,02</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 2)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2356</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.8.3 Injection courant continu (indice de menu 5.7.2)

### P 5.7.2.1 Temps de freinage CC

Configurer la durée d’une injection de courant de freinage CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2267</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.2.2 Courant de freinage CC

Configurer le courant de freinage CC en % du courant nominal du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2266</td><td><strong>Unité :</strong></td><td>%</td></tr>
</table>
</div>

![](../../_img/p0179-20.png){width=701px}

<span id="page-180"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.2.3 Vitesse de freinage CC

Configurer la vitesse en dessous de laquelle le freinage CC est activé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2268</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.2.4 Temps d’arrêt CC

Configurer la durée d’injection d’arrêt du courant continu. La valeur -1 signifie indéfiniment.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2320</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.2.5 Courant d’arrêt CC

Configurer le courant d’arrêt CC en % du courant nominal du moteur. Appliqué après l’arrêt du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2321</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.8.4 Arrêt rapide (indice de menu 5.7.3)

### P 5.7.3.1 Entrée inversée arrêt rapide

Sélectionner une borne d’entrée pour activer la fonction Arrêt rapide inversé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>212</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.3.2 Temps rampe arrêt rapide

Configurer le temps de décélération de la rampe d’arrêt rapide.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1129</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.3.8 Autoriser arrêt rapide dans toutes les sources de commande

Autoriser l’arrêt rapide dans toutes les sources de commande, y compris la commande locale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (désactivé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-181"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>213</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

## 6.6.8.5 Freinage CA (indice de menu 5.7.4)

### P 5.7.4.1 Freinage CA

Active le freinage CA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4026</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0181-07.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### P 5.7.4.2 Contrôleur Kp de la tension de freinage CA

Configurer la mise à l’échelle du gain proportionnel du contrôleur de freinage CA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4027</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.4.3 Contrôleur Ti de la tension de freinage CA

Configurer la mise à l’échelle du temps d’intégration du contrôleur de freinage CA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4028</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.4.4 Courant de freinage CA

Configurer le courant maximal autorisé pour le moteur en % du courant nominal du moteur à l’activation du freinage CA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 150)</td></tr>
</table>
</div>

<span id="page-182"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>4057</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
