# 5.9 Câblage de commande

Toutes les bornes vers les câbles de commande sont à l’intérieur du variateur sous le LCP. Pour accéder aux bornes de commande, ouvrir la porte (D1h/D2h/D5h/D6h/D7h/D8h) ou retirer le panneau avant (D3h/D4h).

## 5.9.1 Passage des câbles de commande

- Isoler le câblage de commande des composants haute puissance du variateur.

- Regrouper tous les fils de commande après les avoir acheminés

- Connecter les blindages pour assurer une immunité électrique optimale.

- Si le variateur est raccordé à une thermistance, s’assurer que le câblage de commande de la thermistance est blindé et renforcé/doublement isolé. Une tension d’alimentation de 24 V CC est recommandée.

### Connexion du bus de terrain

Les connexions sont faites aux options concernées de la carte de commande. Pour plus de détails, voir les instructions sur le bus de terrain concerné. Le câble doit être fixé et acheminé avec les autres fils de commande dans l’unité.

## 5.9.2 Types de bornes de commande

L’Illustration 5.35 présente les connecteurs de variateur amovibles. Les fonctions des bornes et leurs réglages par défaut sont résumés dans les tableaux suivants : Tableau 5.1 – Tableau 5.3.

![](../_img/p0067-14.png){width=280px}

![](../_img/p0067-15.png){width=8px}

**Illustration 5.35 Emplacement des bornes de commande**

![](../_img/p0067-17.png){width=313px}

**Illustration 5.36 Numéros des bornes situés sur les connecteurs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>61</td><td>–</td><td>–</td><td>Filtre RC intégré pour le blindage des câbles. UNIQUEMENT pour la connexion du blindage en vue de résoudre des problèmes de CEM.</td></tr>
</table>
</div>

<span id="page-68"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>68 (+)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td><td rowspan="2">Interface RS485. Un commutateur (BUS TER.) est prévu sur la carte de commande pour la résistance de terminaison du bus. Voir l'Illustration 5.40.</td></tr>
<tr><td>69 (-)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td></tr>
</table>
</div>

**Tableau 5.1 Descriptions des bornes de communication série**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Bornes d’entrée/sortie digitale</strong></th></tr>
<tr><td><strong>Borne</strong></td><td><strong>Paramètre</strong></td><td><strong>Réglage par défaut</strong></td><td><strong>Description</strong></td></tr>
<tr><td>12, 13</td><td>–</td><td>+24 V CC</td><td>Tension d’alimen-tation 24 V CC des entrées digitales et des transformateurs externes. Le courant de sortie maximal est de 200 mA pour toutes les charges de 24 V.</td></tr>
<tr><td>18</td><td>Paramétre 5-10 Terminal 18 Digital Input</td><td>[8] Démarrage</td><td rowspan="4">Entrées digitales.</td></tr>
<tr><td>19</td><td>Paramétre 5-11 Terminal 19 Digital Input</td><td>[10] Inversion</td></tr>
<tr><td>32</td><td>Paramétre 5-14 Terminal 32 Digital Input</td><td>[0] Inactif</td></tr>
<tr><td>33</td><td>Paramétre 5-15 Terminal 33 Digital Input</td><td>[0] Inactif</td></tr>
<tr><td>27</td><td>Paramétre 5-12 Terminal 27 Digital Input</td><td>[2] Lâchage</td><td rowspan="2">Pour entrée ou sortie digitale. Le réglage par défaut est Entrée.</td></tr>
<tr><td>29</td><td>Paramétre 5-13 Terminal 29 Digital Input</td><td>[14] Jogging</td></tr>
<tr><td>20</td><td>–</td><td>–</td><td>Borne commune pour les entrées digitales et potentiel de 0 V pour l’alimentation 24 V.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Bornes d’entrée/sortie digitale</strong></th></tr>
<tr><td><strong>Borne</strong></td><td><strong>Paramètre</strong></td><td><strong>Réglage par défaut</strong></td><td><strong>Description</strong></td></tr>
<tr><td>37</td><td>–</td><td>STO</td><td>Lorsque la fonction-nalité STO en option n’est pas utilisée, un cavalier est nécessaire entre la borne 12 (ou 13) et la borne 37. Cela permet au variateur de fonctionner avec les valeurs de program-mation par défaut.</td></tr>
</table>
</div>

**Tableau 5.2 Descriptions des bornes d’entrée/sortie digitale**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Bornes d’entrée/sortie analogique</strong></th></tr>
<tr><td><strong>Borne</strong></td><td><strong>Paramètre</strong></td><td><strong>Réglage par défaut</strong></td><td><strong>Description</strong></td></tr>
<tr><td>39</td><td>–</td><td>–</td><td>Commune à la sortie analogique.</td></tr>
<tr><td>42</td><td>Paramétre 6-50 Terminal 42 Output</td><td>[0] Inactif</td><td>Sortie analogique programmable.<br>0-20 mA ou 4-20 mA à un maximum de 500 Ω.</td></tr>
<tr><td>50</td><td>–</td><td>+10 V CC</td><td>Tension d’alimen-tation analogique de 10 V CC pour un potentiomètre ou une thermistance. 15 mA maximum.</td></tr>
<tr><td>53</td><td>Groupe de paramètres 6-1* Entrée ANA 1</td><td>Référence</td><td rowspan="2">Entrée analogique. Pour tension ou courant. Sélectionner mA ou V par les commutateurs A53 et A54.</td></tr>
<tr><td>54</td><td>Groupe de paramètres 6-2* Entrée ANA 2</td><td>Retour</td></tr>
<tr><td>55</td><td>–</td><td>–</td><td>Commun des entrées analogiques</td></tr>
</table>
</div>

**Tableau 5.3 Descriptions des bornes d’entrée/sortie analogique**

## 5.9.3 Câblage vers les bornes de commande

Les bornes de commande se trouvent près du LCP. Les connecteurs des bornes de commande peuvent être débranchés du variateur pour faciliter le câblage, comme indiqué sur l’Illustration 5.35. Des fils solides ou flexibles peuvent être branchés aux bornes de commande. Utiliser les procédures suivantes pour brancher ou débrancher les fils de commande.

<span id="page-69"></span>

**AVIS!**

**Raccourcir au maximum les fils de commande et les séparer des câbles de puissance élevée afin de minimiser les interférences.**

**Raccordement du fil aux bornes de commande**

1. Dénuder 10 mm (0,4 po) de couche en plastique extérieure de l’extrémité du fil.

2. Insérer le fil de commande dans la borne.

   - Dans le cas d’un fil solide, enfoncer le fil dénudé dans le contact. Voir l'Illustration 5.37.

   - Dans le cas d’un fil flexible, ouvrir le contact en insérant un petit tournevis dans la fente entre les orifices de la borne et pousser le tournevis vers l’intérieur. Voir l'Illustration 5.38. Ensuite, insérer le fil dénudé dans le contact et retirer le tournevis.

3. Tirer légèrement sur le fil pour s’assurer que le contact est bien établi. Un câblage de commande mal serré peut être à l’origine de pannes ou d’une baisse de performance.

![](../_img/p0069-11.png){width=156px}

**Illustration 5.37 Raccordement de fils de commande solides**

![](../_img/p0069-13.png){width=157px}

**Illustration 5.38 Raccordement de fils de commande flexibles**

**Débranchement des fils des bornes de commande**

1. Pour ouvrir le contact, insérer un petit tournevis dans la fente entre les orifices de la borne et pousser le tournevis vers l’intérieur.

2. Tirer légèrement sur le fil pour le libérer du contact de borne de commande.

Voir le chapitre 10.5 Spécifications du câble pour les tailles de câble des bornes de commande et le chapitre 8 Exemples de configuration de câblage pour les raccordements typiques des câbles de commande.

## 5.9.4 Activation du fonctionnement du moteur (borne 27)

Un cavalier est nécessaire entre la borne 12 (ou 13) et la borne 27 pour que le variateur fonctionne si les valeurs de programmation d’usine par défaut sont utilisées.

- La borne d’entrée digitale 27 est conçue pour recevoir un ordre de verrouillage externe de 24 V CC.

- Si aucun dispositif de verrouillage n’est utilisé, installer un cavalier entre la borne de commande 12 (recommandée) ou 13 et la borne 27. Ce cavalier fournit un signal 24 V interne sur la borne 27.

- Lorsque la ligne d’état en bas du LCP affiche AUTO REMOTE COAST (ROUE LIBRE DISTANTE AUTO), l’unité est prête à fonctionner, mais il lui manque un signal d’entrée sur la borne 27.

- Lorsque l’équipement optionnel installé en usine est raccordé à la borne 27, ne pas retirer ce câblage.

**AVIS!**

**Le variateur ne peut pas fonctionner sans signal à la borne 27 à moins que la borne 27 ne soit reprogrammée à l’aide du paramétre 5-12 Terminal 27 Digital Input.**

## 5.9.5 Configuration de la communication série RS485

RS485 est une interface de bus à deux fils compatible avec une topologie de réseau multipoints. Elle comporte les caractéristiques suivantes :

- Les protocoles de communication Danfoss FC ou Modbus RTU, tous les deux internes au variateur, peuvent être utilisés.

- Les fonctions peuvent être programmées à distance à l’aide du logiciel de protocole et de la connexion RS485 ou dans le groupe de paramètres 8-** Comm. et options.

- La sélection d’un protocole de communication spécifique modifie de nombreux réglages de

<span id="page-70"></span>

- paramètres par défaut pour s’adapter aux spécifications du protocole et rend disponibles des paramètres spécifiques au protocole supplémentaires.

- Il existe des cartes d’option pour le variateur, offrant des protocoles de communication supplémentaires. Consulter la documentation de la carte d’option pour connaître les instructions d’installation et d’utilisation.

- Un commutateur (BUS TER.) est prévu sur la carte de commande pour la résistance de terminaison du bus. Voir l'Illustration 5.40.

Pour activer la fonction STO, un câblage supplémentaire du variateur est nécessaire. Consulter le Manuel d'utilisation de Safe Torque Off pour plus d'informations.

## 5.9.7 Câblage de l’appareil de chauffage

L’appareil de chauffage est une option destinée à empêcher la formation de condensation dans le boîtier lorsque l’unité est éteinte. Il doit être mis à la terre et contrôlé par un système externe.

### Spécifications

- Tension nominale : 100–240

Pour un réglage de base de la communication série, réaliser les étapes suivantes :

1. Raccorder le câblage de la communication série RS485 aux bornes (+) 68 et (-) 69.

   - 1a Utiliser un câble de communication série blindé (recommandé).

   - 1b Consulter le chapitre 5.4 Raccordement à la terre pour réaliser correctement la mise à la terre.

2. Sélectionner les réglages des paramètres suivants :

   - 2a Type de protocole au paramétre 8-30 Protocol.

   - 2b Adresse du variateur au paramétre 8-31 Address.

   - 2c Vitesse de transmission au paramétre 8-32 Baud Rate.

![](../_img/p0070-19.png){width=273px}

   - Taille des fils : 12–24 AWG

- 5.9.8 Câblage des contacts auxiliaires au sectionneur

Le sectionneur est une option installée en usine. Les contacts auxiliaires, qui sont des accessoires de signaux utilisés avec le sectionneur, ne sont pas installés en usine afin d’offrir plus de flexibilité pendant l’installation. Les contacts s’emboîtent sans qu’aucun outil ne soit nécessaire.

Les contacts doivent être installés à des endroits spécifiques du sectionneur selon leurs fonctions. Se reporter à la fiche technique comprise dans le sac d’accessoires fourni avec le variateur.

### Spécifications

- Ui/[V] : 690

- Uimp/[kV] : 4

- Degré de pollution : 3

- Ith/[A] : 16

- Taille de câble : 1...2 x 0,75...2,5 mm²

- Taille maximale des fusibles : 16 A/gG

- NEMA : A600, R300, taille des fils : 18–14 AWG, 1(2)

## 5.9.9 Câblage de la sonde de température de la résistance de freinage

**Illustration 5.39 Schéma de câblage de la communication série**

## 5.9.6 Câblage de Safe Torque Off (STO)

La fonction Safe Torque Off (STO) est un composant du système de contrôle de la sécurité, qui empêche le variateur de fréquence de générer la tension requise pour faire tourner le moteur.

Le bornier de la résistance de freinage se trouve sur la carte de puissance et permet le raccordement d’une sonde de température de la résistance de freinage externe. Le commutateur peut être configuré comme normalement fermé ou normalement ouvert. Si l’entrée change, un signal fait disjoncter le variateur et génère une alarme 27, Panne hacheur de freinage sur l’écran du LCP. En même temps, le variateur arrête de freiner et le moteur se met en roue libre.

<span id="page-71"></span>

1. Repérer le bornier de la résistance de freinage (bornes 104-106) sur la carte de puissance. Voir l'Illustration 3.3.

2. Enlever les vis M3 maintenant le cavalier sur la carte de puissance.

3. Ôter le cavalier et connecter la sonde de température de la résistance de freinage de l’une des manières suivantes :

   - 3a **Normalement fermé.** Connecter aux bornes 104 et 106.

   - 3b **Normalement ouvert.** Connecter aux bornes 104 et 105.

4. Fixer les câbles de la sonde à l’aide des vis M3. Les serrer au couple de 0,5-0,6 Nm (5 po-lb).

## 5.9.10 Sélection de signal de courant/ tension d’entrée

![](../_img/p0071-10.png){width=302px}

**Illustration 5.40 Emplacement des commutateurs des bornes 53 et 54**

Les bornes d’entrées analogiques 53 et 54 permettent de régler le signal d’entrée de tension (0-10 V) ou de courant (0/4-20 mA).

### Réglage des paramètres par défaut :

- Borne 53 : signal de référence de vitesse en boucle ouverte (voir le paramétre 16-61 Terminal 53 Switch Setting).

- Borne 54 : signal de retour en boucle fermée (voir le paramétre 16-63 Terminal 54 Switch Setting).

**AVIS!**

**Couper l’alimentation du variateur avant de changer la position des commutateurs.**

1. Retirer le LCP. Voir l'Illustration 5.40.

2. Retirer tout équipement facultatif couvrant les commutateurs.

3. Régler les commutateurs A53 et A54 pour sélectionner le type de signal (U = tension, I = courant).

<span id="page-72"></span>
