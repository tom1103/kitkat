# 7.5 Groupes d’événements

Les numéros de groupe d’événements sont basés sur les codes normalisés tels que stipulés dans la norme CEI 61800-7-201 avec quelques ajouts. Les groupes couvrent les catégories suivantes :

**Tableau 29: Groupes d’événements**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe</strong></th><th><strong>Catégorie</strong></th></tr>
<tr><td>20FFh</td><td>Injection de courant de courte durée</td></tr>
<tr><td>2110h</td><td>Court-circuit/fuite à la terre</td></tr>
<tr><td>2212 h</td><td>Court-circuit</td></tr>
<tr><td>2221h, 2222h</td><td>Surcourant (côté secteur)</td></tr>
<tr><td>2310h, 2311h</td><td>Surcourant (côté moteur)</td></tr>
<tr><td>2330h</td><td>Fuite à la terre (côté moteur)</td></tr>
<tr><td>2340h</td><td>Court-circuit (côté moteur)</td></tr>
<tr><td>23FEh</td><td>Déséquilibre de courant entre unités</td></tr>
<tr><td>23FFh</td><td>Moteur déconnecté</td></tr>
<tr><td>3110h</td><td>Sous-tension secteur</td></tr>
<tr><td>3120h</td><td>Surtension secteur</td></tr>
<tr><td>3130h</td><td>Phase réseau absente</td></tr>
<tr><td>3140h</td><td>Fréquence réseaux</td></tr>
<tr><td>3211h, 3212h</td><td>Sous-tension CC</td></tr>
<tr><td>32FFh</td><td>Déséquilibre bus CC</td></tr>
<tr><td>4110h</td><td>Température - Ambiante haute</td></tr>
<tr><td>4210h, 4220h</td><td>Température – Hâcheur de freinage</td></tr>
<tr><td>4280h, 4281h, 42FFh</td><td>Température – Composant externe</td></tr>
</table>
</div>

<span id="page-343"></span>

**Tableau 29: Groupes d’événements - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe</strong></th><th><strong>Catégorie</strong></th></tr>
<tr><td>4310h</td><td>Température – Unité – Haute</td></tr>
<tr><td>4320h</td><td>Température – Unité – Basse</td></tr>
<tr><td>4380h</td><td>Température - Module de refroidissement</td></tr>
<tr><td>43FEh</td><td>Température - Carte de commande</td></tr>
<tr><td>43FFh</td><td>Température - Déséquilibre</td></tr>
<tr><td>4480h</td><td>Température – Filtre externe</td></tr>
<tr><td>5100h</td><td>Alimentation 24 V externe</td></tr>
<tr><td>5112h, 5114h, 5118h</td><td>Tension d’alimentation - Basse</td></tr>
<tr><td>51FEh, 51FFh</td><td>Défaut de commande de gâchette</td></tr>
<tr><td>5210h</td><td>Mesures du circuit</td></tr>
<tr><td>5400h</td><td>Partie puissance</td></tr>
<tr><td>5480h</td><td>Défaut AFE</td></tr>
<tr><td>54FEh</td><td>STO activé ou défaut</td></tr>
<tr><td>54FFh</td><td>Défaut bus CC</td></tr>
<tr><td>5530h</td><td>Mémoire matérielle – EEPROM</td></tr>
<tr><td>6100h</td><td>Logiciel interne</td></tr>
<tr><td>6180h</td><td>Simulation d’événement</td></tr>
<tr><td>6181h</td><td>Sélection E/S inconnue</td></tr>
<tr><td>61F7h</td><td>Espace de stockage faible</td></tr>
<tr><td>61FBh</td><td>Erreur communication interne</td></tr>
<tr><td>61FCh</td><td>Défaut bus vitesse élevée</td></tr>
<tr><td>61FFh</td><td>Défaut de sécurité fonctionnelle</td></tr>
<tr><td>6320h</td><td>Erreur par.</td></tr>
<tr><td>7012 h</td><td>Retour moteur</td></tr>
<tr><td>7080h</td><td>Frein mécanique</td></tr>
<tr><td>70FFh</td><td>Défaut ventilateur</td></tr>
<tr><td>7110h</td><td>Hacheur de freinage</td></tr>
<tr><td>7113h</td><td>Hâcheur de freinage – Protection</td></tr>
<tr><td>7120h</td><td>Moteur</td></tr>
<tr><td>7122h</td><td>Moteur - Défaut</td></tr>
<tr><td>72FFh</td><td>Défaut option de retour</td></tr>
<tr><td>7310h</td><td>Capteur – Vitesse</td></tr>
<tr><td>7500h</td><td>Communication</td></tr>
<tr><td>7580h</td><td>Connexion perdue</td></tr>
<tr><td>8100h</td><td>Communication par bus de terrain</td></tr>
<tr><td>81FDh</td><td>Connexion du bus de terrain absente</td></tr>
</table>
</div>

<span id="page-344"></span>

**Tableau 29: Groupes d’événements - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de groupe</strong></th><th><strong>Catégorie</strong></th></tr>
<tr><td>81FEh</td><td>Connexion du bus de terrain perdue</td></tr>
<tr><td>81FFh</td><td>Temporisation des données de traitement du bus de terrain</td></tr>
<tr><td>8331h</td><td>Défaut de couple</td></tr>
<tr><td>8400h</td><td>Contrôleur de vitesse</td></tr>
<tr><td>8611h</td><td>Contrôleur de positionnement – Erreur de suivi</td></tr>
<tr><td>8612h</td><td>Contrôleur de positionnement – Limite de référence</td></tr>
<tr><td>9080h</td><td>Charge perdue</td></tr>
<tr><td>F004h</td><td>Estimation de l’inertie</td></tr>
<tr><td>FF01h</td><td>Exception externe</td></tr>
<tr><td>FF02h</td><td>Maintenance préventive</td></tr>
<tr><td>FF06h</td><td>Logique</td></tr>
</table>
</div>

Plusieurs codes de défaut peuvent être affectés à chaque groupe. Les codes de défaut sont identifiés par un numéro unique. De plus amples détails sur chaque événement sont disponibles dans le tableau récapitulatif des événements.
