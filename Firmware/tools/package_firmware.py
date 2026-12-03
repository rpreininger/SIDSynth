"""Packt die gebaute Guition-Firmware in ein ZIP zum Weitergeben, ohne PlatformIO.

    cd Firmware
    pio run -e guition
    python tools/package_firmware.py            → ../dist/SIDSynth-guition-<datum>-<commit>.zip

Im ZIP: die vier Abbilder mit ihren Adressen, flash.bat (Windows), flash.sh (Mac/Linux)
und LIESMICH.txt. Geflasht wird mit esptool (`pip install esptool`) oder im Browser.
Die Presets (LittleFS ab 0x310000) und die Einstellungen (NVS bei 0x9000) schreibt keine
der beiden Varianten — nur ein „Erase Flash“ würde sie löschen.
"""
import datetime
import pathlib
import subprocess
import sys
import zipfile

ENV = "guition"
HERE = pathlib.Path(__file__).resolve().parent.parent  # Firmware/
BUILD = HERE / ".pio" / "build" / ENV
FRAMEWORK = pathlib.Path.home() / ".platformio" / "packages" / "framework-arduinoespressif32"

# Wie PlatformIO für dieses Board flasht (platformio-build.py, builder/main.py):
# memory_type qio_opi → Modus dio, 80 MHz, 4 MB.
FLASH_ARGS = "--flash_mode dio --flash_freq 80m --flash_size 4MB"
IMAGES = [  # Adresse, Name im ZIP, Quelle
    ("0x0", "bootloader.bin", BUILD / "bootloader.bin"),
    ("0x8000", "partitions.bin", BUILD / "partitions.bin"),
    ("0xe000", "boot_app0.bin", FRAMEWORK / "tools" / "partitions" / "boot_app0.bin"),
    ("0x10000", "firmware.bin", BUILD / "firmware.bin"),
]
FULL = " ".join(f"{addr} {name}" for addr, name, _ in IMAGES)


def git(*args):
    return subprocess.run(["git", *args], cwd=HERE, capture_output=True, text=True,
                          encoding="utf-8").stdout.strip()


FLASH_BAT = r"""@echo off
rem SID-Synth auf das Guition flashen.  flash.bat COM15        nur das Programm (Update)
rem                                     flash.bat COM15 voll   alles ausser Presets/Einstellungen
rem Braucht Python mit esptool:  pip install esptool
cd /d "%~dp0"
if "%~1"=="" (
  echo Aufruf: flash.bat COMx [voll]
  echo Den COM-Port zeigt der Geraete-Manager unter "Anschluesse" ^(USB Serial Device^).
  exit /b 1
)
if /i "%~2"=="voll" (
  python -m esptool --chip esp32s3 --port %1 --baud 921600 write_flash -z {FLASH_ARGS} {FULL}
) else (
  python -m esptool --chip esp32s3 --port %1 --baud 921600 write_flash -z 0x10000 firmware.bin
)
""".replace("{FLASH_ARGS}", FLASH_ARGS).replace("{FULL}", FULL)

FLASH_SH = """#!/bin/sh
# SID-Synth auf das Guition flashen.  ./flash.sh /dev/cu.usbmodem1101        nur das Programm
#                                     ./flash.sh /dev/cu.usbmodem1101 voll   alles ausser Presets
# Braucht Python mit esptool:  pip3 install esptool
cd "$(dirname "$0")" || exit 1
if [ -z "$1" ]; then
  echo "Aufruf: ./flash.sh <port> [voll]   (Port: ls /dev/cu.usbmodem*)"
  exit 1
fi
if [ "$2" = "voll" ]; then
  exec python3 -m esptool --chip esp32s3 --port "$1" --baud 921600 write_flash -z {FLASH_ARGS} {FULL}
else
  exec python3 -m esptool --chip esp32s3 --port "$1" --baud 921600 write_flash -z 0x10000 firmware.bin
fi
""".replace("{FLASH_ARGS}", FLASH_ARGS).replace("{FULL}", FULL)

README = """SID-Synth – Firmware für das Guition JC4827W543
================================================

Stand: {date}, Commit {commit} ({branch}){dirty}
Zuletzt: {subject}

Das Gerät hängt per USB-C am Rechner (USB-Serial-JTAG des ESP32-S3, kein Treiber nötig).
Presets und Einstellungen (Encoder-Belegung, Display-Montage, WLAN-Daten) bleiben beim
Flashen erhalten. Trotzdem vorher sichern: im Editor ganz oben „Alle Presets →
Sichern (herunterladen)“.

Variante A – im Browser (Chrome oder Edge, nichts installieren)
---------------------------------------------------------------
1. https://espressif.github.io/esptool-js/ öffnen.
2. Baudrate 921600, „Connect“, den Port des Geräts wählen.
3. Für ein Update genügt eine Zeile: Flash Address 0x10000, Datei firmware.bin.
   Für ein frisches Gerät alle vier Zeilen:
{table}
4. „Program“. Danach startet das Gerät neu (sonst kurz USB ab- und anstecken).
   NICHT „Erase Flash“ drücken – das löscht Presets und Einstellungen.

Variante B – esptool auf der Kommandozeile
------------------------------------------
Einmal: pip install esptool   (Mac: pip3 install esptool)

Windows:   flash.bat COM15          Update (nur firmware.bin)
           flash.bat COM15 voll     alle vier Abbilder
Mac/Linux: ./flash.sh /dev/cu.usbmodem1101 [voll]

Von Hand: python -m esptool --chip esp32s3 --port <PORT> --baud 921600 write_flash -z \\
          {flash_args} {full}

Findet esptool das Gerät nicht: BOOT-Taste halten, RESET kurz drücken, BOOT loslassen,
dann noch einmal.

Danach
------
WLAN „SID-Synth“, Passwort sid12345, Editor unter http://192.168.4.1 (oder
http://sid.local). Auf dem iPhone die Adresse mit http:// eingeben.
"""


def main():
    missing = [str(src) for _, _, src in IMAGES if not src.is_file()]
    if missing:
        sys.exit("Fehlt (erst `pio run -e guition`):\n  " + "\n  ".join(missing))

    commit = git("rev-parse", "--short", "HEAD") or "unbekannt"
    dirty = bool(git("status", "--porcelain", "--untracked-files=no"))
    if dirty:
        print("Achtung: ungespeicherte Änderungen im Arbeitsverzeichnis – das Paket heißt "
              "deshalb …-geaendert.zip", file=sys.stderr)
    built = datetime.datetime.fromtimestamp((BUILD / "firmware.bin").stat().st_mtime)
    stamp = built.strftime("%Y-%m-%d")
    name = f"SIDSynth-{ENV}-{stamp}-{commit}" + ("-geaendert" if dirty else "")

    table = "\n".join(f"     {addr:<8} {file}" for addr, file, _ in IMAGES)
    readme = README.format(date=built.strftime("%d.%m.%Y %H:%M"), commit=commit,
                           branch=git("rev-parse", "--abbrev-ref", "HEAD"),
                           dirty=", mit ungespeicherten Änderungen" if dirty else "",
                           subject=git("log", "-1", "--format=%s"), table=table,
                           flash_args=FLASH_ARGS, full=FULL)

    dist = HERE.parent / "dist"
    dist.mkdir(exist_ok=True)
    target = dist / f"{name}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for _, file, src in IMAGES:
            z.write(src, f"{name}/{file}")
        z.writestr(f"{name}/LIESMICH.txt", readme.replace("\n", "\r\n"))
        z.writestr(f"{name}/flash.bat", FLASH_BAT.replace("\n", "\r\n"))
        info = zipfile.ZipInfo(f"{name}/flash.sh", built.timetuple()[:6])
        info.external_attr = 0o100755 << 16  # ausführbar nach dem Entpacken am Mac
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, FLASH_SH)
    print(target)


if __name__ == "__main__":
    main()
