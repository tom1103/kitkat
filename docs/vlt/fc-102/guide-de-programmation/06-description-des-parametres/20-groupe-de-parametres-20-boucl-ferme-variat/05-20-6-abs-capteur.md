# 6.20.5 20-6* Abs. capteur

Paramètres de fonctionnement en l’absence de capteur. Voir aussi :

- Paramètre 20-00 Source retour 1

- Paramètre 18-50 Affichage ss capt. [unité]

- Paramètre 16-26 Puissance filtrée[kW]

- Paramètre 16-27 Puissance filtrée[CV]

**REMARQUE**

L’unité sans capteur et les informations sans capteur doivent être configurées à l’aide du VLT® Motion Control Tool MCT 10 avec le module sans capteur spécifique.

### 20-60 Unité ss capteur

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’unité à utiliser avec le paramètre 18-50 Affichage ss capt. [unité].

|**Option**|**Nom**|**Description**|
|---|---|---|
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||
|[25]|m<sup>3</sup>/h||
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||
|[75]|mm Hg||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||

![](../../_img/p0461-15.png){width=720px}

<span id="page-462"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[170]|psi||
|[171]|lb/po<sup>2</sup>||
|[172]|po WG||
|[173]|pi WG||
|[174]|in Hg||

### 20-69 Informations ss capteur

|Valeur par défaut :|0|Type de paramètre :|0-25, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[25]|Changement pendant|Vrai|
|||l’exploitation :||

Afficher les informations concernant les données sans capteur.
