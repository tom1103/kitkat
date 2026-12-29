# 1 Instalace

## 1.1 Povědomí o bezpečnosti a instalaci

K měniči je přiložena stručná instalační příručka a bezpečnostní příručka. Před zahájením instalace měniče si přečtěte všechny bezpečnostní pokyny a opatření v této bezpečnostní příručce (BH319740379644). Pro podrobnosti o kybernetické bezpečnosti viz _Bezpečnostní funkce_ v _průvodci aplikací iC7 Series HVACR_ (AB528130368657) nebo v _průvodci aplikací iC7 Series Aqua_ (AB493837940842). Další dokumentaci – včetně příručky projektanta a průvodce aplikacemi – získáte naskenováním QR kódu na předním krytu.

## 1.2 Potřebné nářadí

- Zdvihací zařízení

- Měřicí pásmo

- Klíč s nástavci a nástrčnými klíči 8, 13, 17, 19 mm

- Šroubováky Torx a ploché (T20, T25, SL1 a SL2)

- Krimpovací kleště

- Průbojník na plech a/nebo kleště pro vstupní kabelovou desku

## 1.3 Kontrola zásilky a jejího obsahu

Přesvědčte se, zda obsah balení a informace na typovém štítku odpovídají objednávce. Typový štítek je umístěn v pravém dolním rohu vnějších dvířek a také uvnitř měniče. Pomocí kompatibilní čtečky čárových kódů Data Matrix ECC 200 zjistěte kód modelu, objednací číslo, sériové číslo a datum výroby z 2D kódu na štítku výrobku.

![](_img/p0041-14.png){width=505px}

**Obrázek 1: Příklad typového štítku**

- 1 Kód modelu (2D kód zobrazuje kompletní kód modelu) 2 Objednací číslo, sériové číslo, datum výroby (RRTT)

   - 4 Vstupní a výstupní napětí, frekvence a proud

- 3 Jmenovitý výkon

![](_img/p0041-20.png){width=701px}

<span id="page-42"></span>

|5|Kód shody použitý v certifikátu|6<br>2D kód|
|---|---|---|
|7|Označení konstrukce|8<br>Označení řídicí desky|

## 1.4 Instalace vyhovující EMC

Informace o instalaci vyhovující EMC naleznete v návodu k používání nebo v příručce projektanta. Dodržujte pokyny k elektrické instalaci.

- Použijte stíněné kabely pro motor (nestíněné kabely v kovovém kabelovodu jsou přípustné) a řídicí kabely.

- Na obou koncích připojte stínění ke krytí. Pokud mají připojovací body stínění rozdíl napěťových potenciálů, připojte vyrovnávací vodič s nízkou impedancí paralelně ke stíněnému kabelu. Jinak stínění na jednom konci přerušte, abyste zamezili smyčkám zemního proudu.

- Aby byla snížena úroveň rušení z celého systému, zkraťte co nejvíce kabely motoru.

- Mezi napájecími, motorovými a řídicími kabely musí být minimální vzdálenost 200 mm (7,9").

- Proudy ze stínění motorového kabelu veďte zpět do jednotky pomocí desky EMC a kabelových svorek nebo kabelových průchodek. Zajistěte dobrý elektrický kontakt montážní desky a šasi měniče kmitočtu přes montážní šrouby.

### OZNÁMENÍ

#### LIMITY EMISÍ EMC

Tento měnič může ovlivňovat rádiový příjem a nesplňuje limity emisí pro kategorii C1. Když je RFI filtr odpojen, měnič splňuje limity kategorie C4, ale ne kategorie C2.

- Nepoužívejte v obytných prostorách.

- Potřebujete-li pomoc se shodou s C4, obraťte se na společnost Danfoss.

## 1.5 Instalace měniče

Místo instalace je důležité. Plný výstupní proud je k dispozici, když jsou splněny následující instalační podmínky. Informace o teplotách a nadmořských výškách mimo tento rozsah naleznete v části _Odlehčení_ v příručce projektanta.

- Maximální teplota okolního vzduchu pro provoz s nízkým přetížením: 40<sup>º</sup> C (104<sup>º</sup> F) průměr za 24 hodin a 45<sup>º</sup> C (113<sup>º</sup> F) za 1 h. Maximální teplota okolního vzduchu pro vysoké přetížení: 45<sup>º</sup> C (113<sup>º</sup> F)  průměr za 24 hodin a 50<sup>º</sup> C (122<sup>º</sup> F) za 1 h.

- l

- l

- Minimální teplota okolního vzduchu: -30<sup>º</sup> C (-22<sup>º</sup> F).

- Nadmořská výška < 1 000 m (3 280 ft) nad mořem.

1. Identifikujte označení konstrukce a řídicí desky. Viz **<u>Obrázek</u>** <u>1.</u>

2. Zajistěte, aby provozní prostředí a elektrická instalace splňovaly následující standardy.

   - a. Vnitřní prostory bez klimatizace/stupeň znečištění 2.

   - b. Kategorie přepětí 3.

3. Zkontrolujte schéma zapojení podle označení řídicí desky. Viz krok 1 v části _Obrázky_ .

Veškerá kabeláž musí vyhovovat platným národním a místním předpisům pro průřezy kabelů a okolní teplotu. Uvolněné spoje mohou způsobit poruchy zařízení nebo zhoršení výkonu. Dotáhněte svorky správným momentem uvedeným v kroku 8 v části _Obrázky_ .

4. Zkontrolujte specifikace pojistek. Viz krok 2 v části _Obrázky_ .

Tento výrobek je vhodný pro použití v obvodu se zkratovým proudem (SCCR) maximálně 100 kA při příslušném jmenovitém napětí měniče. Podrobnosti naleznete na typovém štítku výrobku. Jmenovitý zkratový proud pro varianty s

<span id="page-43"></span>

vestavěným vypínačem nebo jističem/kombinovaným řízením motoru naleznete v Příručce projektanta. U instalací IEC s polovodičovými pojistkami použijte vhodnou ochranu větve obvodu podle místních předpisů.

5. Zkontrolujte specifikace napájecího kabelu. Viz krok 3 v části _Obrázky_ .

Použijte měděný vodič s minimální charakteristikou 70<sup>º</sup> C (158<sup>º</sup> F). Informace pro hliníkový vodič naleznete v příručce projektanta.

6. Nainstalujte frekvenční měnič podle očíslovaných kroků v části _Obrázky_ . Některé ilustrace/kroky se týkají konkrétních označení rámu a jsou takto označeny. Pokud se obrázek nebo krok týká všech variant, je 2. znak v označení rámu nahrazen znakem x. Například Fx09 označuje varianty FA09, FB09a, FB09c, FK09a a FK09c. V případech, kdy se používají rámy s označením FK09 nebo FK10, obsahuje obrázek/krok varianty se standardní výškou (a) i s prodlouženou výškou (c).

   - a. Odstraňte nebo otevřete přední panel/dvířka pomocí šroubováku T25.

   - b. Odstraňte všechny ochranné kryty.

   - c. Připevněte součásti ze sady s příslušenstvím k měniči (obrázek, krok 4).

V tomto kroku jsou součásti sady s příslušenstvím na obrázku vyznačeny šrafovaně.

   - d. Měnič namontujte na pevný, nehořlavý montážní povrch, např. na beton nebo kov. Viz krok 5 v části _Obrázky_ . Pokud je nakonfigurován s volitelným přístupovým panelem k chladiči, zajistěte volný prostor pro přístupový panel.

      - Modely FK09a/FB09a, FK09c/FB09c a FK10a/FB10a mohou být volně stojící, pokud jsou instalovány s volitelným podstavcem.

   - e. Zajistěte dostatečné chlazení tím, že dodržíte potřebný volný prostor kolem měniče. Nástěnná montáž vyžaduje volný prostor nahoře a dole 225 mm (8,9"), zatímco instalace na podlaze vyžadují pouze volný prostor nahoře 225 mm (8,9").

   - f. Vytvořte otvory ve vstupní desce pro kabely. Viz krok 6 v části _Obrázky_ .

   - g. Vyhledejte svorky pro připojení funkčních rozšíření, komunikační sběrnice, napájení a uzemnění. Viz krok 7 v části _Obrázky_ .

   - h. Připojte kabely motoru, napájení a uzemnění PE. Viz krok 8 v části _Obrázky_ .

   - i. Nainstalujte řídicí vodiče. Viz krok 9 v části _Obrázky_ .

   - j. Pomocí kabelových svorek veďte řídicí kabely k levé straně krytí. Viz krok 10 v části _Obrázky_ .

   - k. Vyměňte panely ochrany proti dotyku.

7. Pomocí šroubováku T25 bezpečně připevněte kryt k budiči. Dotáhněte spojovací součásti momentem 2,3 Nm (20 in-lb).

8. Proveďte počáteční nastavení měniče a motoru. Viz _Průvodce aplikací řady iC7 Aqua_ nebo _Průvodce aplikací iC7 HVACR_ .

9. Nakonfigurujte komunikační sběrnici. Viz příslušná uživatelská příručka komunikační sběrnice iC7.

## 1.6 Provozní bezpečnost (Safe Torque Off)

U frekvenčního měniče jsou při dodání všechny bezpečné vstupy deaktivovány. Bez dalšího zapojení do svorkovnic bezpečných vstupů a výstupů (X31 a X32) je funkce STO vždy aktivní a motor se neotáčí. Další informace naleznete v _uživatelské příručce k provozní bezpečnosti Aqua a HVACR řady iC7_ (136R0448).

- Chcete-li funkci STO vypnout, nainstalujte na svorky X31 a X32 propojky. Viz krok 9 v části _Obrázky_ .

- Chcete-li použít funkci STO, připojte bezpečnostní zařízení k jedné nebo k oběma svorkovnicím bezpečných vstupů a výstupů. Viz krok 1 v části _Obrázky_ . Aby nedocházelo k chybným poruchám nebo varováním, nepoužité svorkovnice bezpečných vstupů a výstupů musí být deaktivovány pomocí propojek. Jedna propojka je součástí sady s příslušenstvím.

<span id="page-44"></span>

### VÝSTRAHA

#### ZBYTKOVÁ ROTACE

Funkci STO lze použít pro libovolný typ motoru. Ve výkonovém polovodiči měniče se mohou vyskytnout 2 poruchy. Zbytkové otáčení může být způsobeno poruchami. Rotaci lze vypočítat jako Úhel = 360/(počet dvojpólů).

l Zajistěte, aby toto zbytkové otáčení nepředstavovalo bezpečnostní riziko. U indukčních motorů není tato situace podstatná.

### OZNÁMENÍ

Úspěšná zkouška funkce STO je vyžadována po počáteční instalaci a po každé následné změně instalace nebo aplikace zahrnující funkci STO.

#### Test uvedení do provozu

Existují 2 typy testů uvedení do provozu podle toho, zda je parametr STO nakonfigurován na ruční restartování (M) nebo automatické restartování (A). Další informace o parametru STO naleznete v průvodci aplikací.

l Pokud _parametr 7.3.1 Safe Torque Off Response_ = _Poplach - reset vyžadován_ , proveďte kroky označené písmenem „M“.

l Pokud _parametr 7.3.1 Safe Torque Off Response_ = _Výstraha - reset není vyžadován_ , proveďte kroky označené písmenem „A“.

**Tabulka 1: Test uvedení do provozu pro funkci STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Typ testu</strong></th><th><strong>Kroky při uvedení do provozu</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Zapněte frekvenční měnič.</td><td></td></tr>
<tr><td>M/A</td><td>Ověřte, že nedošlo k žádným bezpečnostním poruchám.</td><td></td></tr>
<tr><td>M/A</td><td>Spusťte motor.</td><td></td></tr>
<tr><td>M/A</td><td>Bez přerušení síťového napájení odpojte napájecí napětí 24 V DC z obou vstupních svorek STO pomocí bezpečnostního zařízení.</td><td></td></tr>
<tr><td>M/A</td><td>Ověřte, zda motor volně doběhne. Tento proces může chvíli trvat.</td><td></td></tr>
<tr><td>M/A</td><td>Zkontrolujte, zda je na ovládacím panelu nebo v protokolu událostí zobrazena aktivace STO.</td><td></td></tr>
<tr><td>M/A</td><td>Pokud je použita zpětná vazba STO, zkontrolujte aktivaci STO kontrolou stavu zpětné vazby STO.</td><td></td></tr>
<tr><td>M/A</td><td>Znovu přiveďte napětí 24 V DC na obě vstupní svorky STO.</td><td></td></tr>
<tr><td>M/–</td><td>Zkontrolujte, zda motor zůstane ve stavu volného doběhu a všechna připojená relé zůstanou akti-vována.</td><td></td></tr>
<tr><td>M/–</td><td>Odešlete signál resetu prostřednictvím komunikační sběrnice, digitálního vstupu/výstupu nebo ovládacího panelu.</td><td></td></tr>
<tr><td>M/A</td><td>Zkontrolujte, zda se motor rozběhne a běží v původním rozsahu otáček.</td><td></td></tr>
</table>
</div>

## 1.7 Výkonové ztráty a účinnost

Údaje o výkonových ztrátách včetně ztrát při částečném zatížení naleznete na adrese <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-45"></span>
