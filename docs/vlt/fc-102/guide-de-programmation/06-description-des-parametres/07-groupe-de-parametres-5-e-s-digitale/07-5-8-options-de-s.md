# 6.7.7 5-8* Options d’E/S

### 5-80 Temporisation reconnex° condens. AHF

|Valeur par défaut :|25 s|Type de paramètre :|Plage, 1 à 120 s|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Garantit une période d’inactivité minimale des condensateurs. La temporisation démarre dès que le condensateur AHF se déconnecte et doit expirer avant que la sortie puisse être de nouveau activée. Elle est de nouveau activée uniquement si la puissance du variateur est comprise entre 20 et 30 %.
