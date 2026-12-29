# 1 Telepítés

## 1.1 Biztonsággal és telepítéssel kapcsolatos tudatosság

A frekvenciaváltóhoz rövid telepítési útmutatót és biztonsági útmutatót mellékelünk. A telepítés megkezdése előtt olvassa el a biztonsági útmutatóban (136R0243) foglalt biztonsági irányelveket és óvintézkedéseket. A kiberbiztonságot illetően lásd az alkalmazási útmutató (136R0283) _Biztonsági funkciók_ című szakaszát. A tervezői segédlet és az alkalmazási útmutató letölthető a <u>[https://](https://www.danfoss.com/service-and-support) [www.danfoss.com/service-and-support](https://www.danfoss.com/service-and-support) címről.

## 1.2 Szükséges szerszámok

- Emelőeszköz

- Mérőszalag

- Nyomatékkulcs hosszabbítókkal és 8, 17, 19 mm-es dugókulcsokkal

- Torx és laposfejű csavarhúzók (T25, SL1 és SL2)

- Krimpelő

- Fémlemezlyukasztó és/vagy fogó kábelfogadó lemezhez

## 1.3 A szállítmány és tartalmának ellenőrzése

Ellenőrizze, hogy a leszállított tételek és az adattáblán szereplő adatok megfelelnek-e a visszaigazolt rendelésnek. Az adattábla megtalálható a külső ajtó jobb alsó sarkában és a frekvenciaváltó belsejében is.

![](_img/p0040-14.png){width=683px}

Ábra **1: Példa az adattáblára**

![](_img/p0040-16.png){width=698px}

<span id="page-41"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>5</td><td>Gyártási dátum (ÉÉHH)</td><td>6</td><td>2D-kód – leolvasható a Datamatrix ECC 200-kompatibilis vonalkódolvasóval –, amely tartalmazza a modellkódot, a kódszámot, a sorozatszámot és a gyártási dátumot</td></tr>
<tr><td>7</td><td>Házméret megjelölése</td><td>8</td><td>Megfelelőségi kód</td></tr>
</table>
</div>

## 1.4 EMC-kompatibilis telepítés

Az EMC-kompatibilis telepítés érdekében lapozza fel a kezelési útmutatót vagy a tervezői segédletet, és kövesse az elektromos telepítésre vonatkozó utasításokat.

- A motor- és a vezérlőkábelek árnyékolt kábelek legyenek (a motor esetében fém védőcsőben vezetett árnyékolatlan kábel is elfogadható).

- Az árnyékolást mindkét végen csatlakoztassa a készülékházhoz. Ha az árnyékolás csatlakozási pontjain potenciálkülönbség van, akkor az árnyékolt kábellel párhuzamosan csatlakoztasson egy kis impedanciájú kiegyenlítővezetéket. Ellenkező esetben a földzárlati hurkok kialakulásának megelőzése érdekében az árnyékolás egyik végén bontsa a csatlakozást.

- A teljes rendszer interferenciaszintjének csökkentése érdekében a motorkábelek minél rövidebbek legyenek.

- A hálózati táp-, a motor- és vezérlőkábelek között legyen legalább 200 mm (7,9 hüvelyk) távolság.

- Fém szerelőlap használatával vezesse vissza az áramokat a berendezésbe. Biztosítson jó elektromos érintkezést a szerelőlap és a készülékház között a rögzítőcsavarokon keresztül.

## 1.5 A frekvenciaváltó telepítése

### FIGYELMEZTETÉS

#### ÁRAMÜTÉS VESZÉLYE

A burkolat nélküli motor-, hálózati vagy egyenáramú csatlakozódugó vagy csatlakozó megérintése halált vagy súlyos sérülést okozhat.

- A motor-, hálózati és egyenáramú csatlakozások valamennyi csatlakozódugóját és csatlakozó védőburkolatát az IP20 mechanikai védettség biztosítása érdekében az IP20 mechanikai védettségű készülékházba kell szerelni. Ha nincsenek felszerelve dugók és kivezetősapkák, akkor a védettség IP00.

A telepítés helye lényeges. A teljes kimeneti áram akkor áll rendelkezésre, ha teljesülnek az alábbi telepítési feltételek. Ha a hőmérséklet vagy a tengerszint feletti magasság kívül esik ezeken a tartományokon, akkor tekintse meg a tervezői segédlet _Leértékelés_ című részét.

- A környezeti levegő maximális hőmérséklete nagy túlterhelésen történő működés esetén: 24 órás átlagban 45 °C (113 °F), 1 órán át 50 °C (122 °F). A környezeti levegő maximális hőmérséklete nagy túlterhelés esetén: 24 órás átlagban 40 °C (104 °F), 1 órán át 45 °C (113 °F).

- Környezeti levegő minimális hőmérséklete: -30 °C (-22 °F).

- Tengerszint feletti magasság: < 1000 m (3280 láb).

   1. Azonosítsa a házméret megjelölését. Lásd Ábra <u>1.</u>

   2. Gondoskodjon róla, hogy az üzemi környezet és az elektromos telepítés megfeleljen az alábbi szabványoknak.

      - a. Beltéri kondicionálatlan/2-es szennyezettségi fokozat.

      - b. 3. túlfeszültség-kategória.

   3. Tekintse meg a kapcsolási rajzot. Lásd az Illusztrációk 1. lépését.

Minden vezetéknek meg kell felelnie a keresztmetszetre és a környezeti hőmérsékletre vonatkozó helyi és nemzeti előírásoknak. Az érintkezési hibák a berendezés hibásan vagy csökkent teljesítménnyel történő működését okozhatják. Húzza meg a csatlakozókat az Illusztrációk 8. lépésében szereplő megfelelő nyomatékértékkel.

<span id="page-42"></span>

4. Tekintse át a biztosítókra vonatkozó specifikációkat. Lásd az Illusztrációk 2. lépését.

   - A frekvenciaváltó alkalmas lehet olyan áramkörön történő használatra, amely a neki megfelelő névleges feszültségnél 100 kA névleges rövidzárlati áram (SCCR) biztosítására képes. A főkapcsoló SCCR-névleges értékeit illetően lásd a tervezői segédletet.

5. Tekintse át az erősáramú kábelekre vonatkozó specifikációkat. Lásd az Illusztrációk 3. lépését.

Legalább 70 °C (158 °F) védettségű rézvezetéket használjon. Alumíniumvezeték esetén lásd a tervezői segédletet.

6. Telepítse a frekvenciaváltót az _Illusztrációk_ című szakasz számozott lépései alapján. Egyes ábrák, illetve lépések csak bizonyos megjelölésű házméretekre vonatkoznak; ez megállapítható a feltüntetett megjelölésből. Az összes változatra vonatkozó ábrák és lépések esetében a házméret megjelölésének 2. karaktere „x”. Például az Fx09 magában foglalja az FA09, FB09a, FB09c, FK09a és FK09c. változatot. FK09 vagy FK10 házméret használata esetén az ábra/lépés a normál magasságú (a) és a bővített magasságú (c) változatokre egyaránt vonatkozik.

   - a. Szerelje fel a frekvenciaváltóra a tartozékos tasakban található komponenseket (az Illusztrációk 4. lépése).

   - b. A frekvenciaváltót szilárd, nem éghető felületre, például betonra vagy fémre szerelje (az Illusztrációk 5. lépése). Ha a konfiguráció tartalmaz hűtőborda-tisztító nyílás opciót, akkor biztosítson a számára megfelelő szabad helyet.

Opcionális lábazatkészlettel telepítve az FK09a/FB09a, FK09c/FB09c és FK10a/FB10a szabadon állhat.

   - c. A megfelelő hűtés érdekében hagyja szabadon a frekvenciaváltó körül a szükséges előírt távolságot. Falra szereléshez 225 mm (8,9 hüvelyk) szabad távolság szükséges alul és felül, míg padlóra telepítés esetén csupán felül szükséges 225 mm (8,9 hüvelyk) szabad távolság.

   - d. Alakítson ki nyílásokat a kábelfogadó lemezen (az Illusztrációk 6. lépése).

   - e. Azonosítsa a funkcionális bővítő opciók, a terepi busz, a táp és a földelés csatlakozóit (az Illusztrációk 7. lépése).

   - f. Telepítse a vezérlőkábeleket (az Illusztrációk 8. lépése).

   - g. Telepítse a motor-, a hálózati és a földelővezetékeket (az Illusztrációk 9. lépése).

   - h. Vezesse el a vezérlőkábeleket a megfelelő útvonalon (az Illusztrációk 10. lépése).

7. Szilárdan rögzítse a burkolatot a frekvenciaváltóra.

8. Végezze el a frekvenciaváltó és a motor kezdeti beállítását. Lásd _Az iC7 sorozat ipari alkalmazási útmutatóját_ .

9. Konfigurálja a terepi buszt. Lásd _Az iC7 sorozat terepi busz alkalmazási útmutatóját_ .

## 1.6 Funkcionális biztonság (Safe Torque Off)

A leszállított frekvenciaváltó valamennyi biztonsági bemenete feszültségmentes. A biztonsági I/O-sorkapcsok (X31 és X32) külön vezetékezése nélkül az STO funkció mindig aktív, a motor nem fog forogni. További információkkal _Az iC7 sorozat funkcionális biztonsági kezelési útmutatója_ (136R0268) szolgál.

- Az STO funkció letiltásához helyezzen átkötővezetékeket az X31 és az X32 csatlakozókra. Lásd 7. lépés.

- Az STO funkció használatához csatlakoztasson egy biztonsági berendezést az 1-es vagy mindkét biztonsági I/O-sorkapocsra. Lásd 1. lépés. A hibák és figyelmeztetések megelőzése érdekében minden nem használt biztonsági I/O-sorkapcsot le kell tiltani átkötővezeték vagy rövidzár segítségével. A tartozékos tasakban található egy rövidzár.

<span id="page-43"></span>

### FIGYELMEZTETÉS

#### MARADÉKELFORDULÁS

Az STO funkció aszinkron-, szinkron- és állandó mágneses motoroknál egyaránt használható. A frekvenciaváltó erőátviteli félvezetőjében kétféle hiba jelentkezhet. Szinkron- vagy állandó mágnesű motoroknál maradékelfordulást okozhatnak a hibák. Ennek mértéke a szög = 360/(pólusok száma) képlettel határozható meg. A szinkron- vagy állandó mágneses motorral működő alkalmazásoknál ezt a maradékelfordulást számításba kell venni, és gondoskodni kell arról, hogy az ne jelentsen biztonsági kockázatot. Az aszinkronmotorokra mindez nem vonatkozik.

### MEGJEGYZÉS

Az első telepítés után, valamint a telepítés minden későbbi módosítását követően sikeres üzembehelyezési tesztet kell végrehajtani az STO funkcióval.

#### Üzembehelyezési teszt

Az üzembehelyezési tesztnek két típusa van attól függően, hogy az STO paraméter kézi (M) vagy automatikus (A) újraindításra van-e konfigurálva. Az STO paramétert illetően az alkalmazási útmutató szolgál további információkkal.

- Ha a _7.2.1 Safe Torque Off Response paraméter_ = _Fault - reset required_ , hajtsa végre az „M” jelű lépéseket.

- Ha a _7.2.1 Safe Torque Off Response paraméter_ = _Warning - no reset required_ , hajtsa végre az „A” jelű lépéseket.

##### Táblázat 1: Az STO funkció üzembehelyezési tesztje

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Teszt típusa</strong></th><th><strong>Az üzembe helyezés lépései</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>A frekvenciaváltó be van kapcsolva.</td><td></td></tr>
<tr><td>M/A</td><td>Győződjön meg róla, hogy nincsenek biztonsági hibák.</td><td></td></tr>
<tr><td>M/A</td><td>Indítsa el a motort.</td><td></td></tr>
<tr><td>M/A</td><td>A hálózati táp megszakítása nélkül távolítsa el a 24 V-os egyenfeszültséget mindkét STO bemeneti csatlakozóról a biztonsági berendezés segítségével.</td><td></td></tr>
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

<span id="page-44"></span>
