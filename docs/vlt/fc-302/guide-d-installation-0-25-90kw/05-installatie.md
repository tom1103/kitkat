# 1 Installatie

## 1.1 Veiligheids- en installatiebewustzijn

Lees alle veiligheidsrichtlijnen en voorzorgsmaatregelen in deze installatiehandleiding door voordat u de frequentieregelaar installeert. Aanvullende documentatie, zoals de productspecifieke design- en programmeerhandleiding, alsook de functionele veiligheidshandleiding, is toegankelijk door de QR-code op het frontpaneel te scannen. PC-tools en MyDrive® Energy's Efficiency Calculator kunnen worden gedownload op <u>[www.danfoss.com.](https://www.danfoss.com/en/products/dds/low-voltage-drives/)</u>

## 1.2 Veiligheidsoverzicht

Veilige installatie van het product:

- Controleer of de inhoud van de levering correct en volledig is.

- Installeer of start nooit beschadigde eenheden. Als er tekenen van schade zijn, neem dan onmiddellijk contact op met het transportbedrijf om een klacht in te dienen.

- Volg de instructies in deze handleiding en de specifieke producthandleidingen.

- Zorg dat alle medewerkers die aan of met het product werken, deze handleiding en eventuele aanvullende producthandleidingen hebben gelezen en begrepen. Neem contact op met Danfoss als de verstrekte informatie onduidelijk is of ontbreekt.

## 1.3 Doelgroep en vereiste kwalicaties

Een probleemloze en veilige werking van het product is alleen mogelijk als het op correcte en betrouwbare wijze wordt vervoerd, opgeslagen, geïnstalleerd, gebruikt en onderhouden. Alleen gekwalificeerd personeel mag alle gerelateerde activiteiten voor deze taken uitvoeren. Gekwalificeerd personeel is gedefinieerd als goed opgeleide medewerkers die bevoegd zijn om de apparatuur/systemen en circuits te installeren, in bedrijf te stellen en te onderhouden volgens relevante wetten en voorschriften. Het gekwalificeerde personeel moet eveneens op de hoogte zijn van de instructies en veiligheidsmaatregelen die in deze handleiding en andere relevante handleidingen staan beschreven. Niet-gekwalificeerde elektromonteurs mogen geen werkzaamheden uitvoeren op het gebied van elektrische installatie of het verhelpen van problemen.

Voor reparatie is een speciale training vereist. Alleen door Danfoss bevoegd en gekwalificeerd personeel mag deze apparatuur repareren.

## 1.4 Veiligheidssymbolen

In dit document worden de volgende symbolen gebruikt:

### GEVAAR

Geeft een gevaarlijke situatie aan die, als die niet wordt vermeden, leidt tot ernstig of dodelijk letsel.

### WAARSCHUWING

Geeft een gevaarlijke situatie aan die, als die niet wordt vermeden, kan leiden tot ernstig of dodelijk letsel.

### WAARSCHUWING

Geeft een gevaarlijke situatie aan die, als die niet wordt vermeden, kan leiden tot licht of matig letsel.

### LET OP

Geeft informatie aan die belangrijk wordt geacht maar niet verband houdt met gevaar (zoals meldingen in verband met materiële schade).

<span id="page-35"></span>

## 1.5 Veiligheidsmaatregelen

### WAARSCHUWING

#### ONVOLDOENDE VEILIGHEIDSBEWUSTZIJN

Lees alle veiligheidsrichtlijnen en voorzorgsmaatregelen in deze installatiehandleiding door voordat u de installatie gaat uitvoeren. Aanvullende documentatie, zoals de productspecifieke bedieningshandleiding, design guide en programmeerhandleiding, en de handleidingen over functionele veiligheid, zijn toegankelijk door de QR-code op het frontpaneel te scannen. PC-tools en MyDrive® Energy kunnen worden gedownload op www.danfoss.com.

Deze handleiding bevat belangrijke informatie over het voorkomen van lichamelijk letsel en schade aan de apparatuur of het systeem. Het negeren van deze informatie kan leiden tot ernstig of dodelijk letsel of ernstige schade aan de apparatuur.

- Zorg ervoor dat u de gevaren en veiligheidsmaatregelen in de toepassing volledig begrijpt.

- Voordat u elektrische werkzaamheden aan de frequentieregelaar uitvoert, moet u alle voedingen naar de frequentieregelaar onderbreken volgens de lockout-tagout-procedure.

### WAARSCHUWING

#### ZWARE LASTEN TILLEN

De drive kan zwaar zijn. Verkeerd tillen van zware voorwerpen kan leiden tot lichamelijk letsel, de dood of materiële schade.

- Volg de lokale veiligheidsvoorschriften voor tillen op.

- Controleer het gewicht van de frequentieregelaar. Het gewicht wordt aangegeven op de buitenzijde van de verzenddoos.

- Als u hijsapparatuur gebruikt, moet u ervoor zorgen dat die in goede staat verkeert en het gewicht van de frequentieregelaar veilig kan hijsen.

- Hijs de frequentieregelaar bij wijze van test iets omhoog om het juiste zwaartepunt te bepalen. Verplaats het hijspunt als de frequentieregelaar niet waterpas is.

### WAARSCHUWING

#### GEVAARLIJKE SPANNING

Frequentieregelaars bevatten gevaarlijke spanning wanneer ze zijn aangesloten op gelijk- of wisselstroom. Als installatie, opstarten en onderhoud niet worden uitgevoerd door gekwalificeerd personeel, kan dat leiden tot ernstig of dodelijk letsel.

l Installatie, opstarten en onderhoud mogen uitsluitend worden uitgevoerd door gekwalificeerd personeel.

<span id="page-36"></span>

### WAARSCHUWING

#### ONTLADINGSTIJD

De frequentieregelaar bevat DC-tussenkringcondensatoren die geladen kunnen blijven, ook wanneer de frequentieregelaar niet van spanning wordt voorzien. Er kan hoge spanning aanwezig zijn, ook als de waarschuwingslampjes niet branden. Als u de aangegeven wachttijd na afschakeling niet in acht neemt voordat u onderhouds- of reparatiewerkzaamheden uitvoert, kan dat leiden tot ernstig of dodelijk letsel.

- Stop de motor

l Koppel alle voedingsbronnen los, inclusief die van permanentmagneetmotoren.

- Wacht tot de condensatoren volledig ontladen zijn. De ontladingstijd is vermeld op de frequentieregelaar.

- Meet het spanningsniveau op de ingangen van de AC-voeding en de DC-bus om te controleren op volledige ontlading.

### WAARSCHUWING

#### ONBEDOELDE START

Wanneer de frequentieregelaar is aangesloten op de DC-klemmen, kan de motor op elk moment starten, wat kan leiden tot ernstig of dodelijk letsel of tot schade aan apparatuur of eigendommen.

- Stop de frequentieregelaar en de motor voordat u parameters gaat configureren.

- Verzeker dat de motor niet kan worden gestart door een externe schakelaar, een veldbuscommando, een

- ingangsreferentiesignaal vanaf het bedieningspaneel of door het opheffen van een foutconditie.

- Onderbreek de netvoeding naar de frequentieregelaar altijd wanneer een onbedoelde motorstart moet worden voorkomen vanwege de veiligheid.

- Controleer of de frequentieregelaar, motor en alle aangedreven werktuigen bedrijfsklaar zijn.

### WAARSCHUWING

#### GEVAAR VOOR ELEKTRISCHE SCHOKKEN EN BRAND

De frequentieregelaar kan een DC-stroom veroorzaken in de aardleiding op een zwevend/niet-geaard net wanneer 1 fase wordt geaard. Het afzien van een aardlekschakelaar (RCD) van type B kan leiden tot elektrische schokken of brand.

l Gebruik aan de voedingszijde een aardlekschakelaar (RCD) van type B.

<span id="page-37"></span>

### WAARSCHUWING

#### GEVAAR VOOR ELEKTRISCHE SCHOKKEN

Vanwege de parasitaire capaciteit van de afgeschermde motorkabels zijn de lekstromen groter dan 3,5 mA. Een onjuiste aarding van de frequentieregelaar kan leiden tot ernstig of dodelijk letsel.

- Zorg ervoor dat de minimumafmetingen van de aardgeleider voldoet aan de lokale veiligheidsvoorschriften voor apparatuur met hoge aanraakstroom.

- Gebruik een versterkte aardleiding overeenkomstig IEC 60364-5-54 bepaling 543.7 of lokale veiligheidsvoorschriften voor apparatuur met lekstroom > 3,5 mA.

- Voor versterkte aarding:

gebruik een aardleiding met een doorsnede van minimaal 10 mm<sup>2</sup> (8 AWG) Cu of 16 mm<sup>2</sup> (6 AWG) Al, of een extra aardgeleider met dezelfde doorsnede als de originele aardgeleider zoals gespecificeerd in IEC 60364-5-54, met een minimale doorsnede van 2,5 mm<sup>2</sup> (14 AWG) met mechanische beveiliging of 4 mm<sup>2</sup> (12 AWG) zonder mechanische beveiliging.

Gebruik een aardgeleider die omsloten is door een behuizing of op andere wijze over de gehele lengte beschermd is tegen mechanische schade.

Gebruik een aardleiding van een meeraderige voedingskabel met een minimale PE-geleiderdoorsnede van 2,5 mm<sup>2</sup> (14 AWG) die permanent of via een industriële connector is aangesloten. De meeraderige voedingskabel moet worden geïnstalleerd met een adequate trekontlasting.

### WAARSCHUWING

#### GEVAAR BIJ INTERNE FOUT

Een interne fout in de frequentieregelaar kan leiden tot ernstig letsel als de frequentieregelaar niet goed is gesloten.

- Controleer voordat u de spanning inschakelt of alle veiligheidsafdekkingen op hun plaats zitten en stevig zijn vastgezet.

### WAARSCHUWING

#### THERMISTORISOLATIE

Er bestaat een risico op lichamelijk letsel of schade aan apparatuur.

l Om te voldoen aan de PELV-isolatievereisten, moeten thermistors zijn voorzien van versterkte of dubbele isolatie.

### WAARSCHUWING

#### BRANDGEVAAR – BIJZONDERE OMSTANDIGHEID

Open type/IP20 met speciale voorwaarde op labelproducten bieden geen uitgebreide risicobeperking voor brandgevaar.

- Installeer de frequentieregelaar van het open type/IP20 in een aanvullende behuizing of in een niet-brandbare zone met beperkte toegang die voldoende bescherming biedt tegen de verspreiding van brand.

### LET OP

#### GEAARDE DRIEHOEKSCHAKELING

De frequentieregelaar is niet ontworpen voor gebruik op een geaard driehoeksnet.

<span id="page-38"></span>

### LET OP

#### OVERVERHITTING EN MATERIËLE SCHADE

Overstroom kan te veel warmte in de frequentieregelaar produceren. Als er geen overstroombeveiliging wordt geïnstalleerd, kan dat leiden tot brand en materiële schade.

- Gebruik voor toepassingen met meerdere motoren aanvullende beschermende voorzieningen zoals zekeringen,

- overbelastingsbeveiligingen of een motorbeveiliging (MCP) tussen de frequentieregelaar en de motor.

- Beschermende voorzieningen zijn vereist om te voorzien in kortsluit- en overstroombeveiliging. Als deze zekeringen en stroomonderbrekers niet in de fabriek zijn aangebracht, moet de installateur ze plaatsen. Zie de Design Guide voor meer informatie.

### LET OP

#### MOTORSCHADE

Er wordt niet standaard voorzien in beveiliging tegen overbelasting van de motor. Als u de ETR-functie niet activeert, betekent dit dat de motor niet wordt beschermd tegen overbelasting en dat er motorschade kan ontstaan bij oververhitting van de motor.

- Schakel de ETR-functie in om beschermingsklasse 20 voor motoroverbelasting te bereiken. Zie de programmeerhandleiding voor meer informatie.

## 1.6 Benodigd gereedschap

- Hijswerktuig

- Rolmaat

- Boor met verschillende bits

- Schroevendraaiers (torx, kruiskop, platkop)

- Dopsleutel met 7-17 mm doppen

- Verlengstukken voor dopsleutel

- Metaalpons en/of tang

- Striptang

## 1.7 De levering en de inhoud ervan controleren

Controleer of de geleverde artikelen en de informatie op het productlabel overeenkomen met de bestelling. Het productlabel is aangebracht op de buitenkant van de frequentieregelaar. Gebruik een barcodelezer die compatibel is met Data Matrix ECC 200 om de modelcode, het codenummer, het serienummer en de fabricagedatum af te lezen van de 2D-code op het productlabel.

<span id="page-39"></span>

![](_img/p0039-02.png){width=521px}

![](_img/p0039-03.png){width=143px}

![](_img/p0039-04.png){width=8px}

Afbeelding **1: Voorbeeld van een productlabel**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Typecode</td><td>2</td><td>Codenummer (P/N) en serienummer (S/N)</td></tr>
<tr><td>3</td><td>Vermogensklasse</td><td>4</td><td>In-/uitgangsspanning, in-/uitgangsfrequentie en in-/uitgangsstroom</td></tr>
<tr><td>5</td><td>Beschermingsklasse behuizing</td><td>6</td><td>Behuizingsgrootte</td></tr>
<tr><td>7</td><td>2D-code</td><td>8</td><td>Productlabel met ontladingstijd</td></tr>
</table>
</div>

## 1.8 EMC-correcte installatie

Zie de bedieningshandleiding of design guide voor meer informatie.

- Gebruik afgeschermde kabels voor de motoruitgang (niet-afgeschermde kabels in metalen buizen zijn toegestaan), de rem-, DC- en kabels voor besturing.

- Zorg dat de motor-, rem- en DC-kabels zo kort mogelijk worden gehouden, om het interferentieniveau van het totale systeem te beperken. Houd een afstand van minimaal 200 mm (7,9 in) aan tussen netvoedingsingang, motorkabels en stuurkabels.

- Gebruik geschikte EMC-verbindingsklemmen om te zorgen voor een goed elektrisch contact van de montageplaat, via de montagebouten, naar het metalen frame van de behuizing.

- Als de aansluitpunten van de afscherming niet dezelfde potentiaal hebben, sluit dan een vereffeningsdraad met lage impedantie aan, parallel aan de afgeschermde kabel.

- Bij gebruik van afgeschermde kabels voor relais, stuurkabels, signaalinterface, veldbus of rem moet u de afscherming aan beide uiteinden op de behuizing aansluiten. Als het pad naar aarde een hoge impedantie of ruis heeft of stroomvoerend is, moet u de aansluiting van de afscherming aan 1 kant onderbreken om aardlussen te vermijden.

## 1.9 De frequentieregelaar installeren

<span id="page-40"></span>

### WAARSCHUWING

#### GEVAAR VOOR ELEKTRISCHE SCHOKKEN

Het aanraken van een niet-afgedekte motor-, netvoedings- of DC-aansluitstekker of -klem kan leiden tot ernstig of dodelijk letsel.

l Alle stekker- en klemafdekkingen voor de motor-, netvoedings- en DC-aansluitingen moeten binnen de IP20-behuizing worden geïnstalleerd om een IP20-beschermingsklasse te bieden. Als de stekkers en de klemafdekkingen niet zijn geïnstalleerd, wordt de beschermingsklasse beschouwd als IP00.

**De installatielocatie is belangrijk.** Raadpleeg voor het installeren van panelen de productspecifieke design guide.

De volledige uitgangsstroom is beschikbaar wanneer aan de volgende installatievoorwaarden is voldaan. Raadpleeg voor temperaturen en hoogtes buiten dit bereik de secties _Derating_ in de design guide.

- Maximale omgevingstemperatuur: zie productlabel.

- Minimale temperatuur van de omgevingslucht: 0<sup>º</sup> C (32<sup>º</sup> F).

- Hoogte < 1000 m (3280 ft) boven zeeniveau.

   1. Identificeer de behuizingsgrootte. Zie <u>Afbeelding 1.</u>

   2. Raadpleeg de typecodes om opties te identificeren die extra bedrading en configuratie vereisen. Zie stap 1 in de sectie _Afbeeldingen_ .

Door de QR-code op het frontpaneel te scannen, wordt de zoekpagina voor documentatie geopend. Gebruik het optienummer om naar gerelateerde documentatie te zoeken. Gebruik bijvoorbeeld "MCA 120" om te zoeken naar documentatie over de VLT® PROFINET MCA 120.

3. Zorg dat de bedrijfsomgeving en de elektrische installatie aan de volgende vereisten voldoen.

   - a. Binnen zonder conditionering/verontreinigingsgraad 2.

   - b. Overspanningscategorie 3.

4. Raadpleeg het bedradingsschema. Zie stap 2 in de sectie _Afbeeldingen_ .

De volledige bedrading moet voldoen aan de nationale en lokale voorschriften ten aanzien van dwarsdoorsneden en omgevingstemperatuur. Losse aansluitingen kunnen leiden tot apparatuurfouten of verminderde prestaties. Haal de klemmen aan met het juiste aanhaalmoment zoals vermeld in stap 9 in de sectie _Afbeeldingen_ .

5. Controleer de specificaties van de zekering en de circuitbreaker. In bepaalde gevallen wordt een specifieke behuizingsgrootte tussen haakjes weergegeven, wat aangeeft dat het item alleen op die specifieke behuizingsgrootte van toepassing is. Zie stap 3 in de sectie _Afbeeldingen_ .

De frequentieregelaar is geschikt voor gebruik in een circuit dat kan voorzien in een nominale korstluitstroom (SCCR) van maximaal 100 kA bij 480/600 V. Zie de productspecifieke design guide voor de SCCR-waarden van circuitbreakers en schakelaars.

6. Raadpleeg de specificaties van de voedingskabels. Stap 4 in het gedeelte _Afbeeldingen_ toont de maximale kabelgroottes.

Gebruik koperdraad met een classificatie van minstens 70<sup>º</sup> C (158<sup>º</sup> F). Zie de productspecifieke design guide voor aluminium kabels.

7. Installeer de frequentieregelaar volgens de genummerde stappen in de sectie _Afbeeldingen_ . Bepaalde afbeeldingen/stappen hebben betrekking op specifieke behuizingsgroottes en zijn als zodanig gemarkeerd.

   - a. Bevestig de onderdelen uit de accessoiretas op de frequentieregelaar. Zie stap 5 in de sectie _Afbeeldingen_ .

<span id="page-41"></span>

Kijk op het productlabel om het beschermingstype te identificeren (chassis/IP20 of type 1/IP21). In bepaalde regio's kunnen IP21-onderdelen in de fabriek zijn geïnstalleerd. Deze onderdelen moeten echter tijdelijk worden verwijderd om andere accessoires en voedingskabels te kunnen installeren.

- b. Monteer de frequentieregelaar op of tegen een massief, niet-brandbaar montageoppervlak zoals beton of metaal. Zorg voor adequate koeling door een minimale vrije ruimte boven en onder de frequentieregelaar aan te houden. Zie stap 6 in de sectie _Afbeeldingen_ .

- c. Maak openingen in de kabelinvoerplaat. Zie stap 7 in de sectie _Afbeeldingen_ .

- d. Installeer de stuurkabels. Zie stap 8 in de sectie _Afbeeldingen_ .

- e. Installeer de aarding, daarna de motorkabel en daarna de netvoedingskabel. Zie stap 9 in de sectie _Afbeeldingen_ .

Installeer voor type 1/IP21-eenheden de gearceerde onderdelen zoals weergegeven in stap 5.1 in de sectie _Afbeeldingen_ .

   - f. Leg de stuurkabels naar de linkerzijde van alle frequentieregelaars behalve de B3. Leg de stuurkabels voor frequentieregelaars B3 naar de rechterzijde.

8. Bevestig de afdekking stevig op de frequentieregelaar.

9. Voer de basisprogrammering voor de frequentieregelaar en de motor uit. Raadpleeg de productspecifieke programmeerhandleiding.

Voor functionele-veiligheidsopties is extra bedrading en parameterconfiguratie vereist. Zie de afzonderlijke bedieningshandleiding functionele veiligheid, zoals de _Bedieningshandleiding Safe Torque Off_ , voor meer informatie over het installeren van de veiligheidsoptie.

## 1.10 Brand-/noodmodus

Wanneer de frequentieregelaar in de brand-/noodmodus werkt, kan deze worden geprogrammeerd om zichzelf op te offeren, zodat de toepassingen (bijvoorbeeld ventilatoren of waterpompen) zo lang mogelijk blijven werken.

Voordat u de brand-/noodmodus inschakelt, moet u zorgen dat alle relevante parameters voor de motor en de toepassing correct zijn geconfigureerd. Danfoss adviseert om de applicatie van minimum- naar maximumsnelheid te laten werken en vervolgens de applicatie volledig te stoppen om te controleren of deze correct werkt zonder waarschuwingen of alarmen op het lokale bedieningspaneel. Het niet uitvoeren van deze stap voordat de brand-/noodmodus wordt geactiveerd, kan leiden tot het vervallen van de garantie. Zie parametergroep 24-** Applicatiefuncties 2 in de productspecifieke programmeerhandleiding voor meer instructies over het configureren van de brand-/noodmodus of neem contact op met de lokale Danfoss-leverancier.

## 1.11 Vermogensverliezen en rendement

[Zie https://energy.mydrive.danfoss.com](https://energy.mydrive.danfoss.com) voor gegevens over vermogensverliezen, inclusief verliezen in deellast.
