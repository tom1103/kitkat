# 8 Exemples de configuration de câblage

## 8.1 Introduction

Les exemples de cette partie servent de référence rapide pour les applications courantes.

- Les réglages des paramètres correspondent aux valeurs régionales par défaut sauf indication contraire (sélection au paramétre 0-03 Réglages régionaux).

- Les paramètres associés aux bornes et leurs réglages sont indiqués à côté des dessins.

- Le réglage des commutateurs des bornes analogiques A53 ou A54 est indiqué lorsque c'est nécessaire.

- Pour STO, un cavalier peut être nécessaire entre la borne 12 et la borne 37 lorsque les valeurs de programmation d'usine par défaut sont utilisées.

## 8.2 Configurations de câblage pour l’adaptation automatique au moteur (AMA)

![](_img/p0080-11.png){width=313px}

**Tableau 8.1 Configuration de câblage pour l’AMA avec borne 27 connectée**

![](_img/p0080-13.png){width=313px}

**Tableau 8.2 Configuration de câblage pour l’AMA sans borne 27 connectée**

## 8.3 Configurations de câblage pour la référence de vitesse analogique

![](_img/p0080-16.png){width=313px}

**Tableau 8.3 Configuration de câblage pour la référence de vitesse analogique (Tension)**

<span id="page-81"></span>

##### Manuel d’utilisation

![](_img/p0081-03.png){width=313px}

**Tableau 8.4 Configuration de câblage pour la référence de vitesse analogique (Courant)**

## 8.4 Configurations de câblage pour marche/arrêt

![](_img/p0081-06.png){width=313px}

**Tableau 8.5 Configurations de câblage pour ordre de marche/arrêt avec Safe Torque Off**

![](_img/p0081-08.png){width=308px}

**Illustration 8.1 Démarrage/Arrêt avec Safe Torque Off**

![](_img/p0081-10.png){width=313px}

**Tableau 8.6 Configurations de câblage pour impulsion de démarrage/arrêt**

![](_img/p0081-12.png){width=302px}

**Illustration 8.2 Démarrage par impulsion/arrêt**

<span id="page-82"></span>

![](_img/p0082-03.png){width=649px}

**Tableau 8.7 Configurations de câblage pour marche/arrêt avec inversion et quatre vitesses prédéfinies**

**Tableau 8.8 Configurations de câblage pour une réinitialisation d’alarme externe**

## 8.6 Configuration de câblage pour la référence de vitesse à l’aide d’un potentiomètre manuel

![](_img/p0082-07.png){width=313px}

**Tableau 8.9 Configuration de câblage pour la référence de vitesse (à l’aide d’un potentiomètre manuel)**

<span id="page-83"></span>

![](_img/p0083-03.png){width=649px}

*Tableau 8.10 Configuration de câblage pour la référence de A OUT 42*

**Tableau 8.11 Configuration de câblage pour l’accélération/ décélération**

![](_img/p0083-05.png){width=302px}

**Illustration 8.3 Accélération/décélération**

<span id="page-84"></span>

## 8.9 Configuration de câblage pour une thermistance moteur

**AVIS!**

**Les thermistances doivent présenter une isolation renforcée ou double pour satisfaire aux exigences d’isolation PELV.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="5">VLT<br>+24 V 12<br>+24 V 13<br>D IN 18<br>D IN 19<br>COM 20<br>D IN 27<br>D IN 29<br>D IN 32<br>D IN 33<br>D IN 37<br>+10 V 50<br>A IN 53<br>A IN 54<br>COM 55<br>A OUT 42<br>COM 39<br>AU5 3- I 130BB686.12</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramétre 1-90 Protect. thermique mot.</td><td>[2] Arrêt thermistance</td></tr>
<tr><td>Paramétre 1-93 Source Thermistance</td><td>[1] Entrée ANA 53</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>Si seul un avertissement est souhaité, régler le<br>paramétre 1-90 Protect. thermique mot. sur [1] Avertis. Thermist.</td></tr>
</table>
</div>

**Tableau 8.13 Configuration de câblage pour une thermistance moteur**

<span id="page-85"></span>

## 8.10 Configuration de câblage pour un contrôleur de cascade

L’Illustration 8.4 montre un exemple avec le contrôleur de cascade de base intégré, une pompe à vitesse variable (principale) et deux pompes à vitesse fixe, un transmetteur 4-20 mA et un verrouillage de sécurité du système.

![](_img/p0085-05.png){width=643px}

![](_img/p0085-06.png){width=55px}

![](_img/p0085-07.png){width=55px}

**Illustration 8.4 Schéma de câblage du contrôleur de cascade**

<span id="page-86"></span>

## 8.11 Configuration de câblage pour une configuration de relais avec contrôleur logique avancé

![](_img/p0086-04.png){width=313px}

- 8.12 Configuration de câblage pour une pompe à vitesse fixe/variable

![](_img/p0086-06.png){width=123px}

![](_img/p0086-07.png){width=54px}

![](_img/p0086-08.png){width=54px}

**Illustration 8.5 Schéma de câblage de la pompe à vitesse variable/fixe**

## 8.13 Configuration de câblage pour une alternance de pompe principale

![](_img/p0086-11.png){width=307px}

**Illustration 8.6 Schéma de câblage d’alternance de la pompe principale**

Chaque pompe doit être connectée à deux contacteurs (K1/K2 et K3/K4) à l’aide d’un verrouillage mécanique. Des relais thermiques ou d’autres dispositifs de protection du moteur contre la surcharge doivent être appliqués conformément à la réglementation locale et/ou aux exigences particulières.

**Tableau 8.14 Configuration de câblage pour une configuration de relais avec contrôleur logique avancé**

<span id="page-87"></span>

- Les relais 1 (R1) et 2 (R2) sont les relais intégrés au variateur.

- Quand tous les relais sont hors tension, le 1<sup>er</sup> relais intégré actif enclenche le contacteur correspondant à la pompe contrôlée par le relais. Par exemple, le relais 1 démarre le contacteur K1, qui devient la pompe principale.

- K1 bloque K2 via le verrouillage mécanique, évitant que le secteur ne soit connecté à la sortie du variateur (via K1).

- Le contact normalement fermé auxiliaire sur K1 empêche K3 de démarrer.

- Le relais 2 contrôle le contacteur K4 pour le contrôle on/off de la pompe à vitesse fixe.

- Lors de l’alternance, les deux relais sont hors tension et c’est désormais le relais 2 qui est mis sous tension en tant que 1<sup>er</sup> relais.

<span id="page-88"></span>
