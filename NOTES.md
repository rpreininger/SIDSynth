# SID-Synth — Projektnotizen

**Stand: 03.12.2026** — Branch `sid-guition` (gepusht, nicht gemergt). Das Repo heißt auf
GitHub seit 01.12. **SIDSynth** (vorher EZ-AG-hexmono), der Ordner hier noch wie früher.
**Neues Gerät:** der Synth zieht auf ein **Guition JC4827W543** (4,3″-Display) um, weil das
Display der alten Box zu klein war — und dasselbe Gerät ersetzt auf der Bühne das
**iPixel-Bluetooth-Panel** als vierte Flaschen-Taschen-Tafel. Der Tab5 bleibt allein
die Bühnen-Zuspielung (midi-ft-bridge). Siehe Abschnitt „Guition-Gerät“.

Sitzung 03.12. in Kürze:
- **Brummen weg** (G9 erledigt): Auf dem DAC-Modul (GY-PCM5102) fehlte ein Jumper. Mit
  gesetztem Jumper ist der Ton sauber. Welcher es war, ist noch nicht notiert (in Frage
  kommen SCK → GND vorn sowie FLT/DEMP/XSMT/FMT hinten, siehe
  [docs/guition-verdrahtung.md](docs/guition-verdrahtung.md)).
- **Editor kam am Handy nicht** („WLAN läuft, Seite nicht gefunden“) → behoben, G4
  beantwortet: ja, es stört. Solange `strato_accesspoint` fehlt, hat der Arduino-Kern
  nach jedem `NO_AP_FOUND` sofort wieder alle Kanäle abgesucht, und das eigene WLAN
  sprang mit (gemessen: Kanal 12 statt 6). Jetzt sucht `web::poll()` selbst: alle 10 s,
  und nur einmal je Minute, solange ein Handy im WLAN „SID-Synth“ ist (Falle 21).
  Danach am iPhone: verbunden nach 17 s, Editor geladen, WebSocket offen, Speichern und
  Laden gingen.
- `wifi` an der Konsole zeigt jetzt auch Kanal, verbundene Geräte, wie oft der Editor
  geladen wurde, offene WebSockets und den Stand der Anmeldung im fremden Netz.
- **Editor: neue Karte „Alle Presets“ ganz oben** mit „Sichern (herunterladen)“ und
  „Hochladen“. Vorher stand beides unten in „Einstellungen“, das Sichern nur als Link,
  und war nicht zu finden. Die Datei heißt jetzt `sid-presets-JJJJ-MM-TT.json`.
  **Sichern und Hochladen über WLAN am iPhone bestätigt** (Punkt 0 der alten Liste erledigt).
- iPhone: Safari legt Downloads in „Dateien“ ab, unter iCloud Drive → Downloads (bzw.
  „Auf meinem iPhone → Downloads“ ohne iCloud Drive); einstellbar unter Einstellungen →
  Apps → Safari → Downloads.
- Fotos eingecheckt: [docs/fotos/](docs/fotos/) (Verkabelung vom 02.12., Steckerseite der
  Adapterplatine).
- Firmware-Paket zum Weitergeben ohne PlatformIO: `Firmware/tools/package_firmware.py`,
  siehe „Befehle“.

Sitzung 02.12. in Kürze:
- **MIDI geht** (Rückmeldung vom Löter Eric). Was an der Adapterplatine repariert wurde,
  ist nicht notiert. Damit ist G3 bis auf die Belegung der TRS-Buchse erledigt.
- **Neu: Störungen im Audio.** Wie sie klingen (Brummen, Sirren, Knistern?), ist noch
  offen. Das Gerät hing nicht am Firmen-PC (kein COM15), gemessen wurde nichts.
  Verdacht und Testplan: G9.
- Fotos der aktuellen Verkabelung: `docs/fotos/signal-2026-12-02-*.jpeg` (Übersicht,
  Guition, Lötseite der Adapterplatine; eingecheckt am 03.12.). Die Unterseite mit dem
  DAC-Modul (rote Platine) und dem MIDI-Teil fehlt, ein Foto davon ist angefragt.
- Kabelfarben auf den Fotos, jeweils Pin 1 → 4 am Guition:
  P1 gelb/weiß/rot/schwarz = +5V/TXD/RXD/GND, P3 gelb/weiß/rot/schwarz =
  BCK/LRCK/DIN/MIDI. Auf der Adapterplatine kommt P3 gespiegelt an (schwarz zuerst).
  Zettel an der TRS-Buchse: „Tip = MIDI violett, Ring = blau, Sleeve“.
- **Frage von Eric: Pull-ups?** BCK, LRCK, DIN nein: Die Pins treibt der ESP32 aktiv,
  ein Pull-up bringt nichts. Dagegen hilft ein Serienwiderstand von 47 Ω (33–100 Ω), am
  besten im Kabel 2–3 cm hinter dem Guition-Stecker, schwächer direkt an P3 der
  Adapterplatine. MIDI ja: 2,2 kΩ (1–4,7 kΩ) von der MIDI-Leitung nach **3,3 V** (P4
  Pin 2, nie 5 V). Der Optokoppler zieht nur nach 0 V, nach oben zieht bisher nur der
  interne Pull-up (~45 kΩ). Vorher stromlos messen, ob das MIDI-Modul schon einen hat.
- Angeboten, noch nicht gebaut: die I2S-Pins per Firmware schwächer treiben, mit einem
  Konsolenbefehl zum Umschalten. Wirkt ähnlich wie die Serienwiderstände, nur ohne Löten.

Sitzung 01.12. in Kürze:
- **Repo umbenannt** in SIDSynth, neue [README.md](README.md) fürs ganze Projekt (Gerät,
  App, Plugin); die alte MidiFilter-README liegt unter [docs/midifilter.md](docs/midifilter.md).
- **Probelauf Guition + Tab5** (Tab5 `stress 30 240`, nach 16 min für den MIDI-Test
  abgebrochen): kein Neustart, Audio-Lücke höchstens 3,0 ms, Heap 140–141 KB,
  Presetwechsel mit Überblendung höchstens 122 (Falle 18 hält).
- **MIDI mit Kabel getestet:** ein Synth über TRS–TRS (3,5 mm) an der Buchse der
  Adapterplatine — keine einzige Note kam an, weil IO16 schon vorher auf 0 V lag, auch
  ohne Kabel (G3). Neu: die Leitung zappelt nur, wenn jemand das Gerät anfasst — dreimal
  genau zu den Drehs am Encoder. Spricht für Wackelkontakt oder Lötbrücke auf der
  Adapterplatine. Ungeprüft, ob es stattdessen elektrisch vom I2C kommt (P4 und P5
  teilen IO17/18): dazu per Konsole `turn` schicken, ohne das Gerät zu berühren.
- **Lücke im Wächter:** während die Leitung zappelte, kamen trotzdem ~21 900
  Müll-Nachrichten durch (Falle 17, G8).
- **MIDI-Diagnose auf dem Display** für den Löter: `screen midi`, siehe „Guition-Gerät“
  und [docs/guition-verdrahtung.md](docs/guition-verdrahtung.md). Geflasht, auf dem
  Gerät noch nicht angesehen. `stat` hat dazu `mlow`.
- Der Preset-Encoder blättert nur durch die Plätze 1–8 — kein Fehler (Falle 20).

Sitzung 30.11. in Kürze:
- **DAC am Guition läuft** (G2 erledigt): Ton aus der Klinke des PCM5102, Encoder
  steuern. Erst nichts gehört — das Klinkenkabel steckte in der TRS-Buchse für MIDI.
  Am Chip gemessen: IO6/7/15 richtig auf I2S geschaltet und schaltend.
- **Presetwechsel knallte** (Filtertyp, Filter-Routing, Chip beim 6581 bis zum vollen
  Ausschlag) → jetzt Überblendung im Core, siehe Falle 18.
- **MIDI-Eingang hängt auf 0 V** — Fehler auf der Adapterplatine, siehe G3 und Falle 17.
  Ohne Kabel kamen ~450 Müll-Nachrichten/s: komischer Klang, Regler und USB-Konsole
  tot. Die Firmware sperrt den Eingang jetzt, solange die Leitung hängt.
- **JTAG am Firmen-PC eingerichtet** (Falle 19) — damit gefunden, dass die Schleife
  lief und nur Konsole bzw. MIDI gestört waren.
- Foto der Adapterplatine (Lochraster, P3/P4/P1, TRS-Buchse):
  `SIDSynth/snap/layout.jpg` (noch nicht eingecheckt).

Sitzung 19.11. in Kürze:
- Board erkannt (ESP32-S3 N4R8: 4 MB Flash, 8 MB Octal-PSRAM), Werks-Firmware gesichert:
  `D:\Developer\Arduino\SID\backup\guition-jc4827w543-factory-4MB.bin`. Foto der
  Platine mit allen Stecker-Aufdrucken: `D:\Developer\Arduino\SID\snap\expressiv.jpeg`.
- Neue Umgebung `pio run -e guition`, dieselbe Synth-Firmware: Display, Encoder-Board an
  P5, DIN-MIDI statt C2MIDI (USB-C bleibt für Konsole und Flashen), DAC-Pins auf P3.
- **Auf der Hardware geprüft:** Encoder-Board wird gefunden; Engine 17–19 % Last,
  Testnote 39 % Pegel; das Gerät meldet sich am Hotspot des Tab5 an (feste Adresse
  192.168.10.23), der Tab5 spielt „Pixel“, **das Display zeigt den Clip** (32×16, je
  Punkt 15×15 Pixel), ~150 Pakete/s, keins verworfen.
- Tab5 von der Bass-Synth-Firmware zurück auf die Bridge (`tab5-playout`, auf diesem PC
  mit ESP-IDF 5.5.1 gebaut); dort Tafel D in die eingebaute Tafelliste aufgenommen —
  auf der SD-Karte liegt **keine** config.json. NVS des Bass-Synth gesichert:
  `backup\tab5-e8f60ae2e8b7-bass-synth-nvs-2026-11-19.bin` (Patches, Loops, bleiben auch
  im Gerät stehen).
- **Dauertest 1 h** (Tab5 `stress 30 120`: alle 30 s ein zufälliger Clip, jede 5. Runde
  ein Stopp — 96 Clips, 24 Stopps; dabei wurde an den Encodern gedreht): **keine
  Fehler, kein Neustart** auf beiden Geräten. Guition: in 541 Fünf-Sekunden-Fenstern
  mit laufendem Clip je 709–777 Pakete (142–155/s, Mittel 149,8 — nichts verloren),
  461 581 Pakete gesamt, keins verworfen; Audio-Lücke höchstens 3,0 ms (Puffer 11,6 ms),
  Last im Mittel 18,9 %, Spitze 37,2 %; Heap 140–141 KB, also kein Leck. Tab5: 25 fps,
  Senden höchstens 12,4 ms je Bild, DMA-Speicher die ganze Stunde unverändert (76 KB).
  Die Tafeln A–C waren nicht da (der Tab5 überspringt sie).
  Achtung beim Auswerten: 8-mal kam eine Statuszeile 5 s verspätet am PC an (USB), das
  Gerät selbst lief durch — Paketraten deshalb nach dem Zähler des Geräts rechnen.
- Am Gerät bestätigt: die Farbprobe beim Start stimmt, ein Dreh am
  Encoder schaltet auf die SID-Seite.
- **Montage:** das Gerät zeigt zum Publikum, Andre schaut von der anderen Seite drauf →
  SID-Seite um 180° gedreht, Tafel richtig herum. Einstellbar an der Konsole (`flip`) und
  im Editor unter Einstellungen → „Display-Montage“ (nur bei Geräten mit Display; über
  WLAN am iPhone noch nicht ausprobiert).
- `stat` zeigt jetzt auch die Anzeige: `disp` = Anteil der letzten Sekunde, den das
  Zeichnen auf Kern 0 gebraucht hat, `dfps` = Bilder in der Sekunde, `dmax` = längstes
  einzelnes Bild seit dem Start.
- **Last gemessen** (Clips vom Tab5, eine Note gehalten): Klangerzeugung Kern 1 im Mittel
  20 %, schlechtester Block 37 %, Audio-Lücke höchstens 3,4 ms (Puffer 11,6 ms) — reichlich
  Reserve, reSID rechnet unabhängig von der Notenzahl immer gleich viel. Kern 0: das
  Zeichnen der Tafel braucht bei Clips mit viel Bewegung bis 69 % (bis 42 Teilbilder/s;
  die Bibliothek wartet aktiv auf den QSPI-Bus); die Anzeige-Aufgabe hat die niedrigste
  Priorität und nimmt nur, was übrig ist — WLAN, Pakete und Encoder kommen vorher dran,
  nichts verloren, nichts verworfen. SID-Seite allein 2–3 %. Ein voller Seitenwechsel
  dauert bis 99 ms (einmalig). Heap 141 KB, stabil.
- **Presets hochladen am Guition geprüft** (über USB, `tools/synth_presets.py COM15`):
  Sicherung und unverändert zurück → „0 geladen, 8 unverändert“; ein Preset auf Platz 16
  geschrieben (42 ms), gelöscht, alles wie vorher. Sicherung der 8 Presets:
  `D:\Developer\Arduino\SID\backup\guition-presets-2026-11-19.json`. Der Weg über WLAN
  (Editor am iPhone) ist weiterhin ungeprüft, siehe „Was fehlt“ Punkt 0.
- Tab5 (midi-ft-bridge `tab5-playout`): Songliste rechts im freien Bereich unter Tafel D
  und Touch-Auswahl mit großen Knöpfen, siehe dort `tab5/README.md`.
- **Nachttest 19./20.11. bestanden** (7 h 21 min, alle 30 s ein Clip/Stop vom Tab5 per
  Konsole oder Touch, jede 3. Runde `press 1` = gedrehte SID-Seite): Guition 0 Neustarts,
  0 verworfene Pakete, Audio-Lücke max 3,8 ms, Last max 40 %, Heap 141 KB konstant,
  Anzeige max 75 % / längstes Bild 106 ms, im Mittel 147 Tafel-Pakete/s.

Sitzung 13.10. in Kürze:
- Anschluss des Encoder-Boards geklärt, Foto der Rückseite:
  [docs/encoder-board-rueckseite.jpg](docs/encoder-board-rueckseite.jpg) — zwei gleichwertige STEMMA-QT-Buchsen
  links und rechts, die Lochreihen bleiben leer, die Adress-Lötpunkte nicht anfassen.
  Das DevKitC hat keine STEMMA-QT-Buchse → Kabel Adafruit 4397 (STEMMA QT auf
  Dupont-Buchse, 15 cm). Belegung in Schritt 2 und in der README.
- USB-Audio-Interface statt DAC durchgesprochen, zurückgestellt (siehe unten). Später
  am Tag einen Yamaha AG06 MK2 angesteckt: an der nativen Buchse kam nur ein Hub an.
- Das Board hing zwischendurch an **COM6**, und Windows meldete den CH340 als
  „funktioniert nicht" — einmal ab- und wieder anstecken, Port neu nachsehen. Abends
  war es wieder COM5.
- **Presets hochladen:** im Editor „Presets aus Datei laden“ (seit 03.12. „Alle Presets →
  Hochladen“, `POST /api/restore`), an der
  Konsole `backup` / `restore <bytes>`, dazu `tools/synth_presets.py`. Über die Konsole
  auf dem Board geprüft, der Weg über WLAN noch nicht (siehe „Was fehlt“).
- Fehler behoben: ein Name, der auf einen Umlaut endet, verlor seinen letzten Buchstaben
  („Menü“ → „Men“). Die Kürzung steckt jetzt einmal in `params.cpp` (`set_name`).
- Sicherung der Presets vom 13.10. (8 Plätze, eigene auf 1 und 2):
  [docs/sid-presets-2026-10-13.json](docs/sid-presets-2026-10-13.json) — lässt sich
  mit „Presets aus Datei laden“ wieder einspielen.
- Plan für eine Mac-/iPad-App: [PORTIERUNG.md](PORTIERUNG.md).

Technischer Aufbau, Verdrahtung und Befehle: [Firmware/README.md](Firmware/README.md),
Abschnitt „Der eingebaute SID-Synth". Diese Datei hier ist Stand, Plan und Fallen.

---

## Guition-Gerät (ab 19.11.)

**Guition JC4827W543:** ESP32-S3 (Modul „N4R8“), 4,3″ IPS 480×272, NV3041A über QSPI,
USB-C an der nativen USB-Schnittstelle (USB-Serial-JTAG, am Firmen-PC **COM15**),
MAC 44:bd:8d:7a:6d:e4. Touch vermutlich resistiv (6-polige Touch-Buchse leer), wird
nicht gebraucht.

| Stecker | Aufdruck | Belegung |
|---|---|---|
| P1 | GND RXD TXD +5V | frei — +5 V/GND für den DAC |
| P2 | IO46 IO9 IO14 IO5 | frei (IO46 ist ein Boot-Pin) |
| P3 | IO6 IO7 IO15 IO16 | DAC: BCK 6, LRCK 7, DIN 15 · DIN-MIDI-Eingang an 16 |
| P4 | GND 3.3V IO17 IO18 | dieselben Pins wie P5 — nur GND/3,3 V fürs MIDI-Modul |
| P5 | GND 3.3V IO17 IO18 | STEMMA QT: **Encoder-Board** (SDA 17, SCL 18), steckt |

Intern: Display CS 45, SCK 47, D0–D3 21/48/40/39, Hintergrundlicht 1. Alles in
`Firmware/src/synth/board.h`. **Anschlussplan für DAC, MIDI und Encoder:**
[docs/guition-verdrahtung.md](docs/guition-verdrahtung.md) (mit Foto der Platine).

**Display** (`display.cpp`): im Normalbetrieb die vierte Tafel — das 32×16-Bild vom
Tab5, jeder Punkt als Block von 15×15 Pixeln (480×240, oben und unten 16 Pixel
schwarz), die Auflösung des iPixel bleibt. Ein Dreh oder Druck am Encoder zeigt die
**SID-Seite** (Platz, Name, die drei Live-Regler mit Balken, MIDI, Pegel, Netz) und
bleibt 4 s nach dem letzten Dreh. Kommt 2 s kein Bild vom Tab5, bleibt die SID-Seite
stehen. Beim Start 3 s Farbprobe (ROT/GRÜN/BLAU/WEISS).
**Drehung:** das Gerät zeigt zum Publikum, Andre schaut von der anderen Seite drauf —
deshalb steht die SID-Seite um 180° gedreht (für ihn lesbar), Tafel und Farbprobe richtig
herum fürs Publikum. Gedreht wird im Controller (MADCTL), beim Seitenwechsel wird ohnehin
alles neu gezeichnet. Umstellen ohne Flashen: `flip sid|tafel|beide|aus` (gespeichert,
Standard `sid`).

**Tafel** (`panel.cpp`): UDP 1337, PPM P6 mit „#FT: x y“ (wie der Tab5 sendet) oder
Versatz im Nachspann. Auf dem Tab5 (`midi-ft-bridge`, Branch `tab5-playout`,
`main.c`/`config.c`) steht die Tafel **D_sidpanel 192.168.10.23, Ausschnitt 256,0 32×16**
mit fester DHCP-Adresse für die MAC oben. Die Mac-App-config.json hat noch den
iPixel-Eintrag.

**Netz:** das Gerät meldet sich beim gespeicherten fremden Netz an (`wifi <ssid> <pw>`,
im NVS, auf der Bühne `strato_accesspoint`) und hält das eigene WLAN „SID-Synth“ (Kanal
6 wie der Tab5) für den Editor offen. Fehlt das fremde Netz, versucht es das Gerät alle
10 s, und nur einmal je Minute, solange ein Handy im eigenen WLAN ist (Falle 21). Auf dem Bühnen-Hotspot ist der Editor unter
http://192.168.10.23 erreichbar.

**MIDI:** DIN über ein Optokoppler-Modul (3,3 V) an IO16, Pull-up an, kein MIDI OUT.
Der Weg über den C2MIDI ist für dieses Gerät gestrichen.

Neue Konsolenbefehle: `screen auto|sid|tafel|farben`, `paneltest <s>` (Testbild wie vom
Tab5), `tafel` (empfangenes Bild als Helligkeitsstufen), `wifi [<ssid> <pw> | -]`
(ohne Angabe: Stand beider WLANs, Editor-Aufrufe, WebSockets),
`reboot`, `flip sid|tafel|beide|aus` (welches Bild auf dem Kopf steht). Die Konsole
schreibt das WLAN-Passwort nicht zurück.

**MIDI-Diagnose** (`screen midi`, seit 01.12.): eine Seite für Arbeiten an der
Hardware, ohne Rechner abzulesen. Sie zeigt:
- den Zustand der Leitung: „in Ordnung“ (grün), „WACKELT“ (orange: gesperrt oder in
  den letzten 5 s gesperrt gewesen), „HÄNGT AUF 0 V“ (rot);
- den Anteil 0 V der letzten Sekunde als Balken;
- „Eingang offen/gesperrt“ mit der Zahl der Sperren;
- die Zahl der durchgelassenen Nachrichten und den Pegel an IO16 jetzt (3,3 V / 0 V);
- die letzten fünf Nachrichten, roh vor dem EZ-AG-Filter (Kanal, Note mit Namen,
  Velocity, CC, Pitchbend).

Die Seite steht richtig herum, wird höchstens alle 100 ms neu gezeichnet und bleibt
über einen Neustart (NVS `diag`). Zurück mit `screen auto`. **„Eingang gesperrt“** ist
der Wächter aus Falle 17, kein Schalter: IO16 liegt auf 0 V. Ist die Leitung heil, steht
dort auch ohne Kabel „Eingang offen“.

## Ziel

Aus der EZ-AG-Filter-Box einen SID-Synthesizer machen: der ESP32-S3 rechnet einen
SID-Chip nach (reSID), gespielt wird mit der **Casio DG-20** über den CME C2MIDI Pro.
Klang im Browser bearbeiten, Presets speichern, drei Live-Regler und ein Preset-Regler.

## Entscheidungen

| Was | Entscheidung |
|---|---|
| Board | das bisherige ESP32-S3-DevKitC-1, N16R8-Nachbau (16 MB Flash, 8 MB Octal-PSRAM, CH340 an COM5) |
| Instrument | Casio DG-20 — MIDI geht ungefiltert in die Engine, EZ-AG-Filter im Editor abschaltbar, Voreinstellung aus |
| Klangerzeugung | reSID 0.16, SAMPLE_FAST, 44,1 kHz, ein SID mit drei Oszillatoren auf einer Note (wie SidStation mono) |
| Audio | Youmile GY-PCM5102, pHAT-Bauform (Amazon B09NXKPZ8N), bestellt; Stiftleiste lose → wird gelötet |
| Regler | Adafruit Quad Rotary Encoder 5752 („NeoRotary 4") aus dem Chromakey-Projekt `D:\Developer\Arduino\ESP32` |
| Aufbau | „Weg A": Board + Module, bis der Tab5 läuft. **M5Stack Tab5 am 15.10. bestellt** (ESP32-P4, USB-A-Host, ES8388 mit Klinke, 5″-Touch, Grove) — das Gerät aus einem Guss, siehe „Tab5" |
| **ab 19.11.** | **Guition JC4827W543** statt Box und Tab5: Synth + Display + vierte Tafel (ersetzt das iPixel-Panel) in einem Gerät. DIN-MIDI statt C2MIDI, derselbe PCM5102 an P3, Encoder-Board an P5. Der Tab5 bleibt die Bühnen-Zuspielung. Siehe „Guition-Gerät" |

---

## Was funktioniert (auf dem Board geprüft)

- Alle 8 Werksklänge klingen, Pegel 20–47 %, keine Übersteuerung (`tools/synth_check.py`)
- CPU-Last der Klangerzeugung 14–16 % eines Kerns, Spitze um 30 %
- Speichern 66–99 ms, ausgeblendet; Löschen; Presets überleben das Neu-Flashen
- Editor auf dem iPhone: Seite, Regler, Presets, Speichern, Ton im Browser
- WebSocket-Rundlauf Median 6–8 ms, bis 52 Reglerbefehle/s ohne Wirkung auf den Klang
- Regler-Logik über die Konsole (`turn`/`press`): Schrittweite, Zurückholen, Preset-Blättern,
  Belegung bleibt über Neustart
- Filter-Firmware (`pio run`) baut nach dem Umbau weiterhin
- Presets zurückspielen über die Konsole (`restore`, `tools/synth_presets.py`): nur
  geänderte Plätze werden geschrieben (dieselbe Sicherung → „0 geladen, 8 unverändert“),
  3 Plätze in 427 ms; Werte außerhalb des Bereichs begrenzt, unbekannte Schlüssel
  übergangen, Platz doppelt → der letzte gilt; Editor folgt seinem Platz, ungespeicherte
  Änderungen bleiben; kaputte Datei, `fmt` 2, leere Liste, zu groß → Meldung, nichts
  geschrieben. JavaScript des Editors mit `node --check` geprüft.
- Presets sichern und hochladen im Editor über WLAN (am iPhone, Guition, 03.12.):
  „Alle Presets → Sichern (herunterladen)“ und „Hochladen“, also auch
  `on_restore_body` in `web.cpp`

## Was fehlt — nächste Schritte, in dieser Reihenfolge

**Guition-Gerät (gilt ab 19.11. vor der alten Liste darunter):**

G1. ~~Farbprobe beim Start~~ und ~~Encoder → SID-Seite~~: bestätigt 19.11. Noch sagen:
    springt es nach 4 s zurück zur Tafel? Ist die SID-Seite lesbar (Umlaute, Werte,
    Balken)? Drehrichtung der Encoder. **Neu (19.11.):** SID-Seite für Andre auf dem
    Kopf, Tafel richtig herum — am Gerät in Spielhaltung ansehen; die Drehrichtung der
    Encoder danach aus Andres Sicht prüfen (rechts herum = Balken wächst).
G2. ~~**DAC an P3**~~: läuft seit 30.11. (Adapterplatine mit P1/P3/P4 und TRS-Buchse).
G3. ~~**MIDI-Eingang reparieren, dann testen.**~~ **02.12.: MIDI geht.** Offen bleibt nur
    der Absatz „Danach klären“ am Ende dieses Punkts. Verlauf: Am 30.11. lag IO16 (P3 Pin 4) dauerhaft
    auf 0 V, auch mit gestecktem TRS-Kabel; der Chip zieht nicht (geprüft: Eingang,
    Pull-up an, nicht getrieben, nicht auf RTC/32-kHz-Quarz). Also auf der Platine:
    Optokoppler ohne 3,3 V (P4), oder Lötbrücke nach GND (dicke Lötstellen an P3/P4).
    Messen: P3 Pin 4 gegen GND (soll 3,3 V), Versorgung am Optokoppler, Durchgang
    MIDI in ↔ GND. Erst dann DG-20 mit `miditrace 1`. `stat` zeigt `"mstuck":true`,
    solange die Leitung hängt.
    **01.12.:** auch mit einem Synth an TRS–TRS kam nichts an. Die Leitung zappelt, wenn
    jemand das Gerät anfasst. Für den Löter, Schritt für Schritt:
    1. P3 Pin 4 gegen GND messen (soll 3,3 V sein).
    2. Den Draht vom MIDI-Modul an P3 Pin 4 abziehen und noch einmal messen:
       3,3 V → Fehler im Modul oder in dessen Verdrahtung; weiter 0 V → Brücke an P3.
    3. Ohne Rechner prüfen: `screen midi` (MIDI-Diagnose). Ist alles heil, steht dort ohne
       Kabel „in Ordnung“, und Tasten am Synth erscheinen als Zeilen.

    Danach klären, wie die TRS-Buchse belegt ist (Typ A oder B, muss zum Kabel bzw. Synth
    passen), und in docs/guition-verdrahtung.md eintragen. Welcher Synth am 01.12.
    dranhing, ist noch nicht notiert.
G4. ~~**Ohne Tab5 mit gespeichertem Bühnen-WLAN:** stört das ständige Suchen nach
    `strato_accesspoint` das eigene WLAN „SID-Synth“?~~ **03.12.: ja, behoben** (Falle 21).
    Noch prüfen: Kommt Tafel D nach einem Neustart des Tab5 innerhalb von 10 s wieder
    (bzw. 60 s, wenn ein Handy im WLAN „SID-Synth“ ist)?
G5. Bühnen-Durchlauf: alle drei Tafeln + Tafel D, Fantom-Pads, eine Stunde; dabei
    `stat` auf beiden Geräten (Lücken `gap`, verlorene Kacheln auf dem Tab5). Der
    Dauertest vom 19.11. lief ohne die Tafeln A–C — mit ihnen teilt sich Tafel D den
    Funkkanal mit ~20 Mbit/s.
G6. Tafel D auch in die config.json der Mac-App (statt des iPixel-Eintrags), falls die
    Mac-App ohne Tab5 spielen soll — dann muss das Gerät in deren Netz.
G7. Commits: `sid-guition` hier, `tab5-playout` (main.c, config.c) in midi-ft-bridge.
G8. **Wächter härten** (Falle 17): beim Wiederöffnen die UART leeren und den Running
    Status zurücksetzen, kurze LOW-Pulse (< 50 ms) mitzählen. Prüfen: Leitung zappeln
    lassen → `"midi"` in `stat` darf nicht steigen.
G9. ~~**Störungen im Audio (seit 02.12.).**~~ **03.12.: erledigt** — es war ein fehlender
    Jumper auf dem DAC-Modul (welcher, noch eintragen). Die Liste bleibt für den Fall,
    dass wieder etwas brummt. Zuerst klären, wie es klingt: Brummen (tief,
    gleichmäßig) → eher b oder c, Sirren/Pfeifen → eher d oder b, Knistern/Knacken →
    eher a. Verdacht aus den Fotos, der wahrscheinlichste zuerst:
    a. **Im P3-Kabel läuft keine Masse mit.** Aus BCK (1,4 MHz) macht der PCM5102 seinen
       ganzen Takt (SCK auf GND). Der Rückstrom fließt über P1, und dessen Kabel macht
       einen großen Bogen um die Platine. Abhilfe: P3-, P4- und P1-Kabel eng
       zusammenbinden, Serienwiderstände wie oben (Sitzung 02.12.) oder die I2S-Pins
       per Firmware schwächer treiben.
    b. **Brummschleife USB ↔ Audio:** USB-C am PC, Klinke an Pult oder Interface an
       derselben Erde.
    c. **Sleeve der MIDI-Buchse an GND?** Dann holt das MIDI-Kabel die Masse des anderen
       Synths ins Gerät. Bei MIDI IN gehören nur Tip und Ring an den Optokoppler,
       Sleeve (Schirm, DIN Pin 2) bleibt frei.
    d. **Der DAC hängt an den 5 V vom USB**, zusammen mit Display und WLAN. Abhilfe:
       100 µF und ein Ferrit am 5-V-Eingang des DAC-Moduls.
    e. **Müll vom MIDI-Eingang** (Falle 17, G8): durchgerutschte Noten oder Pitchbend
       klingen auch wie eine Störung.

    Nebenbei: Auf der Adapterplatine liegen die Lötbahnen von 5 V und GND dicht an den
    mittleren Pins von P1 (TXD/RXD). Durchgang messen: Die beiden dürfen nirgends
    anliegen.

    Tests am Gerät, je etwa eine Minute:
    1. MIDI-Kabel ziehen. Ist die Störung weg, ist es c oder e. Dazu `screen midi`:
       Erscheinen Zeilen, ohne dass jemand spielt, ist es e.
    2. USB-Netzteil oder Powerbank statt PC. Ist die Störung weg, ist es b. Dann hilft
       ein Massetrennfilter im Audiokabel.
    3. Die drei Kabel anfassen, bewegen, zusammendrücken. Ändert sich die Störung, ist
       es a.
    4. Tafel mit laufendem Clip, dann die ruhige SID-Seite. Ändert sich die Störung, ist
       es d.

    Hängt das Gerät wieder am PC: `stat` ansehen (`gap` für Aussetzer, `mlow`/`midi`
    für Müll vom MIDI-Eingang).

**Alte Liste (DevKitC-Box), Punkte 1–3 gehen in G2/G3 auf, Punkt 7 entfällt:**

0. ~~**Hochladen im Browser prüfen**~~ **03.12.: am iPhone bestätigt.** Ablauf zum
   Wiederholen, am iPhone im
   WLAN „SID-Synth“: Karte „Alle Presets“ (ganz oben) → „Sichern (herunterladen)“, dann
   „Hochladen“ mit genau dieser Datei (Dateien → iCloud Drive → Downloads) → erwartet
   „0 Presets geladen, 8 unverändert“. Mitlesen an der Konsole: die Meldung kommt dort auch.
   Danach einen Klang ändern, auf einem freien Platz speichern, sichern, Platz löschen,
   Datei wieder laden → der Platz ist zurück.

1. **DAC anschließen.** Foto von beiden Seiten des gelöteten Moduls ansehen, dann:
   - Lötbrücken, falls vorhanden: **FLT = L, DEMP = L, XSMT = H, FMT = L** (XSMT auf L = stumm)
   - Pi-Pins **2 → 5V, 6 → GND, 12 → GPIO 12, 35 → GPIO 13, 40 → GPIO 14**
   - Am Verstärker über die Tastatur im Editor spielen; erwartet ~15 ms Latenz
2. **Encoder-Board** per STEMMA-QT-auf-Dupont-Kabel (Adafruit 4397), egal an welche der
   beiden weißen Buchsen: rot → 3V3 (links oben), schwarz → GND der **rechten** Leiste
   (links gibt es nur ein GND, das braucht der DAC), blau → GPIO 8, gelb → GPIO 9.
   Im Log muss `ENC   Encoder-Board gefunden` stehen.
   **Ungeprüft:** Drehrichtung — `kEncoderSign = -1` ist aus dem Chromakey-Projekt
   übernommen; Schrittweite (~128 Rasten für den ganzen Bereich) am Gefühl prüfen.
3. **DG-20 über den C2MIDI**, mit `miditrace 1` auf der Konsole. Klären:
   Kanal, Velocity, Pitchbend, ob sie Program Change schickt (**wechselt dann das
   Preset!** — gegebenenfalls abschaltbar machen), ob sie mehrstimmig sendet (die
   Engine spielt einstimmig, die zuletzt angeschlagene Note).
4. **OLED**, falls bestellt (Adafruit 938, 1,3″ 128×64, STEMMA QT, Adresse 0x3C) —
   wird an der zweiten Buchse des Encoder-Boards durchgesteckt. Anzeige schreiben:
   Platz, Presetname, die drei Reglerwerte.
5. **Umbau der Klangerzeugung prüfen** (13.10. abends für die Mac-App gemacht, siehe
   PORTIERUNG.md): nach dem Flashen `tools/synth_check.py` — Pegel müssen bei 20–47 %
   bleiben, Last bei 14–16 %. Dann einmal aus der Mac-App einen Klang auf die Box
   übertragen (Menü „Box“).
6. Danach: Pull Request `sid-synth` → `main`.
7. ~~**Umzug auf den Tab5**~~ — entfällt (19.11.): der Tab5 ist die Bühnen-Zuspielung,
   der Synth zieht auf das Guition-Gerät.

Ideen für später: dreistimmiger Modus (eine SID-Stimme je Note), zweiter SID für
Stereo, 96 kHz gegen Aliasing in hohen Lagen (Last 26 %). App für macOS und
iPadOS, um Presets dort zu bauen und 1:1 auf die Box zu übertragen: geplant in
[PORTIERUNG.md](PORTIERUNG.md).

**USB-Audio-Interface statt DAC (13.10., zurückgestellt — mehr dagegen als dafür):**
Test mit dem vorhandenen Steinberg UR22mkII (Audio + MIDI-DIN) wäre möglich, unterbleibt
vorerst, weil er dafür über einen Hub umgesteckt werden müsste. Für den Versuch: UR22 an
die native USB-Buchse des ESP32 statt des C2MIDI, eigene Versorgung über seine
„5V DC"-Buchse. Erst Deskriptoren auslesen: läuft er im Full-Speed-Modus des S3
(12 Mbit/s), UAC1 oder UAC2? Die MIDI-Schnittstelle könnte die jetzige Firmware schon
beanspruchen. Für Audio bräuchte es Arduino 3 / IDF 5 und eine Engine, deren Takt der
USB vorgibt statt I2S — mehrere Tage Arbeit.

Erster Blick am 13.10. mit einem **Yamaha AG06 MK2** (laut Yamaha UAC2) an der nativen
Buchse, Konsolenbefehl `usb` (neu): es meldete sich **nur ein Hub**, VID 0424 / PID 2422
(Microchip USB2422, zwei Ports, „self-powered"), im Full-Speed-Modus. Steckt der AG06
direkt am Board, sitzt der Hub in ihm selbst — noch offen. Das Audiogerät dahinter sieht
der S3 nicht: Arduino 2.0.17 / IDF 4.4 kennt keine Hubs, erst neuere IDF-Versionen mit
`CONFIG_USB_HOST_HUBS_SUPPORTED` — und auch dann nur Geräte mit derselben
Geschwindigkeit wie der Hub, hier also Full Speed.

## Tab5 (bestellt am 15.10.)

Gesucht war ein fertiges Board mit Klinke und Display. Ein ESP32-S3-Board mit beidem gibt
es nicht — die S3-Boards mit Display haben nur einen Lautsprecheranschluss. Verworfen:
CoreS3 + Module Audio (nur eine USB-Buchse → keine Konsole, solange der C2MIDI steckt),
Cardputer-Adv (kein PSRAM). Der Tab5: ESP32-P4, 16 MB Flash, 32 MB PSRAM, WLAN über einen
ESP32-C6, 5″-Touch 1280×720, ES8388 mit 3,5-mm-Klinke, USB-A-Host, USB-C, Grove.
Empfohlen war der K145 (mit NP-F550-Akku), bei Mouser um 52 € netto.

Ein Händler führte ihn als „EOL" („wird nicht mehr hergestellt … solange der Bestand
reicht"). Die Produktseite bei M5Stack hat am 15.10. keinen solchen Vermerk, beide
Varianten auf Lager (55 $ / 60 $ mit Akku); am 28.04.2026 wurde noch der Display-Treiber
getauscht, das Datenblatt ist vom 14.10.2026. Händlerbestand kann eine ältere
Display-Variante sein (bei DigiKey Datecode 2509). Anfrage
beim Hersteller läuft (EOL? welche Hardware-Version? Versand?) — Antwort hier nachtragen.

Aus der [Doku](https://docs.m5stack.com/en/core/Tab5) und dem Blockschaltbild dort:
- **USB:** USB-C hängt an `USB1_D+/D-`, USB-A an `USB2_OTG_D+/D-` — getrennte Leitungen,
  also C2MIDI an USB-A und gleichzeitig Flashen/Konsole über USB-C (M5Stack setzt
  `-DARDUINO_USB_MODE=1`, Konsole über USB-Serial-JTAG).
- **5 V an USB-A** (`SYS_USB5V`) kommen aus der 5-V-Schiene hinter der Stromweiche, die
  aus USB-C gespeist wird — geht auch ohne Akku. Muss per `USB5V_EN` (IO-Expander)
  eingeschaltet werden. Ordentliches USB-C-Netzteil nehmen, Ladeteil, Display und C2MIDI
  hängen alle daran.
- **Audio:** Klinke direkt am ES8388 (I2C 0x10; I2S MCLK G30, BCLK G27, DOUT G26,
  LRCK G29; I2C SCL G32, SDA G31). Lautsprecher-Verstärker NS4150 getrennt dahinter —
  per `SPK_EN` abschalten, sonst spielt er mit. Kopfhörer-Erkennung `HP_DET`.
- **Grove** hängt an zwei freien GPIOs (nicht am internen I2C) und liefert **5 V**.
  Vor dem Anstecken des Encoder-Boards prüfen, ob es SDA/SCL dann auf 5 V hochzieht —
  der P4 verträgt 3,3 V.
- **PlatformIO** laut M5Stack: `platform = https://github.com/pioarduino/platform-espressif32.git#54.03.21`,
  `board = esp32-p4-evboard`, `board_build.mcu = esp32p4`, `-DBOARD_HAS_PSRAM`,
  M5Unified ≥ 0.2.23, M5GFX ≥ 0.2.30.

Was der Umzug bedeutet (mehrere Tage, nichts davon geprüft):
- Arduino-Kern 3.x / IDF 5 statt des festgenagelten 2.0.17 — der USB-Host-Teil ist nur
  gegen 2.0.17 geprüft
- WLAN über den C6 (ESP-Hosted)
- ES8388 über I2C einstellen (der PCM5102 brauchte das nicht)
- Anzeige für das 5″-Display
- reSID-Last auf dem P4 neu messen
- **Falle:** drei Display-Varianten (Mai 2025, Okt. 2025, Apr. 2026) — nur aktuelle
  M5Stack-Bibliotheken erkennen alle; ESPHome kann nur die erste

Der Tab5 ist auch Versuchsgerät für das zweite Projekt **midi-ft-bridge** (Fantom → Videoclips
auf LED-Panels, heute eine Mac-App): Plan und Testreihenfolge dort in `WISSEN/ESP32-PORT.md`.
Wenn das Board da ist, beginnen die Tests dort — vorher klären, ob zuerst der SID-Umzug oder
die Bridge.

## Noch zu besorgen

- Dupont-Kabel **Buchse–Buchse** — Board und DAC haben beide Stifte; die beim DAC
  beiliegenden Kabel sind Buchse–Stecker und passen dann nicht
- STEMMA-QT-Kabel auf Dupont-Buchse (z. B. Adafruit 4397) für das Encoder-Board
- Klinkenkabel 3,5 mm auf den Eingang von Mischpult oder Verstärker (Line, nicht
  Instrumenteneingang)
- optional OLED Adafruit 938 + STEMMA-QT-Kabel Stecker–Stecker (z. B. Adafruit 4210)
- für den Tab5: Kabel Grove auf STEMMA QT (Encoder-Board), USB-C-Netzteil, und falls der
  C2MIDI einen USB-C-Stecker hat, einen Adapter USB-C-Buchse auf USB-A-Stecker

---

## Alltag

```sh
cd Firmware
pio run -e synth -t upload --upload-port COM5     # Synth flashen, Presets bleiben
pio run -t upload --upload-port COM5              # zurück zur reinen Filter-Box
~/.platformio/penv/Scripts/python.exe tools/synth_check.py COM5      # Selbsttest
~/.platformio/penv/Scripts/python.exe tools/synth_console.py COM5 "stat" "miditrace 1"
```

PlatformIO liegt unter `~/.platformio/penv/Scripts/pio.exe` und ist nicht im PATH.
Der COM-Port wechselt je nach USB-Buchse (13.10. war es COM6) — nachsehen mit
`~/.platformio/penv/Scripts/python.exe -m serial.tools.list_ports`.

Guition-Gerät (USB-C, am Firmen-PC COM15; Tab5 COM13):

```sh
cd Firmware
pio run -e guition -t upload --upload-port COM15   # Presets und WLAN-Daten bleiben
python tools/package_firmware.py                  # ZIP zum Weitergeben → ../dist/
# Tab5 (Bridge), PowerShell:
#   . C:\Users\rpreini1\esp\esp-idf-v5.5.1\export.ps1
#   cd D:\Developer\C++\midi-ft-bridge\midi-ft-bridge\tab5\firmware; idf.py -p COM13 build flash
# Tab5-Konsole: play Pixel / stop  (Intro hat im Bereich der Tafel D nichts)
```

- WLAN **SID-Synth**, Passwort `sid12345`, Editor unter **http://sid.local** oder
  http://192.168.4.1
- Vollsicherung der alten Filter-Firmware: `D:\Developer\Arduino\SID\backup\
  ezag-filter-2026-10-12-full16MB.bin` (zurückspielen mit esptool `write_flash 0 …`)

---

## Diagnose-Fallen

1. **Flash-Schreiben hält beide Kerne 23–37 ms an** — länger als der I2S-Puffer
   (4 × 128 Samples = 11,6 ms). Deshalb wird vor jedem Schreiben ausgeblendet
   (`while_muted` in `synth_main.cpp`), auch für NVS-Einstellungen. Neue Schreibzugriffe
   immer dort hindurch.
2. **Der I2S-Unterlaufzähler sieht diese Aussetzer nicht** — die Interrupt-Routine steht
   während des Flash-Zugriffs ebenfalls. Maßgeblich ist die gemessene Lücke zwischen
   zwei Blöcken (`gap` in der Statuszeile).
3. **iPhone stumm im Browser:** der Lautlos-Schalter schaltet Web-Audio ab. Die Seite
   setzt `navigator.audioSession.type = 'playback'`, trotzdem zuerst den Schalter prüfen.
4. **`peak` in der Statuszeile ist ein Sekundenfenster** — kurze Klänge (Pluck) fallen
   leicht dazwischen. Zum Messen den Konsolenbefehl `peak` nehmen: Spitze seit dem
   letzten Abruf.
5. **Lautstärke ändern knackt beim 6581** — das ist echtes Chipverhalten (DC-Sprung),
   kein Fehler. Pegel nach so einer Änderung erst nach ein, zwei Sekunden messen.
6. **Serielle Werkzeuge starten das Board neu**, wenn sie RTS setzen (Auto-Reset).
   `synth_console.py` lässt DTR/RTS unten, `synth_check.py` startet absichtlich neu.
7. **COM5 belegt** → Upload scheitert. Erst jeden laufenden Mitschnitt beenden.
8. **Der Firmen-PC kommt nicht ins SID-WLAN** (Internet über USB-LAN, WLAN-Adapter frei,
   aber nicht verbunden) — Tests im Browser übers iPhone.
9. **`"usb":true` heißt nicht „MIDI-Gerät da"** — findet `USBConnection` keine
   MIDI-Streaming-Schnittstelle, liest es auf gut Glück Endpunkt 0x81 und meldet sich
   trotzdem bereit. So stand es auch bei einem Hub. Was wirklich dran ist, zeigt `usb`.
10. **`LittleFS.exists()` schreibt für jede fehlende Datei einen Fehler** auf die Konsole;
   deshalb liest `presets::begin()` einmal das Verzeichnis.
11. **Guition: GPIO 48 ist eine Datenleitung des Displays** — die Board-Definition
   `esp32-s3-devkitc-1` legt dort die Aktivitäts-LED hin. `SYNTH_HAS_ACTIVITY_LED` ist
   für das Guition aus; nie `neopixelWrite(LED_BUILTIN, …)` aufrufen.
12. **Display-Bibliothek 1.4.9, nicht neuer:** Arduino_GFX ab 1.5/1.6 bindet
   `esp32-hal-periman.h` ein, das es erst im Arduino-Kern 3.x gibt — mit dem
   festgenagelten 2.0.17 bricht der Bau ab.
13. **Konsole des Guition neu starten (Windows):** RTS allein löst über USB-Serial-JTAG
   keinen Reset aus, erst mit einer DTR-Änderung dahinter (so macht es esptool).
14. **`Serial1.begin()` mit zwei Pins −1 nimmt die Standard-Pins** (TX1 = 17 = SDA des
   Encoder-Boards). Für DIN-MIDI wird RX 16 gesetzt, TX −1 — dann bleibt 17 frei.
15. **Tafel D bleibt schwarz?** Der Clip hat dort vielleicht nichts (Intro). `tafel` auf
   der Konsole zeigt das empfangene Bild als Zeichen, `stat` zählt die Pakete (`tafel`)
   und das Alter des letzten (`tafel_alt`).
16. **USB-Konsole des Guition schweigt** (HWCDC im Kern 2.0.17): hat kein Programm den
   Port offen, gilt der PC als „nicht verbunden“, und die Ausgabe bleibt liegen, bis der
   PC etwas schickt. Deshalb zuerst einen Befehl senden. Hängt sie ganz: Neustart über
   RTS (wie `synth_check.py`) oder USB neu stecken. Am 30.11. war das meist eine Folge
   von Falle 17.
17. **Müll vom MIDI-Eingang** (IO16 auf 0 V, oder Audio in der MIDI-Buchse): die UART
   liefert ~450 Nachrichten/s — zufällige Noten und Pitchbend, Regler und Konsole wie
   tot, die Engine läuft weiter. Seit 30.11. sperrt ein Wächter in `poll_midi()` den
   Eingang (50 ms nur LOW → gesperrt, 200 ms HIGH → wieder offen), `stat` zeigt
   `mstuck`/`mtrips`, der Web-Editor rot „DIN-MIDI gestört“. Ob die Leitung hängt, sieht
   man ohne Konsole per JTAG am GPIO-Eingangsregister (Bit 16 von 0x6000403C), seit
   01.12. auch auf dem Display (`screen midi`) und in `stat` als `mlow` (Anteil 0 V der
   letzten Sekunde, Prozent).
   **Lücke (01.12.):** zappelt die Leitung, statt zu hängen, rutschen kurze LOW-Pulse
   (< 50 ms) und Bytes aus dem Moment des Wiederöffnens durch. Das sind Nullbytes, aus
   denen der Running Status „Kanal 1 Off 0 0“ macht; beim Test ~21 900 Nachrichten.
   Behebung steht aus (G8).
18. **Klangwechsel beim 6581:** Filtertyp, Routing (`o*.filt`) und Chip verschieben den
   Gleichanteil — direkt umgeschaltet knallt das bis 32 767. `engine::load()` blendet
   deshalb aus, schaltet im Stillen um und blendet nach 58 ms wieder ein (Befehl
   `Switch` im Core). Wer Klänge anders lädt, muss `Switch` vorher schicken.
19. **JTAG am Firmen-PC** (OpenOCD aus `~/.espressif/tools/openocd-esp32`,
   `board/esp32s3-builtin.cfg`): für das Guition musste einmal als Administrator
   `DeviceInterfaceGUIDs` = `{80869AD8-C37F-476A-A6B4-AE241C30A473}` unter
   `HKLM\SYSTEM\CurrentControlSet\Enum\USB\VID_303A&PID_1001&MI_02\a&19aefee6&0&0002\Device Parameters`
   eingetragen und das Gerät neu gesteckt werden — sonst `LIBUSB_ERROR_NOT_FOUND`.
   Dieses OpenOCD kennt die Tasks von IDF 4.4 nicht (alle zeigen denselben Rahmen):
   TCBs von Hand lesen. Jeder Halt hält das ganze Gerät an — Ton, Anzeige, WLAN.
20. **Preset-Encoder blättert nur 1–8:** `presets::step` überspringt leere Plätze, und
   belegt sind nur die 8 Werksklänge. Kein Fehler — ein Klang auf Platz 9 oder höher
   gespeichert, und der Encoder kommt auch dorthin.
21. **Editor kommt nicht, obwohl das Handy im WLAN „SID-Synth“ ist:** das Gerät sucht
   das gespeicherte fremde Netz (`strato_accesspoint`), und jede Suche nimmt den eigenen
   Zugangspunkt mit über alle Kanäle. Der Arduino-Kern 2.0.17 sucht nach `NO_AP_FOUND`
   sofort wieder (`_isReconnectableReason`), also pausenlos. Deshalb ist
   `setAutoReconnect` aus und `web::poll()` versucht es selbst, alle 10 s bzw. 60 s mit
   Handy. `wifi` an der Konsole zeigt Kanal (springt er während einer Suche, z. B. auf
   12, ist das diese Falle), Geräte, Editor-Aufrufe und den letzten Trennungsgrund.

## Messwerte

| | |
|---|---|
| reSID FAST, 44,1 kHz | 12,8 % eines Kerns |
| reSID FAST, 96 kHz / zwei SIDs | 26 % / 25 % |
| reSID INTERPOLATE | 156 % — nicht machbar |
| Synth gesamt | 14–16 %, Spitze ~30 % |
| Freier Heap | 170–187 KB |
| Firmware | 1,18 MB von 6,25 MB |
| Speichern eines Presets | 66–99 ms |
| WebSocket-Rundlauf | Median 6–8 ms, max ~31 ms |
| Presetwechsel ohne Note, schlimmster (3 → 4) | 32 767 direkt, 122 mit Überblendung |
| Guition, Testnote Werksklang 1 | Pegel 12 000–13 700 (37–42 %) |
| Guition mit hängender MIDI-Leitung | Last +3 Punkte, einzelne Blöcke bis 155 %, Lücke ≤ 4,8 ms |
