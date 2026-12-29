# 1 Instalacja

## 1.1 Świadomość bezpieczeństwa i instalacji

Do napędu dołączona jest instrukcja instalacji oraz podręcznik dotyczący bezpieczeństwa. Przed rozpoczęciem instalacji należy zapoznać się ze wszystkimi wytycznymi i środkami ostrożności opisanymi w niniejszym podręczniku dotyczącym bezpieczeństwa (BH319740379644). Szczegóły dotyczące cyberbezpieczeństwa zob. _Funkcje zabezpieczeń_ w _Przewodniku programowania aplikacji serii iC7_ (AB528130368657) lub w _Przewodniku programowania aplikacji serii iC7 Aqua_ (AB493837940842). Więcej dokumentacji, w tym zalecenia projektowe i przewodnik programowania aplikacji, można uzyskać, skanując kod QR na przedniej okładce.

## 1.2 Wymagane narzędzia

- Przyrząd do podnoszenia

- Taśma pomiarowa

- Klucz z przedłużkami i nasadkami 8, 13, 17, 19 mm

- Wkrętaki Torx oraz płaskie (T20, T25, SL1 i SL2)

- Zaciskarka do przewodów

- Przebijak do blachy i/lub szczypce do płyty wejściowej kabli

## 1.3 Werykacja przesyłki i jej zawartości

Należy się upewnić, że dostarczone elementy oraz informacje znajdujące się na etykiecie produktu odpowiadają informacjom zawartym w potwierdzeniu zamówienia. Etykieta produktu jest umieszczona w prawym dolnym rogu drzwi zewnętrznych, a także wewnątrz przetwornicy. Użyć czytnika kodów kreskowych kompatybilnego z Data Matrix ECC 200, aby uzyskać kod modelu, numer kodu, numer seryjny i datę produkcji z kodu 2D na etykiecie produktu.

![](_img/p0031-14.png){width=450px}

**Rysunek 1: Przykład etykiety produktu dla przetwornicy częstotliwości FA10b**

- 1 Kod modelu 2 Numer kodu, numer seryjny, data produkcji (YYWW) 3 Moc znamionowa 4 Napięcie wejściowe oraz wyjściowe, częstotliwość i natężenie

- 5 Kod zgodności 6 Kod 2D 7 Oznaczenie obudowy 8 Oznaczenie karty sterującej

<span id="page-32"></span>

## 1.4 Instalacja zgodna z wymogami kompatybilności elektromagnetycznej (EMC)

W przypadku instalacji zgodnej z wymogami kompatybilności elektromagnetycznej (EMC) należy zapoznać się z instrukcją obsługi lub zaleceniami projektowymi oraz przestrzegać instrukcji instalacji elektrycznej.

- Używać kabli ekranowanych do okablowania silnika (dopuszczalne są kable nieekranowane w metalowych kanałach kablowych) i sterowania.

- Podłączyć ekran do obudowy na obu końcach. Jeśli punkty połączeń ekranu wykazują różnicę potencjałów, podłączyć przewód wyrównawczy o niskiej impedancji równolegle do kabla ekranowanego. W przeciwnym razie należy przerwać połączenie ekranowania na jednym końcu, aby uniknąć powstawania pętli uziemienia.

- Kable silnika powinny być jak najkrótsze, aby ograniczyć poziom zakłóceń z całego systemu.

- Należy zapewnić co najmniej 200 mm (7,9 cala) odstępu między wejściem zasilania, kablami silnika oraz kablami sterującymi.

- Odprowadzić prądy z ekranu kabla silnika z powrotem do urządzenia za pomocą płyty EMC z zaciskami kablowymi lub dławikami kablowymi. Należy zapewnić dobry styk elektryczny między płytą montażową a obudową przetwornicy częstotliwości poprzez wkręty montażowe.

### UWAGA

#### LIMITY EMISJI EMC

Ta przetwornica częstotliwości może zakłócać odbiór radiowy i nie spełnia limitów emisji dla kategorii C1. Gdy filtr RFI jest odłączony, przetwornica częstotliwości spełnia limity kategorii C4, ale nie kategorii C2.

- Nie używać w środowiskach mieszkalnych.

- Prosimy skontaktować się z firmą Danfoss, aby uzyskać pomoc w uzyskaniu zgodności z C4.

## 1.5 Montaż przetwornicy

Lokalizacja instalacji jest ważna. Praca ze znamionowym prądem wyjściowym jest możliwa jedynie wówczas, gdy spełnione są poniższe warunki instalacji. W przypadku temperatur i wysokości poza tym zakresem należy zapoznać się z rozdziałem _Obniżanie wartości znamionowych_ w zaleceniach projektowych konkretnego produktu.

- Dla niskiego przeciążenia, maksymalna temperatura powietrza otoczenia: 40<sup>°</sup> C (104<sup>°</sup> F) średnio przez 24 godziny oraz 45<sup>°</sup> C (113<sup>°</sup> F) przez 1 godzinę.

- Minimalna temperatura powietrza otoczenia: -30<sup>°</sup> C (-22<sup>°</sup> F).

- Wysokość < 1000 m (3280 stóp) n.p.m.

   1. Zidentyfikować oznaczenia obudowy i karty sterującej. Patrz ilustracja 1.

   2. Upewnić się, że środowisko pracy oraz instalacja elektryczna są zgodne z następującymi normami.

      - a. Wewnątrz budynku, bez klimatyzacji/stopień zanieczyszczenia 2.

      - b. Kategoria przepięcia 3.

   3. Zapoznać się ze schematem elektrycznym na podstawie oznaczenia karty sterującej. Patrz krok 1 w rozdziale _Ilustracje_ .

Całe okablowanie musi być zgodne z międzynarodowymi oraz lokalnymi przepisami dotyczącymi przekrojów poprzecznych kabli oraz temperatury otoczenia. Luźne połączenia mogą spowodować usterkę urządzenia lub obniżenie wydajności. Dokręcić zaciski momentem obrotowym podanym w kroku 9 w rozdziale _Ilustracje_ .

4. Sprawdzić specyfikacje bezpieczników. Patrz krok 2 w rozdziale _Ilustracje_ .

Produkt może być stosowany w obwodzie o zdolności zwarciowej do 100 kA (SCCR) przy właściwym znamionowym napięciu napędu. Szczegółowe informacje podano na etykiecie produktu. Wartości znamionowe prądu zwarcia (SCCR) dla wariantów z wbudowanym wyłącznikiem lub wyłącznikiem automatycznym/kombinowanym sterownikiem silnika

<span id="page-33"></span>

znajdują się w zaleceniach projektowych. W przypadku instalacji IEC z bezpiecznikami półprzewodnikowymi należy zastosować odpowiednie zabezpieczenie obwodu odgałęzionego zgodnie z lokalnymi przepisami.

5. Sprawdzić specyfikacje przewodów silnoprądowych. Patrz krok 3 w rozdziale _Ilustracje_ .

Należy używać przewodu miedzianego o minimalnej wartości klasy temperaturowej 70°C (158°F). Przewody aluminiowe — patrz zalecenia projektowe.

6. Zainstalować przetwornicę, wykonując numerowane kroki opisane w rozdziale _Ilustracje_ . Niektóre ilustracje/kroki odnoszą się do określonych oznaczeń obudowy i są odpowiednio oznaczone.

   - a. Zdjąć lub otworzyć panel przedni/drzwi za pomocą wkrętaka T25.

   - b. Przymocować komponenty z torby z wyposażeniem dodatkowym do przetwornicy (krok 4).

   - c. Przetwornicę częstotliwości należy zamontować do lub na solidnej, niepalnej powierzchni montażowej, takiej jak beton lub metal (krok 5).

   - d. Należy zapewnić odpowiednie chłodzenie, zostawiając niezbędną wolną przestrzeń wokół przetwornicy. Montaż naścienny wymaga 225 mm (8,9 cala) wolnej przestrzeni u góry i u dołu, natomiast montaż na podłożu wymaga 225 mm (8,9 cala) wolnej przestrzeni tylko u góry.

   - e. Wykonać otwory w płycie wejściowej kabli (krok 6).

   - f. Zidentyfikować zaciski dla rozszerzeń funkcjonalnych, magistrali komunikacyjnej, zasilania i połączenia z uziemioną masą (krok 7).

Otwory DC+/DC- są przeznaczone wyłącznie do serwisu. Nie należy ich używać do podziału obciążenia.

- g. Zainstalować okablowanie silnika, zasilania i uziemienia PE (krok 8).

W przypadku obudów FB10b/FK10b należy zdjąć zacieniony panel, aby uzyskać dostęp do zacisków. Ponownie zainstalować i bezpiecznie przymocować panel do przetwornicy częstotliwości za pomocą wkrętaka T20. Dokręcić mocowania momentem 1,1 Nm (10 in-lb).

   - h. Zamontować okablowanie sterowania (krok 9).

   - i. Poprowadzić przewody sterownicze do lewej strony obudowy za pomocą zacisków okablowania.

7. Za pomocą wkrętaka T25 mocno przymocować pokrywę (pokrywy) do przetwornicy częstotliwości. Dokręcić mocowania momentem 2,3 Nm (20 in-lb).

8. Przeprowadzić wstępną konfigurację przetwornicy oraz silnika. Zapoznać się z _Przewodnikiem programowania aplikacji serii iC7 Aqua_ lub _Przewodnikiem programowania aplikacji iC7 HVACR_ .

9. Skonfigurować magistralę komunikacyjną. Zapoznać się z odpowiednią instrukcją obsługi magistrali komunikacyjnej iC7.

## 1.6 Bezpieczeństwo funkcjonalne (Safe Torque Off)

Napęd jest dostarczany z odłączonym zasilaniem wszystkich wejść bezpiecznych. Bez dodatkowego okablowania do bezpiecznych bloków zacisków we/wy (X31 i X32), funkcja STO jest zawsze aktywna oraz silnik nie obraca się. Więcej informacji można znaleźć w _instrukcji obsługi bezpieczeństwa funkcjonalnego iC7-Aqua i iC7-HVACR_ (136R0448).

- Aby wyłączyć funkcję STO, należy zainstalować przewody zwierające na zaciskach X31 oraz X32. Patrz krok 9 w rozdziale _Ilustracje_ .

- Aby użyć funkcji STO, należy podłączyć urządzenie zabezpieczające do jednego lub obu bezpiecznych bloków zacisków we/ wy. Patrz krok 1 w rozdziale _Ilustracje_ . Aby zapobiec błędnym usterkom lub ostrzeżeniom, wszystkie nieużywane bloki zacisków bezpiecznego wejścia/wyjścia należy wyłączyć za pomocą przewodów zwierających lub zworki. W torbie z wyposażeniem dodatkowym znajduje się zworka.

<span id="page-34"></span>

### OSTRZEŻENIE

#### ROTACJA SZCZĄTKOWA

Funkcja STO może być używana dla każdego typu silnika. W półprzewodniku mocy przetwornicy częstotliwości mogą wystąpić dwie usterki. Usterki te mogą powodować rotację szczątkową. Rotację można obliczyć według wzoru: kąt = 360/(liczba par biegunów).

l Upewnić się, że rotacja szczątkowa nie stanowi zagrożenia dla bezpieczeństwa. Ta sytuacja nie dotyczy silników indukcyjnych.

### UWAGA

Pomyślne przeprowadzenie próby uruchomienia funkcji STO jest wymagane po pierwszej instalacji oraz po każdej zmianie wprowadzonej w instalacji lub aplikacji obejmującej STO.

#### Próba uruchomienia

Są 2 typy testów uruchomienia, w zależności od tego, czy parametr STO jest skonfigurowany na restart ręczny (M) czy automatyczny

(A). W celu uzyskania dalszych informacji dotyczących parametru STO zachęcamy do zapoznania się z przewodnikiem programowania aplikacji.

- Jeśli _parametr 7.3.1 Safe Torque Off Response_ = _Fault - reset required_ , wykonać kroki oznaczone literą „M”.

- Jeśli _parametr 7.3.1 Safe Torque Off Response_ = _Warning - no reset required_ , wykonać kroki oznaczone literą „A”.

**Tabela 1: Próba uruchomienia funkcji STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Rodzaj próby</strong></th><th><strong>Kroki uruchomienia</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Włączyć zasilanie przetwornicy częstotliwości.</td><td></td></tr>
<tr><td>M/A</td><td>Sprawdzić, czy nie występują żadne błędy zabezpieczeń.</td><td></td></tr>
<tr><td>M/A</td><td>Uruchomić silnik.</td><td></td></tr>
<tr><td>M/A</td><td>Nie przerywając zasilania, odłączyć napięcie 24 V DC od obydwu zacisków wejściowych STO za pomocą urządzenia zabezpieczającego.</td><td></td></tr>
<tr><td>M/A</td><td>Sprawdzić, czy silnik obraca się z wybiegiem. Proces ten może potrwać pewien czas.</td><td></td></tr>
<tr><td>M/A</td><td>Sprawdzić, czy na panelu sterującym lub w logach zdarzeń wyświetlana jest informacja, że STO zostało aktywowane.</td><td></td></tr>
<tr><td>M/A</td><td>Jeśli używane jest sprzężenie zwrotne STO, należy sprawdzić, czy funkcja STO jest aktywowana, sprawdzając stan sprzężenia zwrotnego STO.</td><td></td></tr>
<tr><td>M/A</td><td>Ponownie doprowadzić zasilanie 24 V DC do obu zacisków wejściowych STO.</td><td></td></tr>
<tr><td>M/–</td><td>Sprawdzić, czy silnik pozostaje w stanie wybiegu, a wszystkie podłączone przekaźniki pozostają aktywne.</td><td></td></tr>
<tr><td>M/–</td><td>Wysłać sygnał Reset za pośrednictwem magistrali komunikacyjnej, wejścia/wyjścia cyfrowego lub panelu sterowania.</td><td></td></tr>
<tr><td>M/A</td><td>Sprawdzić, czy silnik uruchamia się i pracuje w pierwotnym zakresie prędkości.</td><td></td></tr>
</table>
</div>

## 1.7 Straty mocy i wydajność

Dane dotyczące strat mocy, w tym strat przy obciążeniu częściowym, można znaleźć na stronie <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-35"></span>
