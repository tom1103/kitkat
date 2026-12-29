# 1 Installation

## 1.1 Sicherheits- und Installationshinweise

Lesen Sie vor der Installation des Umrichters alle Sicherheitsrichtlinien und Schutzmaßnahmen in diesem Installationshandbuch. Weitere Dokumente wie die produktspezifischen Projektierungs- und Programmierhandbücher sowie das Handbuch zur funktionalen Sicherheit können durch Scannen des QR-Codes an der Frontabdeckung aufgerufen werden. Die PC-Tools und der Effizienzrechner von MyDrive® Energy können unter <u>[www.danfoss.com](https://www.danfoss.com/en/products/dds/low-voltage-drives/)</u> heruntergeladen werden.

## 1.2 Übersicht Sicherheit

Zur sicheren Installation dieses Produkts:

- Überprüfen Sie den Inhalt der Lieferung auf Richtigkeit und Vollständigkeit.

- Beschädigte Geräte niemals installieren oder in Betrieb nehmen. Wenden Sie sich bei Anzeichen von Schäden sofort an das Transportunternehmen und reichen Sie eine Reklamation ein.

- Befolgen Sie die Anweisungen in dieser Anleitung und in den spezifischen Produktanleitungen.

- Stellen Sie sicher, dass alle Personen, die an oder mit dem Produkt arbeiten, diese Anleitung und alle zusätzlichen Produktanleitungen gelesen und verstanden haben. Wenden Sie sich an Danfoss, wenn die dort angegebenen Informationen unklar sind oder Informationen fehlen.

## 1.3 Zielgruppe und erforderliche Qualikationen

Der einwandfreie und sichere Betrieb des Produktes setzt einen fachgerechten und zuverlässigen Transport voraus. Lagerung, Installation, Bedienung und Instandhaltung müssen diese Anforderungen ebenfalls erfüllen. Nur qualifiziertes Personal darf alle mit diesen Aufgaben im Zusammenhang stehenden Tätigkeiten ausführen. Qualifiziertes Personal sind per Definition angemessen geschulte Mitarbeiter, die gemäß den einschlägigen Gesetzen und Vorschriften zur Installation, Inbetriebnahme und Instandhaltung der Betriebsmittel, Systeme und Schaltungen berechtigt und mit diesen Tätigkeiten vertraut sind. Ferner muss das qualifizierte Personal mit den in dieser und anderen relevanten Anleitungen enthaltenen Anweisungen und Sicherheitsmaßnahmen vertraut sein. Nicht qualifizierte Elektriker dürfen weder Arbeiten an der elektrischen Installation noch Fehlersuche und -behebung durchführen.

Für die Reparatur ist eine spezielle Schulung erforderlich. Dieses Gerät darf nur von durch Danfoss autorisiertem, qualifiziertem Personal repariert werden.

## 1.4 Sicherheitssymbole

Folgende Symbole kommen in diesem Handbuch zum Einsatz:

### GEFAHR

Kennzeichnet eine gefährliche Situation, die, wenn sie nicht vermieden wird, zum Tod oder zu schweren Verletzungen führen wird.

**WARNUNG**

Kennzeichnet eine gefährliche Situation, die, wenn sie nicht vermieden wird, zum Tod oder zu schweren Verletzungen führen kann.

**VORSICHT**

Kennzeichnet eine gefährliche Situation, die, wenn sie nicht vermieden wird, zu geringfügigen bis mittelschweren Verletzungen führen kann.

<span id="page-11"></span>

**HINWEIS**

Zeigt Informationen als wichtig, jedoch nicht gefahrenbezogen an (zum Beispiel Meldungen hinsichtlich Sachbeschädigungen).

## 1.5 Sicherheitsmaßnahmen

**WARNUNG**

#### MANGELNDES SICHERHEITSBEWUSSTSEIN

Lesen Sie vor Beginn der Installation alle Sicherheitsrichtlinien und Schutzmaßnahmen in dieser Installationsanleitung. Weitere Dokumente, wie die produktspezifische Bedienungsanleitung, das Projektierungshandbuch, das Programmierhandbuch und die Handbücher zur funktionalen Sicherheit können durch Scannen des QR-Codes an der Frontabdeckung aufgerufen werden. Die PC-Tools und MyDrive® Energy können unter www.danfoss.com heruntergeladen werden.

Diese Installationsanleitung enthält wichtige Informationen zur Vermeidung von Verletzungen und Schäden am Gerät oder System. Die Nichtbeachtung der vorliegenden Informationen kann zum Tod, zu schweren Verletzungen oder schweren Schäden am Gerät führen.

- Stellen Sie sicher, dass Sie die in der Anwendung bestehenden Gefahren und die vorhandenen Sicherheitsmaßnahmen vollständig verstehen.

- Vor der Durchführung von Elektroarbeiten am Frequenzumrichter sind alle Stromquellen vom Frequenzumrichter zu trennen, abzusperren und zu kennzeichnen (Lockout/Tagout).

**WARNUNG**

#### HEBEN SCHWERER LASTEN

Der Frequenzumrichter kann schwer sein. Ein unsachgemäßes Anheben schwerer Gegenstände kann zum Tod, zu Verletzungen oder zu Sachschäden führen.

- Befolgen Sie die lokalen Sicherheitsvorschriften für Hebearbeiten.

- Überprüfen Sie das Gewicht des Frequenzumrichters. Das Gewicht ist auf der Außenseite der Versandkiste angegeben.

- Vergewissern Sie sich bei Verwendung von Hebezeugen, dass diese ordnungsgemäß funktionieren und das Gewicht des Frequenzumrichters sicher heben können.

- Heben Sie den Frequenzumrichter probeweise etwas an, um den richtigen Schwerpunkt zu finden. Ändern Sie den Hebepunkt, wenn der Frequenzumrichter nicht im Lot ist.

**WARNUNG**

#### GEFÄHRLICHE SPANNUNG

Frequenzumrichter führen beim Anschluss an die AC- oder DC-Versorgung eine gefährliche Spannung. Erfolgen Installation, Inbetriebnahme und Wartung nicht durch qualifiziertes Personal, kann dies zum Tod oder zu schweren Verletzungen führen.

- Installation, Inbetriebnahme und Wartung dürfen ausschließlich von qualifiziertem Personal durchgeführt werden.

<span id="page-12"></span>

**WARNUNG**

#### ENTLADEZEIT

Der Frequenzumrichter enthält DC-Zwischenkreiskondensatoren, die auch bei abgeschaltetem Frequenzumrichter geladen sein können. Auch wenn die Warn-Anzeigeleuchten nicht leuchten, kann Hochspannung vorliegen. Das Nichteinhalten der angegebenen Wartezeit nach dem Trennen der Stromversorgung vor Wartungs- oder Reparaturarbeiten kann zum Tod oder zu schweren Verletzungen führen.

- Stoppen Sie den Motor.

- Trennen Sie alle Stromquellen, einschließlich Permanentmagnetmotoren.

- Warten Sie, bis sich die Kondensatoren vollständig entladen haben. Die Entladezeit ist auf dem Frequenzumrichter angegeben.

- Überprüfen Sie die vollständige Entladung durch eine Messung der Spannungsniveaus am AC- und DCBus des Eingangs.

**WARNUNG**

#### UNERWARTETER ANLAUF

Wenn der Frequenzumrichter an das Versorgungsnetz oder die DC-Klemmen angeschlossen ist, kann der Motor jederzeit anlaufen, was zum Tod oder zu schweren Verletzungen sowie zu Geräte- oder Sachschäden führen kann.

- Stoppen Sie den Frequenzumrichter und den Motor vor jeder Konfiguration von Parametern.

- Stellen Sie sicher, dass der Frequenzumrichter nicht über einen externen Schalter, einen Feldbusbefehl, ein

- Sollwerteingangssignal von der Bedieneinheit oder nach der Quittierung eines Fehlerzustandes gestartet werden kann.

- Ist ein unerwarteter Anlauf des Motors aus Sicherheitserwägungen unerwünscht, trennen Sie den Frequenzumrichter ggf. vom Netz.

l Prüfen Sie, ob der Frequenzumrichter, der Motor und alle angetriebenen Geräte betriebsbereit sind.

**WARNUNG**

#### STROMSCHLAG- UND BRANDGEFAHR

Der Frequenzumrichter kann einen Gleichstrom im Erdleiter in einem schwebenden/ungerdeten Netz verursachen, wenn 1 Phase geerdet wird. Die Nichtverwendung eines Fehlerstromschutzschalters (RCD) vom Typ B kann zu Stromschlag oder Brand führen.

l Verwenden Sie versorgungsseitig ein Fehlerstromschutzgerät (RCD) der Typklasse B.

<span id="page-13"></span>

**WARNUNG**

#### GEFAHR EINES STROMSCHLAGS

Aufgrund der Streukapazität des abgeschirmten Motorkabels überschreiten die Ableitströme 3,5 mA. Eine fehlende oder nicht vorschriftsgemäße Erdung des Frequenzumrichters kann zum Tod oder zu schweren Verletzungen führen!

- Stellen Sie sicher, dass der Mindestquerschnitt des Erdleiters den örtlichen Sicherheitsvorschriften für Geräte mit hohem Berührungsstrom entspricht.

- Verwenden Sie einen verstärkten Erdleiter gemäß IEC 60364-5-54 Kl. 543.7 oder gemäß den örtlichen Sicherheitsvorschriften für Geräte mit einem Ableitstrom >3,5 mA.

- Gehen Sie zur verstärkten Erdung wie folgt vor:

Verwenden Sie einen Erdleiter mit einem Querschnitt von mindestens 10 mm<sup>2</sup> (8 AWG) Cu, 16 mm<sup>2</sup> (6 AWG) Al oder einen zusätzlichen Erdleiter mit demselben Querschnitt wie der ursprüngliche Erdleiter gemäß IEC 60364-5-54, mit einem Mindestquerschnitt von 2,5 mm<sup>2</sup> (14 AWG) (mechanisch geschützt) bzw. 4 mm<sup>2</sup> (12 AWG) (mechanisch ungeschützt).

Verwenden Sie einen Erdleiter, der vollständig von einem Gehäuse umschlossen oder anderweitig über die gesamte Länge gegen mechanische Beschädigungen geschützt ist.

Verwenden Sie einen Erdleiter, der Teil eines mehradrigen Leistungskabels mit einem MindestSchutzleiterquerschnitt von 2,5 mm<sup>2</sup> (14 AWG) ist, das fest angeschlossen oder über einen Industriestecker eingesteckt ist. Das mehradrige Leistungskabel muss mit einer geeigneten Zugentlastung installiert werden.

**WARNUNG**

#### GEFAHR BEI EINEM INTERNEN FEHLER

Ein interner Fehler im Frequenzumrichter kann zu schweren Verletzungen führen, wenn der Frequenzumrichter nicht ordnungsgemäß geschlossen wird.

- Stellen Sie vor dem Anlegen von Netzspannung sicher, dass alle Sicherheitsabdeckungen angebracht und ordnungsgemäß befestigt sind.

**WARNUNG**

#### THERMISTORISOLIERUNG

Gefahr von Verletzungen oder Sachschäden!

- Um die PELV-Isolieranforderungen zu erfüllen, verwenden Sie ausschließlich Thermistoren mit verstärkter oder doppelter Isolierung.

**WARNUNG**

#### BRANDGEFAHR – SONDERBEDINGUNG

Offener Typ/IP20 mit Sonderbedingung auf dem Etikett – Die Produkte bieten keinen umfassenden Schutz gegen Brandgefahren.

- Der Frequenzumrichter Offener Typ/IP20 ist für die Installation in einem zusätzlichen Gehäuse oder in einem nicht

- brandgefährdeten Bereich mit eingeschränktem Zugang bestimmt, der angemessenen Schutz gegen die Ausbreitung von Bränden bietet.

<span id="page-14"></span>

**HINWEIS**

#### GEERDETE DREIECKSCHALTUNG

Der Frequenzumrichter ist nicht für den Betrieb in einem geerdeten Dreieck-Netz ausgelegt.

**HINWEIS**

#### ÜBERMÄSSIGE WÄRME UND SACHSCHÄDEN

Ein Überstrom kann zu übermäßiger Wärme im Umrichter führen. Bei fehlendem Überstromschutz besteht die Gefahr von Feuer und Sachschäden.

- Verwenden Sie bei Anwendungen mit mehreren Motoren zusätzliche Schutzvorrichtungen wie Sicherungen, Motorüberlastoder Motorkurzschlussschutz zwischen Frequenzumrichter und Motor.

- Schutzvorrichtungen für Kurzschluss- und Überstromschutz sind zwingend erforderlich. Wenn die Sicherungen und Hauptschalter nicht Bestandteil der Lieferung ab Werk sind, müssen sie vom Installateur als Bestandteil der Installation bereitgestellt werden. Weitere Informationen finden Sie im Projektierungshandbuch.

**HINWEIS**

#### MOTORSCHÄDEN

Der Schutz vor Motorüberlastung ist standardmäßig nicht aktiv. Wird die ETR-Funktion nicht eingestellt, ist kein thermischer Motorüberlastschutz aktiviert und bei einer Motorüberhitzung kann es zu Motorschäden kommen.

- Aktivieren Sie die ETR-Funktion, um einen Motorüberlastschutz der Klasse 20 zu gewährleisten. Weitere Informationen finden Sie im Programmierhandbuch.

## 1.6 Erforderliche Werkzeuge

- Hubvorrichtung

- Maßband

- Bohrmaschine mit einer Auswahl von Bohreinsätzen

- Schraubendreher (Torx-, Kreuzschlitz- und Schlitzschraubendreher)

- Schraubenschlüssel mit Schlüsseleinsätzen (7–17 mm)

- Schlüsseleinsatzverlängerungen

- Blechstanze und/oder Zange

- Kabelcrimper

## 1.7 Überprüfen der Lieferung und ihres Inhalts

Überprüfen Sie, ob alle mitgelieferten Teile und die Angaben auf dem Typenschild mit der Bestellung übereinstimmen. Das Typenschild befindet sich an der Außenseite des Frequenzumrichters. Verwenden Sie einen ECC 200-kompatiblen Data Matrix-Barcodeleser, um Typencode, Bestellnummer, Seriennummer und Herstellungsdatum vom 2D-Code auf dem Typenschild abzulesen.

<span id="page-15"></span>

![](_img/p0015-02.png){width=521px}

![](_img/p0015-03.png){width=8px}

Abbildung **1: Beispiel für ein Typenschild**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Typencode</td><td>2</td><td>Bestellnummer (P/N) und Seriennummer (S/N)</td></tr>
<tr><td>3</td><td>Nennleistung</td><td>4</td><td>Eingangs-/Ausgangsspannung, Frequenz und Strom</td></tr>
<tr><td>5</td><td>Schutzart</td><td>6</td><td>Gehäusegröße</td></tr>
<tr><td>7</td><td>2D-Code:</td><td>8</td><td>Produktetikett mit Entladezeit</td></tr>
</table>
</div>

## 1.8 EMV-gerechte Installation

Weitere Informationen finden Sie in der Bedienungsanleitung oder im Projektierungshandbuch.

- Verwenden Sie für Motorausgangs-, Brems-, DC- und Steuerkabel abgeschirmte Kabel (ungeschirmte Kabel in Metallrohren sind ebenfalls zulässig).

- Stellen Sie sicher, dass die Motor-, Brems- und Gleichstromkabel so kurz wie möglich gehalten werden, um das Störungsniveau des Gesamtsystems zu reduzieren. Halten Sie einen Mindestabstand von 200 mm (7,9 in) zwischen Netzanschluss, Motorkabeln sowie Steuerleitungen ein.

- Verwenden Sie geeignete EMV-Anschlussklemmen, um durch die Montageschrauben einen guten elektrischen Kontakt von der Montageplatte zum Metallrahmen des Gehäuses sicherzustellen.

- Schließen Sie einen niederohmigen Ausgleichsdraht parallel zum abgeschirmten Kabel an, wenn die Anschlusspunkte des Schirmgeflechts eine Spannungspotenzialdifferenz aufweisen.

- Bei Verwendung von Relais, Steuerleitungen, Signalgeber, Feldbus oder Bremse verbinden Sie die Abschirmung an beiden Enden mit dem Gehäuse. Wenn der Erdungspfad eine hohe Impedanz hat, rauscht oder Strom führt, unterbrechen Sie die Abschirmung an einem Ende, um Masseschleifen zu vermeiden.

## 1.9 Installation des Frequenzumrichters

<span id="page-16"></span>

**WARNUNG**

#### STROMSCHLAGGEFAHR

Das Berühren eines nicht abgedeckten Motor-, Netz- oder DC-Anschlusssteckers oder -anschlusses kann zum Tod oder zu schweren Verletzungen führen.

l Alle Stecker und Klemmenschutzabdeckungen für die Motor-, Netz- und DC-Anschlüsse müssen innerhalb des IP20-Gehäuses installiert werden, um die Schutzart IP20 zu gewährleisten. Wenn Stecker und Klemmenabdeckungen nicht installiert sind, gilt die Schutzart IP00.

**Der Einbauort ist wichtig.** Informationen zur Installation eines Bedienfelds finden Sie im produktspezifischen Projektierungshandbuch.

Der volle Ausgangsstrom steht zur Verfügung, wenn die folgenden Installationsbedingungen erfüllt sind. Für Temperaturen und Höhen außerhalb dieses Bereichs lesen Sie bitte die Abschnitte zur _Leistungsreduzierung_ im Projektierungshandbuch.

- Maximale Umgebungslufttemperatur: siehe Typenschild.

- Maximale Temperatur der Umgebungsluft: 0<sup>º</sup> C (32<sup>º</sup> F).

- Höhe weniger als 1000 m (3280 ft) über Meeresspiegel.

   1. Ermitteln Sie die Gehäusegröße. Siehe <u>Abbildung 1.</u>

   2. Identifizieren Sie mithilfe des Typencodes alle Optionen, die eine zusätzliche Verdrahtung und Einrichtung erfordern. Siehe Schritt 1 im Abschnitt _Abbildungen_ .

Durch Scannen des QR-Codes auf der Abdeckung wird die Seite Dokumentationssuche geöffnet. Verwenden Sie die Optionsnummer, um nach der zugehörigen Dokumentation zu suchen. Verwenden Sie zum Beispiel „MCA 120“, um nach der Dokumentation für VLT® PROFINET MCA 120 zu suchen.

3. Stellen Sie sicher, dass die Betriebsumgebung und die elektrische Installation die folgenden Voraussetzungen erfüllen:

   - a. Innenräume nicht klimatisiert/Verschmutzungsgrad 2.

   - b. Überspannungskategorie 3.

4. Überprüfen Sie den Schaltplan. Siehe Schritt 2 im Abschnitt _Abbildungen._

In Bezug auf Querschnitte und Umgebungstemperaturen müssen alle Leitungen lokale und nationale Vorschriften erfüllen. Lockere oder lose Anschlüsse können zu Gerätefehlern oder Leistungseinbußen führen. Ziehen Sie die Klemmen mit dem in Schritt 9 im Abschnitt _Abbildungen_ angegebenen Drehmoment an.

5. Überprüfen Sie die Spezifikationen der Sicherungen und des Hauptschalters. In einigen Fällen wird eine bestimmte Gehäusegröße in Klammern angegeben. Dies soll darauf hinweisen, dass der entsprechende Wert nur für diese spezifische Gehäusegröße gilt. Siehe Schritt 3 im Abschnitt _Abbildungen_ .

Der Frequenzumrichter ist für einen Kurzschluss-Nennstrom (SCCR) von maximal 100 kA bei 480/600 V geeignet. Angaben zu den SCCR-Nennwerten des Hauptschalters und Schalters finden Sie im produktspezifischen Projektierungshandbuch.

6. Überprüfen Sie die Spezifikationen des Leistungskabels. Schritt 4 im Abschnitt _Abbildungen_ zeigt die maximalen Kabelquerschnitte.

Verwenden Sie Kupferleiter mit einer zulässigen Mindestbetriebstemperatur von 70<sup>º</sup> C (158<sup>º</sup> F). Angaben für Aluminiumdraht finden Sie im produktspezifischen Projektierungshandbuch.

7. Installieren Sie den Frequenzumrichter gemäß den nummerierten Schritten im Abschnitt _Abbildungen_ . Beachten Sie, dass sich manche Abbildungen/Schritte auf bestimmte Gehäusegrößen beziehen und entsprechend gekennzeichnet sind.

   - a. Befestigen Sie die Komponenten des Montagezubehörs am Frequenzumrichter. Siehe Schritt 5 im Abschnitt _Abbildungen_ .

<span id="page-17"></span>

Sehen Sie auf dem Produktetikett nach, um die Schutzart zu ermitteln (Gehäuse/IP20 oder Typ 1/IP21). In bestimmten Regionen können IP21-Teile werkseitig installiert sein. Diese Teile müssen jedoch vorübergehend ausgebaut werden, um anderes Zubehör und die Leistungskabel zu installieren.

   - b. Montieren Sie den Frequenzumrichter auf oder an einer stabilen, nicht brennbaren Montagefläche wie Beton oder Metall. Sorgen Sie für ausreichende Kühlung, indem Sie einen freien Mindestabstand über und unter dem Frequenzumrichter einhalten. Siehe Schritt 6 im Abschnitt _Abbildungen_ .

   - c. Stellen Sie Öffnungen in der Kabeleinführungsplatte her. Siehe Schritt 7 im Abschnitt _Abbildungen_ .

   - d. Installieren Sie die Steuerleitungen. Siehe Schritt 8 im Abschnitt _Abbildungen_ .

   - e. Montieren Sie zuerst die Erdungskabel, dann die Motorkabel und zuletzt die Netzkabel. Siehe Schritt 9 im Abschnitt _Abbildungen_ .

      - Für Typ 1/IP21-Einheiten installieren Sie die schattiert dargestellten Teile, die in Schritt 5.1 im Abschnitt _Abbildungen_ dargestellt sind.

   - f. Verlegen Sie die Steuerleitungen bei allen Frequenzumrichtern außer dem B3 auf der linken Seite. Verlegen Sie die Steuerleitungen bei B3-Umrichtern auf der rechten Seite.

8. Befestigen Sie die Abdeckung sicher am Frequenzumrichter.

9. Führen Sie die Ersteinrichtung von Freqenzumrichter und Motor durch. Schlagen Sie hierzu im produktspezifischen Programmierhandbuch nach.

Funktionale Sicherheitsoptionen erfordern eine zusätzliche Verdrahtung und Parameterkonfiguration. Weitere Informationen zur Installation der Sicherheitsoption finden Sie in der spezifischen Bedienungsanleitung zur funktionalen Sicherheit, wie z. B. in der _Bedienungsanleitung zu „Safe Torque Off“_ .

## 1.10 Notfallbetrieb

Der Frequenzumrichter kann so programmiert werden, dass er sich im Notfallbetrieb selbst „opfert“, damit die Anwendungen (z. B. eine Lüftungsanlage oder Wasserpumpen) so lange wie möglich weiterlaufen.

Stellen Sie vor der Aktivierung des Notfallbetriebs sicher, dass alle relevanten Parameter für den Motor und die Anwendung korrekt konfiguriert sind. Danfoss empfiehlt, die Anwendung von minimaler bis maximaler Drehzahl zu betreiben und dann vollständig anzuhalten, um zu überprüfen, ob sie ordnungsgemäß funktioniert, ohne Warnungen oder Alarme auf der LCP-Bedieneinheit auszulösen. Die Nichtdurchführung dieses Schritts vor einer Aktivierung des Notfallbetriebs kann den Verlust des Garantieanspruchs zur Folge haben. Weitere Anweisungen zur Konfiguration des Notfallbetriebs finden Sie in Parametergruppe 24-** Anwendungsfunktionen 2 im produktspezifischen Programmierhandbuch. Wenden Sie sich ansonsten bitte an die lokale Danfoss-Niederlassung.

## 1.11 Verlustleistungen und Wirkungsgrad

Informationen zu Leistungsverlusten, inklusive Teillastverlusten, finden Sie unter <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-18"></span>
