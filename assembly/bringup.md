# Platinen prüfen: Funktionstests vor dem Einbau

Wenn die Platinen von JLCPCB kommen, wird jede Platine einzeln geprüft, auf dem Tisch,
noch nicht eingebaut. Erst danach kommen die Drähte nach Plan (`guide/steps.md`, Kapitel
Verkabelung). Ziel: Fehler finden, solange man noch an alles herankommt.

Die Tests bauen aufeinander auf: Erst kommt die Hauptplatine allein an USB, dann mit
Firmware, dann mit Akku, dann die Bass-Tastenplatine, dann über die Kontaktplatinen die
Diskant-Tastenplatine, zuletzt die Messplatten. Jeder Schritt hat **Erwartet** und
**Wenn nicht**. Was wo spezifiziert ist, steht in Klammern.

## Ausrüstung

- **Nötig:** Multimeter (Spannung, Widerstand, Durchgang), USB-C-Kabel, ein PC mit ESP-IDF
  5.5.6 (`firmware/spec.md` §6), ein Magnet wie in den Tasten (⌀3 × 1,5 N52), Kopfhörer und
  eine 3,5-mm-Buchse (die Switchcraft oder irgendeine), dünne Litze, Lötkolben.
- **Hilfreich:** ein USB-C-Messadapter (Spannung, Strom), ein Labornetzteil mit
  Strombegrenzung, ein Oszilloskop (nur für Test 9), ein USB-Seriell-Adapter 3,3 V (nur,
  falls das Flashen über USB nicht geht).

Löten auf Zeit: Für die Tests reichen Drähte, die später ersetzt werden. Die Drahtpads
(Löcher ⌀0,7) vertragen ein paarmal Ein- und Auslöten, aber nicht beliebig oft. Wo es geht,
die Litzen gleich in der Länge und Farbe nach `assembly/spec.md` (Wiring) nehmen, dann
bleiben sie drin.

Die Tests der Hauptplatine (0–8) gibt es auch grafisch, jeder Messpunkt auf der Platine markiert:
`main_pcb/bringup_view.py` schreibt `build/main_pcb/bringup.html`.

## 0. Sichtprüfung (alle Platinen)

- [ ] Hauptplatine: USB-C-Buchse sauber gelötet (Schirmbeine, keine Brücken zwischen den
      feinen Pins), die QFN-Bausteine (Lader U3, Wandler U5, DAC) ohne sichtbare Brücken,
      das ESP32-Modul plan aufliegend.
- [ ] Lade-LED D1: liegt sie richtig herum? Die markierte Seite ist C1 (rot)
      (`main_pcb/spec.md` §2, Charge light).
- [ ] Diskant-Tastenplatine: **U7 (NAU7802)** mit Pin 1 an der Markierung im Bestückungsdruck.
      Die Drehung wurde vor der Bestellung zweimal korrigiert (`common/jlc.py`); hier zuerst nachsehen.
- [ ] Hall-Sensoren (46 + 18, SOT-23) alle da, keiner verdreht (Pin 1 einheitlich).
- [ ] Kontaktplatinen ausbrechen und entgraten; die Federstifte der Stiftplatine gehen frei
      und federn zurück.

## 1. Kurzschlüsse, stromlos (alle Platinen)

Mit dem Multimeter (Widerstand) gegen GND messen, bevor irgendwo Strom drankommt.

| Platine | Messen | Erwartet |
|---|---|---|
| Hauptplatine | VBUS an Pad 1 von C4 (4,7 µF neben dem Lader; die Pins der USB-Buchse J1 sind zu fein) | nicht unter 1 kΩ |
| Hauptplatine | BATP (P15) | nicht unter 1 kΩ |
| Hauptplatine | 3,3 V (P7) | nicht unter 100 Ω (Modul und Wandler laden langsam auf) |
| Hauptplatine | 3,3 V Diskant (P2) | hochohmig: der Schalter Q3 ist aus |
| Bass-Tastenplatine | 3V3 an J1 | nicht unter 100 Ω |
| Diskant-Tastenplatine | 3V3 an J1 | nicht unter 100 Ω |
| Kontaktplatinen | jeder Stift / jedes Pad gegen sein Drahtpad | Durchgang; Nachbarn untereinander kein Durchgang |
| Padplatine | DET gegen GND | Durchgang (auf der Platine verbunden) |

**Wenn nicht:** Einen Kurzschluss zuerst unter der Lupe suchen (Brücken an QFN und
USB-C). Erst dann weiter, wenn er weg ist.

## 2. Hauptplatine allein an USB, ohne Firmware

Ohne Akku, ohne Tastenplatinen. USB allein schaltet das System ein (`main_pcb/spec.md` §3).
Am besten über einen USB-C-Messadapter oder ein strombegrenztes Netzteil.

- [ ] USB anstecken. **Erwartet:** unter 150 mA ohne Firmware.
- [ ] 3,3 V an P7 gegen GND (P8): **3,25 … 3,35 V**.
- [ ] 3,3 V Diskant an P2: **0 V** (ohne DET bleibt der Diskant stromlos).
- [ ] Lade-LED: ohne Akku **schwach grün**, kein Rot. Grün heißt USB erkannt (~PGOOD); ohne NTC liegt
      TS hoch, der Lader lädt nicht, ~CHG bleibt frei und schaltet Grün durch. Schwach ist richtig:
      1,5 mA je Farbe (`main_pcb/spec.md` §2, Charge light) [geprüft 2026-12-12 an der ersten Platine].
- [ ] Am PC meldet sich ein Espressif-Gerät „USB JTAG/serial debug unit“ (`lsusb`: 303a:1001), auch
      ohne Firmware: 3,3 V, ESP32 und USB laufen.
- [ ] **Erste Hauptplatine (Bestellung 2026-11):** EN1 des Laders hängt über R30 an 3,3 V, die beim
      Einstecken noch fehlen; der Lader startet dann mit 100 mA, VSYS bleibt bei etwa 1,6 V,
      U3 und D2 werden heiß (`TODO.md` 26b). Vorher nachrüsten: 47k von Pin 5 des Moduls
      (IO5 = EN1, rechte Reihe, von der Antenne her gezählt) nach VBUS. Danach VSYS 4,4 V.
      Auch damit lief sie an USB allein nicht zuverlässig (Neustarts, U3 heiß); mit
      angeschlossener Zelle stabil, auch ohne den 47k (wieder ausgelötet). Auf dieser
      Platine also Schritt 6 (Akku) vorziehen (`TODO.md` 26c).

**Wenn nicht:** Stimmen die 3,3 V nicht, an VSYS (Ausgang des Laders) messen: etwa 4,4 … 5 V
an USB. Ist VSYS da, aber 3,3 V nicht, liegt es am Wandler U5 oder an seinem EN (Q2, D2).

## 3. Firmware aufspielen

Das ESP32-S3 kann schon beim ersten Mal über USB geflasht werden: Den Boot-Testpad
(oben auf der Hauptplatine) beim Einstecken auf GND halten, dann meldet sich der Lader des
Chips als `/dev/ttyACM0`.

```sh
cd firmware && . ~/esp/esp-idf-v5.5.6/export.sh
idf.py build
idf.py -p /dev/ttyACM0 flash          # App und Soundfont (sound/ZiachMini.sf2)
```

- [ ] Flashen läuft durch. Danach ab- und wieder anstecken (ohne Boot-Pad).
- [ ] Es erscheint ein USB-Gerät „eziach“ mit MIDI und einer seriellen Schnittstelle.
- [ ] `idf.py -p /dev/ttyACM0 monitor`, dann `help`: die Befehle erscheinen.

**Wenn nicht:** Wenn das Flashen über USB nicht klappt, geht es über UART0: einen
USB-Seriell-Adapter (3,3 V) an die TX/RX-Testpads, Boot auf GND beim Einschalten,
`idf.py -p /dev/ttyUSB0 flash monitor` (`firmware/spec.md` §6). Die Bootmeldungen kommen
auch dann dort, wenn USB nicht hochkommt.

## 4. Konsole: Busse und DAC

- [ ] `i2c`. **Erwartet:** auf Bus 2 nur `18h DAC`, auf Bus 1 nichts (es hängt noch nichts dran).
- [ ] `status`: `boards: discant down (plug out), bass down; gauges down`; `battery` um 0 mV
      (kein Akku); `USB yes`, `offers … mA`.

**Wenn nicht:** Fehlt 18h, sind DAC, seine 1,8 V (TLV75518) oder sein Reset (IO39) zu
prüfen. Antwortet etwas Unerwartetes, steht es mit Adresse in der Liste.

## 5. Ton

Kopfhörerbuchse auf Zeit an P19–P21 (Spitze weiß, Ring rot, Hülse schwarz;
`guide/steps.md` #7). Kopfhörer zuerst leise halten.

- [ ] `play 1 0 4` (eine Basstaste, die Töne der aktuellen Balgrichtung): Ton auf beiden
      Seiten, sauber, ohne Brummen.
- [ ] Ein paar Tasten nacheinander, auch `play 0 1 6` (Diskant).
- [ ] `status` zeigt die Synth-Last.

**Wenn nicht:** Ist nur eine Seite still, Ring und Spitze vertauscht oder ein Koppelkondensator.
Ist alles still, I²S (IO9–IO12) und die DAC-Konfiguration prüfen (`dac.c`).

## 6. Akku und Laden

Vor dem Anlöten der Zelle:

- [ ] **Polarität** an der Zelle mit dem Multimeter: Plus an P15 (BATP), Minus an P12 (GND).
- [ ] **NTC:** etwa 10 kΩ zwischen den beiden NTC-Drähten bei Zimmertemperatur, kleiner beim
      Anfassen (TODO 23). Er kommt an P14 (TS) und P13 (GND).

Dann die Zelle anlöten (ohne USB):

- [ ] Ohne USB und ohne DET: System aus, 3,3 V an P7 = 0 V. Ruhestrom (Multimeter in Reihe
      zum Plus der Zelle, falls gewünscht): wenige µA.
- [ ] USB anstecken: **rote** LED (lädt). `status`: Akkuspannung plausibel (3,6 … 4,1 V).
- [ ] Mit Messadapter: Ladestrom an einem PC-Port etwa 0,5 A Eingang (500 mA Grenze); an einem
      USB-C-Netzteil mit 3 A meldet `status` `offers 3000 mA`, Eingangsgrenze 1000 mA, Laden mit
      etwa 0,9 A (`main_pcb/spec.md` §2, Charger settings).
- [ ] USB abziehen: das System geht aus (DET ist offen).
- [ ] DET (P5) mit GND (P4) verbinden: das System läuft aus dem Akku. 3,3 V Diskant an P2: jetzt
      **3,3 V**. `status`: `plug in`. Brücke wieder entfernen.
- [ ] Laden bis zum Ende (Stunden): die LED wechselt auf **grün**.

**Wenn nicht:** Lädt nichts und die LED bleibt dunkel, zuerst TS: ohne NTC liegt TS hoch und
der Lader lädt nicht. Zu kleine Eingangsgrenze an einem 3-A-Netzteil: CC1/CC2 (IO2/IO4), die
Firmware liest sie über die 5,1k.

## 7. Bass-Tastenplatine

Den JST-SH-Stecker der Bass-Platine an P7–P11 (3,3 V, GND, INT, SCL, SDA; **Achtung,
J1 hat eine andere Reihenfolge**: INT, 3V3, SDA, SCL, GND). Die Drähte gleich in
Endlänge (`guide/steps.md` #5).

- [ ] Vor dem Einschalten: 3V3 gegen GND am Stecker nicht unter 100 Ω (Kurzschluss an der Verdrahtung?).
- [ ] Einschalten (USB). Strom steigt um etwa 40 … 70 mA (18 Sensoren zu 2–4 mA).
- [ ] `i2c`: Bus 2 zeigt **10h, 11h, 12h** (Bass-ADCs) und 18h.
- [ ] `status`: `bass up`.
- [ ] `keys`: die Bass-Zeilen (`bass`) zeigen ohne Magnet ruhige Werte, alle etwa gleich
      (Sensor bei 0 mT in der Mitte seines Bereichs).
- [ ] Mit dem Magneten unter jeden Sensor halten (die Platine liegt mit den Bauteilen nach
      unten, der Magnet kommt von oben auf die Tastenposition, wie in der Taste): **genau die
      eine Zeile** dieser Taste ändert sich deutlich (einige hundert Zähler, Richtung je nach
      Pol). So alle 18 Tasten in der Reihenfolge der Reihen durchgehen und die Zuordnung
      Ort → Zeile abhaken.

**Wenn nicht:** Fehlt ein ADC, seine Adresse (ADDR-Widerstand) und seine Lötstellen prüfen. Bewegt
sich die falsche Zeile, stimmt die Zuordnung in `firmware/config` nicht zum Platinenplan
(`firmware/spec.md` §1): notieren, welche Taste welche Zeile bewegt.

## 8. Kontaktplatinen und Diskant-Tastenplatine

Die Stiftplatine an P1–P6 der Hauptplatine (INT, 3,3 V, SCL, GND, DET, SDA), die Padplatine
an J1 der Diskant-Platine (`guide/steps.md` #2 und #4). Zum Prüfen die Padplatine von Hand
auf die Federstifte drücken (oder mit einer Klammer halten), Pad auf Stift.

- [ ] Vor dem Zusammenstecken: 3V3 gegen GND an der Diskant-Platine nicht unter 100 Ω.
- [ ] Padplatine auf die Stifte drücken: Weil DET auf der Padplatine an GND liegt, geht das
      System auch ohne USB an (mit Akku), und nach 3 … 12 ms bekommt der Diskant seine 3,3 V.
- [ ] `i2c`: Bus 1 zeigt **10h … 15h** (sechs Diskant-ADCs); 2Ah erst mit Test 10.
- [ ] `status`: `discant up (plug in)`.
- [ ] Strom steigt um etwa 90 … 180 mA (46 Sensoren).
- [ ] `keys` mit dem Magneten wie in Test 7, alle 46 Diskanttasten.
- [ ] Padplatine lösen: `discant down (plug out)`, nach dem Wiederaufsetzen wieder `up`
      (die Firmware stellt die ADCs neu ein).

**Wenn nicht:** Kommt der Diskant nicht, die sechs Stifte einzeln durchmessen (Durchgang
Pad → Drahtpad der Hauptplatine bei aufgedrückter Padplatine). Bleibt P2 bei 0 V, liegt DET
nicht auf GND oder Q3 schaltet nicht.

## 9. Diskant-Spannung beim Stecken (nur mit Oszilloskop)

TODO 24, `main_pcb/spec.md` §3.

- [ ] Kanal 1 an DET (P5), Kanal 2 an P2 (3,3 V Diskant), Auslösen auf die fallende Flanke
      von DET. Padplatine aufdrücken.
- [ ] **Erwartet:** P2 beginnt 3 … 7 ms nach DET zu steigen und ist nach etwa 12 ms ganz oben;
      keine Einbrüche der 3,3 V der Hauptplatine (Kanal 2 kurz auf P7 umstecken und wiederholen).

## 10. Messplatten (NAU7802)

Die beiden Wägezellen an J2 und J3 der Diskant-Platine (E+, Mitte, E−): gelb ist die Mitte,
rot und schwarz die Enden der Brücke (`strain_gauge/spec.md` §4a, `guide/steps.md` #3).
Welches Ende E+ ist, ist egal: Das Vorzeichen stellt später `sign` ein. Vorher je Zelle messen:
rot–gelb und schwarz–gelb etwa 1 kΩ, schwarz–rot etwa 2 kΩ (an den gekauften Zellen am 21.11.2026 gemessen).

- [ ] `i2c`: Bus 1 zeigt jetzt auch **2Ah** (Messplatten).
- [ ] `status`: `gauges up`; `cells` zeigen zwei ruhige Zahlen.
- [ ] Eine Zelle mit den Fingern biegen: ihre Zahl ändert sich deutlich, die andere kaum.
      Dann die andere.
- [ ] `tare`, dann `force log on`: `F,`-Zeilen, `newtons` nahe 0, solange niemand drückt.
      `force log off`.

**Wenn nicht:** Ist 2Ah da, aber `cells` stehen still oder springen, die Brücken-Versorgung
(E+) und die Leitungen der Zelle prüfen. Fehlt 2Ah: Lage von U7 (Test 0) und seine Lötstellen.

## 11. Zusammen: Strom und Dauerlauf

- [ ] Alles dran (beide Tastenplatinen, Messplatten, Akku), über die Kontaktplatinen
      eingeschaltet: Strom aus dem Akku etwa 270 mA bei 3,3 V im Mittel (`main_pcb/spec.md` §5,
      3,3-V-Budget), also etwa 250 … 350 mA aus der Zelle.
- [ ] Zehn Minuten laufen lassen, dabei `play` und Tasten mit dem Magneten: kein Neustart
      (`history` zeigt nach einem Absturz einen Eintrag, `crash` den Rückverfolgungsweg).
- [ ] Nichts wird warm außer dem Wandler U5 und dem Lader U3 beim Laden (handwarm).

## Danach

Die Ergebnisse (Abweichungen, gemessene Werte) in die Specs und in `TODO.md` eintragen:
TODO 23 und 24 werden hier erledigt, TODO 21 (Drift) und 26 (Inbetriebnahme am
Instrument) folgen nach dem Einbau. Dann weiter mit `guide/steps.md` (Tasten, Verkabelung).
