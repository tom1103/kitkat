# 2.3 Structures de contrôle

Un variateur de fréquence redresse la tension CA du secteur en tension CC. La tension CC est convertie en un courant CA d'amplitude et de fréquence variables.

La tension/le courant et la fréquence variables qui alimentent le moteur offrent des possibilités de régulation de vitesse variable à l'infini pour les moteurs standard triphasés à courant alternatif et les moteurs synchrones à aimant permanent.

## 2.3.1 Modes de commande

Le variateur de fréquence peut contrôler la vitesse ou le couple sur l'arbre moteur. Le variateur de fréquence contrôle aussi le processus pour certaines applications se servant des données de processus comme référence ou signal de retour, p. ex. la température et la pression. Le réglage du paramétre 1-00 Configuration Mode détermine le type de contrôle.

<span id="page-21"></span>

## Commande de vitesse

Il en existe deux types :

- commande de la vitesse en boucle ouverte qui ne nécessite pas de signal de retour du moteur (sans capteur) ;

- commande PID de la vitesse en boucle fermée qui nécessite un retour vitesse vers un entrée. Une commande de la vitesse en boucle fermée correctement optimisée est plus précise qu'une commande en boucle ouverte.

Sélectionner l'entrée à utiliser comme référence PID de vitesse au paramétre 7-00 Speed PID Feedback Source.

## Contrôle de process

Il existe deux types de contrôle de process :

- Le contrôle de process en boucle fermée, qui commande la vitesse du moteur en boucle ouverte en interne, est un régulateur PID de process basique.

- Le contrôle PID étendu de vitesse en boucle ouverte, qui commande aussi la vitesse du moteur en boucle ouverte en interne, étend la fonction du régulateur PID de process basique en y ajoutant de nouvelles telles qu'anticipation de la vitesse, verrouillage, filtre de référence/signal de retour et mise à l'échelle du gain.

## Commande de couple

La fonction de commande de couple est utilisée dans les applications où le couple sur l'arbre de sortie du moteur contrôle l'application, pour contrôler la tension par exemple. Sélectionner [2] Couple ou [4] Boucl.ouverte couple au paramétre 1-00 Configuration Mode. Le réglage du couple s'effectue en définissant une référence analogique, digitale ou contrôlée par bus. En cas d'utilisation de la commande de couple, il est recommandé de réaliser une procédure d'AMA complète car les données correctes du moteur sont cruciales pour une performance optimale.

- Boucle fermée en mode VVC<sup>+</sup> . Cette fonction sert dans les applications à variation dynamique de l'arbre faible à moyenne et offre d'excellentes performances sur les 4 quadrants et à toutes les vitesses de moteur. Le signal de retour vitesse est obligatoire. S'assurer que la résolution du codeur est d'au moins 1024 PPR et que le câble blindé du codeur est correctement mis à la terre car la précision du signal de retour vitesse est cruciale. Ajuster le paramétre 7-06 Speed PID Lowpass Filter Time de façon à obtenir le meilleur signal de retour vitesse.

- Boucle ouverte en mode VVC<sup>+</sup> . Cette fonction est utilisée dans des applications mécaniques robustes mais la précision est limitée. La fonction de couple en boucle ouverte fonctionne dans les deux sens. Le couple est calculé à partir de la mesure de courant interne du variateur de fréquence.

## Référence vitesse/couple

La référence pour ces contrôles peut être soit une référence unique soit la somme de plusieurs références, y compris celles mises à l'échelle de manière relative. L'utilisation des références est détaillée dans le chapitre 2.4 Utilisation des références.

<span id="page-22"></span>

## 2.3.2 Principe de fonctionnement

Le VLT<sup>®</sup> Midi Drive FC 280 est un variateur de fréquence à usage général destiné aux applications à vitesse variable. Le principe de fonctionnement repose sur le VVC<sup>+</sup> .

Les variateurs de fréquence FC 280 peuvent prendre en charge des moteurs asynchrones et des moteurs synchrones à aimant permanent de puissance max. 22 kW (30 HP).

Le principe de détection du courant des variateurs de fréquence FC 280 repose sur la mesure du courant dans le circuit intermédiaire par une résistance. La protection contre le défaut de mise à la terre et le comportement en cas de courtcircuit sont gérés par la même résistance.

![](../_img/p0022-07.png){width=7px}

![](../_img/p0022-08.png){width=545px}

![](../_img/p0022-09.png){width=125px}

**Illustration 2.10 Schéma de commande**

## 2.3.3 Structure de contrôle en mode VVC<sup>+</sup>

![](../_img/p0022-12.png){width=641px}

**Illustration 2.11 Structure de contrôle en configurations boucles ouverte et fermée VVC**<sup>**+**</sup>

<span id="page-23"></span>

Dans la configuration présentée sur l'Illustration 2.11, le paramétre 1-01 Motor Control Principle est réglé sur [1] VVC<sup>+</sup> et le paramétre 1-00 Configuration Mode sur [0] Boucle ouverte vitesse. La référence résultant du système de gestion des références est reçue et soumise à la limite de rampe et de vitesse avant d'être transmise au contrôle du moteur. La sortie du contrôle est alors limitée par la limite de fréquence maximale.

Si le paramétre 1-00 Configuration Mode est réglé sur [1] Boucle fermée vit., la référence résultante passe de la limite de rampe et de vitesse à un régulateur PID de vitesse. Les paramètres du régulateur PID de vitesse se trouvent dans le groupe de paramètres 7-0* PID vit.régul. La référence résultant du régulateur PID de vitesse est transmise au contrôle du moteur soumis à la limite de fréquence.

Sélectionner [3] Process au paramétre 1-00 Configuration Mode afin d'utiliser le régulateur PID de process pour le contrôle en boucle fermée de la vitesse ou de la pression dans l'application contrôlée. Les paramètres du process PID se trouvent dans les groupes de paramètres 7-2* PIDproc/ ctrl retour et 7-3* PID proc./Régul.

## 2.3.4 Contrôle de courant interne en mode VVC<sup>+</sup>

Le variateur de fréquence intègre un contrôleur de limite de courant qui est activé lorsque le courant du moteur et donc le couple dépassent les limites de couple réglées aux paramétre 4-16 Torque Limit Motor Mode, paramétre 4-17 Torque Limit Generator Mode et paramétre 4-18 Current Limit.

Si le variateur de fréquence est en limite de courant en mode moteur ou en mode régénérateur, il tente de descendre le plus rapidement possible en dessous des limites de couple réglées sans perdre le contrôle du moteur.

## 2.3.5 Contrôle local (Hand On) et distant (Auto On)

Actionner le variateur de fréquence manuellement via le panneau de commande local (LCP graphique ou numérique) ou à distance via les entrées analogiques/digitales ou le bus de terrain.

Démarrer et arrêter le variateur de fréquence via le LCP à l'aide des touches [Hand On] et [Reset]. Régler les paramètres suivants :

- Paramétre 0-40 Touche [Hand on] sur LCP.

- Paramétre 0-44 Touche [Off/Reset] sur LCP.

- Paramétre 0-42 Touche [Auto on] sur LCP.

Réinitialiser les alarmes à l'aide de la touche [Reset] ou via une entrée digitale si la borne est programmée sur Reset.

![](../_img/p0023-16.png){width=308px}

**Illustration 2.12 Touches de commande du GLCP**

**Illustration 2.13 Touches de commande du NLCP**

La référence locale force le mode de configuration sur boucle ouverte, quel que soit le réglage du paramétre 1-00 Mode Config..

La référence locale est restaurée à la mise hors tension du variateur de fréquence.

<span id="page-24"></span>
