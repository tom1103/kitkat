# 1 Montiranje

## 1.1 Svest o bezbednosti i ugradnji

Uz pretvarač se isporučuje kratki priručnik za instalaciju i uputstvo za bezbednost. Pre započinjanja ugradnje, pročitajte sve bezbednosne smernice i mere opreza u ovom uputstvu za bezbednost (136R0243). Detalje o visokotehnološkoj bezbednosti potražite u odeljku _Bezbednosne funkcije_ u vodiču za aplikaciju (136R0283). Uputstvo za projektovanje i vodič za aplikaciju možete da preuzmete sa <u>[https://](https://www.danfoss.com/service-and-support) [www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Potrebni alati

- Pomagalo za podizanje

- Traka za merenje

- Ključ za odvijanje sa nastavcima i utičnicama od 8, 17, 19 mm

- Torx i odvijači sa otvorom (T25, SL1 i SL2)

- Klešta za krimpovanje provodnika

- Šilo za lim i/ili klešta za ploču sa kablovskim ulazima

## 1.3 Potvrda isporuke i sadržaja

Proverite da li sadržaj pakovanja i informacije sa natpisne ploče odgovaraju potvrdi porudžbine. Natpisna ploča se nalazi na donjem desnom uglu spoljnih vrata, kao i na unutrašnjem delu pretvarača.

![](_img/p0074-14.png){width=683px}

Slika **1: Primer natpisne ploče**

- 1 Kôd modela (2D kôd prikazuje puni kôd modela) 2 Broj koda (P/N) i serijski broj (S/N) 3 Nominalna snaga 4 Ulazni i izlazni napon, frekvencija i struja

<span id="page-75"></span>

- 5 Datum proizvodnje (YYWW) 6 2D kod – dostupan korišćenjem kompatibilnog čitača barkodova Datamatrix ECC 200 – koji sadrži kod modela, broj koda, serijski broj i datum proizvodnje

- 7 Oznaka kućišta 8 Šifra usklađenosti

## 1.4 Instalacija u skladu sa EMC zahtevima

Korake za instalaciju u skladu sa EMC zahtevima pogledajte u uputstvu za rad ili uputstvu za projektovanje i pratite uputstva za električnu instalaciju.

- Koristite kablove sa omotačem za motor (neoklopljeni kablovi u metalnoj kanalici su prihvatljivi) i ožičenje upravljanja.

- Povežite omotač sa kućištima na oba kraja. Ako tačke spoja omotača imaju razliku u potencijalu napona, povežite provodnik niske impendanse za izjednačenje potencijala paralelno sa kablom sa omotačem. U suprotnom, prekinite vezu omotača na jednom kraju da biste sprečili petlje sa strujom uzemljenja.

- Uverite se da su kablovi motora što je moguće kraći, kako bi se smanjio nivo smetnji celokupnog sistema.

- Obezbedite minimalni zazor od 200 mm (7,9 in) između ulaznog napajanja, kablova motora i upravljačkih kablova.

- Usmerite struju natrag u jedinicu pomoću metalne montažne ploče. Osigurajte dobar električni kontakt od montažne ploče kroz montažne šrafove do kućišta frekventnog pretvarača.

## 1.5 Instalacija frekventnog pretvarača

### UPOZORENJE

#### OPASNOST OD STRUJNOG UDARA

Dodirivanje nepokrivenog motora, mrežnog napajanja ili utikača ili priključka jednosmerne struje može dovesti do smrti ili ozbiljne povrede.

- Svi utikači i zaštitni poklopci priključaka za motor, mrežno napajanje i priključke jednosmernne struje moraju da se instaliraju unutar IP20 kućišta da bi se obezbedio stepen zaštite IP20. Ako poklopci utikača i terminala nisu instalirani, stepen zaštite se smatra IP00.

Lokacija za instalaciju je važna. Pun kapacitet izlazne struje uređaja je dostupan kada su ispunjeni sledeći uslovi za ugradnju. Za temperature i nadmorske visine izvan ovog opsega, pogledajte odeljak o _smanjenju izlazne snage_ u uputstvu za projektovanje.

- Maksimalna temperatura vazduha u okolini za rad pri visokom preopterećenju: 45 ºC (113 ºF) prosečno tokom 24 časa i 50 ºC (122 ºF) na 1 čas. Za nisko preopterećenje, maksimalna temperatura vazduha u okolini: 40 ºC (104 ºF) prosečno tokom 24 časa i 45 ºC (113 ºF) na 1 čas.

- Minimalna temperatura vazduha okoline: -30 °C (-22 °F).

- Nadmorska visina < 1000 m (3280 ft).

   1. Utvrdite oznaku kućišta. Pogledajte <u>Slika 1.</u>

   2. Uverite se da radno okruženje i električna instalacija zadovoljavaju sledeće standarde.

      - a. Zatvoreni neklimatizovani prostor / stepen zagađenosti 2.

      - b. Kategorija prenapona 3.

   3. Pregledajte dijagram ožičenja. Pogledajte korak 1 na ilustraciji.

Sva ožičenja moraju da budu u skladu sa lokalnim i nacionalnim propisima u pogledu zahteva za poprečni presek provodnika i temperaturu okoline. Labave veze mogu da dovedu do kvarova na opremi ili smanjenja performanse. Zategnite priključke prema odgovarajućoj vrednosti zateznog momenta prikazanoj u koraku 8 na ilustraciji.

4. Pregledajte specifikacije osigurača. Pogledajte korak 2 na ilustraciji.

<span id="page-76"></span>

Frekventni pretvarač može biti pogodan za upotrebu u strujnom kolu koje može da provede maksimalno 100 kA po nominalnim podacima za napon datog frekventnog pretvarača. Za SCCR nominalne podatke prekidača za isključenje, pogledajte uputstvo za projektovanje.

5. Pogledajte specifikacije energetskog kabla. Pogledajte korak 3 na ilustraciji.

Koristite bakarni provodnik nominalnog kapaciteta od najmanje 70 ºC (158 ºF). Kada je reč o aluminijumskom provodniku, pogledajte uputstvo za projektovanje.

6. Instalirajte pretvarač prateći numerisane korake u odeljku _Ilustracije_ . Određene ilustracije/koraci se odnose na određene oznake kućišta i označene su u skladu sa time. Ako se ilustracija ili korak odnosi na sve varijante, drugi znak u oznaci kućišta je zamenjen znakom x. Na primer, Fx09 označava FA09, FB09a, FB09c, FK09a i FK09c. U slučajevima kada se koriste oznake kućišta FK09 ili FK10, ilustracija/korak uključuje i varijante standardne visine (a) i proširene visine (c).

   - a. Postavite komponente iz torbe sa dodatnom opremom na frekventni pretvarač (korak 4 na ilustraciji).

   - b. Montirajte frekventni pretvarač na čvrstu i nezapaljivu montažnu površinu, kao što je beton ili metal (korak 5 na ilustraciji). Ako je konfigurisan sa opcijom pristupnog panela za hladnjak, obezbedite dovoljan slobodan prostor za pristupni paneli.

FK09a/FB09a, FK09c/FB09c i FK10a/FB10a mogu da budu samostalni ako se instaliraju uz opcioni komplet nosača.

   - c. Obezbedite ispravno hlađenje tako što ćete ostaviti minimalni zazor oko pretvarača. Za montažu na zid potreban je zazor od 225 mm (8,9 in) sa gornje i donje strane, dok je za montažu na pod potreban zazor od samo 225 mm (8,9 in) sa gornje strane.

   - d. Napravite otvore na ploči sa kablovskim ulazima (korak 6 na ilustraciji).

   - e. Identifikujte priključke za funkcionalna proširenja, komunikacione protokole, napajanje i veze uzemljenja (korak 7 na ilustraciji).

   - f. Ugradite ožičenje upravljanja (korak 8 na ilustraciji).

   - g. Ugradite kablove za ožičenje motora, mrežnog napajanja i PE uzemljenja (korak 9 na ilustraciji).

   - h. Sprovedite upravljačke kablove (korak 10 na ilustraciji).

7. Dobro pričvrstite poklopac na pretvarač.

8. Obavite početno podešavanje pretvarača i motora. Pogledajte _Vodič za industrijsku primenu za seriju iC7_ .

9. Konfigurišite komunikacioni protokol. Pogledajte _Vodič za primenu komunikacionog protokola za seriju iC7_ .

## 1.6 Funkcionalna bezbednost (Safe Torque Off)

Pretvarač se isporučuje tako da su svi sigurnosni ulazi bez napona. Bez dodatnog ožičenja do bezbednih U/I blokova priključaka (X31 i X32), funkcija STO je uvek aktivna i motor se neće okretati. Više informacija potražite u _Uputstvu za rukovanje za funkcionalnu bezbednost serije iC7_ (136R0268).

- Da biste onemogućili funkciju STO, instalirajte kratkospojnike na priključke X31 i X32. Pogledajte korak 7.

- Da biste koristili funkciju STO, ožičite sigurnosni uređaj na 1 ili oba sigurnosna U/I bloka priključaka. Pogledajte korak 1. Da biste sprečili pojavu grešaka ili upozorenja, onemogućite sve bezbedne U/I blokove priključaka koji se ne koriste, koristeći kratkospojnike ili krokodil-spoj kratkospojnik. U torbi sa dodatnom opremom nalazi se jedan krokodil-spoj kratkospojnik.

<span id="page-77"></span>

#### UPOZORENJE

##### NAKNADNA ROTACIJA

Funkcija STO može da se koristi za asinhrone, sinhrone i motore sa trajnim magnetima. Dve greške mogu da se jave u energetskoj poluprovodničkoj komponenti frekventnog pretvarača. Kada se koriste sinhroni motori ili motori sa trajnim magnetima, može da se javi naknadna rotacija usled kvara. Rotacija može da se izračuna za ugao = 360/(broj polova). Kod aplikacija koje koriste sinhrone ili motore sa trajnim magnetima mora da se uzme u obzir ova naknadna rotacija i da se uverite da li ona predstavlja sigurnosni rizik. Ova situacija se ne odnosi na asinhrone motore.

#### OBAVEŠTENJE

Nakon početne instalacije, kao i nakon svake sledeće promene na instalaciji ili primene koja uključuje STO, neophodno je izvršiti uspešan test puštanja u rad funkcije STO.

##### Test puštanja u rad

Postoje 2 tipa testova puštanja u rad na osnovu toga da li je STO parametar podešen za manuelno (M) ili automatsko ponovno startovanje (A). Više informacija o STO parametru potražite u vodiču za aplikaciju.

- Ako je _parameter 7.2.1 Safe Torque Off Response_ = _Fault - reset required_ , izvršite korake označene sa „M“.

- Ako je _parametar 7.2.1 Safe Torque Off Response_ = _Warning - no reset required_ , izvršite korake označene sa „A“.

Tabela **1: Test puštanja u rad za funkciju STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tip testa</strong></th><th><strong>Koraci puštanja u rad</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Uključeno je napajanje frekventnog pretvarača.</td><td></td></tr>
<tr><td>M/A</td><td>Proverite da nema sigurnosnih grešaka.</td><td></td></tr>
<tr><td>M/A</td><td>Startujte motor.</td><td></td></tr>
<tr><td>M/A</td><td>Isključite napajanje od 24 V= za oba STO ulazna priključka koristeći sigurnosni uređaj bez prekida mrežnog napajanja.</td><td></td></tr>
<tr><td>M/A</td><td>Uverite se da dolazi do slobodnog zaustavljanja motora. Ovaj proces može da potraje neko vreme.</td><td></td></tr>
<tr><td>M/A</td><td>Proverite da li se na upravljačkom panelu ili u dnevniku događaja prikazuje STO aktivirano.</td><td></td></tr>
<tr><td>M/A</td><td>Ako se koristi STO povratna informacija, proverite da li je STO aktiviran tako što ćete proveriti stanje STO povratne informacije.</td><td></td></tr>
<tr><td>M/A</td><td>Ponovo primenite 24 V= napajanje na oba STO ulazna priključka.</td><td></td></tr>
<tr><td>M/–</td><td>Proverite da li motor ostaje u stanju slobodnog zaustavljanja i da li svi povezani releji ostaju aktivirani.</td><td></td></tr>
<tr><td>M/–</td><td>Pošaljite signal za resetovanje preko komunikacionog protokola, digitalnog U/I ili upravljačkog panela.</td><td></td></tr>
<tr><td>M/A</td><td>Postarajte se da motor startuje i da se kreće u okviru zadatog opsega brzine.</td><td></td></tr>
</table>
</div>

## 1.7 Gubici snage i efikasnost

Za podatke o gubicima snage, uključujući gubitke delimičnog opterećenja, pogledajte <u>https://energy.mydrive.danfoss.com</u>
