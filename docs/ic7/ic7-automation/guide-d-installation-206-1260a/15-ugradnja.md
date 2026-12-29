# 1 Ugradnja

## 1.1 Informacije o sigurnosti i ugradnji

Kratki vodič za ugradnju i vodič za sigurnost isporučuju se s pretvaračem. Prije početka ugradnje pročitajte sve sigurnosne smjernice i mjere opreza u ovom vodiču za sigurnost (136R0243). Pojedinosti o kibernetičkoj sigurnosti potražite u odjeljku _Sigurnosne značajke_ u [vodiču za primjenu (136R0283). Priručnik s uputama za projektiranje i vodič za primjenu možete preuzeti na https://www.danfoss.com/](https://www.danfoss.com/service-and-support) <u>[service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Potrebni alati

- Pomagalo za podizanje

- Traka za mjerenje

- Ključ s produžecima i nastavcima od 8, 17, 19 mm

- Torx i plosnati odvijači (T25, SL1 i SL2)

- Kliješta za krimpanje žice

- Probijač i/ili kliješta za ulaznu ploču kabela

## 1.3 Provjera pošiljke i njezina sadržaja

Provjerite odgovaraju li priložene stavke i informacije na naljepnici proizvoda potvrdi narudžbe. Naljepnica proizvoda nalazi se u donjem desnom kutu vanjskih vrata i na unutrašnjoj strani pretvarača.

![](_img/p0062-14.png){width=683px}

Slika **1: Primjer naljepnice proizvoda**

![](_img/p0062-16.png){width=698px}

<span id="page-63"></span>

- 5 Datum proizvodnje (YYWW) 6 2D kod, dostupan pomoću čitača crtičnog koda kompatibilan s Datamatrix ECC 200, koji sadrži šifru modela, broj koda, serijski broj i datum proizvodnje

- 7 Oznaka okvira 8 Kodeks o usklađenosti

## 1.4 Ugradnja u skladu s EMC zahtjevima

Za instalaciju u skladu s EMC zahtjevima pogledajte priručnik s uputama za projektiranje i slijedite upute za električnu instalaciju.

- Upotrijebite oklopljene kabele za motor (prihvatljivi su i nezaštićeni kabeli u metalnoj cijevi) i upravljačko ožičenje.

- Spojite oklop kabela s kućištima na oba kraja. Ako točke povezivanja oklopa kabela imaju moguću razliku u naponu, povežite žicu za izjednačavanje niske impedancije paralelnu s oklopljenim kabelom. U suprotnom prekinite oklop kabela na jednom kraju kako biste spriječili petlje struje uzemljenja.

- Kabeli za spoj s motorom moraju biti što kraći kako bi se smanjila razina interferencija od cijelog sustava.

- Ostavite prostor od minimalno 200 mm (7,9 in) između mrežnog ulaza, kabela za spoj s motorom i kabela za prijenos upravljačkih signala.

- Preusmjerite struje natrag na jedinicu pomoću metalne montažne ploče. Osigurajte dobar električni kontakt između montažne ploče preko montažnih vijaka na kućište pretvarača.

## 1.5 Ugradnja pretvarača

### UPOZORENJE

#### OPASNOST OD UDARA

Dodirivanje otvorenog motora, mrežnog napajanja, istosmjernog priključka ili stezaljke može rezultirati smrću ili ozbiljnim ozljedama.

- Svi utikači i zaštitni poklopci stezaljki za priključke motora, mrežnog napajanja i istosmjerne struje moraju se ugraditi unutar kućišta IP20 kako bi se osigurali nazivni podaci zaštite IP20. Ako utikač i poklopci stezaljke nisu ugrađeni, nazivni podaci zaštite su IP00.

Mjesto ugradnje je važno. Puna izlazna struja dostupna je kada se ispune sljedeći uvjeti ugradnje. Za temperature i nadmorske visine izvan ovog raspona pogledajte odjeljak _Smanjenje_ u priručniku s uputama za projektiranje.

- Maksimalna temperatura zraka okoline za rad uz visoko preopterećenje: 45 ºC (113 ºF) prosječno tijekom 24 sata i 50 ºC (122 ºF) 1 sat. Za nisko preopterećenje, maksimalna temperatura zraka okoline: 40 ºC (104 ºF) prosječno tijekom 24 sata i 45 ºC (113 ºF) 1 sat.

- Minimalna temperatura zraka u okolini: -30 ºC (-22 ºF).

- Nadmorska visina < 1000 m (3280 ft) iznad razine mora.

   1. Identificirajte oznaku okvira. Pogledajte <u>Slika 1.</u>

   2. Provjerite zadovoljavaju li radno okruženje i električna instalacija sljedeće standarde.

      - a. Zatvoreni prostor nekondicioniran / stupanj onečišćenja 2.

      - b. Kategorija prenapona 3.

   3. Pregledajte dijagram ožičenja. Pogledajte ilustraciju 1. koraka.

Sva ožičenja moraju biti u skladu s lokalnim i državnim propisima o presjecima kabela i temperaturi okoline. Labave veze mogu prouzrokovati kvarove opreme ili smanjene performanse. Zategnite priključke u skladu s odgovarajućom vrijednošću momenta prikazanom u 8. koraku.

4. Pregledajte specifikacije osigurača. Pogledajte ilustraciju 2. koraka.

<span id="page-64"></span>

Pretvarač može biti prikladan za upotrebu na krugu koji može isporučiti do 100 kA nazivne jakosti struje kratkog spoja (SCCR) pri odgovarajućem nazivnom naponu pretvarača. Za nazivne podatke SCCR za sklopku za isključenje mrežnog napajanja pogledajte priručnik s uputama za projektiranje.

5. Pregledajte specifikacije učinskog kabela. Pogledajte ilustraciju 3. koraka.

Koristite bakrenu žicu s minimalnim nazivnim podatkom od 70 ºC (158 ºF). Za aluminijsku žicu pogledajte priručnik s uputama za projektiranje.

6. Ugradite pretvarač prema numeriranim koracima u odjeljku _Ilustracije_ . Određene ilustracije/koraci odnose se na određene oznake okvira i označeni su kao takvi. Ako se prikaz odnosno radni korak odnosi na sve varijante, 2. mjesto u oznaci okvira zamjenjuje se znakom x. Na primjer, Fx09 označava FA09, FB09a, FB09c, FK09a i FK09c. U slučajevima kada se upotrebljavaju oznake okvira FK09 ili FK10, ilustracija/korak uključuje i varijante standardne visine (a) i produžene visine (c).

   - a. Pričvrstite komponente iz vrećice s priborom na pretvarač (ilustracija 4. koraka).

   - b. Montirajte pretvarač na ili uz čvrstu, nezapaljivu površinu za montažu kao što je beton ili metal (ilustracija 5. koraka). Ako je konfigurirano s opcijom pristupnog panela za rashladno tijelo, osigurajte slobodan prostor za pristupni panel.

      - FK09a/FB09a, FK09c/FB09c i FK10a/FB10a mogu biti samostojeći ako se instaliraju s opcionalnim kompletom za podest.

   - c. Osigurajte odgovarajuće hlađenje ostavljanjem minimalnog slobodnog prostora oko pretvarača. Za ugradnju na zid potreban je slobodan prostor gore i dolje od 225 mm (8,9 inča), dok je za podnu montažu potreban samo slobodan prostor gore od 225 mm (8,9 inča).

   - d. Izradite otvore na ulaznoj ploči kabela (ilustracija 6. koraka).

   - e. Identificirajte priključke za funkcionalna proširenja, sabirnicu za komunikaciju, spojeve napajanja i uzemljenja (ilustracija 7. koraka).

   - f. Ugradite upravljačko ožičenje (ilustracija 8. koraka).

   - g. Ugradite motor, glavno napajanje i ožičenje uzemljenja PE (ilustracija 9. koraka).

   - h. Usmjerite kabele za prijenos upravljačkih signala (ilustracija 10. koraka).

7. Čvrsto pričvrstite poklopac na pretvarač.

8. Izvršite početno podešavanje pretvarača i motora. Pogledajte _vodič za primjenu serije iC7 Industry_ .

9. Konfigurirajte sabirnicu za komunikaciju. Pogledajte _vodič za primjenu sabirnice za komunikaciju serije iC7_ .

## 1.6 Funkcionalna sigurnost (Safe Torque Off)

Pretvarač se isporučuje bez napajanja na svim sigurnim ulazima. Bez dodatnog ožičenja na sigurnosnim U/I priključcima (X31 i X32), funkcija STO uvijek je aktivna i motor se neće okretati. Više informacija potražite u _vodiču za upotrebu u odjeljku funkcionalne sigurnosti serije iC7_ (136R0268).

- Kako biste onemogućili funkciju STO, ugradite žice premosnika na priključcima X31 i X32. Pogledajte 7. korak.

- Kako biste upotrijebili funkciju STO, ožičite zaštitni uređaj na jednom ili oba sigurna U/I priključka. Pogledajte 1. korak. Kako bi se spriječio lažni kvar ili upozorenje, svi nekorišteni sigurni U/I priključci moraju se onemogućiti pomoću žica premosnika ili stezaljke za premosnik. Jedna stezaljka za premosnik uključena je u vrećicu s priborom.

<span id="page-65"></span>

### UPOZORENJE

#### REZIDUALNA VRTNJA

Funkcija STO može se upotrijebiti za asinkrone, sinkrone i trajne magnetske motore. Dva kvara mogu se dogoditi u poluprovodniku snage pretvarača. Pri uporabi sinkronih ili trajnih magnetskih motora od kvarova može doći do rezidualne vrtnje. Vrtnja se može izračunati na kut = 360/(broj polova). Primjenom sinkronih motora ili motora s permanentnim magnetima mora se uzeti u obzir ta rezidualna vrtnja te osigurati da ne predstavlja sigurnosni rizik. Ta situacija nije važna za asinkrone motore.

### OBAVIJEST

Uspješan test puštanja u pogon funkcije STO potreban je nakon početne instalacije i nakon svake sljedeće promjene u instalaciji ili primjene koja uključuje STO.

#### Test puštanja u pogon

Postoje dvije vrste testova puštanja u pogon koji se temelji na tome je li STO parametar postavljen na ručno (M) ili automatsko ponovno pokretanje (A). Više informacija o parametru STO potražite u vodiču za primjenu.

- Ako je _odziv parametra 7.2.1 Safe Torque Off_ = _kvar - potrebno vraćanje u početno stanje_ , izvršite korake označene slovom „M”.

- Ako je _odziv parametra 7.2.1 Safe Torque Off_ = _upozorenje - nije potrebno vraćanje u početno stanje_ , izvršite korake označene slovom „A”.

Tablica **1: Test puštanja u pogon za STO funkcionalnosti**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Vrsta testa</strong></th><th><strong>Koraci puštanja u pogon</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Uključite napajanje frekvencijskog pretvarača.</td><td></td></tr>
<tr><td>M/A</td><td>Potvrdite da nema pogrešaka u sigurnosti.</td><td></td></tr>
<tr><td>M/A</td><td>Pokrenite motor.</td><td></td></tr>
<tr><td>M/A</td><td>Bez prekida napajanja mreže, uklonite napajanje istosmjernog napona 24 V na obje ulazne ste-zaljke STO pomoću zaštitnog uređaja.</td><td></td></tr>
<tr><td>M/A</td><td>Potvrdite zaustavlja li se motor slobodno. Ovaj postupak može potrajati nekoliko minuta.</td><td></td></tr>
<tr><td>M/A</td><td>Provjerite prikazuje li se aktiviran STO na upravljačkoj ploči ili u dnevniku događaja.</td><td></td></tr>
<tr><td>M/A</td><td>Ako se koriste povratne informacije funkcije STO, provjerite je li funkcija STO aktivirana tako da provjerite stanje povratnih informacija funkcije STO.</td><td></td></tr>
<tr><td>M/A</td><td>Ponovno primijenite napajanje istosmjernim naponom 24 V na obje ulazne stezaljke funkcije STO.</td><td></td></tr>
<tr><td>M/–</td><td>Provjerite ostaje li motor u stanju slobodnog zaustavljanja i je li korisnički relej i dalje uključen.</td><td></td></tr>
<tr><td>M/–</td><td>Pokrenite signal za poništavanje putem sabirnice, digitalnog ulaza/izlaza ili upravljačke ploče.</td><td></td></tr>
<tr><td>M/A</td><td>Potvrdite da se motor pokreće i da radi na izvornom rasponu brzine.</td><td></td></tr>
</table>
</div>

## 1.7 Gubici i učinkovitost

Podatke o gubicima, uključujući gubitke djelomičnog opterećenja, potražite na stranici <u>https://energy.mydrive.danfoss.com</u>

<span id="page-66"></span>
