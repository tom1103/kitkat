# 4 Sélection des filtres de sortie

## 4.1 Comment sélectionner le bon filtre de sortie

Un filtre de sortie se choisit en fonction du courant nominal du moteur. Tous les filtres sont prévus pour une surcharge de 160 % pendant 1 minute, toutes les 10 minutes.

### 4.1.1 Vue générale du produit

Pour un aperçu clair, le Tableau 4.1 Sélection du filtre indique quel filtre sinus convient à un variateur de fréquence donné. Cette sélection s'appuie sur une surcharge de 160 % pendant une minute toutes les 10 minutes et n'est fournie qu'à titre indicatif.

|||Alimentation|secteur 3 x 240|à 500 V||||
|---|---|---|---|---|---|---|---|
|Courant filtre|Fréquence de<br>|Fréquence de sortie max.|Numéro de<br>d|Numéro de<br>d|Taille du|Variateur de f|réquence|
|nominal à 50 Hz|commutation<br>minimale [kHz]|[Hz] avec déclassement|coe<br>IP20|coe<br>IP00|200-240V|380-440V|441-500V|
|2,5|5|120|130B2439|130B2404|PK25-PK37|PK37-PK75|PK37-PK75|
|4,5|5|120|130B2441|130B2406|PK55|P1K1-P1K5|P1K1-P1K5|
|8|5|120|130B2443|130B2408|PK75-P1K5|P2K2-P3K0|P2K2-P3K0|
|10|5|120|130B2444|130B2409||P4K0|P4K0|
|17|5|120|130B2446|130B2411|P2K2-P4K0|P5K5-P7K5|P5K5-P7K5|
|24|4|100|130B2447|130B2412|P5K5|P11K|P11K|
|38|4|100|130B2448|130B2413|P7K5|P15K-P18K|P15K-P18K|
|48|4|100|130B2307|130B2281|P11K|P22K|P22K|
|62|3|100|130B2308|130B2282|P15K|P30K|P30K|
|75|3|100|130B2309|130B2283|P18K|P37K|P37K|
|115|3|100|130B3181|130B3179|P22K-P30K|P45K-P55K|P55K-P75K|
|180|3|100|130B3183|130B3182|P37K-P45K|P75K-P90K|P90K-P110|
|260|3|100|130B3185|130B3184||P110-P132|P132|
|410|3|100|130B3187|130B3186||P160-P200|P160-P200|
|510|3|100|130B3189|130B3188||P250|P250|
|660|2|70|130B3192|130B3191||P315-P355|P315-P355|
|800|2|70|130B3194|130B3193||P400|P400-P450|
|1020|2|70|2 x 130B3189|2 x 130B3188||P450-P500|P500-P560|
|1320|2|70|2 x 130B3192|2 x 130B3191||P560-P630|P630-P710|
|1530|2|70|3 x 130B3189|3 x 130B3188||P710-P800|P800|
|1980|2|70|3 x 130B9192|3 x 130B3191|||P1M0|

Tableau 4.1 Sélection du filtre

<span id="page-19"></span>

|Alimentation secte|ur 3 x 525 à 600/69|0 V|||||
|---|---|---|---|---|---|---|
|Courant filtre<br>|Fréquence de<br>commutation|Fréquence de sortie max.<br>|Numéro de code<br>|Numéro de code<br>|Taille du Variate<br>fréquence|ur de|
|nominal à 50 Hz|minimale [kHz]|[Hz] avec déclassement|IP20|IP00|525-600V|525-690V|
|13|2|70|130B3196|130B3195|PK75-P7K5||
|28|2|100|130B4113|130B4112|P11K-P18K||
|45|2|100|130B4115|130B4114|P22K-P30K|P37K|
|76|2|100|130B4117|130B4116|P37K-P45K|P45K-P55K|
|115|2|100|130B4119|130B4118|P55K-P75K|P75K-P90K|
|165|2|70|130B4124|130B4121||P110-P132|
|260|2|100|130B4126|130B4125||P160-P200|
|303|2|70|130B4151|130B4129||P250|
|430|1,5|60|130B4153|130B4152||P315-P400|
|530|1,5|100|130B4155|130B4154||P500|
|660|1,5|100|130B4157|130B4156||P560-P630|
|868|1,5|60|2 x 130B4153|2 x 130B4152||P710|
|1060|1,5|100|2 x 130B4155|2 x 130B4154||P800-P900|
|1590|1,5|60|3 x 130B4155|3 x 130B4154||P1M0|

Tableau 4.2 Sélection du filtre

Généralement, les filtres de sortie sont conçus pour la fréquence de commutation nominale du variateur de fréquence.

**REMARQUE!**

Des filtres sinus peuvent être utilisés à des fréquences de commutation plus élevées que la fréquence nominale, mais ils ne doivent jamais être utilisés à des fréquences de commutation inférieures de moins de 20 % à la fréquence de commutation nominale.

**REMARQUE!**

À l'inverse des filtres sinus, les filtres dU/dt peuvent être utilisés à une fréquence de commutation inférieure à la fréquence de commutation nominale, mais une fréquence de commutation plus élevée entraîne une surchauffe du filtre et doit donc être évitée.

<span id="page-20"></span>

### 4.1.2 Sélection HF-CM

Les noyaux peuvent être installés aux bornes de sortie du variateur de fréquence (U, V, W) ou dans le bornier du moteur.

Lorsqu'il est installé au niveau des bornes du variateur de fréquence, le kit HF-CM réduit les contraintes sur les paliers et les interférences électromagnétiques haute fréquence du câble moteur. Le nombre de noyaux dépend de la longueur du câble du moteur et de la tension du variateur de fréquence. Un tableau de sélection est disponible ci-après.

Dans des conditions de fonctionnement normales, la température est inférieure à 70 °C. Toutefois, si les noyaux sont saturés, ils peuvent chauffer et atteindre des températures supérieures à 70 °C. Il est donc important d'utiliser le nombre de noyaux qui convient pour éviter la saturation. Une saturation peut se produire si le moteur du câble est trop long, si des câbles moteur sont mis en parallèle ou si des câbles moteur haute capacitance ne convenant pas au fonctionnement du variateur de fréquence sont utilisés. Toujours éviter les câbles moteur avec des âmes sectorales. Utiliser uniquement des câbles arrondis.

#ATTENTION

|Longu<br>eur de|Châssi<br>|s A et<br>B|Châs|sis C|Châs|sis D|Châssi|s E et F|
|---|---|---|---|---|---|---|---|---|
|câble<br>[m]|T5|T7|T5|T7|T5|T7|T5|T7|
|50|2|4|2|2|2|4|2|2|
|100|4|4|2|4|4|4|2|4|
|150|4|6|4|4|4|4|4|4|
|300|4|6|4|4|4|6|4|4|

Vérifier la température du noyau lors de la mise en service. Une température supérieure à 70 °C indique une saturation des noyaux. Dans ce cas, ajouter d'autres noyaux. Si les noyaux saturent, cela signifie que la capacitance des câbles est trop importante à cause des éléments suivants : câble trop long, câbles parallèles trop nombreux, câble présentant une capacitance élevée.

#### Applications avec câbles parallèles

Installé dans le bornier du moteur, le kit HF-CM réduit uniquement les contraintes sur les paliers et n'a pas d'effet sur les interférences électromagnétiques du câble du moteur. Deux noyaux suffisent dans la plupart des cas, quelle que soit la longueur de câble du moteur.

Danfoss fournit les noyaux HF-CM dans des kits de deux pièces/kit. Les noyaux sont de forme ovale afin de faciliter l'installation et sont disponibles dans quatre tailles : pour les châssis A et B, pour les châssis C, pour les châssis D, pour les châssis E et F. Pour les variateurs de fréquence à châssis F, un kit à un noyau doit être installé à chaque borne du module d'onduleur. L'assemblage mécanique peut être réalisé avec des colliers de serrage. Il n'est soumis à aucune condition.

![](_img/p0020-13.png){width=308px}

Lorsque des câbles parallèles sont utilisés, la longueur totale du câble doit être prise en compte. Deux câbles de 100 m par exemple équivalent à un câble de 200 m. Si de nombreux moteurs parallèles sont utilisés, un kit de noyaux séparés doit être installé pour chaque moteur.

Les numéros de code des kits de noyaux (2 noyaux/ conditionnement) sont indiqués dans le tableau suivant.

|Taille<br>de<br>châssis|N° de<br>code<br>Danfoss|Dim<br>[mm|ensio<br>]|ns du|noy|au|Poids|Dimensions<br>de<br>l'emballage|
|---|---|---|---|---|---|---|---|---|
|du VLT||W|w|H|h|d|[kg]|[mm]|
|A et B|130B3257|60|43|40|25|22|0,25|130 x 100 x<br>70|
|C|130B3258|102|69|61|28|37|1,6|190 x 100 x<br>70|
|D|130B3259|189|143|126|80|37|2,45|235 x 190 x<br>140|
|E et F|130B3260|305|249|147|95|37|4,55|290 x 260 x<br>110|

<span id="page-21"></span>

## 4.2 Données électriques – Filtres dU/dt

|nées<br>iltre<br>C<br>nF|10<br> 13,6|15<br> 15<br>20<br>43|66<br>99|||
|---|---|---|---|---|---|
|Don<br>du f<br>μH<br>uH|150<br>110|95<br>111 <br>50<br>30|17<br>13|||
|Pertes<br>maximales<br>du filtre<br>W|37<br>130|145<br>205<br>315<br>398|550<br>850|||
|690 V<br>A|13<br>18<br>22<br>27<br>34<br>41<br>52|62<br>83<br>108<br>131<br>155<br>192<br>242<br>290|344<br>380<br>410<br>500<br>570<br>630|||
|LT<br>  551 -<br>kW|11<br>15<br>18,5<br>22<br>30<br>37<br>45|55<br>75<br>90<br>110<br>132<br>160<br>200<br>250|315<br>355<br>400<br>500<br>560<br>630|||
|nt du V<br>- 550 V<br>A|14<br>19<br>23<br>28<br>43<br>54<br>65|87<br>113<br>137<br>162<br>201<br>253<br>303|360<br>395<br>429<br>523<br>596<br>659|0 Hz.||
|coura<br>525<br>kW|7,5<br>11<br>15<br>18,5<br>30<br>37<br>45|55<br>75<br>90<br>110<br>132<br>160<br>200|250<br>300<br>315<br>400<br>450<br>500|75 x 5||
|ance et de<br>441 -<br>500 V<br>kW<br>A|11<br>21<br>15<br>27<br>18,5<br>34<br>22<br>40<br>30<br>52<br>37<br>65<br>55<br>80|75<br>105<br>90<br>130<br>110<br>160<br>132<br>190<br>160<br>240<br>200<br>303<br>250<br>361<br>315<br>443|355<br>540<br>400<br>590<br>450<br>678<br>500<br>730<br>560<br>780|t 100 Hz = 0,||
|e puiss<br>- 440 V<br>A|24<br>32<br>37,5<br>44<br>61<br>73<br>90|106<br>147<br>177<br>212<br>260<br>315<br>395<br>480|600<br>658<br>745<br>800<br>880|50 Hz e||
|Courant nominal du filtre à une tension et à une fréquence du<br>moteur données [A]2)<br>Caractéristique d<br>380 V à 60 Hz<br>et 200/440 V à<br>50 Hz<br>460/480 V à<br>60 Hz et<br>500/525 V à<br>50 H3<br>575/600 V<br>à 60 Hz<br>690 V<br>à 50 Hz<br>200 - 240 V 380<br>kW<br>A<br>kW|z)<br>44<br>40<br>32<br>27<br>5,5<br>24,2<br>11<br>7,5<br>30,8<br>15<br>18,5<br>22<br>90<br>80<br>58<br>54<br>11<br>46,2<br>30<br>15<br>59,4<br>37<br>18,5<br>74,8<br>45<br>22<br>88|106<br>105<br>94<br>86<br>55<br>177<br>160<br>131<br>108<br>30<br>115<br>75<br>37<br>143<br>90<br>45<br>170<br>315<br>303<br>242<br>192<br>110<br>132<br>160<br>480<br>443<br>344<br>290<br>200<br>250|658<br>590<br>500<br>450<br>315<br>355<br>880<br>780<br>630<br>630<br>400<br>450<br>500|du filtre est IP20 pour les filtres à montage mural et IP23 pour les filtres à montage au sol.<br>ssement avec la fréquence du moteur, prendre les caractéristiques nominales 60 Hz = 0,94 x<br>ement à 525 V requiert un variateur T7.<br>IP54 n'est disponiblequejusqu'à 177 A.|tre dU/dt 3 x 200-690 V IP00/IP20/IP23/IP54|
|Numéro de<br>code<br>IP00<br>IP20/IP231)<br>IP544|130B2835<br>130B2836<br>130B2837<br>130B2838<br>130B2839<br>130B2840|130B2841<br>130B2842<br>130B2843<br>130B2844<br>130B2845<br>130B2846<br>130B2847<br>130B2848<br>130B2849<br>130B2850|130B2851<br>130B2852<br>130B2853<br>130B2854|1)La protection<br>2)Pour le décla<br>3)Un fonctionn<br>4Laprotection|Tableau 4.3 Fil|

<span id="page-22"></span>

|s du<br>Données<br>du filtre<br>L<br>C|μH<br>nF|||||||
|---|---|---|---|---|---|---|---|
|Pertes<br>maximale<br>filtre|W|||||||
|- 690 V|A||945<br><br>1060<br><br>1260|||||
|551|kW||900<br>1000<br>1200|||||
|- 550 V|A|988|1108<br>1317|659||5 x 50 Hz||
|VLT<br>525|kW|750|850<br><br>1000|500||z = 0,7||
|nt du<br>-|V<br>A|1160|1380<br>1530|730<br>780||100 H||
|coura<br>441|500<br>kW|800|1000<br>1100|500<br>560||0 Hz et||
|sance et<br>- 440 V|A|1260|1460<br><br>1700|800<br>880|au sol|0,94 x 5||
|Puis<br>380|kW|710|800<br>1000|450<br>500|montage|s 60 Hz =||
|à une fréquence du<br>690 V|à 50 Hz|doit être utilisé pour|||IP23 pour les filtres à|actéristiques nominale||
|à une tension et<br>60<br>575/600 V|25<br>à 60 Hz|, un filtre parallèle|||montage mural et|eur, prendre les car|r T7|
|nominal du filtre<br>données [A]2<br>60 Hz<br>460/480 V à|40 V<br>Hz et 500/5<br>V à 50 Hz3|variateurs à châssis F<br>module d'onduleur.|||20 pour les filtres à|a fréquence du mot|requiert un variateu|
|<br>Courant<br>moteur<br>380 V à|et 200/4<br>à 50 Hz|Pour les<br>chaque|||filtre est IP|ment avec l|ent à 525 V|
|ro de code<br>231||130B2851<br>1302852<br>ou<br>130B2849<br>130B3850|130B2853<br>130B2854<br>ou<br>130B2851<br>130B2852<br>130B2853<br>130B2854|130B2849<br>130B2852|otection du|le déclasse|nctionnem|
|Numé<br>IP00<br>IP20/IP||2 x<br>2 x<br>3 x<br>3 x|2 x<br>2 x<br>3 x<br>3 x<br>3 x<br>3 x|2 x<br>2 x|1)La pr|2)Pour|3)Un fo|

<span id="page-23"></span>

## 4.3 Données électriques - Filtres sinus

||Valeur Cy1|μF|1|2,2|4,7|6,8|10|10|10|14,7|30|30|15|25|25||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||Valeur L|mH|29|13|6,9|5,2|3,1|2,4|1,6|1,1|0,85|0,75|0,51|0,33|0,34||
||à 441-500 V|W|45<br>50<br>60|60<br>65|70<br>80|90|100<br>115|150|160<br>170|260|280|330|||||
|Pertes du filtre|à 380-440 V|W|45<br>50<br>60|60<br>70|70<br>80|95|110<br>125|150|170<br>180|270|310|350|470|650|850||
||à 200-240 V|W|50<br>60|65|65<br>75<br>80||90<br>100<br>125|150|160|270|300|350|||||
|u VLT|500 V|A|1,1<br>1,6<br>2,1|3<br>3,4|4,8<br>6,3|8,2|11<br>14,5|21|27<br>34|40|52|65|80<br>105|130<br>160|190<br>240||
|courant d|à 441-|kW|0,37<br>0,55<br>0,75|1,1<br>1,5|2,2<br>3|4|5,5<br>7,5|11|15<br>18,5|22|30|37|55<br>75|90<br>110|132<br>160||
|nce et de|0-440 V|A|1,3<br>1,8<br>2,4|3<br>4,1|5,6<br>7,2|10|13<br>16|24|32<br>37,5|44|61|73|90<br>106|147<br>177|212<br>260||
|de puissa|à 38|kW|0,37<br>0,55<br>0,75|1,1<br>1,5|2,2<br>3|4|5,5<br>7,5|11|15<br>18,5|22|30|37|45<br>55|75<br>90|110<br>132||
|éristiques|-240 V|A|1,8<br>2,4|3,5|4,6<br>6,6<br>7,5||10,6<br>12,5<br>16,7|24,2|30,8|46,2|59,4|74,8|88<br>115|143<br>170|||
|Caract|à 200|kW|0,25<br>0,37|0,55|0,75<br>1,1<br>1,5||2,2<br>3<br>3,7|5,5|7,5|11|15|18,5|22<br>30|37<br>45|||
|Fréquence<br>de|commutatio<br>|n<br>kHz|5|5|5|5|5|4|4|4|3|3|3|3|3|ile|
|du filtre|à 100 Hz|A|2*|3,5*|5*|7,5*|13|18|28,5|36|46,5|56|86|135|195|nexion éto<br>u sol|
|nominal|à 60 Hz|A|2,5|4|7,5|9,5|156|23|36|45,5|59|71|109|170|246|de la con<br>ontage a|
|Courant|à 50 Hz|A|2,5|4,5|8|10|17|24|38|48|62|75|115|180|260|la valeur<br>iltres à m|
|Numéro de|code<br>IP00|IP20(IP23)2|130B2404<br>130B2439|130B2406<br>130B2441|130B2408<br>130B2443|130B2409<br>130B2444|130B2411<br>130B2446|130B2412<br>130B2447|130B2413<br>130B2448|130B2281<br>130B2307|130B2282<br>130B2308|130B2283<br>130B2309|130B3179<br>130B3181|130B3182<br>130B3183|130B3184<br>130B3185|*) 120 Hz<br>1Équivalent à<br>2IP23 - Tous f|

<span id="page-24"></span>

||Valeur Cy1|μF|33|66|106|153||||||
|---|---|---|---|---|---|---|---|---|---|---|---|
||Valeur L|mH|0,25|0,14|0,15|0,1||||||
||à 441-500 V|W||||||||||
|Pertes du filtre|à 380-440 V|W|1150|1450|2000|3000|2900|4000|4350|6000||
||à 200-240 V|W||||||||||
|u VLT|500 V|A|303<br>361|443|540<br>590|678|730<br>780|890<br>1050|1160<br>1380|1530||
|courant d|à 441-|kW|200<br>250|315|355<br>400|450|500<br>560|630<br>710|800<br>1000|1100||
|nce et de|0-440 V|A|315<br>395|480|600<br>658|745|800<br>880|990<br>1120|1260<br>1460|1700||
|de puissa|à 38|kW|160<br>200|250|315<br>355|400|450<br>500|560<br>630|710<br>800|1000||
|Caractéristiques|à 200-240 V|kW<br>A||||||||||
|Fréquence<br>d|e<br>commutatio|n<br>kHz|3|3|3|2|2|2|2|2<br>oile|0/IP20/IP23|
|du filtre|à 100 Hz|A|308|360|495|562|720|990|1080|1485<br>nexion ét<br>u sol|-500 V IP0|
|nominal|à 60 Hz|A|390|456|627|712|912|1254|1368|1881<br>de la con<br>ontage a|s 3 x 380|
|Courant|à 50 Hz|A|410|510|660|800|1020|1320|1530|1980<br>a valeur<br>tres à m|ltre sinu|
|Numéro de|code<br>IP00|IP20(IP23)2|130B3186<br>130B3187|130B3188<br>130B3189|130B3191<br>130B3192|130B3193<br>130B3194|2 x 130B3188<br>2 x 130B3189|2 x 130B3191<br>2 x 130B3192|3 x 130B3188<br>3 x 130B3189|3 x 130B3191<br>3 x 130B3192<br>*) 120 Hz<br>1Équivalent à l<br>2IP23 - Tous fil|Tableau 4.5 Fi|

4 4

<span id="page-25"></span>

|Valeur|Cy1|μF|4,7|10|15|33|33|66|66|66|99|120|153|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||Valeur L|mH|8,1|5|2,5|1,6|0,91|0,765|0,48|0,42|0,285|0,215|0,19|||
||à 690 V|W||||||||||||||
|Pertes du filtre|à 525-600 V|W|115|150|250|475|750|1100|1300|1800|2150|2400|3000|||
||à 525-550 V|W||||||||||||||
|courant du VLT|à 690 V|kW<br>A||11<br>13<br>15<br>18<br>18,5<br>22<br>22<br>2|7<br>30<br>34<br>37<br>46|45<br>54<br>55<br>73|75<br>86<br>90<br>108|110<br>131<br>132<br>155|160<br>192<br>200<br>242|250<br>290<br>250<br>360|315<br>429|400<br>523|500<br>596|||
|sance et de|5-600 V|A|||46|56<br>76|90<br>113|137<br>162|201<br>253|303<br>344|410|500|570<br>630|||
|s de puis|à 52|kW|||30|37<br>45|55<br>75|90<br>110|132<br>160|200<br>315|400|500|560<br>630|||
|actéristique|5-550 V|A<br>1,7<br>2,4|2,7<br>4,1<br>5,2<br>6,4<br>9,5<br>11,5|18<br>22<br>2|7<br>34<br>41|52<br>62|83<br>100|131<br>155|192<br>242|290<br>344|429|523|596<br>630|||
|Car|à 52|kW<br>0,75<br>1,1|1,5<br>2,2<br>3<br>4<br>5,5<br>7,5|11<br>15<br>|18,5<br>22<br>30|37<br>45|55<br>75|90<br>110|150<br>180|220<br>260|300|375|450<br>480|||
|Fréquence<br>de|commutati|on<br>kHz|2|2|2|2|2|2|2|2|1,5|1,5|1,5|toile|00/IP20/IP23|
|du filtre|à 100<br>Hz|A|9|21|33|57|86|124|195|270|323|398|496|exion é<br>sol|90 V IP|
|nominal|à 60 Hz|A|12|26|42|72|109|156|246|314|407|502|625|e la conn<br>ntage au|3 x 525-6|
|Courant|à 50 Hz|A|13|28|45|76|115|165|260|360|430|530|660|la valeur d<br>iltres à mo|Filtre sinus|
|Numéro de|code<br>IP00|IP20(IP23)2|130B3195<br>130B3196|130B4112<br>130B4113|130B4114<br>130B4115|130B4116<br>130B4117|130B4118<br>130B4119|130B4121<br>130B4124|130B4125<br>130B4126|130B4129<br>130B4151|130B4152<br>130B4153|130B4154<br>130B4155|130B4156<br>130B4157|1Équivalent à<br>2IP23 - Tous f|Tableau 4.6|

<span id="page-26"></span>

|Valeur Cy1||μF|||||||
|---|---|---|---|---|---|---|---|---|
|Valeur L|à 690 V|W<br>mH|||||||
|Pertes du filtre|à 525-550 V<br>à 525-600 V|W<br>W||4300|4800|7200|||
|du VLT||A||1317<br>630|763<br>939|1108<br>1317|||
|courant|à 690 V|kW||1000<br>460|630<br>710|800<br>1000|||
|nce et de|V<br>|A||1260<br>730|850<br>945|1060<br>1260|||
|de puissa|à 525-600|kW||1200<br>710|800<br>900|1000<br>1200|||
|stiques|V|A||1260<br>730|898|1060<br>1260|||
|Caractéri|à 525-550|kW||970<br>560|670|820<br>970|||
|de commutation||kHz||1,5|1,5|1,5|||
|du filtre<br>Fréquence|à 100 Hz|A||646|796|1194|exion étoile|sol|
|ominal|60 Hz|A||814|1004|1506|la conn|age au|
|nt n|z à||||||de|ont|
|o de<br>Coura|à 50 H|A|3)2|B4142<br>860<br>B4153|B4154<br>1060<br>B4155|B4154<br>1590<br>B4155|lent à la valeur|Tous filtres à m|
|ér|e||(IP2|130<br>130|130<br>130|130<br>130|iva|3 -|
|Num|cod|IP00|IP20|2 x<br>2 x|2 x<br>2 x|3 x<br>3 x|1Équ|2IP2|

<span id="page-27"></span>

|Valeur Cy1|μF|1,36|2,04<br>2,04||
|---|---|---|---|---|
|Valeur L|mH|5,3|3,1<br>3,1||
|à 441-500 V|W|60|100<br>100||
|Pertes du filtre<br>à 380-440 V|W|60|100<br>100||
|à 200-240 V|W||100<br>100||
|VLT<br>00 V|A|8,2|11<br>14,5||
|u<br>-5|||||
|courant d<br>à 441|kW|4|5,5<br>7,5||
|nce et de<br>440 V|A|10|13<br>16||
|de puissa<br>à 380-|kW|4|5,5<br>7,5||
|éristique<br>40 V|A|10,6|12,5<br>16,7||
|ct<br>-2|||||
|Cara<br>à 200|kW|2,2|3<br>3,7|V IP20|
|Fréquence<br>de<br>commutati<br>on|kHz|5|5|3 x 200-500|
|du filtre<br><br>à 100 Hz|A|8|13,6|ge à pattes|
|nal<br>Hz||||onta|
|nomi<br>à 60|A|10|17|s à m|
|Courant<br>à 50 Hz|A|10|17|Filtre sinu|
|Numéro de<br>code||130B2542|130B2543|Tableau 4.7|

<span id="page-28"></span>

### 4.3.1 Pièces de rechange/accessoires

Plaque de protection par mise à la terre (PE) pour les filtres à montage mural IP00 et IP20. Le sac d'accessoires comprend également toutes les vis et fixations de câble nécessaires.

|Filtres sinus à|montage mural|'|
|---|---|---|
|IP00|IP20|Sac daccessoires|
|130B2404|130B2439||
|130B2406|130B2441||
|130B2408|130B2443|130B0385|
|130B2409|130B2444||
|130B2411|130B2446||
|130B2412|130B2447||
|130B2413|130B2448|130B0386|
|130B2341|130B2321||
|130B2281|130B2307||
|130B2282|130B2308|130B0387|
|130B2283|130B2309||
|130B2835|130B2836|130B4175|
|130B2838|130B2839|130B4176|
|130B2841|130B2842|130B4177|

|Courant nominal du filtre<br>(200-380/460/600/690 V)<br>[A]|Numéro de code du<br>filtre|Sac d'acces-<br>soires|
|---|---|---|
|44/40/32/27|130B2835<br>130B2836|130B4175|
|90/80/58/54|130B2838<br>130B2839|130B4176|
|106/105/94/86|130B2841<br>130B2842|130B4176|
|177/160/131/108|130B2844<br>130B2845|130B4127|

|Tension|Courant|IP|N° de code<br>Danfoss|Forme en<br>L|
|---|---|---|---|---|
||13|00|130B3195|---|
||13|20|130B3196|---|
||28|00|130B4112|---|
||28|20|130B4113|---|
||45|00|130B4114|---|
||45|20|130B4115|---|
||76|00|130B4116|---|
||76|23|130B4117|---|
||115|00|130B4118|---|
||115|23|130B4119|---|
||165|00|130B4121|130B3137|
|690|165|23|130B4124|130B3137|
||260|00|130B4125|130B3137|
||260|23|130B4126|130B3137|
||360|00|130B4129|130B3138|
||360|23|130B4151|130B3138|
||430|00|130B4152|130B3138|
||430|23|130B4153|130B3138|
||530|00|130B4154|130B3138|
||530|23|130B4155|130B3138|
||660|00|130B4156|130B3139|
||660|23|130B4157|130B3139|

### 4.3.2 Presse-étoupes pour filtres à montage au sol

|Courant nominal du filtre|Numéro de code|Pièce de rechange|
|---|---|---|
|(200-380/460/600/690 V)|du filtre|n°|
|[A]|||
|315/303/242/192|130B2848||
|480/443/344/290|130B2850|B|
|658/590/500/450|130B2852|1304178|
|880/780/630/630|130B2854||

Accessoires – Forme en L

|Tension<br>Co|urant|IP|N° de code<br>Danfoss|Forme en<br>L|
|---|---|---|---|---|
||115|00|130B3179|---|
||115|23|130B3181|---|
||180|00|130B3182|---|
||180|23|130B3183|---|
||260|00|130B3184|130B3137|
||260|23|130B3185|130B3137|
||410|00|130B3186|130B3138|
|500<br>|410|23|130B3187|130B3138|
||510|00|130B3188|130B3138|
||510|23|130B3189|130B3138|
||660|00|130B3191|130B3139|
||660|23|130B3192|130B3139|
||800|00|130B3193|130B3139|
||800|23|130B3194|130B3139|

![](_img/p0028-12.png){width=308px}

<span id="page-29"></span>

### 4.3.3 Kits de bornes

|Tension|Courant|IP|N° de code<br>Danfoss|Pièces de<br>rechange|
|---|---|---|---|---|
||115|00|130B3179|-|
||115|23|130B3181|130B4178|
||180|00|130B3182|-|
||180|23|130B3183|130B4178|
||260|00|130B3184|-|
||260|23|130B3185|130B4178|
|500|410|00|130B3186|-|
||410|23|130B3187|130B4178|
||510|00|130B3188|-|
||510|23|130B3189|130B4178|
||660|00|130B3191|-|
||660|23|130B3192|130B4178|
||800|00|130B3193|-|
||800|23|130B3194|130B4178|
||13|00|130B3195|130B4175|
||13|20|130B3196|130B4175|
||28|00|130B4112|130B4175|
||28|20|130B4113|130B4175|
||45|00|130B4114|130B4176|
||45|20|130B4115|130B4176|
||76|00|130B4116|-|
||76|23|130B4117|130B4178|
||115|00|130B4118|-|
||115|23|130B4119|130B4178|
|690|165|00|130B4121|-|
||165|23|130B4124|130B4178|
||260|00|130B4125|-|
||260|23|130B4126|130B4178|
||360|00|130B4129|-|
||360|23|130B4151|130B4178|
||430|00|130B4152|-|
||430|23|130B4153|130B4178|
||530|00|130B4154|-|
||530|23|130B4155|130B4178|
||660|00|130B4156|-|
||660|23|130B4157|130B4178|

<span id="page-30"></span>

## 4.4 Filtres sinus

|Caractéristiques techniques||
|---|---|
|Tension nominale|3 x 200-500 V et 500-690 V CA|
|Courant nominal à 50 Hz|jusqu'à 800 A (500 V) et 660 A (690 V). Le courant nominal du châssis F est atteint par la<br>mise enparallèle des filtres (un filtrepar module d'onduleur).|
|Déclassement de la fréquence du moteur||
|50 Hz|Inominal|
|60 Hz|0,94 x Inominal|
|100Hz|0,75 x Inominal|
|Fréquence de commutation minimale|fréquence de commutation nominale des FC 102, 202 ou 302 x 0,80|
|Fréquence de commutation max.|8 kHz|
|Capacité de surcharge|160 %pendant 60 secondes toutes les 10 minutes|
|Niveau deprotection|IP00, IP20 à montage mural, IP23 à montage au sol|
|Température ambiante|-10°à +45°C|
|Température de stockage|-25°à +60°C|
|Température de transport|-25°à +70°C|
|Température ambiante maximale (avec déclas-<br>sement)|55°C|
|Altitude maximale sans déclassement|1000 m|
|Altitude maximale avec déclassement|4000 m|
|Déclassement en altitude|5 %/1000 m|
|MTBF|1481842 h|
|FIT|1,5 10<sup>6</sup>/h|
|Tolérance de l'inductance|±10%|
|Degré depollution EN 61800-5-1|II|
|Catégorie de surtension EN 61800-5-1|III|
|Conditions environnementalespendant la charge|3K3|
|Conditions environnementales pendant le||
|stockage|1K3|
|Conditions environnementales pendant le||
|transport|2K3|
|Niveau sonore|< variateur de fréquence|
|Approbations|CE (EN 61558, VDE 0570), RoHS, cULus fichier E219022 (en attente)|

La chute de tension dans la bobine d'induction peut être calculée à l'aide de la formule suivante :

ud= 2 × π × f m × L × I fm = fréquence de sortie L = induction du filtre I = courant

![](_img/p0030-07.png){width=308px}

![](_img/p0030-08.png){width=273px}

Illustration 4.1 Schéma du filtre

<span id="page-31"></span>

### 4.4.1 Filtres dU/dt

|Caractéristiques techniques||
|---|---|
|Tension nominale|3 x 200-690 V|
|Courant nominal à 50 Hz|jusqu'à 880 A. Le courant nominal du châssis F est atteint par la mise en parallèle des filtres (un filtre<br>par module d'onduleur).|
|Déclassement de la fréquence du||
|moteur||
|50 Hz|Inominal|
|60 Hz|0,94 x Inominal|
|100 Hz|0,75 x Inominal|
|Fréquence de commutation minimale|pas de limite|
|Fréquence de commutation max.|Fréquence de commutation nominale des FC 102, 202 ou 302|
|Capacité de surcharge|160 %pendant 60 secondes toutes les 10 minutes|
|Niveau de protection|IP00, IP20 pour le montage mural, IP23 pour le montage au sol. IP21/NEMA 1 disponible pour un<br>montage mural avec des kits séparés.|
|Température ambiante|-10°à +45°C|
|Température de stockage|-25°à +60°C|
|Température de transport|-25°à +70°C|
|Température ambiante maximale (avec<br>déclassement) Altitude maximale sans|55°C|
|déclassement||
|Altitude maximale sans déclassement|1000 m|
|Altitude maximale avec déclassement|4000 m|
|Déclassement en altitude|5 %/1000 m|
|MTBF|1481842 h|
|FIT|1,5 10<sup>6</sup>/ h|
|Tolérance de l'inductance|±10%|
|Degré depollution EN 61800-5-1|II|
|Catégorie de surtension EN 61800-5-1|III|
|Conditions environnementales pendant|3K3|
|la charge||
|Conditions environnementales pendant<br>le stockage|1K3|
|Conditions environnementales pendant|2K3|
|le transport||
|Niveau sonore|< variateur de fréquence|
|Approbations|CE (EN61558, VDE 0570), RoHS, cULus fichier E219022 (en attente)|

<span id="page-32"></span>

### 4.4.2 Filtre sinus à montage à pattes

Spécifications techniques

|Tension nominale|3 x 200-500 V CA|
|---|---|
|Courant nominal I¬N à 50 Hz|10 - 17 A|
|Fréquence moteur|0-60 Hz sans déclassement, 100/120 Hz avec déclassement (voir les courbes de déclassement ci-<br>dessous)|
|Température ambiante|-25°à 45°C en montage côte à côte, sans déclassement (voir les courbes de déclassement ci-dessous)|
|Fréquence de commutation min.|fmin 5 kHz|
|Fréquence de commutation max.|fmax 16 kHz|
|Capacité de surcharge|160 %pendant 60 secondes toutes les 10 minutes|
|Niveau deprotection|IP20|
|Homologation|CE, RoHS|

Illustration 4.2 Déclassement en température

Illustration 4.3 Déclassement en fréquence de sortie

<span id="page-33"></span>
