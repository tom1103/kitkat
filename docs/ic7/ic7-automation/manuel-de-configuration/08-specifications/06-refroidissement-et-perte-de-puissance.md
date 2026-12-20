# 8.6 Refroidissement et perte de puissance

## 8.6.1 Perte de puissance

Le variateur de fréquence dissipe la chaleur due à une perte de puissance lors de la mise sous tension et du fonctionnement. Les principales sources de dissipation de chaleur sont :

- Radiateur (refroidissement des IGBT et des thyristors)

- Bobine d’induction du bus CC

- Condensateurs du bus CC

- Barres bus (applicables aux modèles Fx09-Fx12)

Les variateurs de fréquence peuvent être montés côte à côte, et un ventilateur à vitesse variable est utilisé pour le refroidissement pulsé.

Les pertes de puissance du variateur de fréquence sont répertoriées au <u>Tableau 43. Les données de perte de puissance à d’autres points</u> de fonctionnement conformément à la norme CEI 61800-9-2 sont disponibles dans MyDrive® ecoSmart™.

**Tableau 43: Perte de puissance par unité**

|**Code produit**<sup>(1)(1)</sup>|**Surcharge faib**|**le**|**Surcharge élev**|**ée**|**Surcharge éle**<br>**sif**|**vée avec usage inten-**|
|---|---|---|---|---|---|---|
||**Ptyp**<br>(2)(2)**[W]**|**Pmax**<br>(3)(3)**[W]**|**Ptyp**<br>(2)**[W]**|**Pmax**<br>(3)**[W]**|**Ptyp**<br>(2)**[W]**|**Pmax**<br>(3)**[W]**|
|05-01A3|26|31|26|31|24|27|
|05-01A8|29|36|29|36|26|31|
|05-02A4|31|44|31|44|29|36|
|05-03A0|35|52|35|52|32|45|
|05-04A0|40|67|40|67|37|58|
|05-05A6|50|83|50|83|43|66|
|05-07A2|59|105|59|105|49|82|
|05-09A2|69|126|69|126|63|109|
|05-12A5|76|175|76|175|71|130|
|05-16A0|92|221|92|221|77|171|

<span id="page-74"></span>

**Tableau 43: Perte de puissance par unité - (suite)**

|**Code produit**<sup>(1)(1)</sup>|**Surcharge faib**|**le**|**Surcharge élev**|**ée**|**Surcharge éle**<br>**sif**|**vée avec usage inten-**|
|---|---|---|---|---|---|---|
||**Ptyp**<br>(2)(2)**[W]**|**Pmax**<br>(3)(3)**[W]**|**Ptyp**<br>(2)**[W]**|**Pmax**<br>(3)**[W]**|**Ptyp**<br>(2)**[W]**|**Pmax**<br>(3)**[W]**|
|05-24A0|128|315|128|315|95|207|
|05-31A0|162|397|162|397|133|305|
|05-38A0|197|484|197|484|169|391|
|05-43A0|220|541|220|541|195|462|
|05-61A0|269|650|269|650|207|460|
|05-73A0|320|817|320|817|269|647|
|05-90A0|406|992|406|992|344|766|
|05-106A|461|1204|461|1204|395|977|
|05-147A|659|1682|659|1682|499|1155|
|05-170A|708|1845|708|1845|620|1546|
|05-206A|976|2316|827|1867|738|1604|
|05-245A|1114|2651|955|2172|817|1771|
|05-302A|1369|3438|1118|2658|959|2180|
|05-385A|1648|4053|1357|3041|1139|2434|
|05-395A|1764|4061|1445|3029|1233|2468|
|05-480A|2117|5123|1732|3969|1453|3052|
|05-588A|2570|6348|2111|4975|1733|3889|
|05-658A|3235|7576|2940|6698|2500|5433|
|05-736A|3578|8553|3242|7539|2948|6676|
|05-799A|3854|9339|3400|7962|3242|7495|
|05-893A|4438|10547|4045|9321|3788|8538|
|05-1 000|4869|11823|4357|10207|4022|9179|
|05-1 120|5152|13354|4622|11638|4164|10197|
|05-1 260|5772|15402|5042|12981|4602|11564|

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

_2) Perte de puissance absolue à 50 % de la fréquence de sortie nominale et 50 % du couple nominal_

_3) Perte de puissance absolue à 100 % de la fréquence de sortie nominale et 100 % du couple nominal_

## 8.6.2 Débit d’air et niveaux sonores

Pour assurer un refroidissement correct du variateur, un débit d’air correct est nécessaire. Les valeurs indiquent le débit maximal à pleine vitesse du ventilateur pour chaque châssis.

Pendant le fonctionnement, le variateur émet du bruit. Le niveau de pression acoustique dépend de la taille du variateur, de la charge réelle et des conditions environnantes. La principale source de bruit est le ventilateur de refroidissement du variateur. Pour les châssis Fx09-Fx12, les données de débit d’air sont indiquées à la fois pour le ventilateur du radiateur et pour le ventilateur supérieur ou de porte. Le ventilateur du radiateur est le ventilateur principal fournissant un débit d’air sur le radiateur, et le ventilateur supérieur ou de porte fournit un débit d’air supplémentaire dans l’électronique de commande.

<span id="page-75"></span>

Respecter les réglementations locales relatives à l’environnement de travail et à la protection du personnel en ce qui concerne les niveaux de bruit acoustique.

**Tableau 44: Débit d’air et niveaux sonores pour châssis IP20/UL type ouvert (FA02-FA12)**

|**Châssis**|**Débit d’air (m**<sup>**3**</sup>**/h [**|**cfm])**|**Niveau sonore dB(A)**|||
|---|---|---|---|---|---|
||**Ventilateur du**<br>**radiateur**|**Ventilateur**<br>**supérieur/de porte**|**Vitesse du ventila-**<br>**teur à 40 %**|**Vitesse du ventila-**<br>**teur à 80 %**|**Vitesse du ventila-**<br>**teur à 100 %**|
|FA02|50 (29)|–|41|49|52|
|FA03|100 (59)|–|35|50|56|
|FA04|165 (97)|–|40|55|59|
|FA05|280 (165)|–|46|61|65|
|FA06|280 (165)|–|46|57|62|
|FA07|280 (165)|–|50|64|71|
|FA08|370 (218)|–|54|65|71|
|FA09|638 (375)|150 (88)|63|75|78|
|FA10|638 (375)|150 (88)|57|72|79|
|FA11|994 (585)|660 (390)|61|71|76|
|FA12|1 206 (710)|660 (390)|62|74|78|

**Tableau 45: Débit d’air et niveaux sonores pour châssis IP21/type 1 (FK06-FK12)**

|**Châssis**|**Débit d’air (m**<sup>**3**</sup>**/h [**|**cfm])**|**Niveau sonore dB(A)**|||
|---|---|---|---|---|---|
||**Ventilateur du**<br>**radiateur**|**Ventilateur**<br>**supérieur/de porte**|**Vitesse du ventila-**<br>**teur à 40 %**|**Vitesse du ventila-**<br>**teur à 80 %**|**Vitesse du ventila-**<br>**teur à 100 %**|
|FK06|280 (165)|–|46|57|62|
|FK07|280 (165)|–|50|64|71|
|FK08|370 (218)|–|54|65|71|
|FK09|638 (375)|144 (85)|57|73|77|
|FK10|638 (375)|204 (120)|57|72|79|
|FK11|994 (585)|595 (350)|63|73|79|
|FK12|1 206 (710)|1 020 (600)|71|75|79|

**Tableau 46: Débit d’air et niveaux sonores pour châssis IP54/UL type 12 (FB09-FB12)**

|**Châssis**|**Débit d’air (m**<sup>**3**</sup>**/h [**|**cfm])**|**Niveau sonore dB(A)**|||
|---|---|---|---|---|---|
||**Ventilateur du**<br>**radiateur**|**Ventilateur**<br>**supérieur/de porte**|**Vitesse du ventila-**<br>**teur à 40 %**|**Vitesse du ventila-**<br>**teur à 80 %**|**Vitesse du ventila-**<br>**teur à 100 %**|
|FB09|638 (375)|144 (85)|57|73|77|
|FB10|638 (375)|204 (120)|57|72|79|
|FB11|994 (585)|595 (350)|63|73|79|
|FB12|1 206 (710)|1 020 (600)|71|75|79|

<span id="page-76"></span>
