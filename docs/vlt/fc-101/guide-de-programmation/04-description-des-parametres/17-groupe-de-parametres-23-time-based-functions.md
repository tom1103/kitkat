# 4.17 Groupe de paramètres 23- Time-based Functions

## 4.17.1 23-0* Timed Interval Running Settings

Réglages permettant de faire fonctionner le moteur pendant une durée spécifique, à une vitesse spécifique et dans un sens spécifique pendant un intervalle spécifique.

#### 23-05 Interval Between Operation

|**Valeur par défaut :**|0 min|**Type de paramètre :**|Plage (0–65535 min)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Intervalle entre les démarrages du moteur en minutes. Lorsque ce paramètre est réglé sur 0. la fonction de temporisation est désactivée.

#### 23-06 Running Time

|**Valeur par défaut :**|60 s|**Type de paramètre :**|Plage (0–65535 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Durée de fonctionnement du moteur après le démarrage en secondes.

#### 23-07 Running Speed and Direction

|**Valeur par défaut :**|50.0 Hz|**Type de paramètre :**|Plage (-400.0–400.0 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Vitesse de fonctionnement et sens en Hz. Une valeur positive signifie _Forward_ et une valeur négative signifie _Reverse_ .
