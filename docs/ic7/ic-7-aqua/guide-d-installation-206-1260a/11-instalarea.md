# 1 Instalarea

## 1.1 Cunoașterea instrucțiunilor privind siguranța și instalarea

Convertizorul de frecvență este însoțit de un ghid de instalare rapidă și de un ghid de siguranță. Înainte de a instala convertizorul de frecvență, citiți toate instrucțiunile privind siguranța și măsurile de precauție din acest ghid de siguranță (BH319740379644). Pentru detalii privind securitatea cibernetică, consultați _Caracteristicile de securitate_ din _Ghidul de aplicații HVACR din seria iC7_ (AB528130368657) sau _ghidul de aplicații Aqua din seria iC7_ (AB493837940842). Puteți accesa mai multă documentație - inclusiv un ghid de proiectare și un ghid de aplicații - prin scanarea codului QR de pe capacul din față.

## 1.2 Unelte necesare

- Instrument de ridicare

- Ruletă

- Cheie fixă cu extensii și chei tubulare de 8, 17, 19 mm

- Șurubelnițe Torx și drepte (T20, T25, SL1, și SL2)

- Clește de sertizare

- Perforator și/sau clește pentru tablă pentru placa de intrare a cablului

## 1.3 Vericarea pachetului livrat și a conținutului

Asigurați-vă că articolele furnizate și informațiile de pe plăcuțele nominale corespund cu confirmarea comenzii. Plăcuța nominală este amplasată în colțul din dreapta jos al ușii exterioare și, de asemenea, în interiorul convertizorului de frecvență. Utilizați un cititor de coduri de bare compatibil cu Data Matrix ECC 200 pentru a obține codul de model, numărul de cod, numărul de serie și data fabricației din codul 2D de pe eticheta produsului.

![](_img/p0050-14.png){width=683px}

**Figura 1: Exemplu de etichetă de produs**

<span id="page-51"></span>

- 1 Cod model (codul 2D indică codul complet al modelului) 2 Număr de cod, număr de serie, data fabricației (AASS)

- 3 Putere nominală

   - 4 Tensiune, frecvență, curent de intrare și ieșire

- 5 Cod de conformitate utilizat pe certificat 6 Cod 2D 7 Denumire carcasă 8 Denumire placă de comandă

## 1.4 Instalarea în conformitate cu prevederile directivei privind compatibilitatea electromagnetică

Pentru instalarea în conformitate cu EMC, consultați Ghidul de operare sau Ghidul de proiectare și urmați instrucțiunile de instalare electrică.

- Utilizați cabluri ecranate pentru motor (cablurile neecranate în conducte metalice sunt acceptate) și cabluri de control.

- Conectați cablul ecranat la carcase la ambele capete. Dacă punctele de conectare ale învelișului de ecranare au o diferență de potențial de tensiune, atunci conectați un cablu de egalizare cu impedanță scăzută în paralel cu cablul ecranat. Dacă nu, atunci întrerupeți conexiunea cablului ecranat la unul din capete pentru a preveni buclele de curent de împământare.

- Utilizați cabluri de motor cât mai scurte pentru a reduce nivelul de interferență de la întregul sistem.

- Lăsați o distanță minimă de 200 mm (7,9 in) între intrarea rețelei de alimentare, cablurile de motor și cablurile de comandă.

- Ghidați curenții de la învelișul de ecranare al cablului motorului înapoi la unitate utilizând o placă de EMC cu cleme de cablu sau garnituri de etanşare pentru cablu. Asigurați un bun contact electric de la placa de montaj prin șuruburile de instalare către șasiul convertizorului de frecvență.

#### NOTIFICARE

##### NIVELURI DE EMISIE EMC

Acest dispozitiv poate afecta recepția radio și nu respectă limitele de emisie pentru categoria C1. Cu filtrul RFI deconectat, convertizorul de frecvență îndeplinește limitele categoriei C4, însă nu și pe cele ale categoriei C2.

- A nu se utiliza în locații rezidențiale.

l Contactați Danfoss pentru asistență în ceea ce privește conformitatea cu C4.

## 1.5 Montarea convertizorului de frecvență

Locul de montare este important. Curentul de ieșire complet este disponibil atunci când sunt îndeplinite următoarele condiții de instalare. Pentru temperaturi și altitudini în afara acestui interval, consultați secțiunea _Reducerea capacității_ din Ghidul de proiectare.

- Temperatura maximă a mediului ambiant pentru funcționarea cu o suprasarcină redusă: 40<sup>º</sup> C (104<sup>º</sup> F) medie timp de 24 h și 45<sup>º</sup> C

   - (113<sup>º</sup> F) timp de 1 h. Pentru o suprasarcină mare, temperatura maximă a mediului ambiant: 45<sup>º</sup> C (113<sup>º</sup> F) medie timp de 24 h și 50<sup>º</sup> C (122<sup>º</sup> F) timp de 1 h.

- Temperatura minimă a aerului ambiant: -30<sup>º</sup> C (-22<sup>º</sup> F).

- Altitudine < 1000 m (3280 ft) deasupra nivelului mării.

   1. Identificați denumirile carcasei și plăcii de comandă. Consultați **<u>Figura</u>** <u>1.</u>

   2. Asigurați-vă că mediul de funcționare și instalația electrică respectă standardele următoare.

      - a. Interior fără aer condiționat/grad de poluare 2.

      - b. Supratensiune categoria 3.

   3. Verificați schema electrică pe baza denumirii plăcii de comandă. Consultați pasul 1 din secțiunea _Ilustrații_ .

<span id="page-52"></span>

Toate cablurile trebuie să respecte reglementările locale și naționale cu privire la cerințele legate de secțiunea transversală și de temperatura mediului ambiant. Conexiunile slăbite pot cauza defecțiuni ale echipamentului sau performanțe reduse. Strângeți bornele conform valorii de cuplu corespunzătoare indicate la pasul 8 din secțiunea _Ilustrații_ .

4. Consultați specificațiile legate de siguranțele fuzibile. Consultați pasul 2 din secțiunea _Ilustrații_ .

Acest produs poate fi adecvat pentru utilizare în cadrul unui circuit capabil să livreze curent nominal de scurtcircuit (SCCR) de cel mult 100 kA la tensiunea nominală a respectivului convertizor de frecvență. Pentru detalii, consultați eticheta produsului. Pentru valorile nominale ale curentului de scurtcircuit pentru variantele cu întrerupător de circuit încorporat sau întrerupător circuit/controler motor combinat, consultați Ghidul de proiectare. Pentru instalațiile IEC cu siguranțe fuzibile pentru semiconductori, utilizați protecția circuitului derivat adecvată, conform reglementărilor locale.

5. Consultați specificațiile pentru cablul de alimentare. Consultați pasul 3 din secțiunea _Ilustrații_ .

Utilizați un conductor din cupru cu o valoare nominală de minimum 70<sup>º</sup> C (158<sup>º</sup> F). Pentru cablurile din aluminiu, consultați Ghidul de proiectare.

6. Instalați convertizorul de frecvență urmând pașii numerotați din secțiunea _Ilustrații_ . Anumite ilustrații/anumiți pași se referă la carcase speciale și sunt marcate ca atare. Dacă ilustrația sau pasul se aplică tuturor variantelor, al 2-lea caracter din denumirea carcasei este înlocuit cu un x. De exemplu, Fx09 indică FA09, FB09a, FB09c, FK09a și FK09c. În cazurile în care se utilizează denumirile de carcasă FK09 sau FK10, ilustrația/pasul include atât variantele cu înălțime standard (a), cât și pe cele cu înălțime extinsă (c).

   - a. Scoateți sau deschideți panoul frontal/ușa cu ajutorul unei unități de acționare T25.

   - b. Îndepărtați eventualele panouri de protecție la atingere.

   - c. Atașați componentele din geanta cu accesorii la convertizorul de frecvență (pasul 4 din ilustrație).

Pentru această etapă, componentele genții accesoriilor sunt reprezentate hașurate în imagine.

- d. Montați convertizorul de frecvență pe o suprafață de montare solidă, neinflamabilă, cum ar fi o suprafață din beton sau metal. Consultați pasul 5 din secțiunea _Ilustrații_ . Dacă este configurat cu opțiunea de panou de acces la radiator, lăsați spațiu liber pentru panoul de acces.

FK09a/FB09a, FK09c/FB09c și FK10a/FB10a pot fi independente dacă sunt instalate cu setul de soclu opțional.

   - e. Asigurați răcirea corespunzătoare lăsând spațiul liber necesar în jurul convertizorului de frecvență. Montarea pe perete necesită un spațiu liber de 225 mm (8,9 in) în partea de sus și de jos, în timp ce instalațiile montate pe podea necesită un spațiu liber de 225 mm (8,9 in) doar în partea de sus.

   - f. Creați orificiile în placa de intrare a cablurilor. Consultați pasul 6 din secțiunea _Ilustrații_ .

   - g. Identificați bornele pentru extensiile funcționale, magistrala de comunicație, alimentarea electrică și conexiunile de împământare. Consultați pasul 7 din secțiunea _Ilustrații_ .

   - h. Instalați motorul, rețeaua de alimentare și cablurile de împământare PE. Consultați pasul 8 din secțiunea _Ilustrații_ .

   - i. Instalați cablurile de control. Consultați pasul 9 din secțiunea _Ilustrații_ .

   - j. Dirijați cablurile de comandă spre partea stângă a carcasei, utilizând clemele de cablare. Consultați pasul 10 din secțiunea _Ilustrații_ .

   - k. Remontați apărătorile de protecție la atingere.

7. Fixați bine capacul pe unitatea de acționare utilizând o șurubelniță T25. Strângeți piulițele cu un cuplu de 2,3 Nm (20 in-lb).

8. Efectuați configurarea inițială a convertizorului de frecvență și a motorului. Consultați ghidul _aplicativ al seriei iC7 Aqua_ sau ghidul aplicativ _iC7 HVACR_ .

<span id="page-53"></span>

9. Configurați magistrala de comunicație. Consultați ghidul de operare corespunzător pentru magistrala de comunicație iC7.

## 1.6 Siguranța funcțională (Safe Torque Off)

Convertizorul de frecvență este livrat cu toate intrările de siguranță scoase de sub tensiune. Fără cabluri suplimentare la blocurile de borne I/O de siguranță (X31 și X32), funcția STO este întotdeauna activă, iar motorul nu se va roti. Pentru mai multe informații, consultați _Ghidul de operare privind siguranța funcțională pentru iC7-Aqua și iC7-HVACR_ (136R0448).

- Pentru a dezactiva funcția STO, montați conductori de șuntare la bornele X31 și X32. Consultați pasul 9 din secțiunea _Ilustrații_ .

- Pentru a utiliza funcția STO, conectați un dispozitiv de siguranță la unul sau la ambele blocuri de borne I/O de siguranță. Consultați pasul 1 din secțiunea _Ilustrații_ . Pentru a preveni apariția erorilor sau avertismentelor false, toate blocurile de borne I/O de siguranță neutilizate trebuie dezactivate utilizând conductori de șuntare sau o clemă de șuntare. În geanta cu accesorii se găsește o clemă de șuntare.

#### AVERTISMENT

##### ROTAȚIE REZIDUALĂ

Funcția STO poate fi utilizată pentru orice tip de motor. În semiconductorul de putere al convertizorului de frecvență pot apărea 2 erori. Din cauza erorilor poate rezulta o rotație reziduală. Rotația poate fi calculată la un unghi = 360/(număr de perechi de poli).

- Asigurați-vă că această rotație reziduală nu reprezintă un risc la adresa siguranței. Această situație nu este relevantă pentru motoarele cu inducție.

#### NOTIFICARE

Un test de punere în funcțiune reușit pentru funcția STO este necesar după instalarea inițială și după fiecare modificare ulterioară a instalației sau a aplicației care conține STO.

##### Test de punere în funcțiune

În funcție de setarea parametrului STO pentru repornire manuală (M) sau pentru repornire automată (A), există 2 tipuri de testări de punere în funcțiune. Pentru mai multe informații despre parametrul STO, consultați Ghidul aplicației.

- Dacă _parametrul 7.3.1 Safe Torque Off Response_ = _Fault - reset required_ , efectuați pașii marcați cu un „M”.

- Dacă _parametrul 7.3.1 Safe Torque Off Response_ = _Warning - no reset required_ , efectuați pașii marcați cu un „A”.

**Tabel 1: Test de punere în funcțiune pentru funcția STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tip de test</strong></th><th><strong>Pași pentru punerea în funcțiune</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Convertizorul de frecvență este alimentat.</td><td></td></tr>
<tr><td>M/A</td><td>Verificați să nu existe erori de siguranță.</td><td></td></tr>
<tr><td>M/A</td><td>Porniți motorul.</td><td></td></tr>
<tr><td>M/A</td><td>Fără a întrerupe alimentarea de la rețea, îndepărtați sursa de alimentare cu tensiune de 24 V c.c. de la ambele borne de intrare STO utilizând dispozitivul de siguranță.</td><td></td></tr>
<tr><td>M/A</td><td>Verificați dacă motorul se rotește din inerție. Acest proces poate dura.</td><td></td></tr>
<tr><td>M/A</td><td>Verificați dacă funcția STO activată este afișată pe panoul de comandă sau în jurnalul de eveni-mente.</td><td></td></tr>
<tr><td>M/A</td><td>Dacă se utilizează feedbackul STO, verificați dacă funcția STO este activată verificând starea feed-backului STO.</td><td></td></tr>
<tr><td>M/A</td><td>Aplicați din nou tensiunea de 24 V c.c. la ambele borne de intrare ale funcției STO.</td><td></td></tr>
<tr><td>M/–</td><td>Verificați dacă motorul rămâne în starea de rotire din inerție și dacă releele conectate rămân acti-vate.</td><td></td></tr>
</table>
</div>

<span id="page-54"></span>

**Tabel 1: Test de punere în funcțiune pentru funcția STO - (continuare)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tip de test</strong></th><th><strong>Pași pentru punerea în funcțiune</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/–</td><td>Trimiteți un semnal de resetare prin magistrala de comunicație, prin I/E digitală sau de la panoul de comandă.</td><td></td></tr>
<tr><td>M/A</td><td>Verificați dacă motorul pornește și funcționează în intervalul de turație original.</td><td></td></tr>
</table>
</div>

## 1.7 Pierderile de putere și eciența

Pentru date privind pierderile de putere, inclusiv pierderile de sarcină parțială, consultați <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>
