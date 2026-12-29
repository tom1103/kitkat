# 2 Sécurité

## 2.1 Symboles de sécurité

Les symboles suivants sont utilisés dans ce manuel :

**AVERTISSEMENT**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures graves ou le décès.**

**ATTENTION**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures superficielles à modérées. Ce signe peut aussi être utilisé pour mettre en garde contre des pratiques non sûres.**

**AVIS!**

**Fournit des informations importantes, notamment sur les situations qui peuvent entraîner des dégâts matériels.**

## 2.2 Personnel qualifié

Seul du personnel qualifié est autorisé à installer ou utiliser cet équipement.

Par définition, le personnel qualifié est un personnel formé, autorisé à installer, mettre en service et maintenir l'équipement, les systèmes et les circuits conformément aux lois et aux réglementations en vigueur. En outre, il doit être familiarisé avec les instructions et les mesures de sécurité décrites dans ce manuel.

## 2.3 Précautions de sécurité

**AVERTISSEMENT**

#### HAUTE TENSION

**Les variateurs contiennent des tensions élevées lorsqu'ils sont reliés à l'alimentation secteur CA, à l'alimentation CC, à la répartition de la charge ou à des moteurs à aimants permanents. La non-utilisation de personnel qualifié pour l'installation, le démarrage et la maintenance du variateur peut entraîner la mort ou des blessures graves.**

- **L'installation, le démarrage et la maintenance du variateur doivent être effectués uniquement par du personnel qualifié.**

**AVERTISSEMENT**

#### TEMPS DE DÉCHARGE

**Le variateur contient des condensateurs dans le circuit intermédiaire qui peuvent rester chargés même lorsque le variateur n'est pas alimenté. Une haute tension peut être présente même lorsque les voyants d'avertissement sont éteints. Le non-respect du temps d'attente spécifié dans le Tableau 2.1 après la mise hors tension avant un entretien ou une réparation expose à un risque de décès ou de blessures graves.**

**1. Arrêter le moteur.**

**2. Déconnecter le secteur CA et les alimentations à distance du circuit CC, y compris les batteries de secours, les alimentations sans interruption et les connexions du circuit intermédiaire aux autres variateurs.**

**3. Déconnecter ou verrouiller le moteur.**

**4. Attendre que les condensateurs soient complètement déchargés. Se reporter au Tableau 2.1.**

**5. Avant tout entretien ou toute réparation, utiliser un dispositif de mesure de tension approprié pour s'assurer que les condensateurs sont complètement déchargés.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension</strong></th><th><strong>Dimensionnement puissance (surcharge normale)</strong></th><th><strong>Boîtier</strong></th><th><strong>N<sup>bre</sup> de minutes nécessaires à la décharge</strong></th></tr>
<tr><td>380–500</td><td>90-250 kW<br>125-350 HP</td><td>D1h-D8h</td><td>20</td></tr>
<tr><td>380–500</td><td>315-500 kW<br>450-650 HP</td><td>E1h-E4h</td><td>40</td></tr>
<tr><td>525–690</td><td>55-315 kW<br>60-350 HP</td><td>D1h-D8h</td><td>20</td></tr>
<tr><td>525–690</td><td>355-710 kW<br>400-750 HP</td><td>E1h-E4h</td><td>40</td></tr>
</table>
</div>

**Tableau 2.1 Temps de décharge pour les boîtiers D1h-D8h et E1h-E4h**

**AVERTISSEMENT**

#### RISQUE DE COURANT DE FUITE

**Les courants de fuite à la terre dépassent 3,5 mA. Le fait de ne pas mettre le variateur à la terre peut entraîner le décès ou des blessures graves.**

- **L'équipement doit être correctement mis à la terre par un installateur électrique certifié.**

<span id="page-8"></span>

**AVIS!**

#### OPTION DE SÉCURITÉ BLINDAGE SECTEUR

**Une option de blindage secteur est disponible pour les boîtiers de protection IP21/IP54 (Type 1/Type 12). Le blindage secteur est un cache installé dans le boîtier en guise de protection contre le contact accidentel avec les bornes d'alimentation, conformément à BGV A2, VBG 4.**

### 2.3.1 Installation selon les critères ADN

Afin d'empêcher la formation d'étincelles conformément à l'Accord européen relatif au transport international des marchandises dangereuses par voie de navigation intérieure (ADN), il convient de prendre des précautions pour les variateurs avec un niveau de protection IP00 (châssis), IP20 (châssis), IP21 (type 1) ou IP54 (type 12).

- Ne pas installer de sectionneur secteur.

- Vérifier que le paramétre 14-50 Filtre RFI est réglé sur [1] Actif.

- Retirer toutes les fiches relais marquées RELAY. Voir l'Illustration 2.1.

- Vérifier quelles options relais sont installées le cas échéant. La seule option relais autorisée est la VLT<sup>®</sup> Extended Relay Card MCB 113.

![](_img/p0008-12.png){width=313px}

**Illustration 2.1 Emplacement des fiches relais**

<span id="page-9"></span>
