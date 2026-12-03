# SIDSynth

Ein SID-Synthesizer: reSID rechnet den Soundchip des Commodore 64 nach, gespielt wird
über MIDI. Derselbe Klangkern läuft dreifach:

- **als Gerät** auf einem ESP32-S3, mit DAC, vier Drehreglern und einem Klangeditor im
  Browser,
- **als App** für macOS, iPadOS und iOS, um Klänge am Rechner zu bauen,
- **als VST3-Plug-in** für macOS.

Alle drei übersetzen dieselben Quelldateien aus `Firmware/` und lesen dieselben Presets.
Ein Preset geht ohne Umrechnung vom einen zum anderen. Der Klang ist bis auf Rundungen in
der letzten Stelle derselbe.

## Klang

Aufgebaut wie die SidStation:

- drei Oszillatoren auf einer Note (Wellenform, Transponierung, Feinstimmung, Pulsbreite,
  SID-Hüllkurve, Sync, Ringmodulation)
- der Filter des 6581 oder des 8580
- eine Hüllkurve für Filter und Tonhöhe, zwei LFOs, Glide, Legato, Pitchbend

Gerechnet wird mit reSID 0.16 im Modus `SAMPLE_FAST`, 44,1 kHz, mono. Die Modulation
läuft alle 128 Samples, gut 344-mal pro Sekunde. Auf dem ESP32-S3 braucht das rund
15–20 % eines Kerns.

Es gibt 32 Presetplätze, die ersten 8 mit Werksklängen. Ein Preset ist eine kleine
JSON-Datei mit einem ganzzahligen Wert je Parameter. Alle Parameter stehen in einer
einzigen Tabelle, [`Firmware/src/synth/params.h`](Firmware/src/synth/params.h). Aus ihr
bauen sich Klangerzeugung, Presets und Editor auf, ein neuer Parameter ist eine Zeile.

## Die Geräte

| | Guition JC4827W543 | ESP32-S3-DevKitC-1 („Box“) |
|---|---|---|
| Firmware | `pio run -e guition` | `pio run -e synth` |
| Display | 4,3″, zeigt Preset, Regler, MIDI und Pegel | – |
| MIDI | DIN-Eingang über Optokoppler | USB-Host für den CME C2MIDI Pro, MIDI OUT |
| Audio | PCM5102A über I2S, Line-Pegel | PCM5102A über I2S, Line-Pegel |
| Regler | Adafruit I2C Quad Rotary Encoder (5752) | dasselbe |
| Stand | DAC und Regler laufen; der MIDI-Eingang hängt an einem Fehler der Adapterplatine | auf dem Board geprüft |

Das Guition-Gerät ist das aktuelle. Auf der Bühne zeigt sein Display außerdem eine Tafel
einer LED-Wand: ein 32×16-Bild, das per UDP kommt (Port 1337, PPM). Sobald jemand an
einem Regler dreht, wechselt es für ein paar Sekunden auf die SID-Seite.

Anschlusspläne: [docs/guition-verdrahtung.md](docs/guition-verdrahtung.md) für das
Guition, [Firmware/README.md](Firmware/README.md) (Abschnitt „Der eingebaute
SID-Synth“) für die Box.

## Firmware bauen und flashen

Mit [PlatformIO](https://platformio.org/). Die Plattform ist auf `espressif32@7.0.1`
festgenagelt, also Arduino-Kern 2.0.17; der USB-Host-Teil ist nur dagegen geprüft.

```sh
cd Firmware
pio run -e guition -t upload    # Guition-Gerät
pio run -e synth -t upload      # DevKitC-Box
pio run -t upload               # nur der EZ-AG-Filter, ohne Synth
```

Presets und gespeicherte Einstellungen bleiben beim Flashen stehen.

## Spielen und Klang bearbeiten

- **Editor:** mit dem WLAN **SID-Synth** verbinden (Passwort `sid12345`), dann
  http://sid.local oder http://192.168.4.1 öffnen. Jede Reglerbewegung ist nach wenigen
  Millisekunden im Klang; eine Tastatur auf der Seite spielt Noten, auch ohne Instrument.
  Ganz oben unter „Alle Presets“ lassen sich alle Presets als eine Datei sichern
  (herunterladen) und wieder hochladen.
- **Drehregler:** 1–3 verstellen je einen Parameter, voreingestellt Cutoff, Resonanz und
  das Tempo von LFO 1, im Editor frei zuzuweisen. Ein Druck holt den gespeicherten Wert
  zurück. Regler 4 blättert durch die Presets.
- **MIDI:** Program Change wählt das Preset mit derselben Nummer (0 = Platz 1). Die
  Engine spielt einstimmig, die zuletzt angeschlagene Note.
- **Konsole** (USB, 115200 Baud) mit denselben Befehlen wie der Editor, zum Beispiel
  `on 57 100`, `off 57`, `set f.cut 400`, `load 2`, `save 31`, `stat`, `peak`,
  `miditrace 1`. In `Firmware/tools/`: `synth_console.py` schickt Befehle,
  `synth_presets.py` sichert Presets über USB und spielt sie zurück, `synth_check.py`
  ist ein Selbsttest.

## App und Plug-in

Gebaut wird am Mac, mit Xcode und [XcodeGen](https://github.com/yonaskolb/XcodeGen),
für das Plug-in zusätzlich CMake und Ninja. JUCE 8.0.14 lädt CMake beim ersten Bauen
selbst.

```sh
make synth-run     # App am Mac bauen und starten
make synth-ipad    # dieselbe App aufs iPad (DEVICE=… für ein anderes Gerät)
make synth-vst3    # Plug-in bauen, wie eine DAW laden und prüfen, installieren
make synth-test    # Klangkern und Übertragen prüfen, ohne Xcode und ohne Gerät
make synth-dmg     # signiert und beglaubigt als DMG, zum Weitergeben
```

App und Plug-in zeigen denselben Web-Editor wie das Gerät, unverändert eingebettet. Ihre
Presets liegen gemeinsam in `~/Library/Application Support/SIDSynth/Presets`. Über das
Menü „Box“ holt die App die Presets vom Gerät und überträgt Klänge dorthin; der Rechner
muss dafür im WLAN „SID-Synth“ sein.

## Der EZ-AG-Filter

Angefangen hat das Projekt als Filter für die Yamaha EZ-AG, eine MIDI-Gitarre. Er führt
ihre sechs Saitenkanäle auf einen zusammen, verwirft die Noten der Bund-Tasten und
Hammer-Ons und lässt nur eine Stimme übrig, damit ein monophoner Synth wie die SidStation
damit spielbar ist. Den Filter gibt es als Mac-App (`make run`), als eigene Firmware und
im Synth, dort im Editor unter „Einstellungen“ zuschaltbar. Aufbau und die Messungen am
Instrument: [docs/midifilter.md](docs/midifilter.md).

## Aufbau

```
Firmware/                  ESP32-S3, PlatformIO
  src/synth/               der Synth: Parametertabelle, Klangkern, Presets, Webserver,
                           Regler, Display, Tafel; board.h mit allen Pins
  src/midi_filter.*        EZ-AG-Filter in C++, src/midi_event.* der MIDI-Parser
  lib/reSID/               reSID 0.16 von Dag Lem
  web/index.html           der Editor, wird beim Bauen in die Firmware gepackt
  tools/                   Konsole, Presets über USB, Selbsttest
  test/                    Tests des Filters, laufen am Rechner (make firmware-test)
SIDSynth/
  Core/                    Hülle um den Klangkern für App und Plug-in
  App/                     App für macOS, iPadOS, iOS (SwiftUI)
  Plugin/                  VST3-Plug-in (JUCE), mit Tests
  Release/                 Signieren, DMG, TestFlight
Packages/MidiFilterCore/   EZ-AG-Filter in Swift, mit Tests
Sources/, Tools/           Mac-App MidiFilter und Werkzeuge dazu
Spikes/sid-bench/          Messfirmwares: Last von reSID, alles gleichzeitig
docs/                      Verdrahtung, Fotos, Preset-Sicherung
```

## Weiterlesen

- [Firmware/README.md](Firmware/README.md) – Firmware, Verdrahtung der Box, alle
  Konsolenbefehle
- [docs/guition-verdrahtung.md](docs/guition-verdrahtung.md) – Anschlussplan des
  Guition-Geräts
- [PORTIERUNG.md](PORTIERUNG.md) – App und Plug-in: wie der Klangkern geteilt wird und
  was „1:1“ heißt
- [NOTES.md](NOTES.md) – Stand, nächste Schritte, Diagnose-Fallen, Messwerte
- [docs/midifilter.md](docs/midifilter.md) – die Mac-App MidiFilter und das gemessene
  Verhalten der EZ-AG

## Lizenzen

- reSID steht unter der GPL-2.0-or-later ([Firmware/lib/reSID/COPYING](Firmware/lib/reSID/COPYING)).
  Synth-Firmware, App und Plug-in binden es ein; wer sie weitergibt, muss den Quelltext
  unter der GPL mitgeben. Die reine Filter-Firmware bindet reSID nicht ein.
- Das Plug-in nutzt JUCE 8 und steht damit unter der AGPLv3.
- Der USB-Transport stammt aus ESP32_Host_MIDI von Saulo Veríssimo, MIT
  ([Firmware/src/USBConnection.LICENSE](Firmware/src/USBConnection.LICENSE)).
