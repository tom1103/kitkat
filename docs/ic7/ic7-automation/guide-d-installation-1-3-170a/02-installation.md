# 1 Installation

## 1.1 Sicherheits- und Installationsbewusstsein

Eine Schnellinstallationsanleitung und ein Sicherheitshandbuch sind im Lieferumfang des Frequenzumrichters enthalten. Lesen Sie vor Beginn der Installation alle Sicherheitsrichtlinien und Schutzmaßnahmen im Sicherheitshandbuch (136R0243). Weitere Informationen zur Cybersicherheit finden Sie unter Sicherheitsfunktionen im Applikationshandbuch (136R0283). Das Projektierungshandbuch und das Applikationshandbuch sind unter <u>https://www.danfoss.com/service-and-support</u> zum Download verfügbar.

## 1.2 Erforderliche Werkzeuge

- Hubvorrichtung

- Maßband

- Schraubenschlüssel mit Verlängerungen sowie 8-, 17- und 19-mm-Steckschlüsseleinsätzen

- Torx- und Schlitzschraubendreher (T25, SL1 und SL2)

- Kabelcrimper

- Blechstanze und/oder Zange für Kabeleinführungsplatte

## 1.3 Überprüfung der Lieferung und des Inhalts

Stellen Sie sicher, dass die gelieferten Teile und die Angaben auf dem Typenschild mit der Auftragsbestätigung übereinstimmen. Das Typenschild befindet sich oben auf dem Frequenzumrichter.

![](_img/p0007-15.png){width=387px}

![](_img/p0007-16.png){width=415px}

![](_img/p0007-17.png){width=8px}

**Abbildung 1: Beispiel für ein Typenschild**

- **1** Typencode (2D-Code zeigt den vollständigen Typencode) **2** Bestellnummer, Seriennummer und Herstellungsdatum (JJWW)

- **3** Nennleistung **4** Ein- und Ausgangsspannung, Frequenz und Strom

- **5** Baugröße **6** Konformitätscode

- **7** 2D-Code – mit einem Datamatrix ECC 200-kompatiblen Barcode-Lesegerät abrufbar – enthält Typencode, Bestellnummer, Seriennummer und Herstellungsdatum

<span id="page-8"></span>

## 1.4 EMV-gerechte Installation

Informationen zur EMV-gerechten Installation finden Sie im Betriebs- oder Projektierungshandbuch. Halten Sie sich außerdem an die Anweisungen zur fachgerechten Elektroinstallation.

- Verwenden Sie für Motorausgangs-, Brems-, DC- und Steuerkabel abgeschirmte Kabel (ungeschirmte Kabel in Metallrohren sind ebenfalls zulässig).

- Verbinden Sie das Schirmgeflecht an beiden Enden mit den Gehäusen. Schließen Sie einen niederohmigen Ausgleichsdraht parallel zum abgeschirmten Kabel an, wenn die Anschlusspunkte des Schirmgeflechts eine Spannungspotenzialdifferenz aufweisen. Anderenfalls unterbrechen Sie die Schirmgeflechtverbindung an einem Ende, um Erdstromschleifen zu vermeiden.

- Stellen Sie sicher, dass die Motor-, Brems- und Gleichstromkabel so kurz wie möglich gehalten werden, um das Störungsniveau des Gesamtsystems zu reduzieren.

- Halten Sie, wenn möglich, zwischen Netzeingang, Motorkabeln und Steuerleitungen einen Mindestabstand von 200 mm ein.

- Führen Sie die Ströme mithilfe eines Abschirmblechs zurück zum Gerät. Durch die Montageschrauben muss stets ein guter elektrischer Kontakt vom Abschirmblech zum Frequenzumrichtergehäuse gewährleistet sein.

- Mit ( ! ) gekennzeichnete Teile müssen installiert werden. Siehe Schritt 4 im Abschnitt Abbildungen.

## 1.5 Installation des Frequenzumrichters

**WARNUNG**

#### STROMSCHLAGGEFAHR

Das Berühren eines nicht abgedeckten Motor-, Netz- oder DC-Anschlusssteckers oder -anschlusses kann zum Tod oder zu schweren Verletzungen führen.

- Alle Stecker und Klemmenschutzabdeckungen für die Motor-, Netz- und DC-Anschlüsse müssen innerhalb des IP20-Gehäuses installiert werden, um die Schutzart IP20 zu gewährleisten. Wenn Stecker und Klemmenabdeckungen nicht installiert sind, gilt die Schutzart IP00.

Der Einbauort ist wichtig. Der volle Ausgangsstrom steht zur Verfügung, wenn die folgenden Installationsbedingungen erfüllt sind. Für Temperaturen und Höhen außerhalb dieses Bereichs lesen Sie bitte den Abschnitt Leistungsreduzierung im Projektierungshandbuch.

- Maximale Umgebungslufttemperatur: 45 ºC im Mittel über 24 Stunden und 50 ºC während 1 Stunde.

- Minimale Temperatur der Umgebungsluft: -30 °C.

- Höhe weniger als 1000 m über Meeresspiegel.

   **1.** Ermitteln Sie die Baugröße. Siehe **<u>Abbildung</u>** <u>1.</u>

   **2.** Stellen Sie sicher, dass die Betriebsumgebung und die elektrische Installation den folgenden Normen entsprechen.

      - **a.** Innenräume nicht klimatisiert/Verschmutzungsgrad 2.

      - **b.** Überspannungskategorie 3.

   **3.** Überprüfen Sie den Schaltplan. Siehe Abbildung Schritt 1.

In Bezug auf Querschnitte und Umgebungstemperaturen müssen alle Leitungen lokale und nationale Vorschriften erfüllen. Lockere oder lose Anschlüsse können zu Gerätefehlern oder Leistungseinbußen führen. Ziehen Sie die Klemmen gemäß den in der Abbildung in Schritt 8 angegebenen Drehmomenten fest.

**4.** Überprüfen Sie die Sicherungsspezifikationen. Siehe Abbildung Schritt 2.

Der Frequenzumrichter kann für den Einsatz in einem Stromkreis mit einem Kurzschluss-Nennstrom (SCCR) von maximal 100 kA bei der entsprechenden Nennspannung geeignet sein. Die SCCR-Nennwerte für Hauptschalter/ Kombinationsmotorregler und Netztrennschalter finden Sie im Projektierungshandbuch.

<span id="page-9"></span>

**5.** Überprüfen Sie die Spezifikationen des Leistungskabels. Siehe Abbildung Schritt 3.

Verwenden Sie Kupferdraht mit einem Nennwert von mindestens 70 °C für die Gehäuse Fx02–Fx07 und 90 °C für Gehäuse des Typs Fx08. Für Aluminiumdraht siehe Projektierungshandbuch.

**6.** Installieren Sie den Frequenzumrichter gemäß den nummerierten Schritten im Abschitt Abbildungen. Bestimmte Abbildungen/ Schritte beziehen sich auf bestimmte Baugrößen und sind entsprechend gekennzeichnet. Wenn die Abbildung bzw. der betreffende Schritt für alle Varianten gilt, wird das 2. Zeichen in der Baugrößenbezeichnung durch ein x ersetzt – z. B. steht Fx06 für FA06, FB06 und FK06.

   - **a.** Befestigen Sie die Komponenten aus dem Montagezubehör am Frequenzumrichter (Abbildung Schritt 4).

   - **b.** Montieren Sie den Frequenzumrichter auf oder an einer stabilen, nicht brennbaren Montagefläche wie Beton oder Metall. Sorgen Sie für ausreichende Kühlung, indem Sie einen freien Mindestabstand über und unter dem Frequenzumrichter einhalten (Abbildung Schritt 5).

   - **c.** Bohren Sie bei den Baugrößen FK06–FK08 Kabelöffnungen in die Kabeleinführungsplatte und montieren Sie die Kabelverschraubungen (Abbildung Schritt 6).

   - **d.** Installieren Sie die Steuerleitungen (Abbildung Schritt 7).

   - **e.** Installieren Sie die Motor-, Netz- und Schutzerdungskabel (Abbildung Schritt 8).

   - **f.** Verlegen Sie die Steuerleitungen zur Seite des Frequenzumrichters (Abbildung Schritt 9).

**7.** Befestigen Sie die Abdeckung sicher am Frequenzumrichter.

**8.** Führen Sie die Ersteinrichtung von Freqenzumrichter und Motor durch. Lesen Sie das Industrie-Applikationshandbuch zur iC7-Serie.

**9.** Konfigurieren Sie den Feldbus. Lesen Sie die Feldbus-Anwendungsanleitung der iC7-Serie.

## 1.6 Funktionale Sicherheit (Safe Torque Off)

Alle Sicherheitseingänge des Frequenzumrichters sind bei Auslieferung abgeschaltet. Ohne zusätzliche Verdrahtung zu den SicherheitsE/A-Klemmenblöcken (X31 und X32) ist die STO-Funktion immer aktiv und der Motor dreht sich nicht. Weitere Informationen finden Sie in der Bedienungsanleitung zur funktionalen Sicherheit der iC7-Serie (136R0268).

- Installieren Sie zur Deaktivierung der STO-Funktion Drahtbrücken an den Klemmen X31 und X32. Siehe Schritt 7.

- Verdrahten Sie zur Nutzung der STO-Funktion eine Sicherungseinrichtung an einem oder beiden Sicherheits-E/A-Klemmenblöcken. Siehe Schritt 1. Zur Verhinderung unzutreffender Fehler oder Warnungen müssen alle nicht verwendeten Sicherheits-E/AKlemmenblöcke mithilfe von Drahtbrücken oder einer Steckbrückenklemme deaktiviert werden. Eine Steckbrückenklemme ist im Montagezubehör enthalten.

**WARNUNG**

#### RESTDREHUNG

Sie können die STO-Funktion für asynchrone, synchrone und Permanentmagnetmotoren verwenden. Im Leistungshalbleiter des Frequenzumrichters können zwei Fehler auftreten. Bei Verwendung synchroner oder Permanentmagnetmotoren kann dies zu einer Restdrehung führen. Die Drehung ergibt sich mit Winkel = 360/(Polzahl). Bei Anwendungen, die synchrone oder Permanentmagnetmotoren einsetzen, müssen Sie die Restdrehung berücksichtigen und sicherstellen, dass dadurch kein sicherheitskritisches Problem entsteht. Dies trifft nicht auf Asynchronmotoren zu.

**HINWEIS**

Nach der Erstinstallation und jeder darauf folgenden Änderung der Installation oder Applikation ist eine erfolgreiche Inbetriebnahmeprüfung der STO-Funktion erforderlich.

<span id="page-10"></span>

### Inbetriebnahmeprüfung

Es gibt zwei Arten von Inbetriebnahmeprüfungen, je nachdem, ob der STO-Parameter für manuellen (M) oder automatischen

Wiederanlauf (A) konfiguriert ist. Weitere Informationen zu den STO-Parametern finden Sie im Applikationshandbuch.

- Wenn der _Parameter 7.2.1 Safe Torque Off Response_ auf _Fehler, Reset erforderlich_ steht, führen Sie die mit einem „M“ gekennzeichneten Schritte durch.

- Wenn der _Parameter 7.2.1 Safe Torque Off Response_ auf _Warnung, kein Reset erforderlich_ steht, führen Sie die mit einem „A“ gekennzeichneten Inbetriebnahmeschritte aus.

**Tabelle 1: Inbetriebnahmeprüfung für STO-Funktion**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Art der Prüfung</strong></th><th><strong>Inbetriebnahmeschritte</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Den Frequenzumrichter einschalten.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass keine Sicherheitsfehler vorliegen.</td><td></td></tr>
<tr><td>M/A</td><td>Starten Sie den Motor.</td><td></td></tr>
<tr><td>M/A</td><td>Trennen Sie über die Sicherungseinrichtung die 24 V DC-Spannungsversorgung von beiden STO-Eingangsklemmen, ohne die Netzversorgung zu unterbrechen.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass der Motor in den Freilauf geht. Dieser Vorgang kann einige Zeit in An-spruch nehmen.</td><td></td></tr>
<tr><td>M/A</td><td>Überprüfen Sie, ob an der Bedieneinheit oder im Ereignisprotokoll „STO aktiviert“ angezeigt wird.</td><td></td></tr>
<tr><td>M/A</td><td>Überprüfen Sie bei Verwendung des STO-Istwertes, ob STO aktiviert ist, indem Sie den Status des STO-Istwerts überprüfen.</td><td></td></tr>
<tr><td>M/A</td><td>Legen Sie die 24 V DC-Versorgungsspannung wieder an beide STO-Eingangsklemmen an.</td><td></td></tr>
<tr><td>M/–</td><td>Stellen Sie sicher, dass der Motor im Freilauf und angeschlossene Relais aktiviert bleiben.</td><td></td></tr>
<tr><td>M/–</td><td>Senden Sie ein Reset-Signal über Feldbus, Digital-E/A oder die Bedieneinheit.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass der Motor anläuft und innerhalb des ursprünglichen Drehzahlbereichs läuft.</td><td></td></tr>
</table>
</div>

## 1.7 Verlustleistungen und Wirkungsgrad

Informationen zu Leistungsverlusten, inklusive Teillastverlusten, finden Sie unter <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-11"></span>
