# 1 Telepítés

## 1.1 Biztonsággal és telepítéssel kapcsolatos tudatosság

A frekvenciaváltóhoz rövid telepítési útmutatót és biztonsági útmutatót mellékelünk. A telepítés megkezdése előtt olvassa el a biztonsági útmutatóban (136R0243) foglalt biztonsági irányelveket és óvintézkedéseket. A kiberbiztonságot illetően lásd az alkalmazási útmutató (136R0283) Biztonsági funkciók című szakaszát. A tervezői segédlet és az alkalmazási útmutató letölthető a <u>[https://](https://www.danfoss.com/service-and-support) [www.danfoss.com/service-and-support](https://www.danfoss.com/service-and-support) címről.

## 1.2 Szükséges szerszámok

- Emelőeszköz

- Mérőszalag

- Nyomatékkulcs hosszabbítókkal és 8, 17, 19 mm-es dugókulcsokkal

- Torx és laposfejű csavarhúzók (T25, SL1 és SL2)

- Krimpelő

- Fémlemezlyukasztó és/vagy fogó kábelfogadó lemezhez

## 1.3 A szállítmány és a tartalom ellenőrzése

Ellenőrizze, hogy a leszállított tételek és az adattáblán szereplő adatok megfelelnek-e a visszaigazolt rendelésnek. Az adattábla a frekvenciaváltó tetején található.

![](_img/p0039-15.png){width=684px}

**Ábra 1: Példa az adattáblára**

- **1** Modellkód (a 2D-kód megmutatja a teljes modellkódot) **2** Kódszám, sorozatszám, gyártási dátum (ÉÉHH) **3** Névleges teljesítmény **4** Be- és kimeneti feszültség, frekvencia és áram **5** Házméret megjelölése **6** Megfelelőségi kód

- **7** 2D-kód – leolvasható a Datamatrix ECC 200-kompatibilis vonalkódolvasóval –, amely tartalmazza a modellkódot, a kódszámot, a sorozatszámot és a gyártási dátumot

<span id="page-40"></span>

## 1.4 EMC-kompatibilis telepítés

Az EMC-kompatibilis telepítés érdekében lapozza fel a kezelési útmutatót vagy a tervezői segédletet, és kövesse az elektromos telepítésre vonatkozó utasításokat.

- A motorkimenet, a fék-, a DC- és a vezérlőkábelek árnyékolt kábelek legyenek (a motor esetében fém védőcsőben vezetett árnyékolatlan kábel is elfogadható).

- Az árnyékolást mindkét végen csatlakoztassa a készülékházhoz. Ha az árnyékolás csatlakozási pontjain potenciálkülönbség van, akkor az árnyékolt kábellel párhuzamosan csatlakoztasson egy kis impedanciájú kiegyenlítővezetéket. Ellenkező esetben a földzárlati hurkok kialakulásának megelőzése érdekében az árnyékolás egyik végén bontsa a csatlakozást.

- A teljes rendszer interferenciaszintjének csökkentése érdekében a motor-, a fék- és a DC-kábelek minél rövidebbek legyenek.

- A hálózati táp-, a motor- és vezérlőkábelek között legyen legalább 200 mm (7,9 hüvelyk) távolság.

- EMC-lemez használatával vezesse vissza az áramokat a berendezésbe. Biztosítson jó elektromos érintkezést az EMC-lemez és a frekvenciaváltó chassis-je között a rögzítőcsavarokon keresztül.

- A ( ! ) jelölésű alkatrészek telepítése kötelező. Lásd az Illusztrációk című szakasz 4. lépését.

## 1.5 A frekvenciaváltó telepítése

### FIGYELMEZTETÉS

#### ÁRAMÜTÉS VESZÉLYE

A burkolat nélküli motor-, hálózati vagy egyenáramú csatlakozódugó vagy csatlakozó megérintése halált vagy súlyos sérülést okozhat.

l A motor-, hálózati és egyenáramú csatlakozások valamennyi csatlakozódugóját és csatlakozó védőburkolatát az IP20 mechanikai védettség biztosítása érdekében az IP20 mechanikai védettségű készülékházba kell szerelni. Ha nincsenek felszerelve dugók és kivezetősapkák, akkor a védettség IP00.

A telepítés helye lényeges. A teljes kimeneti áram akkor áll rendelkezésre, ha teljesülnek az alábbi telepítési feltételek. Ha a hőmérséklet vagy a tengerszint feletti magasság kívül esik ezeken a tartományokon, akkor tekintse meg a tervezői segédlet Leértékelés című részét.

- Környezeti levegő maximális hőmérséklete: 24 órás átlagban 45 °C (113 °F), 1 órán át 50 °C (122 °F).

- Környezeti levegő minimális hőmérséklete: -30 °C (-22 °F).

- Tengerszint feletti magasság: < 1000 m (3280 láb).

   **1.** Azonosítsa a házméret megjelölését. Lásd **<u>Ábra</u>** <u>1.</u>

   **2.** Gondoskodjon róla, hogy az üzemi környezet és az elektromos telepítés megfeleljen az alábbi szabványoknak.

      - **a.** Beltéri kondicionálatlan/2-es szennyezettségi fokozat.

      - **b.** 3. túlfeszültség-kategória.

   **3.** Tekintse meg a kapcsolási rajzot. Lásd az Illusztrációk 1. lépését.

Minden vezetéknek meg kell felelnie a keresztmetszetre és a környezeti hőmérsékletre vonatkozó helyi és nemzeti előírásoknak. Az érintkezési hibák a berendezés hibásan vagy csökkent teljesítménnyel történő működését okozhatják. Húzza meg a csatlakozókat az Illusztrációk 8. lépésében szereplő megfelelő nyomatékértékkel.

**4.** Tekintse át a biztosítókra vonatkozó specifikációkat. Lásd az Illusztrációk 2. lépését.

A frekvenciaváltó alkalmas lehet olyan áramkörön történő használatra, amely a neki megfelelő névleges feszültségnél 100 kA névleges rövidzárlati áram (SCCR) biztosítására képes. A megszakító/kombinált motorvezérlő és a hálózati főkapcsoló SCCR-értékeit illetően lapozza fel a tervezői segédletet.

**5.** Tekintse át az erősáramú kábelekre vonatkozó specifikációkat. Lásd az Illusztrációk 3. lépését.

<span id="page-41"></span>

Legalább 70 °C (158 °F) névleges értékű rézvezetéket használjon Fx02–Fx07 házméret, illetve 90 °C (194 °F) névleges értékűt Fx08 házméret esetén. Alumíniumvezeték esetén lásd a tervezői segédletet.

**6.** Telepítse a frekvenciaváltót az Illusztrációk című szakasz számozott lépései alapján. Egyes ábrák, illetve lépések csak bizonyos megjelölésű házméretekre vonatkoznak; ez megállapítható a feltüntetett megjelölésből. Az összes változatra vonatkozó ábrák és lépések esetében a házméret megjelölésének 2. karaktere „x” – például az Fx06 magában foglalja az FA06, FB06 és FK06 változatot.

   - **a.** Szerelje fel a frekvenciaváltóra a tartozékos tasakban található komponenseket (az Illusztrációk 4. lépése).

   - **b.** A frekvenciaváltót szilárd, nem éghető felületre, például betonra vagy fémre szerelje. A megfelelő hűtés érdekében legalább a minimálisan előírt távolságot hagyja szabadon a frekvenciaváltó alatt és felett (az Illusztrációk 5. lépése).

   - **c.** FK06–FK08 házméret esetén fúrjon kábelnyílásokat a kábelfogadó lemezbe, és telepítsen kábeltömszelencéket (az Illusztrációk 6. lépése).

   - **d.** Telepítse a vezérlőkábeleket (az Illusztrációk 7. lépése).

   - **e.** Telepítse a motor-, a hálózati és a földelővezetékeket (az Illusztrációk 8. lépése).

   - **f.** Vezesse a vezérlőkábeleket a frekvenciaváltó oldala felé (az Illusztrációk 9. lépése).

**7.** Szilárdan rögzítse a burkolatot a frekvenciaváltóra.

**8.** Végezze el a frekvenciaváltó és a motor kezdeti beállítását. Lásd Az iC7 sorozat ipari alkalmazási útmutatóját.

**9.** Konfigurálja a terepi buszt. Lásd Az iC7 sorozat terepi busz alkalmazási útmutatóját.

## 1.6 Funkcionális biztonság (Safe Torque Off)

A leszállított frekvenciaváltó valamennyi biztonsági bemenete feszültségmentes. A biztonsági I/O-sorkapcsok (X31 és X32) külön vezetékezése nélkül az STO funkció mindig aktív, a motor nem fog forogni. További információkkal Az iC7 sorozat funkcionális biztonsági kezelési útmutatója (136R0268) szolgál.

- Az STO funkció letiltásához helyezzen átkötővezetékeket az X31 és az X32 csatlakozókra. Lásd 7. lépés.

- Az STO funkció használatához csatlakoztasson egy biztonsági berendezést az 1-es vagy mindkét biztonsági I/O-sorkapocsra. Lásd 1. lépés. A hibák és figyelmeztetések megelőzése érdekében minden nem használt biztonsági I/O-sorkapcsot le kell tiltani átkötővezeték vagy rövidzár segítségével. A tartozékos tasakban található egy rövidzár.

### FIGYELMEZTETÉS

#### MARADÉKELFORDULÁS

Az STO funkció aszinkron-, szinkron- és állandó mágneses motoroknál egyaránt használható. A frekvenciaváltó erőátviteli félvezetőjében kétféle hiba jelentkezhet. Szinkron- vagy állandó mágnesű motoroknál maradékelfordulást okozhatnak a hibák. Ennek mértéke a szög = 360/(pólusok száma) képlettel határozható meg. A szinkron- vagy állandó mágneses motorral működő alkalmazásoknál ezt a maradékelfordulást számításba kell venni, és gondoskodni kell arról, hogy az ne jelentsen biztonsági kockázatot. Az aszinkronmotorokra mindez nem vonatkozik.

### MEGJEGYZÉS

Az első telepítés után, valamint a telepítés minden későbbi módosítását követően sikeres üzembehelyezési tesztet kell végrehajtani az STO funkcióval.

<span id="page-42"></span>

### Üzembehelyezési teszt

Az üzembehelyezési tesztnek két típusa van attól függően, hogy az STO paraméter kézi (M) vagy automatikus (A) újraindításra van-e konfigurálva. Az STO paramétert illetően az alkalmazási útmutató szolgál további információkkal.

- Ha a _7.2.1 Safe Torque Off Response paraméter_ = _Fault - reset required_ , hajtsa végre az „M” jelű lépéseket.

- Ha a _7.2.1 Safe Torque Off Response paraméter_ = _Warning - no reset required_ , hajtsa végre az „A” jelű lépéseket.

**Táblázat 1: Az STO funkció üzembehelyezési tesztje**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Teszt típusa</strong></th><th><strong>Az üzembe helyezés lépései</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>A frekvenciaváltó be van kapcsolva.</td><td></td></tr>
<tr><td>M/A</td><td>Győződjön meg róla, hogy nincsenek biztonsági hibák.</td><td></td></tr>
<tr><td>M/A</td><td>Indítsa el a motort.</td><td></td></tr>
<tr><td>M/A</td><td>A hálózati táp megszakítása nélkül távolítsa el a 24 V-os egyenfeszültséget mindkét STO beme-neti csatlakozóról a biztonsági berendezés segítségével.</td><td></td></tr>
<tr><td>M/A</td><td>Győződjön meg róla, hogy a motor szabadon fut. Ez a folyamat némi időt igényelhet.</td><td></td></tr>
<tr><td>M/A</td><td>Győződjön meg róla, hogy a kijelző- és kezelőegységen vagy az eseménynaplóban megjelenik az STO aktiválásának jelzése.</td><td></td></tr>
<tr><td>M/A</td><td>Az STO-visszacsatolás használata esetén az STO Feedback állapota alapján ellenőrizze, hogy akti-válva van-e az STO.</td><td></td></tr>
<tr><td>M/A</td><td>Kapcsolja vissza a 24 V-os egyenfeszültséget mindkét STO bemeneti csatlakozóra.</td><td></td></tr>
<tr><td>M/–</td><td>Győződjön meg róla, hogy a motor szabadonfutás állapotban marad, és a csatlakoztatott relék aktiválva maradnak.</td><td></td></tr>
<tr><td>M/–</td><td>Küldjön hibatörlés jelet terepi busz, digitális I/O vagy a kijelző- és kezelőegység segítségével.</td><td></td></tr>
<tr><td>M/A</td><td>Győződjön meg róla, hogy a motor elindul és az eredeti fordulatszám-tartományban működik.</td><td></td></tr>
</table>
</div>

## 1.7 Teljesítményveszteség és hatásfok

A teljesítményveszteség adatai – beleértve a részterhelési veszteségeket – itt találhatók: <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-43"></span>
