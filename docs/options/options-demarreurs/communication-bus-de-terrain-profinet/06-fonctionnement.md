# 6 Fonctionnement

Le dispositif a été conçu pour être utilisé dans un système conforme à la norme PROFINET. Pour un fonctionnement réussi, le contrôleur doit aussi prendre en charge toutes les fonctions et interfaces décrites dans ce manuel.

## 6.1 Classification du dispositif

Le module PROFINET est un dispositif E/S PROFINET géré par un contrôleur E/S sur Ethernet.

## 6.2 Configuration du maître

[Importer le dernier fichier GSDML dans l'outil de configuration du maître. Le fichier est disponible sur drives.danfoss.com/](http://drives.danfoss.com/services/pc-tools) [services/pc-tools.](http://drives.danfoss.com/services/pc-tools)

Si le maître utilise des icônes d'affichage, 2 fichiers graphiques bitmap sont disponibles sur le site Web. SSPM_N.bmp indique le mode normal. SSPM_D.bmp indique le mode de diagnostic.

## 6.3 Voyants

|||**Nom du voyant**|**État du voyant**|**Description**|
|---|---|---|---|---|
||0|P (litti)|Inactif|Le module n'est pas sous tension.|
||27.1|ower amenaon|Allumé|Le module est alimenté.|
|Pow|7HA6||Inactif|Pas d'erreur|
|er|17|Error (erreur)|Clignote|Pas d'échange de données.|
||||Allumé|Liaison physique absente ou lente. Pas de configuration.|
|||S é|Inactif|Pas d'erreur|
|||tatus (tat)|Clignote|Service de signal DCP lancé par l'intermédiaire du bus.|
|||Lik|Inactif|Pas de connexion réseau|
|En x|||Allumé|Connecté à un réseau|
|rror||TX/RX x|Clignote|Contrôleur non valide.|
|1<br>2<br>TX/RX 2<br>TX/RX 1<br>Link 2<br>Link 1<br>Status|||Allumé|Transmission ou réception de données en cours|

**Tableau 6.1 Voyants indicateurs**

<span id="page-16"></span>
