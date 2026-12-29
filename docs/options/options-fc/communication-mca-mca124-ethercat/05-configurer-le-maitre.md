# 5 Configurer le maître

## 5.1 Importation

### 5.1.1 Importation du fichier XML

Pour configurer un maître EtherCAT, l'outil de configuration demande un fichier XML pour chaque type d'esclave sur le réseau. Le fichier XML est un fichier texte contenant les données de process de communication nécessaires pour un esclave. Télécharger le fichier XML pour le FC 300 à l'adresse http://www.danfoss.com/drives.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Version de l'option</td><td>Fichier</td></tr>
<tr><td>1.x et 2.x</td><td>Danfoss_FC_series_ECAT_013.XML</td></tr>
</table>
</div>

Illustration 5.1

**Tableau 5.1**

Les étapes exposées à la section 5.2.1 Configuration du maître montrent comment ajouter un nouvel appareil à l'outil TwinCAT. Pour les outils venant d'autres fabricants, se reporter à leurs manuels.

3. Sélectionner Danfoss Power Electronics dans I/O Catalogue (catalogue E/S) de la fenêtre Insert EtherCAT Device (insérer un appareil EtherCAT).

4. Sélectionner VLT FC Series.

Copier le fichier XML donné sur la page Internet Danfoss à l'emplacement suivant : C:\TwinCAT\Io\EtherCAT. Redémarrer ensuite le gestionnaire de système TwinCAT. Cette opération met à jour la bibliothèque de descriptions d'appareil de TwinCAT. Si une version antérieure du fichier XML est déjà installée, il faut la supprimer. Dans le cas contraire, cela pourrait fausser l'identification du variateur sur le réseau EtherCAT. Le fichier XML contient trois entrées : FC 300, FC 301 et FC 302. Le FC 300 est l'entrée pour la version 1.02 plus ancienne du variateur EtherCAT, tandis que les versions 2.xx EtherCAT sont gérées via les entrées FC 301 et FC 302.

5. Sélectionner FC-300 VLT AutomationDrive.

![](_img/p0013-16.png){width=268px}

Illustration 5.2

## 5.2 Configuration

### 5.2.1 Configuration du maître

Danfoss FC-300 est inséré dans le système maître EtherCAT.

Insertion de l'esclave EtherCAT Danfoss dans le maître TwinCAT

1. Cliquer droit et sélectionner EtherCAT I/O master (maître E/S EtherCAT).

2. Sélectionner Append Box... (ajouter une boîte).

<span id="page-14"></span>

![](_img/p0014-03.png){width=295px}

![](_img/p0014-04.png){width=282px}

![](_img/p0014-05.png){width=8px}

Illustration 5.5

Illustration 5.3

Pour fonctionner correctement, chacune des quatre données de process doit être liée aux variables du PLC. Dans cet exemple, deux variables de transmission et deux variables de réception ont été insérées dans la mémoire du PLC. Pour voir une liste des données correspondantes :

1. Sélectionner la variable.

2. Cliquer sur le bouton Linked to... (lié à...) dans la fenêtre de droite.

![](_img/p0014-11.png){width=8px}

![](_img/p0014-12.png){width=285px}

Le mot d'état est désormais lié à la variable STW dans le PLC. Les variables restantes doivent être appliquées de la même manière aux variables du PLC.

![](_img/p0014-14.png){width=8px}

![](_img/p0014-15.png){width=280px}

Illustration 5.6

Après l'intégration réussie du variateur de fréquence dans le système TwinCAT, le variateur de fréquence est prêt à fonctionner.

Dans l'exemple suivant, le mot d'état est lié à la variable STW.

<span id="page-15"></span>
