# 1 Instalarea

## 1.1 Cunoașterea instrucțiunilor privind siguranța și instalarea

Convertizorul de frecvență este însoțit de un ghid de instalare rapidă și de un ghid de siguranță. Înainte de a începe instalarea, citiți toate instrucțiunile privind siguranța și măsurile de precauție din acest ghid de instalare (136R0243). Pentru detalii privind securitatea cibernetică, consultați Caracteristicile de securitate din ghidul aplicației (136R0283). Ghidul de proiectare și ghidul aplicației pot fi descărcate de la <u>[https://www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Unelte necesare

- Instrument de ridicare

- Ruletă

- Cheie fixă cu extensii și chei tubulare de 8, 17, 19 mm

- Șurubelnițe Torx și crestate (T25, SL1 și SL2)

- Clește de sertizare

- Perforator și/sau clește pentru tablă pentru placa de intrare a cablului

## 1.3 Verificarea pachetului livrat și a conținutului

Asigurați-vă că articolele furnizate și informațiile de pe plăcuțele nominale corespund cu confirmarea comenzii. Eticheta produsului se află pe convertizorul de frecvență.

![](_img/p0043-15.png){width=684px}

**Figura 1: Exemplu de etichetă de produs**

- **1** Cod model (codul 2D indică codul complet al modelului) **2** Număr de cod, număr de serie, data fabricației (AASS) **3** Putere nominală **4** Tensiune, frecvență și curent de intrare și ieșire **5** Denumire carcasă **6** Cod de conformitate

![](_img/p0043-18.png){width=364px}

- **7** Cod 2D: poate fi accesat cu un cititor de coduri de bare compatibil cu Datamatrix ECC 200, care conține codul de model, numărul de cod, numărul de serie și data fabricației

<span id="page-44"></span>

## 1.4 Instalarea în conformitate cu prevederile directivei privind compatibilitatea electromagnetică

Pentru instalarea în conformitate cu EMC, consultați Ghidul de operare sau Ghidul de proiectare și urmați instrucțiunile de instalare electrică.

- Utilizați cabluri ecranate pentru ieșirea de la motor (cablurile neecranate în conducte metalice sunt acceptate), de frână, de curent continuu și cabluri de control.

- Conectați cablul ecranat la carcase la ambele capete. Dacă punctele de conectare ale cablului ecranat au o diferență de potențial de tensiune, conectați un cablu de egalizare cu impedanță scăzută paralel cu cablul ecranat. În caz contrar, întrerupeți conexiunea cablului ecranat la un capăt pentru a preveni buclele de curent de împământare.

- Asigurați-vă că utilizați cabluri de motor, de frână și de curent continuu cât mai scurte pentru a reduce nivelul de interferență de la întregul sistem.

- Asigurați o distanță minimă de 200 mm (7,9 in), dacă este posibil, între intrarea rețelei de alimentare, cablurile motorului și cablurile de comandă.

- Transmiteți curentul înapoi spre unitate cu ajutorul unei plăci EMC. Asigurați un contact electric bun de la placa EMC către șasiul convertizorului de frecvență prin șuruburile de montaj.

- Piesele marcate cu ( ! ) trebuie montate. Consultați pasul 4 din secțiunea Ilustraţii.

## 1.5 Montarea convertizorului de frecvență

### AVERTISMENT

#### PERICOL DE ELECTROCUTARE

Atingerea unui motor, a rețelei de alimentare sau a fișei sau bornei de conectare la c.c. neacoperite poate cauza deces sau vătămări corporale grave.

- Toate capacele de protecție pentru fișe și borne pentru conexiunile motorului, rețelei de alimentare și conexiunile c.c. trebuie instalate în carcasa IP20 pentru a asigura protecția nominală IP20. Dacă nu sunt instalate capace de protecție pentru fișe și borne, se consideră că protecția nominală este IP00.

Locul de montare este important. Curentul de ieșire complet este disponibil atunci când sunt îndeplinite următoarele condiții de instalare. Pentru temperaturi și altitudini în afara acestui interval, consultați secțiunea Devaluarea din ghidul de proiectare.

- Temperatura maximă a aerului înconjurător: 45 °C (113 °F) medie timp de 24 de ore și 50 °C (122 °F) timp de 1 oră.

- Temperatura minimă a aerului înconjurător: -30 °C (-22 °F).

- Altitudine < 1.000 m (3.280 ft) deasupra nivelului mării.

   **1.** Identificați denumirea carcasei. Consultați **<u>Figura</u>** <u>1.</u>

   **2.** Asigurați-vă că mediul de funcționare și instalația electrică respectă standardele următoare.

      - **a.** Interior fără aer condiționat/grad de poluare 2.

      - **b.** Supratensiune categoria 3.

   **3.** Consultați diagrama de cablare. Consultați pasul 1 din ilustrație.

Toate cablurile trebuie să respecte reglementările locale și naționale cu privire la cerințele legate de secțiunea transversală și de temperatura mediului ambiant. Conexiunile slăbite pot cauza defecțiuni ale echipamentului sau performanțe reduse. Strângeți bornele conform valorii de cuplu corespunzătoare indicate la pasul 8 din ilustrație.

**4.** Consultați specificațiile legate de siguranțele fuzibile. Consultați pasul 2 din ilustrație.

<span id="page-45"></span>

Convertizorul de frecvență poate fi adecvat pentru utilizare în cadrul unui circuit capabil să livreze curent nominal de scurtcircuit (SCCR) de cel mult 100 kA la tensiunea nominală a respectivului convertizor de frecvență. Consultați Ghidul de proiectare pentru valorile nominale pentru SCCR ale întrerupătorului de circuit/controlerului de motor combinat și ale întrerupătorului de rețea.

**5.** Consultați specificațiile pentru cablul de alimentare. Consultați pasul 3 din ilustrație.

Utilizați un cablu de cupru cu o temperatură nominală minimă de 70 °C (158 °F) pentru carcasele Fx02 – Fx07 și o temperatură nominală de 90 °C (194 °F) pentru carcasele Fx08. Pentru cablurile din aluminiu, consultați ghidul de proiectare.

**6.** Instalați convertizorul de frecvență urmând pașii numerotați din secțiunea Ilustraţii. Anumite ilustrații/anumiți pași se referă la carcase speciale și sunt marcate ca atare. Dacă ilustrația sau pasul se aplică tuturor variantelor, al doilea caracter din denumirea carcasei este înlocuit cu un x; de exemplu, Fx06 indică FA06, FB06 și FK06.

   - **a.** Atașați componentele din geanta cu accesorii la convertizorul de frecvență (pasul 4 din ilustrație).

   - **b.** Montați convertizorul de frecvență pe o suprafață de montare solidă, neinflamabilă, cum ar fi o suprafață din beton sau metal. Asigurați răcirea corespunzătoare lăsând un spațiu liber minim deasupra și dedesubtul convertizorului de frecvență (pasul 5 din ilustrație).

   - **c.** Pentru carcasele FK06 – FK08, perforați orificiile pentru cabluri în placa de intrare a cablului și instalați presetupele (pasul 6 din ilustrație).

   - **d.** Instalați cablurile de control (pasul 7 din ilustrație).

   - **e.** Instalați cablurile de motor, de alimentare și de împământare (PE) (pasul 8 din ilustrație).

   - **f.** Treceți cablurile de comandă pe partea laterală a convertizorului de frecvență (pasul 9 din ilustrație).

**7.** Fixați carcasa pe convertizorul de frecvență.

**8.** Efectuați configurarea inițială a convertizorului de frecvență și a motorului. Consultați Ghidul de aplicaţie în industrie pentru seria iC7.

**9.** Configurați magistrala de comunicație. Consultați Ghidul de aplicaţie pentru magistrala de comunicaţie din seria iC7.

## 1.6 Siguranța funcțională (Safe Torque Off)

Convertizorul de frecvență este livrat cu toate intrările de siguranță scoase de sub tensiune. Fără cabluri suplimentare la blocurile de

borne I/O de siguranță (X31 și X32), funcția STO este întotdeauna activă, iar motorul nu se va roti. Pentru mai multe informații, consultați Ghidul de operare privind siguranţa funcţională pentru seria iC7 (136R0268).

- Pentru a dezactiva funcția STO, montați conductori de șuntare la bornele X31 și X32. Consultați pasul 7.

- Pentru a utiliza funcția STO, conectați un dispozitiv de siguranță la unul sau la ambele blocuri de borne I/O de siguranță. Consultați pasul 1. Pentru a preveni apariția erorilor sau avertismentelor false, toate blocurile de borne I/O de siguranță neutilizate trebuie dezactivate utilizând conductori de șuntare sau o clemă de șuntare. În geanta cu accesorii se găsește o clemă de șuntare.

### AVERTISMENT

#### ROTAȚIE REZIDUALĂ

Funcția STO poate fi utilizată pentru motoare asincrone, sincrone și motoare cu magneți permanenți. Pot apărea două defecțiuni în semiconductorul electric al convertizorului de frecvență. La utilizarea motoarelor sincrone sau a motoarelor cu magneți permanenți, o rotație reziduală poate proveni de la defecțiuni. Rotația poate fi calculată la unghi = 360/(număr de poli). Aplicația care utilizează motoare sincrone sau motoare cu magneți permanenți trebuie să ia în considerare această rotație reziduală și trebuie să se asigure că nu reprezintă un pericol pentru siguranță. Această situație nu este relevantă pentru motoarele asincrone.

<span id="page-46"></span>

### NOTIFICARE

Un test de punere în funcțiune reușit pentru funcția STO este necesar după instalarea inițială și după fiecare modificare ulterioară a instalației sau a aplicației care conține STO.

### Test de punere în funcțiune

În funcție de setarea parametrului STO pentru repornire manuală (M) sau pentru repornire automată (A), există 2 tipuri de testări de punere în funcțiune. Pentru mai multe informații despre parametrul STO, consultați Ghidul aplicației.

- Dacă _parametrul 7.2.1 Safe Torque Off Response_ = _Fault - reset required_ , efectuați pașii marcați cu un „M”.

- Dacă _parametrul 7.2.1 Safe Torque Off Response_ = _Warning - no reset required_ , efectuați pașii marcați cu un „A”.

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
<tr><td>M/–</td><td>Trimiteți un semnal de resetare prin magistrala de comunicație, prin I/E digitală sau de la panoul de comandă.</td><td></td></tr>
<tr><td>M/A</td><td>Verificați dacă motorul pornește și funcționează în intervalul de turație original.</td><td></td></tr>
</table>
</div>

## 1.7 Pierderile de putere și eficiența

[Pentru date privind pierderile de putere, inclusiv pierderile de sarcină parțială, consultați https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)
