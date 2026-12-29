# 1 Installation

## 1.1 Sicherheits- und Installationshinweise

Eine Installationsanleitung und ein Sicherheitshandbuch sind im Lieferumfang des Frequenzumrichters enthalten. Lesen Sie alle Sicherheitsrichtlinien und Schutzmaßnahmen im Sicherheitshandbuch (BH319740379644), bevor Sie die Installation des Frequenzumrichters beginnen. Informationen zur Cybersicherheit finden Sie unter _Sicherheitsfunktionen_ im _HVACRApplikationshandbuch der iC7-Serie_ (AB528130368657) oder im _Aqua-Applikationshandbuch der iC7-Serie_ (AB493837940842). Weitere Dokumentationen – einschließlich eines Projektierungshandbuchs und eines Applikationshandbuchs – können Sie durch Scannen des QR-Codes auf der Vorderseite abrufen.

## 1.2 Erforderliche Werkzeuge

- Hebevorrichtung

- Maßband

- Schraubenschlüssel mit Verlängerungen sowie 8-, 13-, 17- und 19-mm-Steckschlüsseleinsätzen

- Torx- und Schlitzschraubendreher (T20, T25, SL1 und SL2)

- Kabel Crimpzange

- Blechstanze und/oder Zange für Kabeleinführungsplatte

## 1.3 Überprüfung der Lieferung und ihres Inhalts

Stellen Sie sicher, dass die gelieferten Teile und die Angaben auf dem Typenschild mit der Auftragsbestätigung übereinstimmen. Das Typenschild befindet sich an der unteren rechten Ecke der Außentür und auch im Inneren des Frequenzumrichters. Verwenden Sie einen ECC 200-kompatiblen Data Matrix-Barcodeleser, um Typencode, Bestellnummer, Seriennummer und Herstellungsdatum vom 2D-Code auf dem Typenschild abzulesen.

![](_img/p0007-14.png){width=682px}

**Abbildung 1: Beispiel eines Typenschilds für den Frequenzumrichter FA10b**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Typencode</td><td>2</td><td>Bestellnummer, Seriennummer und Herstellungsdatum (JJWW)</td></tr>
<tr><td>3</td><td>Nennleistung</td><td>4</td><td>Ein- und Ausgangsspannung, Frequenz und Strom</td></tr>
<tr><td>5</td><td>Konformitätscode</td><td>6</td><td>2D-Code:</td></tr>
<tr><td>7</td><td>Baugröße</td><td>8</td><td>Steuerkartenbezeichnung</td></tr>
</table>
</div>

<span id="page-8"></span>

## 1.4 EMV-gerechte Installation

Informationen zur EMV-gerechten Installation finden Sie im Betriebs- oder Projektierungshandbuch. Halten Sie sich außerdem an die Anweisungen zur fachgerechten Elektroinstallation.

- Verwenden Sie für die Motor- und Steuerkabel abgeschirmte Kabel (ungeschirmte Kabel in Metallrohren sind ebenfalls zulässig).

- Verbinden Sie das Schirmgeflecht an beiden Enden mit den Gehäusen. Schließen Sie einen niederohmigen Ausgleichsdraht parallel zum abgeschirmten Kabel an, wenn die Anschlusspunkte des Schirmgeflechts eine Spannungspotenzialdifferenz aufweisen. Anderenfalls unterbrechen Sie die Schirmgeflechtverbindung an einem Ende, um Erdstromschleifen zu vermeiden.

- Stellen Sie sicher, dass die Motorkabel so kurz wie möglich sind, um das Störungsniveau des gesamten Systems zu reduzieren.

- Halten Sie einen Mindestabstand von 200 mm zwischen Netzanschluss, Motorkabeln sowie Steuerleitungen ein.

- Führen Sie die Ströme vom Schirmgeflecht des Motorkabels über ein EMV-Abschirmblech mit Kabelschellen oder Kabelverschraubungen zur Einheit zurück. Durch die Montageschrauben muss stets ein guter elektrischer Kontakt von der Montageplatte zum Frequenzumrichtergehäuse gewährleistet sein.

**HINWEIS**

#### EMV-STÖRAUSSENDUNGSGRENZEN

Dieser Frequenzumrichter kann den Funkempfang stören und entspricht nicht den Störaussendungsgrenzen gemäß Kategorie C1. Bei Abtrennung des EMV-Filters erfüllt der Frequenzumrichter die Grenzwerte nach Kategorie C4, aber nicht die von Kategorie C2.

- Deshalb ist er nicht für den Einsatz in Wohngebieten vorgesehen.

- Wenden Sie sich an Danfoss, um Unterstützung zur Einhaltung der Kategorie C4 zu erhalten.

## 1.5 Installation des Frequenzumrichters

Der Einbauort ist wichtig. Der volle Ausgangsstrom steht zur Verfügung, wenn die folgenden Installationsbedingungen erfüllt sind. Für Temperaturen und Höhen außerhalb dieses Bereichs lesen Sie bitte den Abschnitt _Leistungsreduzierung_ im Projektierungshandbuch.

- Maximale Umgebungslufttemperatur bei geringer Überlast: 40 ºC im Mittel über 24 Stunden und 45 ºC während 1 Stunde.

- Minimale Umgebungslufttemperatur: -30<sup>º</sup> C.

- Höhe weniger als 1000 m über Meeresspiegel.

   1. Identifizieren Sie die Bezeichnungen der Baugröße und der Steuerkarte, siehe Abbildung 1.

   2. Stellen Sie sicher, dass die Betriebsumgebung und die elektrische Installation den folgenden Normen entsprechen.

      - a. Innenräume nicht klimatisiert/Verschmutzungsgrad 2.

      - b. Überspannungskategorie 3.

   3. Überprüfen Sie den Schaltplan auf Basis der Steuerkartenbezeichnung. Siehe Schritt 1 im Abschnitt _Abbildungen_ .

In Bezug auf Querschnitte und Umgebungstemperaturen müssen alle Leitungen lokale und nationale Vorschriften erfüllen. Lockere oder lose Anschlüsse können zu Gerätefehlern oder Leistungseinbußen führen. Ziehen Sie die Klemmen mit dem in Schritt 9 im Abschnitt _Abbildungen_ angegebenen Drehmoment an.

4. Überprüfen Sie die Sicherungsspezifikationen. Siehe Schritt 2 im Abschnitt _Abbildungen._

Dieses Produkt ist für den Einsatz in einem Stromkreis mit einem Kurzschluss-Nennstrom (SCCR) von maximal 100 kA bei der entsprechenden Nennspannung des Frequenzumrichters geeignet. Weitere Informationen finden Sie auf dem Typenschild. Den Nennwert für den Kurzschlussstrom bei Varianten mit eingebautem Trennschalter oder Hauptschalter/Kombinationsmotorregler finden Sie im Projektierungshandbuch. Verwenden Sie bei IEC-Installationen mit Halbleitersicherungen einen geeigneten Schutz des Abzweigkreises gemäß den örtlichen Vorschriften.

<span id="page-9"></span>

5. Überprüfen Sie die Spezifikationen des Leistungskabels. Siehe Schritt 3 im Abschnitt _Abbildungen_ .

Verwenden Sie Kupferleiter mit einer zulässigen Mindestbetriebstemperatur von 70 ºC. Für Aluminiumdraht siehe Projektierungshandbuch.

6. Installieren Sie den Frequenzumrichter gemäß den nummerierten Schritten im Abschnitt _Abbildungen_ . Bestimmte Abbildungen/Schritte beziehen sich auf bestimmte Baugrößen und sind entsprechend gekennzeichnet.

   - a. Entfernen oder öffnen Sie die Frontplatte/Tür mit einem T25-Schraubendreher.

   - b. Befestigen Sie die Komponenten aus dem Montagezubehör am Frequenzumrichter (Schritt 4).

   - c. Montieren Sie den Frequenzumrichter auf oder an einer festen, nicht brennbaren Montagefläche, wie Beton oder Metall (Schritt 5).

   - d. Sorgen Sie für eine ordnungsgemäße Kühlung, indem Sie für den erforderlichen Freiraum rund um den Frequenzumrichter sorgen. Bei Wandmontage ist ein Mindestabstand von 225 mm nach oben und unten erforderlich, während bei Bodenmontage nur ein Mindestabstand von 225 mm nach oben eingehalten werden muss.

   - e. Stellen Sie die Öffnungen in der Kabeleinführungsplatte her (Schritt 6).

   - f. Identifizieren Sie die Anschlüsse für Funktionserweiterungen, Feldbus, sowie für die Stromversorgungs- und Erdverbindungen. (Schritt 7).

Die DC+/DC- Öffnungen sind nur für Servicezwecke vorgesehen. Verwenden Sie diese nicht zur Zwischenkreiskopplung.

- g. Installieren Sie die Motor-, Netz- und Schutzerdungskabel (Schritt 8).

Entfernen Sie bei den FB10b/FK10b-Gehäusen die schattiert abgebildete Abdeckplatte, um Zugang zu den Klemmen zu erhalten. Bringen Sie die Abdeckplatte wieder an und befestigen Sie sie sicher mit einem T20-Schraubendreher. Ziehen Sie die Befestigungselemente auf ein Drehmoment von 1,1 Nm (10 in-lb) an.

   - h. Installieren Sie die Steuerleitungen (Schritt 9).

   - i. Verlegen Sie die Steuerkabel mithilfe der Kabelklemmen zur linken Seite des Gehäuses.

7. Befestigen Sie die Abdeckung(en) mit einem T25-Schraubendreher sicher am Frequenzumrichter. Ziehen Sie die Befestigungselemente auf ein Drehmoment von 2,3 Nm (20 in-lb) an.

8. Führen Sie die Ersteinrichtung von Frequenzumrichter und Motor durch. Lesen Sie das _Aqua-Applikationshandbuch der iC7-Serie_ beziehungsweise das _HVACR-Applikationshandbuch der iC7-Serie_ .

9. Konfigurieren Sie den Feldbus. Lesen Sie die entsprechende Feldbus-Bedienungsanleitung zur iC7-Serie.

## 1.6 Funktionale Sicherheit (Safe Torque Off)

Alle Sicherheitseingänge des Frequenzumrichters sind bei Auslieferung abgeschaltet. Ohne zusätzliche Verdrahtung zu den SicherheitsE/A-Klemmenblöcken (X31 und X32) ist die STO-Funktion immer aktiv und der Motor dreht sich nicht. Weitere Informationen finden Sie in der _Bedienungsanleitung zur funktionalen Sicherheit von iC7-Aqua ud iC7-HVACR_ (136R0448).

- Installieren Sie zur Deaktivierung der STO-Funktion Drahtbrücken an den Klemmen X31 und X32. Siehe Schritt 9 im Abschnitt _Abbildungen_ .

- Verdrahten Sie zur Nutzung der STO-Funktion eine Sicherungseinrichtung an einem oder beiden Sicherheits-E/A-Klemmenblöcken. Siehe Schritt 1 im Abschnitt _Abbildungen_ . Zur Verhinderung unzutreffender Fehler oder Warnungen müssen alle nicht verwendeten Sicherheits-E/A-Klemmenblöcke mithilfe von Drahtbrücken oder einer Steckbrückenklemme deaktiviert werden. Eine Steckbrückenklemme ist im Montagezubehör enthalten.

<span id="page-10"></span>

**WARNUNG**

#### RESTDREHUNG

Die STO-Funktion kann für jeden Motortyp verwendet werden. Im Leistungshalbleiter des Frequenzumrichters können 2 Fehler auftreten. Die Fehler können zu einer Restdrehung führen. Der Drehwinkel kann nach der Formel „Winkel = 360/(Polzahl)“ berechnet werden.

l Stellen Sie sicher, dass diese Restdrehung kein Sicherheitsrisiko darstellt. Dies trifft nicht auf Asynchronmotoren zu.

**HINWEIS**

Nach der Erstinstallation und jeder darauf folgenden Änderung der Installation oder Applikation ist eine erfolgreiche Inbetriebnahmeprüfung der STO-Funktion erforderlich.

#### Inbetriebnahmeprüfung

Es gibt zwei Arten von Inbetriebnahmeprüfungen, je nachdem, ob der STO-Parameter für manuellen (M) oder automatischen

Wiederanlauf (A) konfiguriert ist. Weitere Informationen zu den STO-Parametern finden Sie im Applikationshandbuch.

- Wenn der _Parameter 7.3.1 Safe Torque Off Response_ auf _Fehler, Reset erforderlich_ steht, führen Sie die mit einem „M“ gekennzeichneten Schritte durch.

- Wenn der _Parameter 7.3.1 Safe Torque Off Response_ auf _Warnung, kein Reset erforderlich_ steht, führen Sie die mit einem „A“ gekennzeichneten Schritte aus.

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
