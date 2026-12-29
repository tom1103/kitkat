# 4.12 Groupe de paramètres 15- Drive Information

## 4.12.1 15-0* Operating Data

#### 15-00 Operating Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 h</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–2147483647 h)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le nombre d’heures de fonctionnement du variateur. La valeur est enregistrée à la mise hors tension du variateur.

#### 15-01 Running Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 h</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–2147483647 h)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-154"></span>

Afficher le nombre d’heures de fonctionnement du moteur. Réinitialiser le compteur au paramètre 15-07 Reset Running Hours Counter. La valeur est enregistrée à la mise hors tension du variateur.

#### 15-02 kWh Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 kWh</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535 kWh)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la puissance de sortie moyenne du variateur par heure en kWh. Réinitialiser le compteur dans le paramètre 15-06 Reset kWh Counter.

#### 15-03 Power Up’s

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–2147483647)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le nombre de mises sous tension du variateur.

#### 15-04 Over Temp’s

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le nombre d’erreurs de température du variateur.

#### 15-05 Overvolt’s

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le nombre de surtensions pour le variateur.

#### 15-06 Reset kWh Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Do not reset</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>Pas de reset.</td></tr>
<tr><td>[1]</td><td>Reset counter</td><td>Sélectionner cette option et appuyer sur [OK] pour remettre le compteur kWh à 0 (voir le paramètre 15-02 kWh Counter).</td></tr>
</table>
</div>

<span id="page-155"></span>

#### 15-07 Reset Running Hours Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Do not reset</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>Pas de reset.</td></tr>
<tr><td>[1]</td><td>Reset counter</td><td>Sélectionner cette option et appuyer sur [OK ] pour remettre le compteur heures de fonctionnement à 0 (voir le paramètre 15-01 Running Hours ).</td></tr>
</table>
</div>

## 4.12.2 15-3* Alarm Log

Paramètres de tableau où 10 mémoires des défauts max. sont visualisables, [0] correspondant aux dernières données consignées et [9] aux plus anciennes. Les codes de défaut, valeurs et horodatages peuvent être visualisés pour toutes les données enregistrées.

#### 15-30 Alarm Log: Error Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–255), tableau [10]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le code de défaut : sa signification se trouve dans le _chapitre Dépannage_ .

#### 15-31 InternalFaultReason

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32767–32767)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher une description de l’erreur. Ce paramètre est utilisé avec l’alarme 38, Internal Fault.

#### 15-32 Alarm Log: Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–2147483647 s), tableau [10]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher l’heure à laquelle l’événement enregistré s’est produit. L’heure est mesurée en secondes dès le démarrage du variateur.

## 4.12.3 15-4* Drive Identification

Par. contenant des informations en lecture seule sur la config. matérielle et logicielle du variateur.

#### 15-40 FC Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–6)</td></tr>
</table>
</div>

<span id="page-156"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le type de produit du variateur. L’affichage est identique au champ de puissance de la série du variateur pour la définition du code de type, caractères 1 à 6.

#### 15-41 Power Section

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–20)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher la puissance du variateur. L’affichage est identique au champ de puissance de la série du variateur pour la définition du code de type, caractères 7 à 10.

#### 15-42 Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–20)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher la tension réseau du variateur. L’affichage est identique au champ de puissance de la série du variateur pour la définition du code de type, caractères 11 à 12.

#### 15-43 Software Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–20)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher version logiciel du variateur. La version du logiciel comprend la version du logiciel de puissance et la version du logiciel de commande.

#### 15-44 Ordered TypeCode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–40)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le type de code string utilisé pour commander à nouveau le variateur dans sa config. d’origine.

#### 15-45 Actual Typecode String

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–40)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-157"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le type de code string actuel.

#### 15-46 Drive Ordering No

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–8)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le code produit à 8 chiffres pour commander à nouveau le variateur dans sa configuration d’origine.

#### 15-48 LCP Id No

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–21)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le numéro d’identification du LCP.

#### 15-49 SW ID Control Card

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–24)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le numéro de version logicielle de la carte de commande.

#### 15-50 SW ID Power Card

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–24)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le numéro de version logicielle de la carte de puissance.

#### 15-51 Drive Serial Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–10)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le numéro de série du variateur.

#### 15-52 OEM Information

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–40), tableau [4]</td></tr>
</table>
</div>

<span id="page-158"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Informations OEM. [0] désigne le nom de l’OEM. [1] designe le code type de l’OEM. [2] désigne le numéro d’identification de l’OEM. [3] désigne le numéro de série de l’OEM.

#### 15-53 Power Card Serial Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–20)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le numéro de série de la carte de puissance.

#### 15-57 File Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535), tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Version du fichier. [0] désigne la version du fichier OEM-SIVP. [1] désigne la version du fichier de base de données du moteur. [2] désigne la version du fichier de tableau de pompes. [3] désigne la version du fichier de démarrage ACP. [4] désigne la version du fichier de démarrage MCP.

#### 15-59 Filename

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–16), tableau [2]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Le nom de fichier réel des fichiers OEM.

## 4.12.4 15-9* Parameter Info

Afficher les informations concernant les paramètres du variateur.

#### 15-92 Defined Parameters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–2000), tableau [44]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher une liste de tous les paramètres définis dans le variateur. La liste se termine par 0.

#### 15-97 Application Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
</table>
</div>

<span id="page-159"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre contient des données utilisées par l’outil logiciel MC T10.

#### 15-98 Drive Identification

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–56)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Ce paramètre contient des données utilisées par l’outil logiciel MC T10.
