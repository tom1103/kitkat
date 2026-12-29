# 1 Telepítés

## 1.1 Biztonsággal és telepítéssel kapcsolatos tudatosság

A frekvenciaváltóhoz telepítési útmutatót és biztonsági útmutatót mellékelünk. A frekvenciaváltó telepítésének megkezdése előtt olvassa el a biztonsági útmutatóban (BH319740379644) foglalt biztonsági iránymutatásokat és óvintézkedéseket. A kiberbiztonságot illetően lásd az _iC7 sorozatú HVACR alkalmazási útmutató_ (AB528130368657) vagy az _iC7 sorozatú Aqua alkalmazási útmutató_ (AB493837940842) _Biztonsági funkciók_ című szakaszát. További dokumentáció – beleértve a tervezői segédletet és az alkalmazási útmutatót – az elülső borítón található QR-kód leolvasásával érhető el.

## 1.2 Szükséges szerszámok

- Emelőeszköz

- Mérőszalag

- Nyomatékkulcs hosszabbítókkal és 8, 17, 19 mm-es dugókulcsokkal

- Torx és hornyos csavarhúzók (T15, T20, T25, T30, T40, T50, SL1 és SL2)

- Krimpelő

- Fémlemezlyukasztó és/vagy fogó kábelfogadó lemezhez

## 1.3 A szállítmány és a tartalom ellenőrzése

Ellenőrizze, hogy a leszállított tételek és az adattáblán szereplő adatok megfelelnek-e a visszaigazolt rendelésnek. Az adattábla a frekvenciaváltó tetején található. Az adattáblán található 2D-kódból Data Matrix ECC 200-kompatibilis vonalkódolvasó használatával kaphatja meg a modellkódot, a kódszámot, a sorozatszámot és a gyártási dátumot.

![](_img/p0044-14.png){width=558px}

![](_img/p0044-15.png){width=9px}

Ábra **1: Példa az adattáblára**

- 1 Modellkód (a 2D-kód megmutatja a teljes modellkódot) 2 Kódszám, sorozatszám, gyártási dátum (ÉÉHH) 3 Névleges teljesítmény 4 Be- és kimeneti feszültség, frekvencia és áram 5 Tanúsítványon szereplő megfelelőségi kód 6 2D-kód 7 Házméret megjelölése 8 Vezérlőkártya megjelölése

## 1.4 EMC-kompatibilis telepítés

Az EMC-kompatibilis telepítés érdekében lapozza fel a tervezői segédletet, és kövesse az elektromos telepítésre vonatkozó utasításokat.

- A kimeneti motorkábelek, a DC-, és a vezérlőkábelek árnyékolt kábelek legyenek (a motor esetében fém védőcsőben vezetett árnyékolatlan kábel is elfogadható).

<span id="page-45"></span>

- Az árnyékolást mindkét végen csatlakoztassa a készülékházhoz. Ha az árnyékolás csatlakozási pontjain potenciálkülönbség van, akkor az árnyékolt kábellel párhuzamosan csatlakoztasson egy kis impedanciájú kiegyenlítővezetéket. Ellenkező esetben a földzárlati hurkok kialakulásának megelőzése érdekében az árnyékolás egyik végén bontsa a csatlakozást.

- A teljes rendszer interferenciaszintjének csökkentése érdekében a motor- és a DC-kábelek minél rövidebbek legyenek.

- A hálózati táp-, a motor- és vezérlőkábelek között legyen legalább 200 mm (7,9 hüvelyk) távolság.

- A motorkábel árnyékolásából származó áramokat kábelrögzítő bilincsekkel vagy kábeltömszelencékkel ellátott EMC-lemez segítségével vezesse vissza az egységbe. Biztosítson jó elektromos érintkezést az EMC-lemez és a frekvenciaváltó hátlapja között a rögzítőcsavarokon keresztül.

- A ( ! ) jelölésű alkatrészek telepítése kötelező. Lásd az _Illusztrációk_ című szakasz 4. lépését.

### MEGJEGYZÉS

#### EMC-KIBOCSÁTÁSI HATÁRÉRTÉKEK

Ez a frekvenciaváltó befolyásolhatja a rádióvételt. A készülék nem felel meg a C1 kategória zavarkibocsátási határértékeinek. Az RFI-szűrő leválasztása esetén a frekvenciaváltó a C4 kategória határértékeinek megfelel, a C2 kategória határértékeinek azonban nem.

l Ne használja lakossági környezetben.

l A C4-nek való megfeleléshez kérjen segítséget a Danfosstól.

## 1.5 A frekvenciaváltó telepítése

### FIGYELMEZTETÉS

#### ÁRAMÜTÉS VESZÉLYE

A burkolat nélküli motor-, hálózati vagy DC-csatlakozódugó vagy -csatlakozó megérintése halált vagy súlyos sérülést okozhat.

- A motor-, hálózati és egyenáramú csatlakozások valamennyi csatlakozódugóját és csatlakozó védőburkolatát az IP20 mechanikai védettség biztosítása érdekében az IP20 mechanikai védettségű készülékházba kell szerelni. Ha nincsenek felszerelve dugó- és csatlakozóburkolatok, akkor a védettség IP00.

A telepítés helye lényeges. A teljes kimeneti áram akkor áll rendelkezésre, ha teljesülnek az alábbi telepítési feltételek. Ha a hőmérséklet vagy a tengerszint feletti magasság kívül esik ezeken a tartományokon, akkor tekintse meg a tervezői segédlet _Leértékelés_ című részét.

- l

- l

- l

- Környezeti levegő maximális hőmérséklete: Kis túlterhelésnél 40<sup>º</sup> C (104<sup>º</sup> F), nagy túlterhelésnél 50<sup>º</sup> C (122<sup>º</sup> F).

- Környezeti levegő minimális hőmérséklete: -30<sup>º</sup> C (-22<sup>º</sup> F).

- Tengerszint feletti magasság: < 1000 m (3280 láb).

1. Azonosítsa a házméret és a vezérlőkártya megjelölését. Lásd <u>Ábra 1.</u>

2. Gondoskodjon róla, hogy az üzemi környezet és az elektromos telepítés megfeleljen az alábbi szabványoknak:

   - a. Beltéri kondicionálatlan/2-es szennyezettségi fokozat.

   - b. 3. túlfeszültség-kategória.

3. Tekintse meg a kapcsolási rajzot a vezérlőkártya megjelölése alapján. Lásd az _Illusztrációk_ című szakasz 1. lépését.

Minden vezetéknek meg kell felelnie a keresztmetszetre és a környezeti hőmérsékletre vonatkozó helyi és nemzeti előírásoknak. Az érintkezési hibák a berendezés hibásan vagy csökkent teljesítménnyel történő működését okozhatják. Húzza meg a csatlakozókat az _Illusztrációk_ című szakasz 7. lépésében szereplő megfelelő nyomatékértékkel.

<span id="page-46"></span>

4. Tekintse át a biztosítókra vonatkozó specifikációkat. Lásd az _Illusztrációk_ című szakasz 2. lépését.

Ez a termék alkalmas lehet olyan áramkörön történő használatra, amely a neki megfelelő névleges feszültségnél 100 kA névleges rövidzárlati áram (SCCR) biztosítására képes. A részletekért lásd az adattáblát. A beépített főkapcsolóval vagy megszakítóval/kombinált motorszabályozóval ellátott változatok névleges rövidzárlati áramára vonatkozó értékeket lásd a tervezői segédletben. Félvezető-biztosítókkal ellátott IEC-telepítés esetén megfelelő mellékáramkör-védelmet kell használni a helyi előírások alapján.

5. Tekintse át az erősáramú kábelekre vonatkozó specifikációkat. Lásd az _Illusztrációk_ című szakasz 3. lépését.

Legalább 70<sup>º</sup> C (158<sup>º</sup> F) névleges értékű rézvezetéket használjon Fx02–Fx07 készülékház, illetve 90<sup>º</sup> C (194<sup>º</sup> F) névleges értékűt Fx08 készülékház esetén. Alumíniumvezeték esetén lásd a tervezői segédletet.

6. Telepítse a frekvenciaváltót az Illusztrációk című szakasz számozott lépései alapján. Egyes ábrák, illetve lépések csak bizonyos megjelölésű házméretekre vonatkoznak; ez megállapítható a feltüntetett megjelölésből. Az összes változatra vonatkozó ábrák és lépések esetében a házméret megjelölésének 2. karaktere „x” – például az Fx06 magában foglalja az FA06, FB06 és FK06 változatot.

   - a. Szerelje fel a frekvenciaváltóra a tartozékos tasakban található komponenseket. Lásd az _Illusztrációk_ című szakasz 4. lépését.

   - b. A frekvenciaváltót szilárd, nem éghető felületre, például betonra vagy fémre szerelje. Lásd az _Illusztrációk_ című szakasz 5. lépését. A megfelelő hűtés érdekében legalább a minimálisan előírt távolságot (C) hagyja szabadon a frekvenciaváltó alatt és felett.

   - c. FB06–FB08 és FK06–FK08 házméret esetén távolítsa el a kábelfogadó lemezt a frekvenciaváltó alapjáról. Készítse elő a kábelfogadó lemezt az _Illusztrációk_ című szakasz 6. lépésében láthatók szerint. Végül szerelje vissza a kábelfogadó lemezt.

Egyes kábelfogadó lemezek előre fúrt lyukakkal rendelkeznek.

      - FB06–FB08 házméret esetén az _Illusztrációk_ című szakasz 6.4. lépésében bemutatott kábelfogadó lemez körüli tömítés a tartozékos tasakban található.

   - d. Telepítse és csatlakoztassa a motor-, a hálózati és a földelőkábeleket az _Illusztrációk_ című szakasz 7. lépése alapján. FB06– FB08 házméret esetén vezesse be a lecsupaszított kábelt úgy, hogy a kábelház hozzáérjen a műanyag falhoz (A), ahogy az az _Illusztrációk_ című szakasz 7.6. lépésében látható.

   - e. Telepítse a vezérlőkábeleket. Lásd az _Illusztrációk_ című szakasz 8. lépését.

   - f. Vezesse a vezérlőkábeleket a frekvenciaváltó bal oldalához. Rögzítse a vezérlőkábeleket az _Illusztrációk_ című szakasz 9. lépésében árnyékoltan ábrázolt rögzítési pontokkal.

7. Szilárdan rögzítse a burkolatot a frekvenciaváltóra.

8. Végezze el a frekvenciaváltó és a motor kezdeti beállítását. Lásd az _iC7 sorozatú Aqua alkalmazási útmutató_ vagy az _iC7 HVACR alkalmazási útmutató_ információit.

9. Konfigurálja a terepi buszt. Lásd a megfelelő iC7 terepi busz kezelési útmutatóját.

## 1.6 Funkcionális biztonság (Safe Torque Off)

A leszállított frekvenciaváltó valamennyi biztonsági bemenete feszültségmentes. A biztonsági I/O-sorkapcsok (X31 és X32) külön vezetékezése nélkül az STO funkció mindig aktív, a motor nem fog forogni. További információkkal _Az iC7-Aqua és az iC7-HVACR funkcionális biztonsági kezelési útmutatója_ (136R0448) szolgál.

- Az STO funkció letiltásához helyezzen átkötővezetékeket az X31 és az X32 csatlakozókra. Lásd az _Illusztrációk_ című szakasz 8. lépését.

- Az STO funkció használatához csatlakoztasson egy biztonsági berendezést az 1-es vagy mindkét biztonsági I/O-sorkapocsra. Lásd az _Illusztrációk_ című szakasz 1. lépését. A hibák és figyelmeztetések megelőzése érdekében minden nem használt biztonsági I/Osorkapcsot le kell tiltani átkötővezeték vagy átkötőkapocs segítségével. A tartozékos tasakban található egy átkötőkapocs.

<span id="page-47"></span>

### FIGYELMEZTETÉS

#### FORGÁSBAN LÉVŐ MOTOR

Az STO funkció bármilyen típusú motoroknál használható. A frekvenciaváltó erőátviteli félvezetőjében kétféle hiba jelentkezhet. A hibák a motor forgásban maradását okozhatják. Ennek mértéke a szög = 360/(póluspárok száma) képlettel határozható meg.

l Győződjön meg róla, hogy a forgásban maradt motor nem jelent biztonsági kockázatot. Az aszinkronmotorokra mindez nem vonatkozik.

### MEGJEGYZÉS

Az első telepítés után, valamint a telepítés minden későbbi módosítását követően sikeres üzembehelyezési tesztet kell végrehajtani az STO funkcióval.

#### Üzembehelyezési teszt

Az üzembehelyezési tesztnek két típusa van attól függően, hogy az STO paraméter kézi (M) vagy automatikus (A) újraindításra van-e konfigurálva. Az STO paramétert illetően az alkalmazási útmutató szolgál további információkkal.

- Ha a _7.3.1 Safe Torque Off Response paraméter_ = _Fault - reset required_ , hajtsa végre az „M” jelű lépéseket.

- Ha a _7.3.1 Safe Torque Off Response paraméter_ = _Warning - no reset required_ , hajtsa végre az „A” jelű lépéseket.

Táblázat **1: Az STO funkció üzembehelyezési tesztje**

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

<span id="page-48"></span>
