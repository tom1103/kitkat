# 9.5 Pic de tension sur le moteur

## Quand un transistor est activé dans le pont de l'onduleur, la tension appliquée au moteur augmente selon un rapport dU/dt dépendant :

- du câble moteur (type, section, longueur, blindage ou non)

- et des inductions.

L'auto-induction provoque un pic de tension moteur UPOINTE avant de se stabiliser à un niveau déterminé par la tension présente dans le circuit intermédiaire. Le temps de montée et la tension de pointe UPOINTE influencent tous deux la durée de vie du moteur. Une tension de pointe trop élevée affecte principalement les moteurs dépourvus de papier d'isolation de phase. Sur les câbles de moteur de faible longueur (quelques mètres), le temps de montée et la tension de pointe seront plutôt faibles. Sur les câbles moteur de grande longueur (100 m), le temps de montée et la tension de pointe augmentent.

Sur les moteurs sans papier d'isolation de phase ou autre renforcement d'isolation convenant à un fonctionnement avec alimentation de tension (par exemple un variateur de fréquence), placer un filtre sinus à la sortie du variateur de fréquence.

Pour obtenir les valeurs approximatives des longueurs de câble et des tensions qui ne sont pas mentionnées ciaprès, utiliser les règles empiriques suivantes :

1. Le temps de montée augmente/diminue proportionnellement à la longueur de câble.

2. UPIC = tension continue circuit intermédiaire x 1,9 (tension continue circuit intermédiaire = tension d'alimentation x 1,35).

3. dU / dt = 0.8 × UPIC Temps de montée

Les données sont mesurées conformément à la norme CEI 60034-17.

Les longueurs de câbles sont exprimées en mètres.

|**Longueur**<br>**de câble [m]**|**Tension**<br>**secteur**<br>**[V]**|**Temps de**<br>**montée**<br>**[**μ**s]**|**Vpic**<br>**[kV]**|**dU/dt**<br>**[kV/**μ**s]**|
|---|---|---|---|---|
|36|240|0,226|0,616|2,142|
|50|240|0,262|0,626|1,908|
|100|240|0,650|0,614|0,757|
|150|240|0,745|0,612|0,655|

**Tableau 9.11 Variateur de fréquence, P5K5, T2**

<span id="page-184"></span>

## Spécifications générales et... Manuel de configuration

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|5|230|0,13|0,510|3,090|
|50|230|0,23|0,590|2,034|
|100|230|0,54|0,580|0,865|
|150|230|0,66|0,560|0,674|

**Tableau 9.12 Variateur de fréquence, P7K5, T2**

|**Longueur**||**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**||**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|36|240|0,264|0,624|1,894|
|136|240|0,536|0,596|0,896|
|150|240|0,568|0,568|0,806|

**Tableau 9.13 Variateur de fréquence, P11K, T2**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|30|240|0,556|0,650|0,935|
|100|240|0,592|0,594|0,807|
|150|240|0,708|0,575|0,669|

**Tableau 9.14 Variateur de fréquence, P15K, T2**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|36|240|0,244|0,608|1,993|
|136|240|0,568|0,580|0,832|
|150|240|0,720|0,574|0,661|

**Tableau 9.15 Variateur de fréquence, P18K, T2**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|36|240|0,244|0,608|1,993|
|136|240|0,560|0,580|0,832|
|150|240|0,720|0,574|0,661|

**Tableau 9.16 Variateur de fréquence, P22K, T2**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|15|240|0,194|0,626|2,581|
|50|240|0,252|0,574|1,929|
|150|240|0,444|0,538|0,977|

**Tableau 9.17 Variateur de fréquence, P30K, T2**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|30|240|0,300|0,598|1,593|
|100|240|0,536|0,566|0,843|
|150|240|0,776|0,546|0,559|

<span id="page-185"></span>

## Spécifications générales et... Manuel de configuration

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|30|240|0,300|0,598|1,593|
|100|240|0,536|0,566|0,843|
|150|240|0,776|0,546|0,559|

**Tableau 9.19 Variateur de fréquence, P45K, T2**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|5|400|0,640|0,690|0,862|
|50|400|0,470|0,985|0,985|
|150|400|0,760|1,045|0,947|

**Tableau 9.20 Variateur de fréquence, P1K5, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|5|400|0,172|0,890|4,156|
|50|400|0,310||2,564|
|150|400|0,370|1,190|1,770|

**Tableau 9.21 Variateur de fréquence, P4K0, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|5|400|0,04755|0,739|8,035|
|50|400|0,207|1,040|4,548|
|150|400|0,6742|1,030|2,828|

**Tableau 9.22 Variateur de fréquence, P7K5, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|15|400|0,408|0,718|1,402|
|100|400|0,364|1,050|2,376|
|150|400|0,400|0,980|2,000|

**Tableau 9.23 Variateur de fréquence, P11K, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|36|400|0,422|1,060|2,014|
|100|400|0,464|0,900|1,616|
|150|400|0,896|1,000|0,915|

**Tableau 9.24 Variateur de fréquence, P15K, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|36|400|0,344|1,040|2,442|
|100|400|1,000|1,190|0,950|
|150|400|1,400|1,040|0,596|

<span id="page-186"></span>

## Spécifications générales et... Manuel de configuration

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|36|400|0,232|0,950|3,534|
|100|400|0,410|0,980|1,927|
|150|400|0,430|0,970|1,860|

**Tableau 9.26 Variateur de fréquence, P22K, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|15|400|0,271|1,000|3,100|
|100|400|0,440|1,000|1,818|
|150|400|0,520|0,990|1,510|

**Tableau 9.27 Variateur de fréquence, P30K, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|5|480|0,270|1,276|3,781|
|50|480|0,435|1,184|2,177|
|100|480|0,840|1,188|1,131|
|150|480|0,940|1,212|1,031|

**Tableau 9.28 Variateur de fréquence, P37K, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|36|400|0,254|1,056|3,326|
|50|400|0,465|1,048|1,803|
|100|400|0,815|1,032|1,013|
|150|400|0,890|1,016|0,913|

**Tableau 9.29 Variateur de fréquence, P45K, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|10|400|0,350|0,932|2,130|

**Tableau 9.30 Variateur de fréquence, P55K, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|5|480|0,371|1,170|2,466|

**Tableau 9.31 Variateur de fréquence, P75K, T4**

|**Longueur**|**Tension**|**Temps de montée**|**Vpic**|**dU/dt**|
|---|---|---|---|---|
|**de câble [m]**|**secteur [V]**|**[**μ**s]**|**[kV]**|**[kV/**μ**s]**|
|5|400|0,364|1,030|2,264|

<span id="page-187"></span>
