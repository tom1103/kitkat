# 12 Commande

## 12.1 Sélection du variateur de fréquence

##### Conditions préalables:

**Lors de la sélection d’un variateur de fréquence, les conditions de charge de l’application doivent toujours être prises en compte en premier. La sélection de la valeur nominale optimale nécessite des connaissances sur le profil de charge du système, par exemple le courant du moteur et la puissance, les caractéristiques de charge de l’application et les conditions de fonctionnement. Pour plus d’informations sur les profils de charge, voir** <u>5.6.1 Vue d’ensemble du profil de charge</u> **<u>.</u>**

Lors de la sélection d’un variateur de fréquence, suivre les étapes ci-dessous pour s’assurer que le variateur répond aux exigences de l’installation et de l’application.

**1.** Sélectionner un module de puissance et un matériel électrique qui correspondent aux exigences de l’installation et de l’application.

**2.** Sélectionner les options de commande, les extensions fonctionnelles, les interfaces de communication et les panneaux de commande.

**3.** Sélectionner l’application logicielle et les fonctions et/ou fonctionnalités supplémentaires, si nécessaire.

Il est également possible de sélectionner des filtres et des options de freinage, des accessoires et des services Danfoss [DrivePro®. Pour plus d’informations, consulter le site de commande à l’adresse https://www.danfoss.com.](https://www.danfoss.com)

## 12.2 Code du modèle

### 12.2.1 Vue d’ensemble

La configuration du variateur est reflétée dans le code du modèle. Le code du modèle peut être utilisé pour identifier la configuration spécifique du variateur et ses caractéristiques intégrées.

Un code du modèle peut ressembler à l’exemple suivant :

**iC7-60FA3N05-43A0E20F1+ACBC+ALDC+BAPR+BDBA+BEF1+BF20+CAC0+CBR0+CCT0+DAAU+DD11+EA000001**

Le code du modèle dans l’exemple contient les éléments suivants :

**Tableau 85: Exemple de code du modèle final**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code du modèle</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>iC7-60</td><td>Groupe de produits : iC7-60</td></tr>
<tr><td>FA</td><td>Catégorie de produits : Var. fréq., refroid. air</td></tr>
<tr><td>3N</td><td>Type de produit : 3~ (alimentation triphasée)</td></tr>
<tr><td>05</td><td>Tension réseau : 380-500 V CA</td></tr>
<tr><td>43A0</td><td>Courant nominal : 43 A</td></tr>
<tr><td>E20</td><td>Classe de protection : IP20/UL type ouvert</td></tr>
<tr><td>F1</td><td>Catégorie CEM : Catégories C1 et C2 (filtre CEM intégré)</td></tr>
<tr><td>+ACBC</td><td>Hacheur de freinage intégré</td></tr>
<tr><td>+ALDC</td><td>Bornes CC</td></tr>
<tr><td>+BAPR</td><td>Interface comm., X1/X2 : Carte de commande avec PROFINET RT OS7PR</td></tr>
<tr><td>+BDBA</td><td>E/S standard : 4xDI, 2xDI/O, 2xAI, 1xAO, 2xRO</td></tr>
<tr><td>+BEF1</td><td>Safe Torque Off, non évolutif</td></tr>
</table>
</div>

<span id="page-177"></span>

**Tableau 85: Exemple de code du modèle final - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code du modèle</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>+BF20</td><td>Control Panel 2.8 OPX20</td></tr>
<tr><td>+CAC0</td><td>General Purpose I/O OC7C0 à l’emplacement A</td></tr>
<tr><td>+CBR0</td><td>Relay Option OC7R0 à l’emplacement B</td></tr>
<tr><td>+CCT0</td><td>Temperature Measurement OC7T0 à l’emplacement C</td></tr>
<tr><td>+DAAU</td><td>iC7-Automation</td></tr>
<tr><td>+DD11</td><td>Application Motion ajoutée à l’application logicielle</td></tr>
</table>
</div>

Le code du modèle se compose d’une section obligatoire qui décrit le matériel électrique de base (22 caractères), et d’une section qui indique d’autres catégories de fonctionnalités (identifiée comme « code plus »). Les sélections dans la partie obligatoire du code du modèle ont des positions fixes.

**Tableau 86: Éléments obligatoires dans le code du modèle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Position</strong></th><th><strong>Exemple</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>1-6</td><td>iC7-60</td><td>Groupe de produits</td></tr>
<tr><td>7-8</td><td>FA</td><td>Catégorie de produits</td></tr>
<tr><td>9-10</td><td>3N</td><td>Type de produit</td></tr>
<tr><td>11-12</td><td>05</td><td>Tension réseau</td></tr>
<tr><td>14-17</td><td>43A0</td><td>Courant nominal</td></tr>
<tr><td>18-20</td><td>E20</td><td>Classe de protection</td></tr>
<tr><td>21-22</td><td>F1</td><td>Catégorie CEM</td></tr>
</table>
</div>

D’autres sélections sont indiquées sous forme de chaînes de caractères fixes avec un signe plus (+) comme séparateur entre chaque chaîne spécifique à une fonctionnalité. Les deux premiers caractères après le signe plus indiquent le groupe de fonctionnalités, et les caractères restants indiquent la sélection. Une fois configurés, les codes sont classés par ordre alphabétique. Une sélection standard est définie pour les produits et indiquée dans ce guide en **gras** , mais n’est pas indiquée dans le code du modèle. Ce n’est que si une autre sélection est effectuée qu’elle s’affiche dans le code du modèle.

Les groupes de catégories de caractéristiques sont présentés dans le <u>Tableau 87.</u>

**Tableau 87: Groupes de codes plus dans le code du modèle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Groupe de code plus</strong></th><th><strong>Description</strong></th></tr>
<tr><td>+Axxx</td><td>Fonctionnalités de matériel électrique en option</td></tr>
<tr><td>+Bxxx</td><td>Matériel de commande</td></tr>
<tr><td>+Cxxx</td><td>Options de commande</td></tr>
<tr><td>+Dxxx</td><td>Application logicielle et fonctionnalités supplémentaires</td></tr>
<tr><td>+Exxx</td><td>Réglages personnalisés (pour référence uniquement)</td></tr>
</table>
</div>

Pour plus d’informations sur les dépendances générales dans les groupes de code plus de code du modèle, consulter les sections dédiées à chaque groupe de code plus. Dans les sections décrivant chacun des groupes de codes plus, les symboles suivants sont utilisés pour indiquer la disponibilité :

- **X** indique une sélection standard.

- **O** indique une sélection en option.

<span id="page-178"></span>

- Un tiret ( **–** ) indique que la sélection n’est pas disponible.

Les dépendances ne sont pas décrites en détail, mais le configurateur sur <u>[www.danfoss.com](https://www.danfoss.com)</u> prend en charge les sélections correctes pour les variateurs de fréquence.

### 12.2.2 Matériel électrique

Lors de la commande d’un variateur, une sélection doit être effectuée pour chacun des éléments obligatoires. Les sélections disponibles sont indiquées pour chaque châssis dans le Tableau 88, le Tableau 89 et le Tableau 90.

**Tableau 88: Éléments de matériel électrique obligatoires pour les variateurs IP20/UL type ouvert (FA02-FA12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Élément</strong></th><th><strong>Code</strong></th><th><strong>Description</strong></th><th><strong>FA02-FA05</strong></th><th><strong>FA06-FA08</strong></th><th><strong>FA09-FA12</strong></th></tr>
<tr><td>Groupe de produits</td><td>iC7-60</td><td>iC7-60</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Catégorie de pro-duits</td><td>FA</td><td>Variateur de fré-quence, refroidi par air</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Type de produit</td><td>3N</td><td>3~ (triphasé)</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Tension réseau<sup>(1)(1)</sup></td><td>05</td><td>380-500 V CA</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Courant nominal<sup>(1)</sup></td><td>01A3-1260</td><td>Puissance nominale du variateur en am-pères.</td><td colspan="3">Voir 8.2.2 Valeurs nominales pour les variateurs de fréquence avec une tension d’alimentation de 380-500 V.</td></tr>
<tr><td>Classe de protection</td><td>E20</td><td>IP20/UL type ouvert</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td rowspan="3">Catégorie CEM<sup>(2)(2)</sup></td><td>F1</td><td>Catégories C1 et C2</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>F2</td><td>Catégorie C2</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>F3</td><td>Catégorie C3</td><td>X</td><td>X</td><td>X</td></tr>
</table>
</div>

_1) Les codes de tension réseau et de courant nominal forment le code produit utilisé pour identifier un châssis, par exemple, sur l’étiquette du produit et dans les spécifications techniques de ce guide._

_2) Pour plus d’informations sur le niveau de conformité et les longueurs de câble recommandées, voir 8.10.1 Niveaux de conformité CEM._

**Tableau 89: Éléments de matériel électrique obligatoires pour les variateurs IP21/UL type 1 (FK06-FK12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Élément</strong></th><th><strong>Code</strong></th><th><strong>Description</strong></th><th><strong>FK06-FK08</strong></th><th><strong>FK09-FK12</strong></th></tr>
<tr><td>Groupe de produits</td><td>iC7-60</td><td>iC7-60</td><td>X</td><td>X</td></tr>
<tr><td>Catégorie de produits</td><td>FA</td><td>Variateur de fréquence, refroidi par air</td><td>X</td><td>X</td></tr>
<tr><td>Type de produit</td><td>3N</td><td>3~ (triphasé)</td><td>X</td><td>X</td></tr>
<tr><td>Tension réseau<sup>(1)(1)</sup></td><td>05</td><td>380-500 V CA</td><td>X</td><td>X</td></tr>
<tr><td>Courant nominal<sup>(1)</sup></td><td>01A3-1260</td><td>Puissance nominale du variateur en ampères.</td><td colspan="2">Voir 8.2.2 Valeurs nominales pour les variateurs<br>de fréquence avec une tension d’alimentation de 380-500 V.</td></tr>
<tr><td>Classe de protection</td><td>E21</td><td>IP21/UL type 1</td><td>X</td><td>X</td></tr>
<tr><td rowspan="3">Catégorie CEM<sup>(2)(2)</sup></td><td>F1</td><td>Catégories C1 et C2</td><td>X</td><td>–</td></tr>
<tr><td>F2</td><td>Catégorie C2</td><td>X</td><td>X</td></tr>
<tr><td>F3</td><td>Catégorie C3</td><td>X</td><td>X</td></tr>
</table>
</div>

_1) Les codes de tension réseau et de courant nominal forment le code produit utilisé pour identifier un châssis, par exemple, sur l’étiquette du produit et dans les spécifications techniques de ce guide._

_2) Pour plus d’informations sur le niveau de conformité et les longueurs de câble recommandées, voir 8.10.1 Niveaux de conformité CEM._

<span id="page-179"></span>

**Tableau 90: Éléments de matériel électrique obligatoires pour les variateurs IP54/IP55/UL type 12 (FB09-FB12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Élément</strong></th><th><strong>Code</strong></th><th><strong>Description</strong></th><th><strong>FB09-FB12</strong></th></tr>
<tr><td>Groupe de produits</td><td>iC7-60</td><td>iC7-60</td><td>X</td></tr>
<tr><td>Catégorie de produits</td><td>FA</td><td>Variateur de fréquence, refroidi par air</td><td>X</td></tr>
<tr><td>Type de produit</td><td>3N</td><td>3~ (triphasé)</td><td>X</td></tr>
<tr><td>Tension réseau<sup>(1)(1)</sup></td><td>05</td><td>380-500 V CA</td><td>X</td></tr>
<tr><td>Courant nominal<sup>(1)</sup></td><td>01A3-1260</td><td>Puissance nominale du varia-teur en ampères.</td><td>Voir 8.2.2 Valeurs nominales pour les variateurs de fréquence avec une tension d’alimentation de 380-500 V.</td></tr>
<tr><td>Classe de protection</td><td>E54</td><td>IP54/UL type 12</td><td>X</td></tr>
<tr><td rowspan="3">Catégorie CEM<sup>(2)(2)</sup></td><td>F1</td><td>Catégories C1 et C2</td><td>–</td></tr>
<tr><td>F2</td><td>Catégorie C2</td><td>X</td></tr>
<tr><td>F3</td><td>Catégorie C3</td><td>X</td></tr>
</table>
</div>

_1) Les codes de tension réseau et de courant nominal forment le code produit utilisé pour identifier un châssis, par exemple, sur l’étiquette du produit et dans les spécifications techniques de ce guide._

_2) Pour plus d’informations sur le niveau de conformité et les longueurs de câble recommandées, voir 8.10.1 Niveaux de conformité CEM._

### 12.2.3 Matériel électrique en option (+Axxx)

Des fonctionnalités matérielles supplémentaires peuvent être sélectionnées comme indiqué dans le Tableau 91, le Tableau 92 et le <u>Tableau 93. Si aucune sélection n’est effectuée lors de la commande d’un variateur, la sélection standard (affichée en gras) est appliquée.</u>

**Tableau 91: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP20/UL type ouvert (FA02-FA12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code du modèle</strong></th><th><strong>Description de la sélection</strong></th><th><strong>FA02-FA05</strong></th><th><strong>FA06-FA08</strong></th><th><strong>FA09-FA12</strong></th></tr>
<tr><td rowspan="2">Hacheur de freinage intégré</td><td><strong>+ACXX</strong></td><td>Aucun</td><td>–</td><td>X</td><td>X</td></tr>
<tr><td>+ACBC</td><td>Oui<sup>(1)(1)</sup></td><td>X</td><td>O</td><td>O<sup>(2)(2)</sup></td></tr>
<tr><td rowspan="2">Protection environnement supp.</td><td><strong>+AGXX</strong></td><td>Aucun</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>+AGCX</td><td>Cartes tropicalisées</td><td>O</td><td>O</td><td>X</td></tr>
<tr><td rowspan="2">Dispositif d’alimentation réseau</td><td><strong>+AJXX</strong></td><td>Aucun</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AJFX</td><td>Fusibles CA</td><td>–</td><td>–</td><td>O</td></tr>
<tr><td rowspan="2">Bornes CC</td><td><strong>+ALXX</strong></td><td>Aucun</td><td>–</td><td>X</td><td>X</td></tr>
<tr><td>+ALDC</td><td>Oui</td><td>X</td><td>O</td><td>O<sup>(2)</sup></td></tr>
<tr><td rowspan="2">Panneau d’accès au radiateur</td><td><strong>+APXX</strong></td><td>Aucun</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+APHS</td><td>Oui</td><td>–</td><td>–</td><td>O</td></tr>
</table>
</div>

_1) Non applicable au modèle 05-385A._

_2) Les bornes CC et le hacheur de freinage ne peuvent pas être combinés. Les bornes CC ne sont pas disponibles sur les châssis FA11 et FA12._

**Tableau 92: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP21/UL type 1 (FK06-FK12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code du modèle</strong></th><th><strong>Description de la sélection</strong></th><th><strong>FK06-FK08</strong></th><th><strong>FK09-FK12</strong></th></tr>
<tr><td rowspan="2">Hacheur de freinage intégré</td><td><strong>+ACXX</strong></td><td>Aucun</td><td>X</td><td>X</td></tr>
<tr><td>+ACBC</td><td>Oui<sup>(1)(1)</sup></td><td>O<sup>(2)(2)</sup></td><td>O<sup>(3)(3)</sup></td></tr>
</table>
</div>

![](_img/p0179-13.png){width=703px}

<span id="page-180"></span>

**Tableau 92: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP21/UL type 1 (FK06-FK12) - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code du modèle</strong></th><th><strong>Description de la sélection</strong></th><th><strong>FK06-FK08</strong></th><th><strong>FK09-FK12</strong></th></tr>
<tr><td rowspan="2">Protection environnement supp.</td><td><strong>+AGXX</strong></td><td>Aucun</td><td>X</td><td>–</td></tr>
<tr><td>+AGCX</td><td>Cartes tropicalisées</td><td>O</td><td>X</td></tr>
<tr><td rowspan="2">Disp. protect. contre l’hum.</td><td><strong>+AHXX</strong></td><td>Aucun</td><td>X</td><td>X</td></tr>
<tr><td>+AHHS</td><td>Résistance de réchauffage</td><td>–</td><td>O</td></tr>
<tr><td rowspan="2">Filtre de mode commun intégré</td><td><strong>+AIXX</strong></td><td>Aucun</td><td>X</td><td>X</td></tr>
<tr><td>+AIC1</td><td>Oui</td><td>–</td><td>X<sup>(4)(4)</sup></td></tr>
<tr><td rowspan="4">Dispositif d’alimentation réseau</td><td><strong>+AJXX</strong></td><td>Aucun</td><td>X</td><td>–</td></tr>
<tr><td>+AJFX</td><td>Fusibles CA</td><td>O</td><td>X</td></tr>
<tr><td>+AJXD</td><td>Interrupteur d’alimentation</td><td>O<sup>(2)</sup></td><td>–</td></tr>
<tr><td>+AJFD</td><td>Fusibles CA et inter. aliment.</td><td>O<sup>(2)</sup></td><td>O</td></tr>
<tr><td rowspan="2">Bornes CC</td><td><strong>+ALXX</strong></td><td>Aucun</td><td>X</td><td>X</td></tr>
<tr><td>+ALDC</td><td>Oui</td><td>O<sup>(2)</sup></td><td>O<sup>(3)</sup></td></tr>
<tr><td rowspan="2">Protection contre les contacts</td><td><strong>+AMXX</strong></td><td>Aucun</td><td>X</td><td>X</td></tr>
<tr><td>+AMMX</td><td>Oui</td><td>–</td><td>O</td></tr>
<tr><td rowspan="2">Panneau d’accès au radiateur</td><td><strong>+APXX</strong></td><td>Aucun</td><td>X</td><td>X</td></tr>
<tr><td>+APHS</td><td>Oui</td><td>–</td><td>O</td></tr>
</table>
</div>

_1) Non applicable au modèle 05-385A._

_2) Le hacheur de freinage intégré et les bornes CC ne peuvent pas être combinés avec le dispositif d’entrée réseau (interrupteur d’alimentation ou fusibles CA et interrupteur d’alimentation)._

_3) Les bornes CC et le hacheur de freinage ne peuvent pas être combinés. Les bornes CC et le frein ne sont pas disponibles sur les châssis FK09a et FK10a. Les bornes CC ne sont pas disponibles sur les châssis FK11 et FK12._

_4) S’applique uniquement aux modèles FK09c et FK10c._

**Tableau 93: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP54/IP55/UL type 12 (FB09-FB12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code du modèle</strong></th><th><strong>Description de la sélection</strong></th><th><strong>FB09-FB12</strong></th></tr>
<tr><td rowspan="2">Hacheur de freinage intégré</td><td><strong>+ACXX</strong></td><td>Aucun</td><td>X</td></tr>
<tr><td>+ACBC</td><td>Oui<sup>(1)(3)</sup></td><td>O<sup>(2)(3)</sup></td></tr>
<tr><td rowspan="2">Protection environnement supp.</td><td><strong>+AGXX</strong></td><td>Aucun</td><td>–</td></tr>
<tr><td>+AGCX</td><td>Cartes tropicalisées</td><td>X</td></tr>
<tr><td rowspan="2">Disp. protect. contre l’hum.</td><td><strong>+AHXX</strong></td><td>Aucun</td><td>X</td></tr>
<tr><td>+AHHS</td><td>Résistance de réchauffage</td><td>O</td></tr>
<tr><td rowspan="2">Filtre de mode commun intégré</td><td><strong>+AIXX</strong></td><td>Aucun</td><td>X</td></tr>
<tr><td>+AIC1</td><td>Oui</td><td>X<sup>(3)(3)</sup></td></tr>
<tr><td rowspan="4">Dispositif d’alimentation réseau</td><td><strong>+AJXX</strong></td><td>Aucun</td><td>X</td></tr>
<tr><td>+AJFX</td><td>Fusibles CA</td><td>O</td></tr>
<tr><td>+AJXD</td><td>Interrupteur d’alimentation</td><td>–</td></tr>
<tr><td>+AJFD</td><td>Fusibles CA et inter. aliment.</td><td>O</td></tr>
<tr><td rowspan="2">Bornes CC</td><td><strong>+ALXX</strong></td><td>Aucun</td><td>X</td></tr>
<tr><td>+ALDC</td><td>Oui</td><td>O<sup>(3)</sup></td></tr>
</table>
</div>

<span id="page-181"></span>

**Tableau 93: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP54/IP55/UL type 12 (FB09-FB12) - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code du modèle</strong></th><th><strong>Description de la sélection</strong></th><th><strong>FB09-FB12</strong></th></tr>
<tr><td rowspan="2">Protection contre les contacts</td><td><strong>+AMXX</strong></td><td>Aucun</td><td>X</td></tr>
<tr><td>+AMMX</td><td>Oui</td><td>O</td></tr>
<tr><td rowspan="2">Panneau d’accès au radiateur</td><td><strong>+APXX</strong></td><td>Aucun</td><td>X</td></tr>
<tr><td>+APHS</td><td>Oui</td><td>O</td></tr>
</table>
</div>

_1) Non applicable au modèle 05-385A._

_2) Les bornes CC et le hacheur de freinage ne peuvent pas être combinés. Les bornes CC et le frein ne sont pas disponibles sur les châssis FB09a et FB10a. Les bornes CC ne sont pas disponibles sur les châssis FB11 et FB12._

_3) S’applique uniquement aux modèles FB09c et FB10c._

### 12.2.4 Caractéristiques de la carte de commande (+Bxxx)

Les sélections disponibles pour les fonctionnalités de la carte de commande sont répertoriées au <u>Tableau 94. Si aucune sélection</u> n’est effectuée, la configuration standard (en gras) est appliquée. Le type de carte de commande (code +BAxx) et le type de sécurité fonctionnelle (code +BExx) doivent toujours être sélectionnés.

**Tableau 94: Caractéristiques de la carte de commande dans le code du modèle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code du modèle</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td rowspan="4">Interface communication, X1/X2</td><td>+BAMT</td><td>Modbus TCP OS7MT</td></tr>
<tr><td>+BAPR</td><td>PROFINET RT OS7PR</td></tr>
<tr><td>+BAIP</td><td>EtherNet/IP OS7IP</td></tr>
<tr><td>+BAEC</td><td>EtherCAT OS7EC</td></tr>
<tr><td rowspan="2">Interface communication, X0</td><td><strong>+BBEL</strong></td><td>Port Ethernet, sans protocole</td></tr>
<tr><td>+BBUC</td><td>OPC UA OS7UC</td></tr>
<tr><td rowspan="2">E/S standard</td><td><strong>+BDXX</strong></td><td><strong>Aucun</strong></td></tr>
<tr><td>+BDBA</td><td>E/S de base (4 x DI, 2 x DI/DO combinées, 2 x AI, 1 x AO, 2 x relais)</td></tr>
<tr><td rowspan="2">Sécurité fonctionnelle</td><td>+BEF1</td><td>Safe Torque Off – Non évolutif</td></tr>
<tr><td>+BEF2</td><td>STO, SS1-t, bus de terrain<sup>(1)</sup></td></tr>
<tr><td rowspan="2">Panneau de commande</td><td><strong>+BF00</strong><sup>(2)</sup></td><td><strong>Blind Panel OPX00</strong></td></tr>
<tr><td>+BF20</td><td>Control Panel 2.8 OPX20</td></tr>
</table>
</div>

_1) Les variateurs de fréquence iC7-Automation prennent en charge PROFIsafe. D’autres bus de terrain seront pris en charge dans les prochaines versions._

_2) Non disponible pour Fx09-Fx12._

### 12.2.5 Options d’extension fonctionnelle (+Cxxx)

Pour obtenir des conseils sur les emplacements d’option, voir <u>Tableau 95.</u>

Le code final de la sélection dépend de l’emplacement où l’option est installée. Par exemple, lors de l’installation de l’option General Purpose I/O OC7C0 à l’emplacement B, le code est +CBC0.

<span id="page-182"></span>

**Tableau 95: Codes du modèle d’extension fonctionnelle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Code du modèle</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td><strong>Emplacement A</strong></td><td><strong>Emplacement B</strong></td><td><strong>Emplacement C</strong></td><td><strong>Emplacement D</strong></td><td><strong>Emplacement E</strong></td><td></td></tr>
<tr><td>–</td><td><strong>+CBXX</strong></td><td>–</td><td>–</td><td>–</td><td>Aucun – Non évolutif<sup>(1)</sup></td></tr>
<tr><td><strong>+CAXO</strong></td><td>+CBX0</td><td><strong>+CCX0</strong></td><td><strong>+CDX0</strong></td><td><strong>+CEX0</strong></td><td>Aucun</td></tr>
<tr><td>+CAC0</td><td>+CBC0</td><td>+CCC0</td><td>+CDC0</td><td>+CEC0</td><td>General Purpose I/O OC7C0</td></tr>
<tr><td>+CAR0</td><td>+CBR0</td><td>+CCR0</td><td>+CDR0</td><td>+CER0</td><td>Relay Option OC7R0</td></tr>
<tr><td>+CAM0</td><td>–</td><td>–</td><td>–</td><td>–</td><td>Encoder/Resolver Option OC7M0</td></tr>
<tr><td>+CAT0</td><td>+CBT0</td><td>+CCT0</td><td>+CDT0</td><td>+CET0</td><td>Temperature Measurement OC7T0</td></tr>
<tr><td>+CAD0</td><td>+CBD0</td><td>+CCD0</td><td>+CDD0</td><td>+CED0</td><td>Digital 230 V AC Input OC7D0</td></tr>
</table>
</div>

_1) Si une seule option est requise pour les châssis FA02-FA05, sélectionner_ +CBXX _. Les désignations du châssis sont FA02a-FA05a._

### 12.2.6 Application logicielle et fonctionnalités supplémentaires (+Dxxx)

Les sélections disponibles pour l’application logicielle et les fonctionnalités supplémentaires sont répertoriées au Tableau 96. Si aucune sélection n’est effectuée lors de la commande d’un variateur, la sélection standard (affichée en gras) est appliquée.

**Tableau 96: Application logicielle et sélections de fonctions supplémentaires dans le code du modèle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code du modèle</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>Série de produits</td><td>+DAAU</td><td>iC7-Automation</td></tr>
<tr><td rowspan="2">Caractérist. supp. variateur 1</td><td><strong>+DD1X</strong></td><td><strong>Aucun</strong></td></tr>
<tr><td>+DD11</td><td>Motion</td></tr>
<tr><td rowspan="2">Vitesse élevée activée</td><td><strong>+DI6X</strong></td><td>Aucun</td></tr>
<tr><td>+DI61</td><td>Activé<sup>(1)</sup></td></tr>
</table>
</div>

_1) Uniquement avec un accord spécial en raison des restrictions de double usage._

### 12.2.7 Paramètres personnalisés (+Exxx)

Les sélections des paramètres personnalisés se basent généralement sur des paramètres qui ne peuvent pas être sélectionnés dans l’offre de produits standard. Ils sont affichés uniquement pour indiquer les variantes possibles.

**Tableau 97: Paramètres personnalisés dans le code du modèle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code du modèle</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>ID package personnalisation</td><td><strong>+EAXXXXXX</strong></td><td>Paramètres personnalisés du variateur indiqués par une valeur al-phanumérique à 6 chiffres</td></tr>
<tr><td>ID logiciel produit</td><td><strong>+ECXX</strong></td><td>Dernière version publiée<sup>(1)</sup></td></tr>
<tr><td rowspan="2">Documentation technique</td><td>+EGXX</td><td>Aucun<sup>(2)</sup></td></tr>
<tr><td><strong>+EGIN</strong></td><td><strong>Guide d’installation inclus</strong></td></tr>
<tr><td rowspan="2">Étiquette spécifique au client</td><td><strong>+EJXX</strong></td><td><strong>Non</strong></td></tr>
<tr><td>+EJCL</td><td>Oui</td></tr>
</table>
</div>

_1) Par défaut, les variateurs sont livrés avec la dernière version du logiciel (+ECXX). S’ils sont livrés avec une version différente, le code est différent et peut être lu dans les informations du code du modèle du variateur._

_2) Avec accord spécial uniquement._

<span id="page-183"></span>

## 12.3 Commande des filtres et options de freinage

### 12.3.1 Filtres harmoniques

#### 12.3.1.1 Directives de sélection des filtres harmoniques

L’Advanced Harmonic Filter OF7P2 doit être sélectionné de manière à correspondre au courant d’entrée nominal du variateur de fréquence.

Plusieurs variateurs de fréquence peuvent être connectés à un seul filtre. Dans ce cas, des fusibles d’entrée sont nécessaires pour le filtre et chaque variateur. Le fusible doit être sélectionné conformément aux directives de sélection des fusibles du variateur. Lors de l’installation d’un filtre harmonique avancé sur un variateur, les fusibles peuvent uniquement être déplacés de l’entrée du variateur vers l’entrée du filtre.

Danfoss recommande d’utiliser des filtres Danfoss avec des variateurs de fréquence iC7-Automation. Pour plus d’informations, voir la documentation du filtre.

#### 12.3.1.2 Advanced Harmonic Filter OF7P2, 380-415 V, alimentation 50 Hz

**Tableau 98: Terminologie utilisée dans le tableau de sélection de l’Advanced Harmonic Filter**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terme</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Code produit</td><td>Code produit du variateur de fréquence. Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle.</td></tr>
<tr><td>Courant nominal d’entrée</td><td>Courant nominal d’entrée du variateur de fréquence en RMS et valeur fondamentale théorique de<br>la capacité de surcharge sélectionnée. La valeur RMS est la valeur effective des courants d’entrée, y compris les harmoniques, au-dessus du courant fondamental ou de la fréquence du réseau. Le cou-rant nominal d’entrée du variateur de fréquence correspond à la valeur fondamentale lorsqu’il est combiné à un filtre harmonique avancé.</td></tr>
<tr><td>Nº de code</td><td>Numéro de code produit du filtre qui correspond aux conditions de fonctionnement du variateur<br>de fréquence. Les classes de protection sont IP20 et UL type ouvert. Un kit de mise à niveau IP21/UL type 1 est disponible en option pour une meilleure protection. Le kit IP21/UL type 1 en option est disponible en deux versions : avec et sans circuit intégré de déconnexion de condensateurs.</td></tr>
<tr><td>Châssis</td><td>Désignation du châssis du filtre. La désignation du châssis sert de référence lors de la sélection des kits IP21/UL type 1 en option.</td></tr>
</table>
</div>

**Tableau 99: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 380-415 V, réseau 50 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Variateur de fréquence</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Code pro-duit</strong></td><td rowspan="3"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant d’entrée nominal 380–440 V</strong></td><td rowspan="3"><strong>Courant nominal 380-415 V 50 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL type ouvert</strong></td></tr>
<tr><td rowspan="2"><strong>RMS [A]</strong></td><td rowspan="2"><strong>Fondamen-tal [A]</strong></td><td colspan="2"><strong>THDi : 5 %</strong></td><td colspan="2"><strong>THDi : 10 %</strong></td></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td></tr>
<tr><td>05-01A3</td><td>Tous</td><td>1,1</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>05-01A8</td><td>Tous</td><td>1,5</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>05-02A4</td><td>Tous</td><td>2,0</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>05-003A</td><td>Tous</td><td>2,6</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>05-004A</td><td>Tous</td><td>3,5</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>05-05A6</td><td>Tous</td><td>5,0</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>05-07A2</td><td>Tous</td><td>6,5</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
</table>
</div>

<span id="page-184"></span>

**Tableau 99: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 380-415 V, réseau 50 Hz - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Variateur de fréquence</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Code pro-duit</strong></td><td rowspan="3"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant d’entrée nominal 380–440 V</strong></td><td rowspan="3"><strong>Courant nominal 380-415 V 50 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL type ouvert</strong></td></tr>
<tr><td rowspan="2"><strong>RMS [A]</strong></td><td rowspan="2"><strong>Fondamen-tal [A]</strong></td><td colspan="2"><strong>THDi : 5 %</strong></td><td colspan="2"><strong>THDi : 10 %</strong></td></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td></tr>
<tr><td>05-09A2</td><td>Tous</td><td>8,8</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>05-12A5</td><td>Tous</td><td>11,2</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>05-16A0</td><td>Tous</td><td>15,3</td><td>–</td><td>–</td><td>P2AX1e</td><td>132N6803</td><td>P2AX1e</td><td>132N6819</td></tr>
<tr><td>05-24A0</td><td>Tous</td><td>22,0</td><td>–</td><td>–</td><td>P2AX2e</td><td>132N6804</td><td>P2AX2i</td><td>132N6820</td></tr>
<tr><td>05-31A0</td><td>Tous</td><td>30,0</td><td>–</td><td>–</td><td>P2AX2e</td><td>132N6805</td><td>P2AX2i</td><td>132N6821</td></tr>
<tr><td>05-38A0</td><td>Tous</td><td>36,0</td><td>–</td><td>–</td><td>P2AX3i</td><td>132N6806</td><td>P2AX3i</td><td>132N6822</td></tr>
<tr><td>05-43A0</td><td>Tous</td><td>43,0</td><td>–</td><td>–</td><td>P2AX3i</td><td>132N6807</td><td>P2AX3i</td><td>132N6823</td></tr>
<tr><td>05-61A0</td><td>Tous</td><td>57,0</td><td>–</td><td>–</td><td>P2AX3i</td><td>132N6808</td><td>P2AX3i</td><td>132N6824</td></tr>
<tr><td>05-73A0</td><td>Tous</td><td>70,0</td><td>–</td><td>–</td><td>P2AX4i</td><td>132N6809</td><td>P2AX4i</td><td>132N6825</td></tr>
<tr><td>05-90A0</td><td>Tous</td><td>85,0</td><td>–</td><td>–</td><td>P2AX4e</td><td>132N6810</td><td>P2AX4e</td><td>132N6826</td></tr>
<tr><td>05-106A</td><td>Tous</td><td>103,0</td><td>–</td><td>–</td><td>P2AX5e</td><td>132N6811</td><td>P2AX5e</td><td>132N6827</td></tr>
<tr><td>05-147A</td><td>Tous</td><td>139,0</td><td>–</td><td>–</td><td>P2AX5e</td><td>132N6812</td><td>P2AX5e</td><td>132N6828</td></tr>
<tr><td>05-170A</td><td>Tous</td><td>167,0</td><td>–</td><td>–</td><td>P2AX6e</td><td>132N6813</td><td>P2AX6i</td><td>132N6829</td></tr>
<tr><td rowspan="2">05-206A</td><td>LO</td><td>198,0</td><td>–</td><td>–</td><td>P2AX6e</td><td>132N6814</td><td>P2AX6i</td><td>132N6831</td></tr>
<tr><td>HO1</td><td>164,0</td><td>–</td><td>–</td><td>P2AX6e</td><td>132N6813</td><td>P2AX6i</td><td>132N6829</td></tr>
<tr><td rowspan="2">05-245A</td><td>LO</td><td>236,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6815</td><td>P2AX7i</td><td>132N6832</td></tr>
<tr><td>HO1</td><td>198,0</td><td>–</td><td>–</td><td>P2AX6e</td><td>132N6814</td><td>P2AX6i</td><td>132N6831</td></tr>
<tr><td rowspan="2">05-302A</td><td>LO</td><td>291,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6816</td><td>P2AX7i</td><td>132N6833</td></tr>
<tr><td>HO1</td><td>236,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6815</td><td>P2AX7i</td><td>132N6832</td></tr>
<tr><td rowspan="2">05-385A</td><td>LO</td><td>371,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N9618</td><td>P2AX7i</td><td>132N9620</td></tr>
<tr><td>HO1</td><td>291,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6816</td><td>P2AX7i</td><td>132N6833</td></tr>
<tr><td rowspan="2">05-395A</td><td>LO</td><td>380,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N9618</td><td>P2AX7i</td><td>132N9620</td></tr>
<tr><td>HO1</td><td>291,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6816</td><td>P2AX7i</td><td>132N6833</td></tr>
<tr><td rowspan="2">05-480A</td><td>LO</td><td>462,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N9619</td><td>P2AX8e</td><td>132N9621</td></tr>
<tr><td>HO1</td><td>371,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N9618</td><td>P2AX7i</td><td>132N9620</td></tr>
<tr><td rowspan="2">05-588A</td><td>LO</td><td>566,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>2 x 132N6816</td><td>P2AX7i</td><td>2 x 132N6833</td></tr>
<tr><td>HO1</td><td>462,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N9619</td><td>P2AX8e</td><td>132N9621</td></tr>
<tr><td rowspan="2">05-685A</td><td>LO</td><td>633,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>2 x 132N6817</td><td>P2AX7i</td><td>2 x 132N6834</td></tr>
<tr><td>HO1</td><td>566,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>2 x 132N6816</td><td>P2AX7i</td><td>2 x 132N6833</td></tr>
</table>
</div>

<span id="page-185"></span>

**Tableau 99: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 380-415 V, réseau 50 Hz - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Variateur de fréquence</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Code pro-duit</strong></td><td rowspan="3"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant d’entrée nominal 380–440 V</strong></td><td rowspan="3"><strong>Courant nominal 380-415 V 50 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL type ouvert</strong></td></tr>
<tr><td rowspan="2"><strong>RMS [A]</strong></td><td rowspan="2"><strong>Fondamen-tal [A]</strong></td><td colspan="2"><strong>THDi : 5 %</strong></td><td colspan="2"><strong>THDi : 10 %</strong></td></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td></tr>
<tr><td rowspan="2">05-736A</td><td>LO</td><td>709,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9618</td><td>P2AX7i</td><td>2 x 132N9620</td></tr>
<tr><td>HO1</td><td>633,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>2 x 132N6817</td><td>P2AX7i</td><td>2 x 132N6834</td></tr>
<tr><td rowspan="2">05-799A</td><td>LO</td><td>769,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9618</td><td>P2AX7i</td><td>2 x 132N9620</td></tr>
<tr><td>HO1</td><td>669,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9618</td><td>P2AX7i</td><td>2 x 132N9620</td></tr>
<tr><td rowspan="2">05-893A</td><td>LO</td><td>860,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9619</td><td>P2AX8e</td><td>2 x 132N9621</td></tr>
<tr><td>HO1</td><td>769,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9618</td><td>P2AX7i</td><td>2 x 132N9620</td></tr>
<tr><td rowspan="2">05-1 000</td><td>LO</td><td>963,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9619</td><td>P2AX8e</td><td>2 x 132N9621</td></tr>
<tr><td>HO1</td><td>847,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9619</td><td>P2AX8e</td><td>2 x 132N9621</td></tr>
<tr><td rowspan="2">05-1 120</td><td>LO</td><td>1 078,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>3 x 132N9618</td><td>P2AX7i</td><td>3 x 132N9620</td></tr>
<tr><td>HO1</td><td>963,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9619</td><td>P2AX8e</td><td>2 x 132N9621</td></tr>
<tr><td rowspan="2">05-1 260</td><td>LO</td><td>1200,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>3 x 132N9619</td><td>P2AX8e</td><td>3 x 132N9621</td></tr>
<tr><td>HO1</td><td>1 059,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>3 x 132N9618</td><td>P2AX7i</td><td>3 x 132N9620</td></tr>
</table>
</div>

#### 12.3.1.3 Advanced Harmonic Filter OF7P2, 380-415 V, alimentation 60 Hz

**Tableau 100: Terminologie utilisée dans le tableau de sélection de l’Advanced Harmonic Filter**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terme</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Code produit</td><td>Code produit du variateur de fréquence. Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle.</td></tr>
<tr><td>Courant nominal d’entrée</td><td>Courant nominal d’entrée du variateur de fréquence en RMS et valeur fondamentale théorique de<br>la capacité de surcharge sélectionnée. La valeur RMS est la valeur effective des courants d’entrée, y compris les harmoniques, au-dessus du courant fondamental ou de la fréquence du réseau. Le cou-rant nominal d’entrée du variateur de fréquence correspond à la valeur fondamentale lorsqu’il est combiné à un filtre harmonique avancé.</td></tr>
</table>
</div>

<span id="page-186"></span>

**Tableau 100: Terminologie utilisée dans le tableau de sélection de l’Advanced Harmonic Filter - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terme</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Nº de code</td><td>Numéro de code produit du filtre qui correspond aux conditions de fonctionnement du variateur<br>de fréquence. Les classes de protection sont IP20 et UL type ouvert. Un kit de mise à niveau IP21/UL type 1 est disponible en option pour une meilleure protection. Le kit IP21/UL type 1 en option est disponible en deux versions : avec et sans circuit intégré de déconnexion de condensateurs.</td></tr>
<tr><td>Châssis</td><td>Désignation du châssis du filtre. La désignation du châssis sert de référence lors de la sélection des kits IP21/UL type 1 en option.</td></tr>
</table>
</div>

**Tableau 101: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 380-415 V, alimentation 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Variateur de fréquence</strong></th><th colspan="4"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Code pro-duit</strong></td><td rowspan="3"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant d’entrée nominal 380-440 V</strong></td><td rowspan="3"><strong>Courant nominal 380-415 V 60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL type ouvert</strong></td></tr>
<tr><td rowspan="2"><strong>RMS [A]</strong></td><td rowspan="2"><strong>Fondamen-tal [A]</strong></td><td colspan="2"><strong>THDi : 5 %</strong></td><td colspan="2"><strong>THDi : 10 %</strong></td></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td></tr>
<tr><td>05-01A3</td><td>Tous</td><td>1,1</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-01A8</td><td>Tous</td><td>1,5</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-02A4</td><td>Tous</td><td>2,0</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-003A</td><td>Tous</td><td>2,6</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-004A</td><td>Tous</td><td>3,5</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-05A6</td><td>Tous</td><td>5,0</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-07A2</td><td>Tous</td><td>6,5</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-09A2</td><td>Tous</td><td>8,8</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-12A5</td><td>Tous</td><td>11,2</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-16A0</td><td>Tous</td><td>15,3</td><td>–</td><td>–</td><td>P2AX1e</td><td>132N6492</td><td>P2AX1e</td><td>132N6786</td></tr>
<tr><td>05-24A0</td><td>Tous</td><td>22,0</td><td>–</td><td>–</td><td>P2AX2e</td><td>132N6496</td><td>P2AX2i</td><td>132N6787</td></tr>
<tr><td>05-31A0</td><td>Tous</td><td>30,0</td><td>–</td><td>–</td><td>P2AX2e</td><td>132N6497</td><td>P2AX2i</td><td>132N6788</td></tr>
<tr><td>05-38A0</td><td>Tous</td><td>36,0</td><td>–</td><td>–</td><td>P2AX3i</td><td>132N6498</td><td>P2AX3i</td><td>132N6789</td></tr>
<tr><td>05-43A0</td><td>Tous</td><td>43,0</td><td>–</td><td>–</td><td>P2AX3i</td><td>132N6499</td><td>P2AX3i</td><td>132N6790</td></tr>
<tr><td>05-61A0</td><td>Tous</td><td>57,0</td><td>–</td><td>–</td><td>P2AX3i</td><td>132N6500</td><td>P2AX3i</td><td>132N6791</td></tr>
<tr><td>05-73A0</td><td>Tous</td><td>70,0</td><td>–</td><td>–</td><td>P2AX4i</td><td>132N6501</td><td>P2AX4i</td><td>132N6792</td></tr>
<tr><td>05-90A0</td><td>Tous</td><td>85,0</td><td>–</td><td>–</td><td>P2AX4e</td><td>132N6502</td><td>P2AX4e</td><td>132N6793</td></tr>
<tr><td>05-106A</td><td>Tous</td><td>103,0</td><td>–</td><td>–</td><td>P2AX5e</td><td>132N6503</td><td>P2AX5e</td><td>132N6794</td></tr>
<tr><td>05-147A</td><td>Tous</td><td>139,0</td><td>–</td><td>–</td><td>P2AX5e</td><td>132N6506</td><td>P2AX5e</td><td>132N6795</td></tr>
<tr><td>05-170A</td><td>Tous</td><td>167,0</td><td>–</td><td>–</td><td>P2AX6e</td><td>132N6510</td><td>P2AX6i</td><td>132N6796</td></tr>
<tr><td rowspan="2">05-206A</td><td>LO</td><td>198,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6511</td><td>P2AX6i</td><td>132N6798</td></tr>
<tr><td>HO1</td><td>164,0</td><td>–</td><td>–</td><td>P2AX6e</td><td>132N6510</td><td>P2AX6i</td><td>132N6796</td></tr>
<tr><td rowspan="2">05-245A</td><td>LO</td><td>236,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6512</td><td>P2AX7i</td><td>132N6799</td></tr>
<tr><td>HO1</td><td>198,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6511</td><td>P2AX6i</td><td>132N6798</td></tr>
</table>
</div>

<span id="page-187"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Variateur de fréquence</strong></th><th colspan="4"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Code pro-duit</strong></td><td rowspan="3"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant d’entrée nominal 380-440 V</strong></td><td rowspan="3"><strong>Courant nominal 380-415 V 60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL type ouvert</strong></td></tr>
<tr><td rowspan="2"><strong>RMS [A]</strong></td><td rowspan="2"><strong>Fondamen-tal [A]</strong></td><td colspan="2"><strong>THDi : 5 %</strong></td><td colspan="2"><strong>THDi : 10 %</strong></td></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td></tr>
<tr><td rowspan="2">05-302A</td><td>LO</td><td>291,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>132N6513</td><td>P2AX7i</td><td>132N6800</td></tr>
<tr><td>HO1</td><td>236,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6512</td><td>P2AX7i</td><td>132N6799</td></tr>
<tr><td rowspan="2">05-385A</td><td>LO</td><td>371,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td>HO1</td><td>291,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>132N6513</td><td>P2AX7i</td><td>132N6800</td></tr>
<tr><td rowspan="2">05-395A</td><td>LO</td><td>380,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td>HO1</td><td>291,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>132N6513</td><td>P2AX7i</td><td>132N6800</td></tr>
<tr><td rowspan="2">05-480A</td><td>LO</td><td>462,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N9615</td><td>P2AX8e</td><td>132N9617</td></tr>
<tr><td>HO1</td><td>371,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td rowspan="2">05-588A</td><td>LO</td><td>566,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>2 x 132N6513</td><td>P2AX7i</td><td>2 x 132N6800</td></tr>
<tr><td>HO1</td><td>462,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N9615</td><td>P2AX8e</td><td>132N9617</td></tr>
<tr><td rowspan="2">05-685A</td><td>LO</td><td>633,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td>HO1</td><td>566,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>2 x 132N6513</td><td>P2AX7i</td><td>2 x 132N6800</td></tr>
<tr><td rowspan="2">05-736A</td><td>LO</td><td>709,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td>HO1</td><td>633,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td rowspan="2">05-799A</td><td>LO</td><td>769,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9614</td><td>P2AX7e</td><td>2 x 132N9616</td></tr>
<tr><td>HO1</td><td>669,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9614</td><td>P2AX7e</td><td>2 x 132N9616</td></tr>
<tr><td rowspan="2">05-893A</td><td>LO</td><td>860,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9615</td><td>P2AX8e</td><td>2 x 132N9617</td></tr>
<tr><td>HO1</td><td>769,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9614</td><td>P2AX7e</td><td>2 x 132N9616</td></tr>
<tr><td rowspan="2">05-1 000</td><td>LO</td><td>963,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9615</td><td>P2AX8e</td><td>2 x 132N9617</td></tr>
<tr><td>HO1</td><td>847,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9615</td><td>P2AX8e</td><td>2 x 132N9617</td></tr>
<tr><td rowspan="2">05-1 120</td><td>LO</td><td>1 078,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>3 x 132N9614</td><td>P2AX7e</td><td>3 x 132N9616</td></tr>
<tr><td>HO1</td><td>963,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9615</td><td>P2AX8e</td><td>2 x 132N9617</td></tr>
</table>
</div>

<span id="page-188"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Variateur de fréquence</strong></th><th colspan="4"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Code pro-duit</strong></td><td rowspan="3"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant d’entrée nominal 380-440 V</strong></td><td rowspan="3"><strong>Courant nominal 380-415 V 60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL type ouvert</strong></td></tr>
<tr><td rowspan="2"><strong>RMS [A]</strong></td><td rowspan="2"><strong>Fondamen-tal [A]</strong></td><td colspan="2"><strong>THDi : 5 %</strong></td><td colspan="2"><strong>THDi : 10 %</strong></td></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td></tr>
<tr><td rowspan="2">05-1 260</td><td>LO</td><td>1200,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>3 x 132N9615</td><td>P2AX8e</td><td>3 x 132N9617</td></tr>
<tr><td>HO1</td><td>1 059,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>3 x 132N9614</td><td>P2AX7e</td><td>3 x 132N9616</td></tr>
</table>
</div>

#### 12.3.1.4 Advanced Harmonic Filter OF7P2, 440-480 V, alimentation 60 Hz

**Tableau 102: Terminologie utilisée dans le tableau de sélection de l’Advanced Harmonic Filter**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terme</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Code produit</td><td>Code produit du variateur de fréquence. Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle.</td></tr>
<tr><td>Courant nominal d’entrée</td><td>Courant nominal d’entrée du variateur de fréquence en RMS et valeur fondamentale théorique de<br>la capacité de surcharge sélectionnée. La valeur RMS est la valeur effective des courants d’entrée, y compris les harmoniques, au-dessus du courant fondamental ou de la fréquence du réseau. Le cou-rant nominal d’entrée du variateur de fréquence correspond à la valeur fondamentale lorsqu’il est combiné à un filtre harmonique avancé.</td></tr>
<tr><td>Nº de code</td><td>Numéro de code produit du filtre qui correspond aux conditions de fonctionnement du variateur<br>de fréquence. Les classes de protection sont IP20 et UL type ouvert. Un kit de mise à niveau IP21/UL type 1 est disponible en option pour une meilleure protection. Le kit IP21/UL type 1 en option est disponible en deux versions : avec et sans circuit intégré de déconnexion de condensateurs.</td></tr>
<tr><td>Châssis</td><td>Désignation du châssis du filtre. La désignation du châssis sert de référence lors de la sélection des kits IP21/UL type 1 en option.</td></tr>
</table>
</div>

**Tableau 103: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 440-480 V, alimentation 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Variateur de fréquence</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Code pro-duit</strong></td><td rowspan="3"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant d’entrée nominal 441-500 V</strong></td><td rowspan="3"><strong>Courant nominal 440-480 V 60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL type ouvert</strong></td></tr>
<tr><td rowspan="2"><strong>RMS [A]</strong></td><td rowspan="2"><strong>Fondamen-tal [A]</strong></td><td colspan="2"><strong>THDi : 5 %</strong></td><td colspan="2"><strong>THDi : 10 %</strong></td></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td></tr>
<tr><td>05-01A3</td><td>Tous</td><td>0,9</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-01A8</td><td>Tous</td><td>1,3</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-02A4</td><td>Tous</td><td>1,8</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-003A</td><td>Tous</td><td>2,3</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-004A</td><td>Tous</td><td>3,1</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-05A6</td><td>Tous</td><td>4,3</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-07A2</td><td>Tous</td><td>5,7</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-09A2</td><td>Tous</td><td>7,4</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>05-12A5</td><td>Tous</td><td>9,8</td><td>–</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
</table>
</div>

<span id="page-189"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Variateur de fréquence</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Code pro-duit</strong></td><td rowspan="3"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant d’entrée nominal 441-500 V</strong></td><td rowspan="3"><strong>Courant nominal 440-480 V 60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL type ouvert</strong></td></tr>
<tr><td rowspan="2"><strong>RMS [A]</strong></td><td rowspan="2"><strong>Fondamen-tal [A]</strong></td><td colspan="2"><strong>THDi : 5 %</strong></td><td colspan="2"><strong>THDi : 10 %</strong></td></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td></tr>
<tr><td>05-16A0</td><td>Tous</td><td>13,4</td><td>–</td><td>–</td><td>P2AX1e</td><td>132N6492</td><td>P2AX1e</td><td>132N6786</td></tr>
<tr><td>05-24A0</td><td>Tous</td><td>20,0</td><td>–</td><td>–</td><td>P2AX2e</td><td>132N6496</td><td>P2AX2i</td><td>132N6787</td></tr>
<tr><td>05-31A0</td><td>Tous</td><td>26,0</td><td>–</td><td>–</td><td>P2AX2e</td><td>132N6497</td><td>P2AX2i</td><td>132N6788</td></tr>
<tr><td>05-38A0</td><td>Tous</td><td>31,0</td><td>–</td><td>–</td><td>P2AX3i</td><td>132N6498</td><td>P2AX3i</td><td>132N6789</td></tr>
<tr><td>05-43A0</td><td>Tous</td><td>37,0</td><td>–</td><td>–</td><td>P2AX3i</td><td>132N6499</td><td>P2AX3i</td><td>132N6790</td></tr>
<tr><td>05-61A0</td><td>Tous</td><td>50,0</td><td>–</td><td>–</td><td>P2AX3i</td><td>132N6500</td><td>P2AX3i</td><td>132N6791</td></tr>
<tr><td>05-73A0</td><td>Tous</td><td>61,0</td><td>–</td><td>–</td><td>P2AX4i</td><td>132N6501</td><td>P2AX4i</td><td>132N6792</td></tr>
<tr><td>05-90A0</td><td>Tous</td><td>74,0</td><td>–</td><td>–</td><td>P2AX4e</td><td>132N6502</td><td>P2AX4e</td><td>132N6793</td></tr>
<tr><td>05-106A</td><td>Tous</td><td>90,0</td><td>–</td><td>–</td><td>P2AX5e</td><td>132N6503</td><td>P2AX5e</td><td>132N6794</td></tr>
<tr><td>05-147A</td><td>Tous</td><td>122,0</td><td>–</td><td>–</td><td>P2AX5e</td><td>132N6506</td><td>P2AX5e</td><td>132N6795</td></tr>
<tr><td>05-170A</td><td>Tous</td><td>145,0</td><td>–</td><td>–</td><td>P2AX6e</td><td>132N6510</td><td>P2AX6i</td><td>132N6796</td></tr>
<tr><td rowspan="2">05-206A</td><td>LO</td><td>189,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6511</td><td>P2AX6i</td><td>132N6798</td></tr>
<tr><td>HO1</td><td>160,0</td><td>–</td><td>–</td><td>P2AX6e</td><td>132N6510</td><td>P2AX6i</td><td>132N6796</td></tr>
<tr><td rowspan="2">05-245A</td><td>LO</td><td>231,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6512</td><td>P2AX7i</td><td>132N6799</td></tr>
<tr><td>HO1</td><td>189,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6511</td><td>P2AX6i</td><td>132N6798</td></tr>
<tr><td rowspan="2">05-302A</td><td>LO</td><td>291,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>132N6513</td><td>P2AX7i</td><td>132N6800</td></tr>
<tr><td>HO1</td><td>231,0</td><td>–</td><td>–</td><td>P2AX7i</td><td>132N6512</td><td>P2AX7i</td><td>132N6799</td></tr>
<tr><td rowspan="2">05-385A</td><td>LO</td><td>350,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td>HO1</td><td>291,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>132N6513</td><td>P2AX7i</td><td>132N6800</td></tr>
<tr><td rowspan="2">05-395A</td><td>LO</td><td>350,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td>HO1</td><td>291,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>132N6513</td><td>P2AX7i</td><td>132N6800</td></tr>
<tr><td rowspan="2">05-480A</td><td>LO</td><td>439,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N9615</td><td>P2AX8e</td><td>132N9617</td></tr>
<tr><td>HO1</td><td>350,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td rowspan="2">05-588A</td><td>LO</td><td>501,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>2 x 132N6513</td><td>P2AX7i</td><td>2 x 132N6800</td></tr>
<tr><td>HO1</td><td>439,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>132N9615</td><td>P2AX8e</td><td>132N9617</td></tr>
<tr><td rowspan="2">05-685A</td><td>LO</td><td>568,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>2 x 132N6513</td><td>P2AX7i</td><td>2 x 132N6800</td></tr>
<tr><td>HO1</td><td>501,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>2 x 132N6513</td><td>P2AX7i</td><td>2 x 132N6800</td></tr>
<tr><td rowspan="2">05-736A</td><td>LO</td><td>633,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td>HO1</td><td>568,0</td><td>–</td><td>–</td><td>P2AX8i</td><td>2 x 132N6513</td><td>P2AX7i</td><td>2 x 132N6800</td></tr>
</table>
</div>

<span id="page-190"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Variateur de fréquence</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Code pro-duit</strong></td><td rowspan="3"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant d’entrée nominal 441-500 V</strong></td><td rowspan="3"><strong>Courant nominal 440-480 V 60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL type ouvert</strong></td></tr>
<tr><td rowspan="2"><strong>RMS [A]</strong></td><td rowspan="2"><strong>Fondamen-tal [A]</strong></td><td colspan="2"><strong>THDi : 5 %</strong></td><td colspan="2"><strong>THDi : 10 %</strong></td></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td></tr>
<tr><td rowspan="2">05-799A</td><td>LO</td><td>703,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td>HO1</td><td>629,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td rowspan="2">05-893A</td><td>LO</td><td>755,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9614</td><td>P2AX7e</td><td>2 x 132N9616</td></tr>
<tr><td>HO1</td><td>674,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td rowspan="2">05-1 000</td><td>LO</td><td>863,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9615</td><td>P2AX8e</td><td>2 x 132N9617</td></tr>
<tr><td>HO1</td><td>755,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9614</td><td>P2AX7e</td><td>2 x 132N9616</td></tr>
<tr><td rowspan="2">05-1 120</td><td>LO</td><td>990,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>3 x 132N6514</td><td>P2AX7e</td><td>3 x 132N6801</td></tr>
<tr><td>HO1</td><td>863,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>2 x 132N9615</td><td>P2AX8e</td><td>2 x 132N9617</td></tr>
<tr><td rowspan="2">05-1 260</td><td>LO</td><td>1 107,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>3 x 132N9614</td><td>P2AX7e</td><td>3 x 132N9616</td></tr>
<tr><td>HO1</td><td>990,0</td><td>–</td><td>–</td><td>P2AX8e</td><td>3 x 132N6514</td><td>P2AX7e</td><td>3 x 132N6801</td></tr>
</table>
</div>

#### 12.3.1.5 Kits IP21/UL type 1 et plaques arrière pour Advanced Harmonic Filter OF7P2

**Tableau 104: Terminologie utilisée dans les tableaux de sélection du kit IP21/UL type 1 pour Advanced Harmonic Filter OF7P2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terme</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Châssis</td><td>Désignation de l’armoire du filtre avec classe de protection IP20/UL type 1.</td></tr>
<tr><td>Kit IP21/type 1</td><td>Les kits en option sont conçus comme des kits génériques qui correspondent aux ar-moires individuelles du filtre harmonique. Le kit de mise à niveau est destiné à une instal-lation sur site.</td></tr>
<tr><td>Kit de base</td><td>Kit de base sans circuit intégré pour déconnecter les condensateurs du filtre. Ce kit fait passer la classe de protection du filtre à IP21/UL type 1.</td></tr>
<tr><td>Avec circuit intégré</td><td>Kit de base avec circuit intégré pour déconnecter les condensateurs du filtre. Ce kit fait passer le filtre à une classe de protection IP21/UL type 1, et comprend un circuit intégré pour déconnecter les condensateurs du filtre au moyen d’une fonction de commande dédiée du variateur de fréquence. Il s’agit de kits génériques qui prennent en charge le programme complet de filtre harmonique avec des réglages individuels correspondant à la tension d’alimentation du réseau.</td></tr>
<tr><td>Châssis IP21/type 1</td><td>Désignation de l’armoire du filtre complet avec le kit IP21/UL type 1 monté.</td></tr>
</table>
</div>

<span id="page-191"></span>

**Tableau 105: Accessoires pour Advanced Harmonic Filter OF7P2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Kit de mise à niveau IP21 (accessoire)</strong></th><th rowspan="2"><strong>Plaque arrière</strong></th></tr>
<tr><td colspan="2"><strong>Kit de base</strong></td><td colspan="2"><strong>Kit avec circuit de découplage des condensateurs inté-gré</strong></td></tr>
<tr><td><strong>Nom</strong></td><td><strong>Code produit</strong></td><td><strong>Nom</strong></td><td><strong>Code produit</strong></td><td><strong>Code produit</strong></td></tr>
<tr><td>Kit IP21/UL type 1 – P2KX1b</td><td>136B3119</td><td>Kit IP21/UL type 1 + contacteur – P2KX1b</td><td>136B3132</td><td>130B3283</td></tr>
<tr><td>Kit IP21/UL type 1 – P2KX2b</td><td>136B3120</td><td>Kit IP21/UL type 1 + contacteur – P2KX2b</td><td>136B3133</td><td>130B3284</td></tr>
<tr><td>Kit IP21/UL type 1 – P2KX3b</td><td>136B3121</td><td>Kit IP21/UL type 1 + contacteur – P2KX3b</td><td>136B3134</td><td>130B3285</td></tr>
<tr><td>Kit IP21/UL type 1 – P2KX4b</td><td>136B3122</td><td>Kit IP21/UL type 1 + contacteur – P2KX4b</td><td>136B3135</td><td>130B3286</td></tr>
<tr><td>Kit IP21/UL type 1 – P2KX5b</td><td>136B3123</td><td>Kit IP21/UL type 1 + contacteur – P2KX5b</td><td>136B3136</td><td>130B3287</td></tr>
<tr><td>Kit IP21/UL type 1 – P2KX6b</td><td>136B3124</td><td>Kit IP21/UL type 1 + contacteur – P2KX6b</td><td>136B3137</td><td>130B3287</td></tr>
<tr><td>Kit IP21/UL type 1 – P2KX7b</td><td>136B3125</td><td>Kit IP21/UL type 1 + contacteur – P2KX7b</td><td>136B3138</td><td>130B3288</td></tr>
<tr><td>Kit IP21/UL type 1 – P2KX8b</td><td>136B3126</td><td>Kit IP21/UL type 1 + contacteur – P2KX8b</td><td>136B3139</td><td>130B3288</td></tr>
</table>
</div>

### 12.3.2 Filtres sinus

#### 12.3.2.1 Directives de sélection

Les filtres sinus sont sélectionnés pour correspondre au courant de sortie du variateur de fréquence. Sélectionner un filtre qui correspond à la surcharge nominale (LO, HO1 ou HO2) sélectionnée pour l’application et la tension d’alimentation.

Pour plus de détails sur la sélection et la commande d’un filtre sinus, voir <u>12.3.2.2 Sine-wave Filter OF7S1.</u>

Pour plus d’informations sur les filtres pour les châssis Fx09-Fx12, contacter Danfoss.

Pour plus d’informations sur l’installation des filtres, voir le _Guide d’installation du Sine-wave Filter OF7S1de la série iC7_ .

#### 12.3.2.2 Sine-wave Filter OF7S1

**Tableau 106: Terminologie utilisée dans le tableau de sélection des filtres sinus**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terme</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Code produit</td><td>Code produit du variateur de fréquence. Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle.</td></tr>
<tr><td>Réglage de surcharge</td><td>Réglage de surcharge du variateur de fréquence.</td></tr>
<tr><td>Courant nominal de sortie</td><td>Courant nominal de sortie du variateur de fréquence dans la plage de tension d’alimentation donnée et selon la capacité de surcharge sélectionnée.</td></tr>
<tr><td>Courant nominal</td><td>Courant nominal du filtre dans la plage de tension d’alimentation donnée, fréquence du moteur 0-70 Hz.</td></tr>
</table>
</div>

<span id="page-192"></span>

**Tableau 106: Terminologie utilisée dans le tableau de sélection des filtres sinus - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terme</strong></th><th><strong>Description</strong></th></tr>
<tr><td>N° de code</td><td>Numéro de code produit du filtre sinus qui correspond aux conditions de fonctionne-ment du variateur de fréquence. Les classes de protection sont IP00 ou IP20 et UL type ouvert. Un kit de mise à niveau IP21/UL type 1 est disponible en option.</td></tr>
<tr><td>Châssis</td><td>Désignation du châssis du filtre, également utilisée comme référence dans les schémas mécaniques.</td></tr>
</table>
</div>

**Tableau 107: Tableau de sélection pour le Sine-wave Filter OF7S1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Variateur de fréquence</strong></th><th colspan="6"><strong>Sine-wave Filter</strong></th></tr>
<tr><td rowspan="2"><strong>Code pro-duit</strong></td><td rowspan="2"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant nominal de sor-tie</strong></td><td colspan="2"><strong>Courant nominal</strong></td><td colspan="2"><strong>IP00/UL type ouvert</strong></td><td colspan="2"><strong>IP20/UL type ouvert</strong> <sup>(1)</sup></td></tr>
<tr><td><strong>380-440 V [A]</strong></td><td><strong>441-500 V [A]</strong></td><td><strong>380-440 V [A]</strong></td><td><strong>441-500 V [A]</strong></td><td><strong>N° de code</strong></td><td><strong>Châssis</strong></td><td><strong>N° de code</strong></td><td><strong>Châssis</strong></td></tr>
<tr><td rowspan="3">05-01A3</td><td>LO</td><td>1,3</td><td>1,2</td><td>2,4</td><td>2,1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td>HO1</td><td>1,3</td><td>1,2</td><td>2,4</td><td>2,1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td>HO2</td><td>0,9</td><td>0,8</td><td>2,4</td><td>2,1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td rowspan="3">05-01A8</td><td>LO</td><td>1,8</td><td>1,6</td><td>2,4</td><td>2,1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td>HO1</td><td>1,8</td><td>1,6</td><td>2,4</td><td>2,1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td>HO2</td><td>1,3</td><td>1,1</td><td>2,4</td><td>2,1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td rowspan="3">05-02A4</td><td>LO</td><td>2,4</td><td>2,1</td><td>2,4</td><td>2,1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td>HO1</td><td>2,4</td><td>2,1</td><td>2,4</td><td>2,1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td>HO2</td><td>1,8</td><td>1,6</td><td>2,4</td><td>2,1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td rowspan="3">05-03A0</td><td>LO</td><td>3,0</td><td>2,1</td><td>4,0</td><td>3,4</td><td>132H5061</td><td>S1C02</td><td>132H5071</td><td>S1A02</td></tr>
<tr><td>HO1</td><td>3,0</td><td>2,7</td><td>4,0</td><td>3,4</td><td>132H5061</td><td>S1C02</td><td>132H5071</td><td>S1A02</td></tr>
<tr><td>HO2</td><td>2,4</td><td>2,1</td><td>4,0</td><td>3,4</td><td>132H5061</td><td>S1C02</td><td>132H5071</td><td>S1A02</td></tr>
<tr><td rowspan="3">05-04A0</td><td>LO</td><td>4,0</td><td>3,4</td><td>4,0</td><td>3,4</td><td>132H5061</td><td>S1C02</td><td>132H5071</td><td>S1A02</td></tr>
<tr><td>HO1</td><td>4,0</td><td>3,4</td><td>4,0</td><td>3,4</td><td>132H5061</td><td>S1C02</td><td>132H5071</td><td>S1A02</td></tr>
<tr><td>HO2</td><td>3,4</td><td>3,0</td><td>4,0</td><td>3,4</td><td>132H5061</td><td>S1C02</td><td>132H5071</td><td>S1A02</td></tr>
<tr><td rowspan="3">05-05A6</td><td>LO</td><td>5,6</td><td>4,8</td><td>7,2</td><td>6,3</td><td>132H5062</td><td>S1C02</td><td>132H5072</td><td>S1A02</td></tr>
<tr><td>HO1</td><td>5,6</td><td>4,8</td><td>7,2</td><td>6,3</td><td>132H5062</td><td>S1C02</td><td>132H5072</td><td>S1A02</td></tr>
<tr><td>HO2</td><td>4,3</td><td>3,4</td><td>7,2</td><td>6,3</td><td>132H5062</td><td>S1C02</td><td>132H5072</td><td>S1A02</td></tr>
<tr><td rowspan="3">05-07A2</td><td>LO</td><td>7,2</td><td>6,3</td><td>7,2</td><td>6,3</td><td>132H5062</td><td>S1C02</td><td>132H5072</td><td>S1A02</td></tr>
<tr><td>HO1</td><td>7,2</td><td>6,3</td><td>7,2</td><td>6,3</td><td>132H5062</td><td>S1C02</td><td>132H5072</td><td>S1A02</td></tr>
<tr><td>HO2</td><td>5,6</td><td>4,8</td><td>7,2</td><td>6,3</td><td>132H5062</td><td>S1C02</td><td>132H5072</td><td>S1A02</td></tr>
<tr><td rowspan="3">05-09A2</td><td>LO</td><td>9,2</td><td>8,2</td><td>12,5</td><td>11</td><td>132H5063</td><td>S1C02</td><td>132H5073</td><td>S1A02</td></tr>
<tr><td>HO1</td><td>9,2</td><td>8,2</td><td>12,5</td><td>11</td><td>132H5063</td><td>S1C02</td><td>132H5073</td><td>S1A02</td></tr>
<tr><td>HO2</td><td>8</td><td>6,3</td><td>12,5</td><td>11</td><td>132H5063</td><td>S1C02</td><td>132H5073</td><td>S1A02</td></tr>
</table>
</div>

<span id="page-193"></span>

**Tableau 107: Tableau de sélection pour le Sine-wave Filter OF7S1 - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Variateur de fréquence</strong></th><th colspan="6"><strong>Sine-wave Filter</strong></th></tr>
<tr><td rowspan="2"><strong>Code pro-duit</strong></td><td rowspan="2"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant nominal de sor-tie</strong></td><td colspan="2"><strong>Courant nominal</strong></td><td colspan="2"><strong>IP00/UL type ouvert</strong></td><td colspan="2"><strong>IP20/UL type ouvert</strong> <sup>(1)</sup></td></tr>
<tr><td><strong>380-440 V [A]</strong></td><td><strong>441-500 V [A]</strong></td><td><strong>380-440 V [A]</strong></td><td><strong>441-500 V [A]</strong></td><td><strong>N° de code</strong></td><td><strong>Châssis</strong></td><td><strong>N° de code</strong></td><td><strong>Châssis</strong></td></tr>
<tr><td rowspan="3">05-12A5</td><td>LO</td><td>12,5</td><td>11</td><td>12,5</td><td>11</td><td>132H5063</td><td>S1C02</td><td>132H5073</td><td>S1A02</td></tr>
<tr><td>HO1</td><td>12,5</td><td>11</td><td>12,5</td><td>11</td><td>132H5063</td><td>S1C02</td><td>132H5073</td><td>S1A02</td></tr>
<tr><td>HO2</td><td>10</td><td>7,6</td><td>12,5</td><td>11</td><td>132H5063</td><td>S1C02</td><td>132H5073</td><td>S1A02</td></tr>
<tr><td rowspan="3">05-16A0</td><td>LO</td><td>16</td><td>14,5</td><td>16</td><td>14,5</td><td>132H5064</td><td>S1C03</td><td>132H5074</td><td>S1A03</td></tr>
<tr><td>HO1</td><td>16</td><td>14,5</td><td>16</td><td>14,5</td><td>132H5064</td><td>S1C03</td><td>132H5074</td><td>S1A03</td></tr>
<tr><td>HO2</td><td>13</td><td>11</td><td>16</td><td>14,5</td><td>132H5064</td><td>S1C03</td><td>132H5074</td><td>S1A03</td></tr>
<tr><td rowspan="3">05-24A0</td><td>LO</td><td>24</td><td>21</td><td>31</td><td>27</td><td>132H5065</td><td>S1C04</td><td>132H5075</td><td>S1A04</td></tr>
<tr><td>HO1</td><td>24</td><td>21</td><td>31</td><td>27</td><td>132H5065</td><td>S1C04</td><td>132H5075</td><td>S1A04</td></tr>
<tr><td>HO2</td><td>17</td><td>14,5</td><td>31</td><td>27</td><td>132H5065</td><td>S1C04</td><td>132H5075</td><td>S1A04</td></tr>
<tr><td rowspan="3">05-31A0</td><td>LO</td><td>31</td><td>27</td><td>31</td><td>27</td><td>132H5065</td><td>S1C04</td><td>132H5075</td><td>S1A04</td></tr>
<tr><td>HO1</td><td>31</td><td>27</td><td>31</td><td>27</td><td>132H5065</td><td>S1C04</td><td>132H5075</td><td>S1A04</td></tr>
<tr><td>HO2</td><td>25</td><td>21</td><td>31</td><td>27</td><td>132H5065</td><td>S1C04</td><td>132H5075</td><td>S1A04</td></tr>
<tr><td rowspan="3">05-38A0</td><td>LO</td><td>38</td><td>34</td><td>43</td><td>40</td><td>132H5066</td><td>S1C05</td><td>132H5077</td><td>S1A05</td></tr>
<tr><td>HO1</td><td>38</td><td>34</td><td>43</td><td>40</td><td>132H5066</td><td>S1C05</td><td>132H5077</td><td>S1A05</td></tr>
<tr><td>HO2</td><td>32</td><td>27</td><td>43</td><td>40</td><td>132H5066</td><td>S1C05</td><td>132H5077</td><td>S1A05</td></tr>
<tr><td rowspan="3">05-43A0</td><td>LO</td><td>43</td><td>40</td><td>43</td><td>40</td><td>132H5066</td><td>S1C05</td><td>132H5077</td><td>S1A05</td></tr>
<tr><td>HO1</td><td>43</td><td>40</td><td>43</td><td>40</td><td>132H5066</td><td>S1C05</td><td>132H5077</td><td>S1A05</td></tr>
<tr><td>HO2</td><td>38</td><td>34</td><td>43</td><td>40</td><td>132H5066</td><td>S1C05</td><td>132H5077</td><td>S1A05</td></tr>
<tr><td rowspan="3">05-61A0</td><td>LO</td><td>61</td><td>55</td><td>73</td><td>66</td><td>132H5067</td><td>S1C05</td><td>132H5078</td><td>S1A06</td></tr>
<tr><td>HO1</td><td>61</td><td>55</td><td>73</td><td>66</td><td>132H5067</td><td>S1C05</td><td>132H5078</td><td>S1A06</td></tr>
<tr><td>HO2</td><td>46</td><td>40</td><td>73</td><td>66</td><td>132H5067</td><td>S1C05</td><td>132H5078</td><td>S1A06</td></tr>
<tr><td rowspan="3">05-73A0</td><td>LO</td><td>73</td><td>66</td><td>73</td><td>66</td><td>132H5067</td><td>S1C05</td><td>132H5078</td><td>S1A06</td></tr>
<tr><td>HO1</td><td>73</td><td>66</td><td>73</td><td>66</td><td>132H5067</td><td>S1C05</td><td>132H5078</td><td>S1A06</td></tr>
<tr><td>HO2</td><td>61</td><td>55</td><td>73</td><td>66</td><td>132H5067</td><td>S1C05</td><td>132H5078</td><td>S1A06</td></tr>
<tr><td rowspan="3">05-90A0</td><td>LO</td><td>90</td><td>81</td><td>106</td><td>96</td><td>132H5068</td><td>S1C07</td><td>132H5080</td><td>S1A07</td></tr>
<tr><td>HO1</td><td>90</td><td>81</td><td>106</td><td>96</td><td>132H5068</td><td>S1C07</td><td>132H5080</td><td>S1A07</td></tr>
<tr><td>HO2</td><td>73</td><td>66</td><td>106</td><td>96</td><td>132H5068</td><td>S1C07</td><td>132H5080</td><td>S1A07</td></tr>
<tr><td rowspan="3">05-106A</td><td>LO</td><td>106</td><td>96</td><td>106</td><td>96</td><td>132H5068</td><td>S1C07</td><td>132H5080</td><td>S1A07</td></tr>
<tr><td>HO1</td><td>106</td><td>96</td><td>106</td><td>96</td><td>132H5068</td><td>S1C07</td><td>132H5080</td><td>S1A07</td></tr>
<tr><td>HO2</td><td>90</td><td>81</td><td>106</td><td>96</td><td>132H5068</td><td>S1C07</td><td>132H5080</td><td>S1A07</td></tr>
<tr><td rowspan="3">05-147A</td><td>LO</td><td>147</td><td>133</td><td>170</td><td>156</td><td>132H5069</td><td>S1C08</td><td>132H5081</td><td>S1A08</td></tr>
<tr><td>HO1</td><td>147</td><td>133</td><td>170</td><td>156</td><td>132H5069</td><td>S1C08</td><td>132H5081</td><td>S1A08</td></tr>
<tr><td>HO2</td><td>106</td><td>96</td><td>170</td><td>156</td><td>132H5069</td><td>S1C08</td><td>132H5081</td><td>S1A08</td></tr>
</table>
</div>

<span id="page-194"></span>

**Tableau 107: Tableau de sélection pour le Sine-wave Filter OF7S1 - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Variateur de fréquence</strong></th><th colspan="6"><strong>Sine-wave Filter</strong></th></tr>
<tr><td rowspan="2"><strong>Code pro-duit</strong></td><td rowspan="2"><strong>Surcharge nominale</strong></td><td colspan="2"><strong>Courant nominal de sor-tie</strong></td><td colspan="2"><strong>Courant nominal</strong></td><td colspan="2"><strong>IP00/UL type ouvert</strong></td><td colspan="2"><strong>IP20/UL type ouvert</strong> <sup>(1)</sup></td></tr>
<tr><td><strong>380-440 V [A]</strong></td><td><strong>441-500 V [A]</strong></td><td><strong>380-440 V [A]</strong></td><td><strong>441-500 V [A]</strong></td><td><strong>N° de code</strong></td><td><strong>Châssis</strong></td><td><strong>N° de code</strong></td><td><strong>Châssis</strong></td></tr>
<tr><td rowspan="3">05-170A</td><td>LO</td><td>170</td><td>156</td><td>170</td><td>156</td><td>132H5069</td><td>S1C08</td><td>132H5081</td><td>S1A08</td></tr>
<tr><td>HO1</td><td>170</td><td>156</td><td>170</td><td>156</td><td>132H5069</td><td>S1C08</td><td>132H5081</td><td>S1A08</td></tr>
<tr><td>HO2</td><td>147</td><td>133</td><td>170</td><td>156</td><td>132H5069</td><td>S1C08</td><td>132H5081</td><td>S1A08</td></tr>
</table>
</div>

_1) Kit IP21/UL type 1 disponible en option._

**Tableau 108: Valeurs caractéristiques des filtres sinus Danfoss**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>L [mH]</strong></th><th><strong>C [µF]</strong></th><th><strong>R [Ω]</strong></th><th><strong>Fres [Hz]</strong></th><th><strong>Fcom min [kHz]</strong></th></tr>
<tr><td>132H4239, 132H5070</td><td>22,0</td><td>1,5</td><td>1,04</td><td>876</td><td>3</td></tr>
<tr><td>132H5061, 132H5071</td><td>12,3</td><td>3,3</td><td>0,734</td><td>790</td><td>3</td></tr>
<tr><td>132H5062, 132H5072</td><td>6,89</td><td>4,95</td><td>0,17</td><td>862</td><td>3</td></tr>
<tr><td>132H5063, 132H5073</td><td>4,4</td><td>10,2</td><td>0,0862</td><td>751</td><td>3</td></tr>
<tr><td>132H5064, 132H5074</td><td>3,24</td><td>12,3</td><td>0,0624</td><td>797</td><td>3</td></tr>
<tr><td>132H5065, 132H5075</td><td>1,76</td><td>18</td><td>0,0235</td><td>894</td><td>3</td></tr>
<tr><td>132H5066, 132H5077</td><td>1,15</td><td>27</td><td>0,0214</td><td>903</td><td>2,7</td></tr>
<tr><td>132H5067, 132H5078</td><td>0,74</td><td>90</td><td>0,00107</td><td>617</td><td>2</td></tr>
<tr><td>132H5068, 132H5080</td><td>0,48</td><td>135</td><td>0,00339</td><td>625</td><td>2</td></tr>
<tr><td>132H5069, 132H5081</td><td>0,32</td><td>210</td><td>0,0023</td><td>614</td><td>2</td></tr>
</table>
</div>

Pour les filtres non inclus dans le tableau <u>Tableau 108, contacter Danfoss.</u>

#### 12.3.2.3 Kits de mise à niveau IP21/UL type 1 pour filtres sinus S1A02-S1A08

**Tableau 109: Tableau de sélection des kits de mise à niveau IP21/UL type 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Filtre sinus (IP20/UL type ouvert)</strong></th><th colspan="3"><strong>Kits d’accessoires IP21/UL type 1</strong></th></tr>
<tr><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Description</strong></td><td><strong>Châssis</strong></td></tr>
<tr><td>132H5070</td><td>S1A02</td><td>136B2782</td><td>Kit IP21/UL type 1 – S1K02b</td><td>S1K02b</td></tr>
<tr><td>132H5071</td><td>S1A02</td><td>136B2782</td><td>Kit IP21/UL type 1 – S1K02b</td><td>S1K02b</td></tr>
<tr><td>132H5072</td><td>S1A02</td><td>136B2782</td><td>Kit IP21/UL type 1 – S1K02b</td><td>S1K02b</td></tr>
<tr><td>132H5073</td><td>S1A02</td><td>136B2782</td><td>Kit IP21/UL type 1 – S1K02b</td><td>S1K02b</td></tr>
<tr><td>132H5074</td><td>S1A03</td><td>136B2783</td><td>Kit IP21/UL type 1 – S1K03b</td><td>S1K03b</td></tr>
<tr><td>132H5075</td><td>S1A04</td><td>136B2784</td><td>Kit IP21/UL type 1– S1K04b</td><td>S1K04b</td></tr>
</table>
</div>

![](_img/p0194-10.png){width=703px}

<span id="page-195"></span>

**Tableau 109: Tableau de sélection des kits de mise à niveau IP21/UL type 1 - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Filtre sinus (IP20/UL type ouvert)</strong></th><th colspan="3"><strong>Kits d’accessoires IP21/UL type 1</strong></th></tr>
<tr><td><strong>Nº de code</strong></td><td><strong>Châssis</strong></td><td><strong>Nº de code</strong></td><td><strong>Description</strong></td><td><strong>Châssis</strong></td></tr>
<tr><td>132H5077</td><td>S1A05</td><td>136B2785</td><td>Kit IP21/UL type 1 – S1K05b</td><td>S1K05b</td></tr>
<tr><td>132H5078</td><td>S1A06</td><td>136B2786</td><td>Kit IP21/UL type 1 – S1K06b</td><td>S1K06b</td></tr>
<tr><td>132H5080</td><td>S1A07</td><td>136B2787</td><td>Kit IP21/UL type 1 – S1K07b</td><td>S1K07b</td></tr>
<tr><td>132H5081</td><td>S1A08</td><td>136B2788</td><td>Kit IP21/UL type 1 – S1K08b</td><td>S1K08b</td></tr>
</table>
</div>

### 12.3.3 Filtres de noyau de mode commun haute fréquence

#### 12.3.3.1 Directives de sélection

Les filtres de noyau de mode commun haute fréquence (HF CM) sont utilisés pour limiter les courants de mode commun à la sortie du variateur. Utiliser toujours le nombre de noyaux correspondant à la longueur du câble. Si trop peu de noyaux sont utilisés, ils se saturent et ne fonctionnent pas correctement. Pour un fonctionnement correct, installer les trois fils de phase moteur (U, V, W) dans les noyaux de mode commun. La PE ne doit pas être installée dans les noyaux de mode commun, mais doit contourner le noyau.

Pour les châssis FK09-FK12 et FB09-FB12, des kits de noyau de mode commun HF dédiés sont disponibles pour l’installation. Pour connaître les codes de commande des kits, voir <u>12.4 Commande des options et accessoires. Chaque kit de noyau HF CM comprend</u> deux noyaux, et est conçu pour être installé à l’intérieur de la protection du variateur. Pour les châssis FK09c/FB09c et FK10c/FB10c, les variateurs peuvent être commandés départ usine avec les noyaux HF CM installés.

Pour plus de détails sur la sélection et la commande d’un filtre HF CM, voir <u>12.3.3.2 Filtres de noyau de mode commun haute fréquence.</u>

Pour plus d’informations sur les filtres pour les châssis Fx06-Fx09, contacter Danfoss.

Pour plus d’informations sur l’installation des filtres HF CM, se reporter au _Manuel de configuration des filtres de sortie_ VLT® (AJ361178726334).

#### 12.3.3.2 Filtres de noyau de mode commun haute fréquence

**Tableau 110: Tableau de sélection des filtres de noyau HF-CM**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Variateur</strong></th><th rowspan="2"><strong>N° de code de filtre</strong></th><th colspan="3"><strong>Nombre de noyaux en fonction de la longueur de câble</strong></th></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Valeur nominale</strong></td><td><strong>≤50 m</strong><br><strong>(≤164 pi)</strong></td><td><strong>≤100 m</strong><br><strong>(≤328 pi)</strong></td><td><strong>≤150 m</strong><br><strong>(≤492 pi)</strong></td></tr>
<tr><td>Fx02</td><td>05-01A3 à 05-12A5</td><td>130B3257</td><td>2</td><td>4</td><td>6</td></tr>
<tr><td>Fx03</td><td>05-16A0</td><td>130B3257</td><td>2</td><td>4</td><td>6</td></tr>
<tr><td>Fx04</td><td>05-24A0 à 05-31A0</td><td>130B3257</td><td>2</td><td>4</td><td>6</td></tr>
<tr><td>Fx05</td><td>05-38A0 à 05-43A0</td><td>130B3257</td><td>2</td><td>4</td><td>6</td></tr>
<tr><td>Fx06</td><td>05-61A0 à 05-73A0</td><td rowspan="4" colspan="4">Contacter Danfoss.</td></tr>
<tr><td>Fx07</td><td>05-90A0 à 05-106A</td></tr>
<tr><td>Fx08</td><td>05-147A à 05-170A</td></tr>
<tr><td>Fx09</td><td>05-206A à 05-385A</td></tr>
<tr><td>Fx10</td><td>05-395A à 05-588A</td><td>130B3259</td><td>2</td><td>4<sup>(1)(1)</sup></td><td>4<sup>(1)</sup></td></tr>
</table>
</div>

<span id="page-196"></span>

**Tableau 110: Tableau de sélection des filtres de noyau HF-CM - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Variateur</strong></th><th rowspan="2"><strong>N° de code de filtre</strong></th><th colspan="3"><strong>Nombre de noyaux en fonction de la longueur de câble</strong></th></tr>
<tr><td><strong>Châssis</strong></td><td><strong>Valeur nominale</strong></td><td><strong>≤50 m</strong><br><strong>(≤164 pi)</strong></td><td><strong>≤100 m</strong><br><strong>(≤328 pi)</strong></td><td><strong>≤150 m</strong><br><strong>(≤492 pi)</strong></td></tr>
<tr><td>Fx11</td><td>05-658A à 05-799A</td><td>130B3260</td><td>2</td><td>2</td><td>4<sup>(1)</sup></td></tr>
<tr><td>Fx12</td><td>05-893A à 05-1260</td><td>130B3260</td><td>2</td><td>2</td><td>4<sup>(1)</sup></td></tr>
</table>
</div>

_1) Applicable aux installations IP20. Les châssis FK09-FK12 et FB09-FB12 n’ont pas d’espace pour loger quatre noyaux._

## 12.4 Commande des options et accessoires

**Tableau 111: Codes produit pour la commande d’options et d’accessoires**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Nom de la pièce</strong></th><th><strong>Compatibilité</strong></th><th><strong>N° de code</strong></th></tr>
<tr><td rowspan="7"><strong>Options et acces-soires du panneau de commande</strong></td><td>Blind Panel OPX00</td><td>Fx02-Fx08</td><td>136B2055</td></tr>
<tr><td>Control Panel 2.8 OPX20</td><td>Fx02-Fx12</td><td>136B3128</td></tr>
<tr><td>Kit de montage aligné du panneau de commande</td><td>Fx02-Fx12</td><td>136B2082</td></tr>
<tr><td>Kit de montage sur porte du panneau de commande</td><td>Fx02-Fx12</td><td>136B2083</td></tr>
<tr><td>Câble du panneau de commande – 2,5 m</td><td>Fx02-Fx12</td><td>136B2084</td></tr>
<tr><td>Câble du panneau de commande – 5 m</td><td>Fx02-Fx12</td><td>136B2085</td></tr>
<tr><td>Câble du panneau de commande – 10 m</td><td>Fx02-Fx12</td><td>136B2086</td></tr>
<tr><td rowspan="5"><strong>Extensions fonc-tionnelles</strong></td><td>General Purpose I/O OC7C0</td><td>Fx02-Fx12</td><td>136B1568</td></tr>
<tr><td>Relay Option OC7R0</td><td>Fx02-Fx12</td><td>136B1567</td></tr>
<tr><td>Encoder/Resolver Option OC7M0</td><td>Fx02-Fx12</td><td>136B1569</td></tr>
<tr><td>Temperature Measurement OC7T0</td><td>Fx02-Fx12</td><td>181B6143</td></tr>
<tr><td>Digital 230 V AC Input OC7D0</td><td>Fx02-Fx12</td><td>136F3568</td></tr>
<tr><td rowspan="13"><strong>Kits de refroidisse-ment pour protec-tions Rittal TS8 et VX25</strong></td><td>Kit de refroidissement avec entrée en bas et sortie en haut, FA09</td><td>FA09</td><td>176F4038</td></tr>
<tr><td>Kit de refroidissement avec entrée en bas et sortie à l’arrière, FA09</td><td>FA09</td><td>176F4040</td></tr>
<tr><td>Kit de refroidissement avec entrée à l’arrière et sortie en haut, FA09</td><td>FA09</td><td>176F4042</td></tr>
<tr><td>Kit de refroidissement avec entrée et sortie à l’arrière, FA09</td><td>FA09</td><td>176F4045</td></tr>
<tr><td>Kit de refroidissement avec entrée et sortie à l’arrière, FK09a/FB09a</td><td>FK09a/FB09a</td><td>176F4184</td></tr>
<tr><td>Kit de refroidissement avec entrée et sortie à l’arrière, FK09c/FB09c</td><td>FK09c/FB09c</td><td>176F4190</td></tr>
<tr><td>Kit de refroidissement avec entrée en bas et sortie en haut, FA10</td><td>FA10</td><td>176F4039</td></tr>
<tr><td>Kit de refroidissement avec entrée en bas et sortie à l’arrière, FA10</td><td>FA10</td><td>176F4041</td></tr>
<tr><td>Kit de refroidissement avec entrée arrière et sortie en haut, FA10</td><td>FA10</td><td>176F4043</td></tr>
<tr><td>Kit de refroidissement avec entrée et sortie à l’arrière, FA10</td><td>FA10</td><td>176F4046</td></tr>
<tr><td>Kit de refroidissement avec entrée et sortie à l’arrière, FK10a/FB10a</td><td>FK10a/FB10a</td><td>176F4185</td></tr>
<tr><td>Kit de refroidissement avec entrée et sortie à l’arrière, FK10c/FB10c</td><td>FK10c/FB10c</td><td>176F4191</td></tr>
<tr><td>Kit de refroidissement avec entrée en bas et sortie en haut pour variateurs de fréquence FA11 – Armoire de 600 mm</td><td>FA11</td><td>176F4047</td></tr>
</table>
</div>

<span id="page-197"></span>

**Tableau 111: Codes produit pour la commande d’options et d’accessoires - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Nom de la pièce</strong></th><th><strong>Compatibilité</strong></th><th><strong>N° de code</strong></th></tr>
<tr><td rowspan="9"></td><td>Kit de refroidissement avec entrée en bas et sortie en haut pour variateurs de fréquence FA11 – Armoire de 800 mm</td><td>FA11</td><td>176F4192</td></tr>
<tr><td>Kit de refroidissement avec entrée en bas et sortie arrière pour va-riateurs de fréquence FA11 – Armoire de 600 mm</td><td>FA11</td><td>176F4059</td></tr>
<tr><td>Kit de refroidissement avec entrée en bas et sortie arrière pour va-riateurs de fréquence FA11 – Armoire de 800 mm</td><td>FA11</td><td>176F4193</td></tr>
<tr><td>Kit de refroidissement avec entrée arrière et sortie en haut pour variateurs de fréquence FA11</td><td>FA11</td><td>176F4061</td></tr>
<tr><td>Kit de refroidissement avec entrée arrière et sortie arrière pour va-riateurs de fréquence FA11</td><td>FA11</td><td>176F4057</td></tr>
<tr><td>Kit de refroidissement avec entrée en bas et sortie en haut pour variateurs de fréquence FA12</td><td>FA12</td><td>176F4048</td></tr>
<tr><td>Kit de refroidissement avec entrée en bas et sortie arrière pour va-riateurs de fréquence FA12</td><td>FA12</td><td>176F4060</td></tr>
<tr><td>Kit de refroidissement avec entrée arrière et sortie en haut pour variateurs de fréquence FA12</td><td>FA12</td><td>176F4062</td></tr>
<tr><td>Kit de refroidissement avec entrée arrière et sortie arrière pour va-riateurs de fréquence FA12</td><td>FA12</td><td>176F4058</td></tr>
<tr><td rowspan="5"><strong>Kits de socle</strong></td><td>Kit de socle 400 mm pour variateurs de fréquence FK09a/FB09a</td><td>FK09a/FB09a</td><td>176F4034</td></tr>
<tr><td>Kit de socle 200 mm pour variateurs de fréquence FK09c/FB09c</td><td>FK09c/FB09c</td><td>176F4036</td></tr>
<tr><td>Kit de socle 400 mm pour variateurs de fréquence FK10a/FB10a</td><td>FK10a/FB10a</td><td>176F4035</td></tr>
<tr><td>Kit de socle 400 mm pour variateurs de fréquence FK11/FB11</td><td>FK11/FB11</td><td>176F4044</td></tr>
<tr><td>Kit de socle 400 mm pour variateurs de fréquence FK12/FB12</td><td>FK12/FB12</td><td>176F4037</td></tr>
<tr><td rowspan="4"><strong>Kits de noyaux de mode commun</strong></td><td>Kit de noyaux de mode commun HF, FK09a/FB09a</td><td>FK09a/FB09a</td><td>176F4174</td></tr>
<tr><td>Kit de noyaux de mode commun HF, FK10a/FB10a</td><td>FK10a/FB10a</td><td>176F4175</td></tr>
<tr><td>Kit de noyaux de mode commun HF, FK11/FB11</td><td>FK11/FB11</td><td>176F4176</td></tr>
<tr><td>Kit de noyaux de mode commun HF pour FK12/FB12</td><td>FK12/FB12</td><td>176F4177</td></tr>
<tr><td rowspan="6"><strong>Kits de protection contre les contacts</strong></td><td>Kit de protection contre les contacts, FK09a/FB09a</td><td>FK09a/FB09a</td><td>176F4164</td></tr>
<tr><td>Kit de protection contre les contacts, FK09c/FB09c</td><td>FK09c/FB09c</td><td>176F4163</td></tr>
<tr><td>Kit de protection contre les contacts, FK10a/FB10a</td><td>FK10a/FB10a</td><td>176F4161</td></tr>
<tr><td>Kit de protection contre les contacts, FK10c/FB10c</td><td>FK10c/FB10c</td><td>176F4162</td></tr>
<tr><td>Kit de protection contre les contacts, FK11/FB11</td><td>FK11/FB11</td><td>176F4132</td></tr>
<tr><td>Kit de protection contre les contacts, FK12/FB12</td><td>FK12/FB12</td><td>176F4135</td></tr>
<tr><td rowspan="4"><strong>Kits de barre de mise à la terre</strong></td><td>Kit de barre de mise à la terre, FK09a/FB09a<sup>(1)(1)</sup></td><td>FK09a/FB09a</td><td>176F4170</td></tr>
<tr><td>Kit de barre de mise à la terre, FK09c/FB09c</td><td>FK09c/FB09c</td><td>176F4186</td></tr>
<tr><td>Kit de barre de mise à la terre, FK10a/FB10a<sup>(1)</sup></td><td>FK10a/FB10a</td><td>176F4171</td></tr>
<tr><td>Kit de barre de mise à la terre, FK10c/FB10c</td><td>FK10c/FB10c</td><td>176F4187</td></tr>
</table>
</div>

<span id="page-198"></span>

**Tableau 111: Codes produit pour la commande d’options et d’accessoires - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Nom de la pièce</strong></th><th><strong>Compatibilité</strong></th><th><strong>N° de code</strong></th></tr>
<tr><td></td><td>Kit de barre de mise à la terre pour FK11/FB11, FK12/FB12<sup>(2)(2)</sup></td><td>FK11/FB11, FK12/FB12</td><td>176F4188</td></tr>
<tr><td><strong>Kits à fils multiples</strong></td><td>Kit à fils multiples, Fx09-Fx10</td><td>Fx09-Fx10</td><td>176F4189</td></tr>
</table>
</div>

_1) Si un kit de filtre de mode commun est utilisé, il n’est pas possible d’utiliser un kit de barre de mise à la terre._

_2) Si un kit de filtre de mode commun est utilisé, les composants du kit de barre de mise à la terre ne peuvent pas être installés côté sortie._

## 12.5 Commande de pièces self-service

Les pièces qu’il peut être nécessaire de remplacer pendant la durée de vie du variateur sont disponibles en tant que pièces de rechange. Les pièces self-service disponibles sont répertoriées dans le Tableau 112. Pour les autres pièces, contacter Danfoss. Une liste des pièces [de rechange disponibles pour les produits est également disponible sur https://www.danfoss.com.](https://www.danfoss.com)

**Tableau 112: Liste des pièces self-service**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de pièce</strong></th><th><strong>Nom de la pièce</strong></th><th><strong>Utilisée dans</strong></th><th><strong>Code produit</strong></th></tr>
<tr><td rowspan="12"><strong>Caches de commande</strong></td><td>Cache du bornier pour iC7, châssis FA02a</td><td>FA02a</td><td>136B2056</td></tr>
<tr><td>Cache du bornier pour iC7, châssis FA02b</td><td>FA02b</td><td>136B2059</td></tr>
<tr><td>Cache du bornier pour iC7, châssis FA03a</td><td>FA03a</td><td>136B2057</td></tr>
<tr><td>Cache du bornier pour iC7, châssis FA03b</td><td>FA03b</td><td>136B2060</td></tr>
<tr><td>Cache du bornier iC7 FA04a-FA05a</td><td>FA04a, FA05a</td><td>136B2058</td></tr>
<tr><td>Cache du bornier iC7 FA04b-FA05b</td><td>FA04b, FA05b</td><td>136B2061</td></tr>
<tr><td>Cache latéral FA03a</td><td>FA03a</td><td>136B2066</td></tr>
<tr><td>Cache latéral FA03b</td><td>FA03b</td><td>136B2069</td></tr>
<tr><td>Cache latéral FA04a</td><td>FA04a</td><td>136B2067</td></tr>
<tr><td>Cache latéral FA04b</td><td>FA04b</td><td>136B2070</td></tr>
<tr><td>Cache latéral FA05a</td><td>FA05a</td><td>136B2068</td></tr>
<tr><td>Cache latéral FA05b</td><td>FA05b</td><td>136B2071</td></tr>
<tr><td rowspan="5"><strong>Supports du panneau de commande</strong></td><td>Support du panneau de commande FA02a</td><td>FA02a</td><td>136B2062</td></tr>
<tr><td>Support du panneau de commande FA02b</td><td>FA02b</td><td>136B2064</td></tr>
<tr><td>Support panneau de commande FA03a-FA05a</td><td>FA03a-FA05a</td><td>136B2063</td></tr>
<tr><td>Support panneau de commande FA03b-FA05b</td><td>FA03b-FA05b</td><td>136B2065</td></tr>
<tr><td>Support du panneau de commande Fx06-Fx08</td><td>Fx06-Fx08</td><td>136B2943</td></tr>
</table>
</div>

<span id="page-199"></span>

**Tableau 112: Liste des pièces self-service - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de pièce</strong></th><th><strong>Nom de la pièce</strong></th><th><strong>Utilisée dans</strong></th><th><strong>Code produit</strong></th></tr>
<tr><td rowspan="8"><strong>Connecteurs de commande</strong></td><td>Connecteurs de carte de commande (X31, X32, X61)</td><td>Carte de commande</td><td>136B1927</td></tr>
<tr><td>Connecteurs E/S (X11, X12, X101, X102)</td><td>Carte d’E/S de base</td><td>136B1924</td></tr>
<tr><td>Connecteurs E/S (X101, X102, X103)</td><td>Relay Option OC7R0</td><td>136B3162</td></tr>
<tr><td>Connecteur E/S (X14)</td><td>General Purpose I/O OC7C0</td><td>136B3160</td></tr>
<tr><td>Connecteur E/S (X15)</td><td>Encoder/Resolver Option OC7M0</td><td>136B3161</td></tr>
<tr><td>Connecteur E/S (X54)</td><td>Temperature Measu-rement OC7T0</td><td>181B6557</td></tr>
<tr><td>Connecteur E/S (X20)</td><td>Digital 230 V AC In-put OC7D0</td><td>136B4606</td></tr>
<tr><td>Connecteur de l’option</td><td>Options</td><td>136B1570</td></tr>
<tr><td rowspan="3"><strong>Connecteurs d’alimentation</strong></td><td>Connecteurs d’alimentation FA02-FA03</td><td>FA02, FA03</td><td>136B2072</td></tr>
<tr><td>Connecteurs d’alimentation FA04</td><td>FA04</td><td>136B2073</td></tr>
<tr><td>Connecteurs d’alimentation FA05</td><td>FA05</td><td>136B2074</td></tr>
<tr><td rowspan="3"><strong>Plaques d’entrée</strong></td><td>Plaque d’entrée FK06</td><td>FK06</td><td>136B2939</td></tr>
<tr><td>Plaque d’entrée FK07</td><td>FK07</td><td>136B2940</td></tr>
<tr><td>Plaque d’entrée FK08</td><td>FK08</td><td>136B2941</td></tr>
<tr><td rowspan="6"><strong>Plaques CEM</strong></td><td>Connecteurs d’alimentation et plaque CEM FA02-FA03</td><td>FA02-FA03</td><td>136B1921</td></tr>
<tr><td>Connecteurs d’alimentation et plaque CEM FA04</td><td>FA04</td><td>136B1922</td></tr>
<tr><td>Connecteurs d’alimentation et plaque CEM FA05</td><td>FA05</td><td>136B1923</td></tr>
<tr><td>Plaque CEM FA06</td><td>FA06</td><td>136B3507</td></tr>
<tr><td>Plaque CEM FA07</td><td>FA07</td><td>136B3508</td></tr>
<tr><td>Plaque CEM FA08</td><td>FA08</td><td>136B3509</td></tr>
<tr><td rowspan="5"><strong>Plaque CEM pour commande</strong></td><td>Emplacement A de la plaque CEM</td><td>Fx02-Fx12</td><td>136B2076</td></tr>
<tr><td>Emplacement B de la plaque CEM</td><td>FA02-FA05</td><td>136B1925</td></tr>
<tr><td>Emplacement C-E de la plaque CEM</td><td>Fx03-Fx12</td><td>136B1928</td></tr>
<tr><td>Plaque CEM pour bus de terrain FA02-FA08</td><td>FA02-FA08</td><td>136B1926</td></tr>
<tr><td>Plaque CEM pour bus de terrain FA09-FA12</td><td>FA09-FA12</td><td>176F3529</td></tr>
<tr><td rowspan="4"><strong>Ventilateurs</strong></td><td>Ventilateur principal FA02</td><td>FA02</td><td>136B2077</td></tr>
<tr><td>Ventilateur principal FA03</td><td>FA03</td><td>136B2078</td></tr>
<tr><td>Ventilateur principal FA04</td><td>FA04</td><td>136B2079</td></tr>
<tr><td>Ventilateur principal FA05</td><td>FA05</td><td>136B2080</td></tr>
<tr><td><strong>Filtre de porte</strong></td><td>Filtre de porte pour FK09-FK12/FB09-FB12</td><td>FK09-FK12/FB09-FB12</td><td>176F3353</td></tr>
</table>
</div>

<span id="page-200"></span>

<span id="page-201"></span>

<span id="page-202"></span>

![](_img/p0202-00.png){width=136px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.

*136R0269*
