# 1 Telepítés

## 1.1 Biztonsággal és telepítéssel kapcsolatos tudatosság

A frekvenciaváltóhoz telepítési útmutatót és biztonsági útmutatót mellékelünk. A frekvenciaváltó telepítésének megkezdése előtt olvassa el a biztonsági útmutatóban (BH319740379644) foglalt biztonsági iránymutatásokat és óvintézkedéseket. A kiberbiztonságot illetően lásd az _iC7 sorozatú HVACR alkalmazási útmutató_ (AB528130368657) vagy az _iC7 sorozatú Aqua alkalmazási útmutató_ (AB493837940842) _Biztonsági funkciók_ című szakaszát. További dokumentáció – beleértve a tervezői segédletet és az alkalmazási útmutatót – az elülső borítón található QR-kód leolvasásával érhető el.

## 1.2 Szükséges szerszámok

- Emelőeszköz

- Mérőszalag

- Nyomatékkulcs hosszabbítókkal és 10 mm-es dugókulcsokkal

- Torx és hornyos csavarhúzók (T25, T30, SL1 és SL2)

- Krimpelő

- Fémlemezlyukasztó és/vagy fogó kábelfogadó lemezhez

## 1.3 A szállítmány és tartalmának ellenőrzése

Ellenőrizze, hogy a leszállított tételek és az adattáblán szereplő adatok megfelelnek-e a visszaigazolt rendelésnek. Az adattábla a frekvenciaváltó tetején található. Az adattáblán található 2D-kódból Data Matrix ECC 200-kompatibilis vonalkódolvasó használatával kaphatja meg a modellkódot, a kódszámot, a sorozatszámot és a gyártási dátumot.

![](_img/p0039-14.png){width=682px}

**Ábra 1: Példa az FB07/FK07 frekvenciaváltó adattáblájára**

- 1 Modellkód (a 2D-kód megmutatja a teljes modellkódot) 2 Kódszám, sorozatszám, gyártási dátum (ÉÉHH) 3 Névleges teljesítmény 4 Be- és kimeneti feszültség, frekvencia és áram 5 Tanúsítási hivatkozáshoz tartozó megfelelőségi kód 6 2D-kód 7 Házméret megjelölése 8 Vezérlőkártya megjelölése

<span id="page-40"></span>

## 1.4 EMC-kompatibilis telepítés

Az EMC-kompatibilis telepítés érdekében lapozza fel a kezelési útmutatót vagy a tervezői segédletet, és kövesse az elektromos telepítésre vonatkozó utasításokat.

- A kimeneti motor- és a vezérlőkábelek árnyékolt kábelek legyenek (a motor esetében fém védőcsőben vezetett árnyékolatlan kábel is elfogadható).

- Az árnyékolást mindkét végen csatlakoztassa a készülékházhoz. Ha az árnyékolás csatlakozási pontjain potenciálkülönbség van, akkor az árnyékolt kábellel párhuzamosan csatlakoztasson egy kis impedanciájú kiegyenlítővezetéket. Ellenkező esetben a földzárlati hurkok kialakulásának megelőzése érdekében az árnyékolás egyik végén bontsa a csatlakozást.

- A teljes rendszer interferenciaszintjének csökkentése érdekében a motorkábelek minél rövidebbek legyenek.

- A hálózati táp-, a motor- és vezérlőkábelek között legyen legalább 200 mm (7,9 hüvelyk) távolság.

- A motorkábel árnyékolásából származó áramokat kábelrögzítő bilincsekkel vagy kábeltömszelencékkel ellátott EMC-lemez segítségével vezesse vissza az egységbe. Biztosítson jó elektromos érintkezést az EMC-lemez és a frekvenciaváltó hátlapja között a rögzítőcsavarokon keresztül.

- A (!) jelölésű alkatrészek telepítése kötelező. Lásd az _Illusztrációk_ című szakasz 4. lépését.

### MEGJEGYZÉS

#### EMC-KIBOCSÁTÁSI HATÁRÉRTÉKEK

Ez a frekvenciaváltó befolyásolhatja a rádióvételt. A készülék nem felel meg a C1 kategória zavarkibocsátási határértékeinek. Az RFI-szűrő leválasztása esetén a frekvenciaváltó a C4 kategória határértékeinek megfelel, a C2 kategória határértékeinek azonban nem.

- Ne használja lakossági környezetben.

- A C4-nek való megfeleléshez kérjen segítséget a Danfosstól.

## 1.5 A frekvenciaváltó telepítése

A telepítés helye lényeges. A teljes kimeneti áram akkor áll rendelkezésre, ha teljesülnek az alábbi telepítési feltételek. Ha a hőmérséklet vagy a tengerszint feletti magasság kívül esik ezeken a tartományokon, akkor tekintse meg a tervezői segédlet _Leértékelés_ című részét.

- Környezeti levegő maximális hőmérséklete: 24 órás átlagban 40<sup>º</sup> C (104<sup>º</sup> F), 1 órán át 45<sup>º</sup> C (113<sup>º</sup> F).

- Környezeti levegő minimális hőmérséklete: -30<sup>º</sup> C (-22<sup>º</sup> F).

- Tengerszint feletti magasság: < 1000 m (3280 láb).

   1. Azonosítsa a házméret és a vezérlőkártya megjelölését. Lásd **<u>Ábra</u>** <u>1.</u>

   2. Győződjön meg róla, hogy az üzemi környezet és az elektromos telepítés megfelel az alábbi szabványoknak.

      - a. Beltéri kondicionálatlan/2-es szennyezettségi fokozat.

      - b. 3. túlfeszültség-kategória.

   3. Tekintse meg a kapcsolási rajzot a vezérlőkártya megjelölése alapján. Lásd az _Illusztrációk_ című szakasz 1. lépését.

Minden vezetéknek meg kell felelnie a keresztmetszetre és a környezeti hőmérsékletre vonatkozó helyi és nemzeti előírásoknak. Az érintkezési hibák a berendezés hibásan vagy csökkent teljesítménnyel történő működését okozhatják. Húzza meg a csatlakozókat az _Illusztrációk_ című szakasz 7. lépésében szereplő megfelelő nyomatékértékkel.

4. Tekintse át a biztosítókra vonatkozó specifikációkat. Lásd az _Illusztrációk_ című szakasz 2. lépését.

Ez a termék alkalmas lehet olyan áramkörön történő használatra, amely a neki megfelelő névleges feszültségnél 100 kA névleges rövidzárlati áram (SCCR) biztosítására képes. A részletekért lásd az adattáblát. A beépített főkapcsolóval vagy megszakítóval/kombinált motorszabályozóval ellátott változatok névleges rövidzárlati áramára vonatkozó értékeket

<span id="page-41"></span>

lásd a tervezői segédletben. Félvezető-biztosítókkal ellátott IEC-telepítés esetén megfelelő mellékáramkör-védelmet kell használni a helyi előírások alapján.

5. Tekintse át az erősáramú kábelekre vonatkozó specifikációkat. Lásd az _Illusztrációk_ című szakasz 3. lépését.

Legalább 70<sup>º</sup> C (158<sup>º</sup> F) névleges értékű rézvezetéket használjon. Alumíniumvezeték esetén lásd a tervezői segédletet.

6. Telepítse a frekvenciaváltót az _Illusztrációk_ című szakasz számozott lépései alapján.

   - a. Távolítsa el vagy nyissa ki az elülső panelt/ajtót T30-as csavarhúzó segítségével.

   - b. Szerelje fel a frekvenciaváltóra a tartozékos tasakban található komponenseket (4. lépés).

   - c. A frekvenciaváltót szilárd, nem éghető felületre, például betonra vagy fémre szerelje (5. lépés). Fémfelületre szerelés esetén győződjön meg róla, hogy a felület megfelelő földeléssel rendelkezik.

   - d. A megfelelő hűtés érdekében hagyja szabadon a frekvenciaváltó körül a szükséges előírt távolságot. Falra szereléshez 200 mm (7,9 hüvelyk) szabad távolság szükséges alul és felül, míg padlóra szerelés esetén csupán felül szükséges 200 mm (7,9 hüvelyk) szabad távolság.

   - e. Alakítson ki nyílásokat a kábelfogadó lemezen a meglévő lyukasztójelölések használatával (6. lépés).

   - f. Telepítse a motor-, a hálózati és a földelővezetékeket (7. lépés).

   - g. Telepítse a vezérlőkábeleket (8. lépés).

   - h. Vezesse a vezérlőkábeleket a kapcsolószekrény bal oldala mentén.

7. Rögzítse biztonságosan a burkolatot a frekvenciaváltóra T30-as csavarhúzó segítségével. Húzza meg a rögzítőelemeket 3,5 Nm (31 hüvelyk-font) nyomatékkal.

8. Végezze el a frekvenciaváltó és a motor kezdeti beállítását. Lásd az _iC7 sorozatú Aqua alkalmazási útmutató_ vagy az _iC7 HVACR alkalmazási útmutató_ információit.

9. Konfigurálja a terepi buszt. Lásd a megfelelő iC7 terepi busz kezelési útmutatóját.

## 1.6 Funkcionális biztonság (Safe Torque Off)

A leszállított frekvenciaváltó valamennyi biztonsági bemenete feszültségmentes. A biztonsági I/O-sorkapcsok (X31 és X32) külön vezetékezése nélkül az STO funkció mindig aktív, a motor nem fog forogni. További információkkal _Az iC7-Aqua és az iC7-HVACR funkcionális biztonsági kezelési útmutatója_ (136R0448) szolgál.

- Az STO funkció letiltásához helyezzen átkötővezetékeket az X31 és az X32 csatlakozókra. Lásd az _Illusztrációk_ című szakasz 8. lépését.

- Az STO funkció használatához csatlakoztasson egy biztonsági berendezést az 1-es vagy mindkét biztonsági I/O-sorkapocsra. Lásd az _Illusztrációk_ című szakasz 1. lépését. A hibák és figyelmeztetések megelőzése érdekében minden nem használt biztonsági I/Osorkapcsot le kell tiltani átkötővezeték vagy átkötőkapocs segítségével. A tartozékos tasakban található egy átkötőkapocs.

### FIGYELMEZTETÉS

#### FORGÁSBAN LÉVŐ MOTOR

Az STO funkció bármilyen típusú motoroknál használható. A frekvenciaváltó erőátviteli félvezetőjében kétféle hiba jelentkezhet. A hibák a motor forgásban maradását okozhatják. Ennek mértéke a szög = 360/(póluspárok száma) képlettel határozható meg.

- Győződjön meg róla, hogy a forgásban maradt motor nem jelent biztonsági kockázatot. Az aszinkronmotorokra mindez nem vonatkozik.

### MEGJEGYZÉS

Az első telepítés után, valamint a telepítés minden későbbi módosítását követően sikeres üzembehelyezési tesztet kell végrehajtani az STO funkcióval.

<span id="page-42"></span>

#### Üzembehelyezési teszt

Az üzembehelyezési tesztnek két típusa van attól függően, hogy az STO paraméter kézi (M) vagy automatikus (A) újraindításra van-e konfigurálva. Az STO paramétert illetően az alkalmazási útmutató szolgál további információkkal.

- Ha a _7.3.1 Safe Torque Off Response paraméter_ = _Fault - reset required_ , hajtsa végre az „M” jelű lépéseket.

- Ha a _7.3.1 Safe Torque Off Response paraméter_ = _Warning - no reset required_ , hajtsa végre az „A” jelű lépéseket.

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
<tr><td>M/A</td><td>Kapcsolja vissza a 24 V-os DC-tápegységet mindkét STO bemeneti csatlakozóra.</td><td></td></tr>
<tr><td>M/–</td><td>Győződjön meg róla, hogy a motor szabadonfutás állapotban marad, és a csatlakoztatott relék aktiválva maradnak.</td><td></td></tr>
<tr><td>M/–</td><td>Küldjön hibatörlés jelet terepi busz, digitális I/O vagy a kijelző- és kezelőegység segítségével.</td><td></td></tr>
<tr><td>M/A</td><td>Győződjön meg róla, hogy a motor elindul és az eredeti fordulatszám-tartományban működik.</td><td></td></tr>
</table>
</div>

## 1.7 Teljesítményveszteség és hatásfok

A teljesítményveszteség adatai – beleértve a részterhelési veszteségeket – itt találhatók: <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-43"></span>
