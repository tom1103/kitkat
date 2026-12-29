# 6.1 Présentation des descriptions des paramètres

## 6.1.1 Lecture du tableau des paramètres

Le guide d’application comprend des tableaux donnant un aperçu des paramètres. Les descriptions suivantes expliquent comment lire les paramètres.

-1 2 3 45 6 7 8

- **Illustration 58: Lecture du tableau des paramètres 1** L’indice et le nom du paramètre. Les indices de paramètres **2** Texte d’aide du paramètre visible sur le panneau de commencent par un P. commande et MyDrive® Insight.

- **3** Réglage d’usine par défaut. **4** Unité du paramètre. Si le paramètre est un paramètre d’affichage d’état, la valeur par défaut est NA.

- **5** Type de données du paramètre. Voir <u>6.1.2 Explication des</u> **6** Type de paramètre. Les paramètres ont des plages de <u>types de données.</u> valeurs ou des sélections définies. Voir 6.1.3 <u>Explication des types de paramètres.</u>

- **7** Type d’accès du paramètre. Voir <u>6.1.4 Explication des types</u> **8** Numéro de paramètre unique, correspondant à la <u>d’accès.</u> programmation du PLC.

**Illustration 58: Lecture du tableau des paramètres**

## 6.1.2 Explication des types de données

Le tableau suivant donne un aperçu des types de données utilisés dans l’application logicielle iC7.

**Tableau 23: Vue d’ensemble des types de données**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de données</strong></th><th><strong>Description</strong></th><th><strong>Taille (Bits)</strong></th><th><strong>Plage</strong></th></tr>
<tr><td>BOOL</td><td>Booléen</td><td>1</td><td>0–1</td></tr>
<tr><td>INT</td><td>Nombre entier</td><td>16</td><td>-32,768 … 32,767</td></tr>
<tr><td>DINT</td><td>Nombre entier double</td><td>32</td><td>-2,147,483,648 … 2,147,483,647</td></tr>
<tr><td>USINT</td><td>Entier court non signé</td><td>8</td><td>0–255</td></tr>
<tr><td>UINT</td><td>Nombre entier non signé</td><td>16</td><td>0–65,535</td></tr>
<tr><td>UDINT</td><td>Entier double non signé</td><td>32</td><td>0–4,294,967,295</td></tr>
<tr><td>REAL</td><td>Nombre réel</td><td>32</td><td>-3.402823466 E+38 (environ 7 chiffres) … -1.175494351 E-38 (environ 7 chiffres) and +1.175494351 E-38 (environ<br>7 chiffres) … +3.402823466 E+38 (environ 7 chiffres)</td></tr>
<tr><td>WORD</td><td>Chaîne de bits de longueur 16</td><td>16</td><td>0–65,535 (16#00–16#FFFF)</td></tr>
<tr><td>STRING</td><td>Séquence de caractères</td><td>N/A</td><td>1 octet par caractère</td></tr>
<tr><td>ULINT</td><td>Entier court non signé</td><td>64</td><td>0–18,446,744,073,709,551,615</td></tr>
<tr><td>DATE_AND_TIME</td><td>Informations de date et heure</td><td>64</td><td>N/A</td></tr>
</table>
</div>

<span id="page-84"></span>

## 6.1.3 Explication des types de paramètres

Le tableau suivant répertorie les différents types de paramètres.

**Tableau 24: Types et descriptions des paramètres**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Selection</td><td>Le paramètre fournit une liste de sélections de valeurs.</td></tr>
<tr><td>Range (0–255)</td><td>La valeur du paramètre se situe dans la plage spécifiée. Dans cet exemple, le paramètre peut avoir n’importe quelle valeur comprise entre 0 et 255.</td></tr>
<tr><td>Range (*–*)</td><td>La valeur du paramètre peut être définie dans la plage complète du type de données REAL. Voir 6.1.2 Explication des types de données.</td></tr>
<tr><td>Range (0–*)</td><td>La valeur du paramètre peut être réglée dans la plage supérieure du type de données REAL. Voir 6.1.2 Explication des types de données.</td></tr>
<tr><td>Range (Unit dependent)</td><td>La plage dépend de l’unité sélectionnée et est visible dans MyDrive Insight et sur le panneau de commande.</td></tr>
</table>
</div>

## 6.1.4 Explication des types d’accès

Le tableau suivant répertorie les différents types d’accès aux paramètres.

**Tableau 25: Types et descriptions des paramètres**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type d’accès</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Read/Write</td><td>Les informations relatives aux paramètres peuvent être lues ou modifiées.</td></tr>
<tr><td>Read only</td><td>Les informations sur les paramètres sont seulement disponibles en lecture.</td></tr>
<tr><td>Read/Conditional Write</td><td>Possibilité de lire et de modifier les informations relatives aux paramètres. Les réglages des para-mètres ne peuvent pas être modifiés tant que le variateur est en marche. Le variateur doit être mis en roue libre pour modifier les valeurs des paramètres.</td></tr>
</table>
</div>
