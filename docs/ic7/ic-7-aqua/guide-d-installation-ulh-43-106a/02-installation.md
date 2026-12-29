# 1 Installation

## 1.1 Sicherheits- und Installationshinweise

Eine Installationsanleitung und ein Sicherheitshandbuch sind im Lieferumfang des Frequenzumrichters enthalten. Lesen Sie alle Sicherheitsrichtlinien und Schutzmaßnahmen im Sicherheitshandbuch (BH319740379644), bevor Sie die Installation des Frequenzumrichters beginnen. Informationen zur Cybersicherheit finden Sie unter _Sicherheitsfunktionen_ im _HVACRApplikationshandbuch der iC7-Serie_ (AB528130368657) oder im _Aqua-Applikationshandbuch der iC7-Serie_ (AB493837940842). Weitere Dokumentationen – einschließlich eines Projektierungshandbuchs und eines Applikationshandbuchs – können Sie durch Scannen des QR-Codes auf der Vorderseite abrufen.

## 1.2 Erforderliche Werkzeuge

- Hubvorrichtung

- Maßband

- Schraubenschlüssel mit Verlängerungen und 10-mm-Steckschlüsseleinsatz

- Torx- und Schlitzschraubendreher (T25, T30, SL1 und SL2)

- Crimpwerkzeug für Kabel

- Blechstanze und/oder Zange für Kabeleinführungsplatte

## 1.3 Überprüfen der Lieferung und ihres Inhalts

Stellen Sie sicher, dass die gelieferten Teile und die Angaben auf dem Typenschild mit der Auftragsbestätigung übereinstimmen. Das Typenschild befindet sich oben auf dem Frequenzumrichter. Verwenden Sie ein ECC 200-kompatibles Data Matrix-Barcodelesegerät, um Typencode, Bestellnummer, Seriennummer und Herstellungsdatum vom 2D-Code auf dem Typenschild abzulesen.

![](_img/p0007-14.png){width=200px}

![](_img/p0007-15.png){width=522px}

![](_img/p0007-16.png){width=8px}

**Abbildung 1: Beispiel für ein FB07/FK07-Typenschild**

- 1 Typencode (2D-Code zeigt den vollständigen Typencode) 2 Bestellnummer, Seriennummer und Herstellungsdatum (JJWW)

- 3 Nennleistung 4 Ein- und Ausgangsspannung, Frequenz und Strom 5 Konformitätscode zur Angabe auf dem Zertifikat 6 2D-Code: 7 Baugröße 8 Steuerkartenbezeichnung

<span id="page-8"></span>

## 1.4 EMV-gerechte Installation

Informationen zur EMV-gerechten Installation finden Sie im Betriebs- oder Projektierungshandbuch. Halten Sie sich außerdem an die Anweisungen zur fachgerechten Elektroinstallation.

- Verwenden Sie für die Motorausgangs- und Steuerkabel abgeschirmte Kabel (ungeschirmte Kabel in Metallrohren sind ebenfalls zulässig).

- Verbinden Sie das Schirmgeflecht an beiden Enden mit den Gehäusen. Schließen Sie einen niederohmigen Ausgleichsdraht parallel zum abgeschirmten Kabel an, wenn die Anschlusspunkte des Schirmgeflechts eine Spannungspotenzialdifferenz aufweisen. Anderenfalls unterbrechen Sie die Schirmgeflechtverbindung an einem Ende, um Erdstromschleifen zu vermeiden.

- Stellen Sie sicher, dass die Motorkabel so kurz wie möglich sind, um das Störungsniveau des gesamten Systems zu reduzieren.

- Halten Sie, wenn möglich, zwischen Netzeingang, Motorkabeln und Steuerleitungen einen Mindestabstand von 200 mm (7.9 in) ein.

- Führen Sie die Ströme mithilfe eines Abschirmblechs mit Kabelschellen oder Kabelverschraubungen vom Schirmgeflecht des Motorkabels zurück zum Gerät. Durch die Montageschrauben muss stets ein guter elektrischer Kontakt vom Abschirmblech zum Frequenzumrichtergehäuse gewährleistet sein.

- Mit (!) gekennzeichnete Teile müssen installiert werden. Siehe Schritt 4 im Abschnitt _Abbildungen_ .

**HINWEIS**

#### EMV-STÖRAUSSENDUNGSGRENZEN

Dieser Frequenzumrichter kann den Funkempfang stören und entspricht nicht den Störaussendungsgrenzen der Kategorie C1. Bei abgetrenntem EMV-Filter erfüllt der Frequenzumrichter zwar die Grenzwerte der Kategorie C4, aber nicht die von Kategorie C2.

- Nicht für den Einsatz in Wohngebieten vorgesehen.

- Wenden Sie sich an Danfoss, um Unterstützung zur Einhaltung der Kategorie C4 zu erhalten.

## 1.5 Installation des Frequenzumrichters

Der Einbauort ist wichtig. Der volle Ausgangsstrom steht zur Verfügung, wenn die folgenden Installationsbedingungen erfüllt sind. Für Temperaturen und Höhen außerhalb dieses Bereichs lesen Sie bitte den Abschnitt _Leistungsreduzierung_ im Projektierungshandbuch.

- Maximale Umgebungslufttemperatur: 40<sup>º</sup> C im Mittel über 24 Stunden und 45<sup>º</sup> C während 1 Stunde.

- Maximale Temperatur der Umgebungsluft: -30<sup>º</sup> C.

- Höhe weniger als 1000 m über Meeresspiegel.

   1. Identifizieren Sie die Bezeichnungen von Baugröße und Steuerkarte. Siehe **<u>Abbildung</u>** <u>1.</u>

   2. Stellen Sie sicher, dass die Betriebsumgebung und die elektrische Installation den folgenden Normen entsprechen.

      - a. Innenräume nicht klimatisiert/Verschmutzungsgrad 2.

      - b. Überspannungskategorie 3.

   3. Überprüfen Sie den Schaltplan auf Basis der Steuerkartenbezeichnung. Siehe Schritt 1 im Abschnitt _Abbildungen_ .

In Bezug auf Querschnitte und Umgebungstemperaturen müssen alle Leitungen lokale und nationale Vorschriften erfüllen. Lockere oder lose Anschlüsse können zu Gerätefehlern oder Leistungseinbußen führen. Ziehen Sie die Klemmen mit dem in Schritt 7 im Abschnitt _Abbildungen_ angegebenen Drehmoment an.

4. Überprüfen Sie die Sicherungsspezifikationen. Siehe Schritt 2 im Abschnitt _Abbildungen_ .

Dieses Produkt ist für den Einsatz in einem Stromkreis mit einem Kurzschluss-Nennstrom (SCCR) von maximal 100 kA bei der entsprechenden Nennspannung des Frequenzumrichters geeignet. Weitere Informationen finden Sie auf dem Typenschild. Den Nennwert für den Kurzschlussstrom bei Varianten mit eingebautem Trennschalter oder

<span id="page-9"></span>

Hauptschalter/Kombinationsmotorregler finden Sie im Projektierungshandbuch. Verwenden Sie bei IEC-Installationen mit Halbleitersicherungen einen geeigneten Schutz des Abzweigkreises gemäß den örtlichen Vorschriften.

5. Überprüfen Sie die Spezifikationen des Leistungskabels. Siehe Schritt 3 im Abschnitt _Abbildungen_ .

Verwenden Sie Kupferleiter mit einer zulässigen Mindestbetriebstemperatur von 70<sup>º</sup> C. Für Aluminiumdraht siehe Projektierungshandbuch.

6. Installieren Sie den Frequenzumrichter gemäß den nummerierten Schritten im Abschnitt _Abbildungen_ .

   - a. Entfernen oder öffnen Sie die Frontplatte/Tür mit einem T30-Schraubendreher.

   - b. Befestigen Sie die Komponenten aus dem Montagezubehör am Frequenzumrichter (Schritt 4).

   - c. Montieren Sie den Frequenzumrichter auf oder an einer festen, nicht brennbaren Montagefläche, wie Beton oder Metall (Schritt 5). Stellen Sie bei Montage auf einer Metallfläche sicher, dass diese ordnungsgemäß geerdet ist.

   - d. Sorgen Sie für eine ordnungsgemäße Kühlung, indem Sie für den erforderlichen Freiraum rund um den Frequenzumrichter sorgen. Bei Wandmontage ist ein Mindestabstand von 200 mm nach oben und unten erforderlich, während bei Bodenmontage nur ein Mindestabstand von 200 mm nach oben eingehalten werden muss.

   - e. Stellen Sie die Öffnungen in der Kabeleinführungsplatte mithilfe der vorhandenen Ankörnungen her (Schritt 6).

   - f. Installieren Sie die Motor-, Netz- und Schutzerdungskabel (Schritt 7).

   - g. Installieren Sie die Steuerleitungen (Schritt 8).

   - h. Verlegen Sie die Steuerleitungen auf der linken Seite des Schaltschranks.

7. Befestigen Sie die Abdeckung mit einem T30-Schraubendreher sicher am Frequenzumrichter. Ziehen Sie die Befestigungselemente mit einem Anzugsmoment von 3,5 Nm (31 in-lb) fest.

8. Führen Sie die Ersteinrichtung von Frequenzumrichter und Motor durch. Lesen Sie das _Aqua-Applikationshandbuch zur iC7-Serie._ oder das _HVACR-Applikationshandbuch zur iC7-Serie_ .

9. Konfigurieren Sie den Feldbus. Lesen Sie die entsprechende iC7 Feldbus-Bedienungsanleitung.

## 1.6 Funktionale Sicherheit (Safe Torque Off)

Alle Sicherheitseingänge des Frequenzumrichters sind bei Auslieferung abgeschaltet. Ohne zusätzliche Verdrahtung zu den SicherheitsE/A-Klemmenblöcken (X31 und X32) ist die STO-Funktion immer aktiv und der Motor dreht sich nicht. Weitere Informationen finden Sie in der _Bedienungsanleitung zur funktionalen Sicherheit von iC7-Aqua und iC7-HVACR_ (136R0448).

- Installieren Sie zur Deaktivierung der STO-Funktion Drahtbrücken an den Klemmen X31 und X32. Siehe Schritt 8 im Abschnitt _Abbildungen_ .

- Verdrahten Sie zur Nutzung der STO-Funktion eine Sicherungseinrichtung an einem oder beiden Sicherheits-E/A-Klemmenblöcken. Siehe Schritt 1 im Abschnitt _Abbildungen_ . Zur Verhinderung unzutreffender Fehler oder Warnungen müssen alle nicht verwendeten Sicherheits-E/A-Klemmenblöcke mithilfe von Drahtbrücken oder einer Steckbrückenklemme deaktiviert werden. Eine Steckbrückenklemme ist im Montagezubehör enthalten.

**WARNUNG**

#### RESTDREHUNG

Die STO-Funktion kann für jeden Motortyp verwendet werden. Im Leistungshalbleiter des Frequenzumrichters können 2 Fehler auftreten. Die Fehler können zu einer Restdrehung führen. Der Drehwinkel kann nach der Formel „Winkel = 360/(Polzahl)“ berechnet werden.

l Stellen Sie sicher, dass diese Restdrehung kein Sicherheitsrisiko darstellt. Dies trifft nicht auf Asynchronmotoren zu.

<span id="page-10"></span>

**HINWEIS**

Nach der Erstinstallation und jeder darauf folgenden Änderung der Installation oder Applikation ist eine erfolgreiche Inbetriebnahmeprüfung der STO-Funktion erforderlich.

#### Inbetriebnahmeprüfung

Es gibt zwei Arten von Inbetriebnahmeprüfungen, je nachdem, ob der STO-Parameter für manuellen (M) oder automatischen Wiederanlauf (A) konfiguriert ist. Weitere Informationen zu den STO-Parametern finden Sie im Applikationshandbuch.

- Wenn der _Parameter 7.3.1 Safe Torque Off Response_ auf _Fehler, Reset erforderlich_ steht, führen Sie die mit einem „M“ gekennzeichneten Schritte durch.

- Wenn der _Parameter 7.3.1 Safe Torque Off Response_ auf _Warnung, kein Reset erforderlich_ steht, führen Sie die mit einem „A“ gekennzeichneten Schritte durch.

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

[Informationen zu Leistungsverlusten, inklusive Teillastverlusten, finden Sie unter https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)

<span id="page-11"></span>
