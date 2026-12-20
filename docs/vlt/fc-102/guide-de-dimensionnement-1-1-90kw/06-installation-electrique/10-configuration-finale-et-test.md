# 6.10 Configuration finale et test

Pour tester la configuration et s'assurer que le variateur de fréquence fonctionne, procéder comme suit.

## Étape 1. Localiser la plaque signalétique du moteur.AVIS!

**Le moteur est connecté en étoile (Y) ou en triangle (Δ). Ces informations sont disponibles sur la plaque signalétique du moteur.**

![](../_img/p0137-17.png){width=293px}

|BAUER D-7|3734 ESLI|NGEN|||
|---|---|---|---|---|
|3~ MOTOR|NR. 18274|21 2003|||
|S/E005A9|||||
||1,5|KW|||
|n2 31,5|/MIN.|400|Y|V|
|n1 1400|/MIN.||50|Hz|
|cos  0,80|||3,6|A|
|1,7L|||||
|B|IP 65|H1/1A|||

**Illustration 6.69 Plaque signalétique du moteur**

<span id="page-138"></span>

## Étape 2. Saisir les données de la plaque signalétique du moteur dans cette liste de paramètres.

Pour accéder à cette liste, appuyer sur [Quick Menu] et choisir Config. rapide Q2.

1. 1-20 Puissance moteur [kW].

**AVIS!**

**L'échec d'une AMA est souvent dû à une mauvaise saisie des données de la plaque signalétique du moteur ou à une différence trop importante entre la puissance du moteur et la puissance du variateur de fréquence.**

   - 1-21 Puissance moteur [CV].

2. 1-22 Tension moteur.

3. 1-23 Fréq. moteur.

4. 1-24 Courant moteur.

5. 1-25 Vit.nom.moteur.

**Étape 3. Activer l'adaptation automatique du moteur (AMA)**

**L'exécution d'une AMA garantit un fonctionnement optimal. L'AMA mesure les valeurs du diagramme équivalent par modèle de moteur.**

1. Relier la borne 37 à la borne 12 (si la borne 37 est disponible).

2. Relier la borne 27 à la borne 12 ou régler 5-12 E.digit.born.27 sur [0] Inactif.

## Étape 4. Configurer la vitesse limite et les temps de rampe

## Configurer les limites souhaitées pour la vitesse et le temps de rampe :

- 3-02 Référence minimale.

- 3-03 Réf. max.

4-11 Vit. mot., limite infér. [tr/min] ou 4-12 Vitesse moteur limite basse [Hz].

4-13 Vit.mot., limite supér. [tr/min] ou 4-14 Vitesse moteur limite haute [Hz].

- 3-41 Temps d'accél. rampe 1.

3-42 Temps décél. rampe 1.

3. Lancer l'AMA 1-29 Adaptation auto. au moteur (AMA).

4. Choisir entre AMA complète ou réduite. En présence d'un filtre sinus, exécuter uniquement l'AMA réduite ou retirer le filtre au cours de la procédure.

5. Appuyer sur [OK]. L'écran affiche Press.[Hand On] pour act. AMA.

6. Appuyer sur [Hand On]. Une barre de progression indique si l'AMA est en cours.

## Arrêter l'AMA en cours de fonctionnement.

1. Appuyer sur [Off] - le variateur de fréquence se met en mode alarme et l'écran indique que l'utilisateur a mis fin à l'AMA.

## AMA réussie

1. L'écran de visualisation indique Press.OK pour arrêt AMA.

2. Appuyer sur [OK] pour sortir de l'état AMA.

## Échec AMA

1. Le variateur de fréquence passe en mode alarme. Une description détaillée des alarmes est disponible au chapitre Avertissements et alarmes du Manuel d'utilisation associé au produit.

2. Val.rapport dans [Alarm Log] montre la dernière séquence de mesures exécutée par l'AMA, avant que le variateur de fréquence n'entre en mode alarme. Ce numéro et la description de l'alarme aident au dépannage. Veiller à noter le numéro et la description de l'alarme avant de contacter le service après-vente Danfoss.

<span id="page-139"></span>
