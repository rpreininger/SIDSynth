// Das 4,3″-Display des Guition-Boards (480×272).
//
// Zwei Bilder im Betrieb, dazu eine Seite für Arbeiten an der Hardware:
//   Tafel     — im Konzert die vierte Tafel: das 32×16-Bild vom Tab5, jeder Punkt als
//               Block von 15×15 Pixeln (480×240, oben und unten 16 Pixel schwarz)
//   SID-Seite — Platz und Name des Presets, die drei Live-Regler, Pegel, MIDI, Netz
//   MIDI-Diagnose — nur auf Befehl (`screen midi`), siehe unten
// Die SID-Seite erscheint, sobald jemand an einem Encoder dreht oder drückt, und
// bleibt vier Sekunden nach dem letzten Dreh. Kommt seit zwei Sekunden kein Bild vom
// Tab5 (Probe, kein Konzert), bleibt sie ganz stehen.
//
// Das Gerät zeigt zum Publikum; der Gitarrist schaut von der anderen Seite drauf. Für
// ihn wird die SID-Seite um 180° gedreht, die Tafel bleibt richtig herum fürs Publikum
// (einstellbar mit set_flip, an der Konsole `flip`).
//
// Gezeichnet wird in einer eigenen Aufgabe auf Kern 0; loop() reicht nur den Stand
// herüber (set_view). Auf Geräten ohne Display sind alle Aufrufe leer.

#pragma once

#include <stddef.h>
#include <stdint.h>

namespace synth {
namespace display {

/// Was die SID-Seite zeigt. loop() füllt es aus, die Anzeige-Aufgabe zeichnet nur, was
/// sich gegenüber dem letzten Bild geändert hat.
/// Ohne Voreinstellungen, damit memset/memcmp darauf erlaubt sind — vor dem Ausfüllen
/// mit memset leeren (auch die Füllbytes), set_view() vergleicht byteweise.
struct View {
    int slot;          // ab 0
    char name[24];
    bool dirty;
    uint8_t knob[3];   // Index in kParams
    int16_t value[3];  // Rohwert
    int16_t peak;      // höchster Ausschlag der letzten Sekunde, bis 32767
    bool midi;         // gerade MIDI empfangen
    bool encoders;     // Encoder-Board da
    char net[24];      // IP-Adresse oder Name des eigenen WLAN
};

void begin();
void set_view(const View& view);

/// Jemand hat am Encoder gedreht oder gedrückt: SID-Seite zeigen.
void wake();

enum class Mode : uint8_t { Auto, Sid, Panel, Colors, Midi };
/// Für Tests an der Konsole (`screen ...`); Auto ist der Normalbetrieb.
void set_mode(Mode mode);
Mode mode();
bool present();

/// MIDI-Diagnose (`screen midi`): Pegel der DIN-Leitung, Stand des Wächters und die
/// letzten Nachrichten — zum Löten und Prüfen der Verdrahtung, ohne Rechner. Steht
/// richtig herum (wie die Tafel). loop() reicht den Stand herüber.
struct MidiStatus {
    bool stuck;             // der Wächter hat den Eingang gesperrt
    uint16_t low_permille;  // Anteil der letzten vollen Sekunde auf 0 V
    uint32_t trips;         // so oft gesperrt seit dem Start
    uint32_t messages;      // durchgelassene Nachrichten seit dem Start
};
/// Der RX-Pin, dessen Pegel die Seite live zeigt; -1 = kein DIN-Eingang.
void set_midi_pin(int pin);
void set_midi_status(const MidiStatus& status);
/// Eine empfangene Nachricht, roh (vor dem EZ-AG-Filter). kind wie midifilter::MessageKind.
void midi_message(uint8_t channel, uint8_t kind, uint8_t data1, uint8_t data2);

/// Welche Bilder um 180° gedreht erscheinen (Bits). Vor begin() setzen, damit schon die
/// Farbprobe richtig herum steht; später gesetzt, zeichnet die Anzeige alles neu.
constexpr uint8_t kFlipSid = 1;    // SID-Seite (für den Gitarristen)
constexpr uint8_t kFlipPanel = 2;  // Tafel und Farbprobe (fürs Publikum)
void set_flip(uint8_t flags);
uint8_t flip();

/// Was das Zeichnen kostet (Kern 0, für `stat`): Anteil der letzten vollen Sekunde, den
/// die Anzeige-Aufgabe gezeichnet hat, Bilder in dieser Sekunde, das langsamste Bild seit
/// dem Start (ein voller Seitenwechsel ist das teuerste).
struct Stats {
    float busy;
    uint16_t frames;
    float worst_ms;
};
Stats stats();

}  // namespace display
}  // namespace synth
