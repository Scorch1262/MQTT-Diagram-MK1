# Changelog

Alle nennenswerten Änderungen an diesem Projekt werden hier dokumentiert.
Das Format orientiert sich an [Keep a Changelog](https://keepachangelog.com/de/),
die Versionierung an [Semantic Versioning](https://semver.org/lang/de/).

## [1.6.0] – 2026-12-02

### Hinzugefügt
- **Web-App-Symbol für iPad/iPhone**: Wird die Seite in Safari über
  „Teilen → Zum Home-Bildschirm" gespeichert, erscheint jetzt ein passendes
  Symbol (mehrfarbige Mindmap mit türkisem Broker-Knoten und Marker) statt
  eines Seiten-Screenshots. Dazu:
  - `static/icons/` mit apple-touch-icon (180/167/152/120 px), Favicon,
    192/512-px-Symbolen und einer „maskable"-Variante;
  - `static/manifest.webmanifest` (Name „MQTT Mindmap", dunkler Hintergrund);
  - Meta-Tags im `<head>` (Web-App-Modus ohne Safari-Leiste, Titel
    „MQTT Mindmap", Theme-Farbe);
  - Server-Routen `/apple-touch-icon.png`, `/apple-touch-icon-precomposed.png`
    und `/favicon.ico`, da iOS diese Standardpfade teils direkt abfragt.
  - `packaging/make_icons.py` erzeugt alle Symbole neu (benötigt Pillow).

## [1.5.1] – 2026-10-03

### Geändert
- Ring-Ansicht auf den Darstellungsaufbau der Vorlage (MQTT-Monitor-Dashboard-MK1,
  `draw()`) korrigiert: Broker in der Mitte (amber/rot nach Verbindungsstatus),
  Innenring bei 28 %, Außenring bei 46 % (+0,15 rad), Kanten nur zwischen
  benachbarten Ringen, Farbschema Türkis/Amber/Grau. Der Innenring zeigt mangels
  Client-Daten (externer Broker) die obersten Themenzweige.

## [1.5.0] – 2026-10-03

### Hinzugefügt
- Umschaltbare **Ring-Ansicht** (Buttons „Mindmap" / „Ring") als Alternative zur
  radialen Mindmap; Sichtbarkeit der Ansichten über CSS-Klasse `view-hidden`
  (SVG spiegelt `.hidden` nicht zuverlässig).

## [1.4.0] – 2026-08-28

### Hinzugefügt
- Ast-Dicke im Mindmap-Diagramm ist jetzt abhängig von der Anzahl der
  Sub-Topics, die von einem Knoten abzweigen: Äste zu Knoten mit vielen
  (verschachtelten) Unterknoten werden dicker gezeichnet als Äste zu
  einzelnen Blatt-Topics. Skalierung erfolgt mit einer Quadratwurzel-Skala
  (`d3.scaleSqrt`, Bereich 1,6–10 px), damit auch sehr große Zweige die
  kleinen nicht optisch verschwinden lassen.

## [1.3.1] – 2026-08-28

### Behoben
- `main.py` importierte `webbrowser` bisher fest auf Modulebene. Auf
  schlanken OpenWrt-/Router-Python-Installationen (z.B. GL.iNet Brume 2),
  wo `opkg` die Standardbibliothek in viele Einzelpakete aufteilt und
  `webbrowser` fehlt, führte das selbst bei `DASHBOARD_OPEN_BROWSER=0`
  zu einem `ModuleNotFoundError` beim Start. Der Import erfolgt jetzt
  lokal innerhalb der Browser-Öffnen-Funktion und ist zusätzlich per
  `try/except` abgesichert – ein fehlendes Modul verhindert den Start
  nicht mehr.

## [1.3.0] – 2026-08-28

### Hinzugefügt
- `main.py` unterstützt jetzt Umgebungsvariablen für den headless-Betrieb
  (z.B. auf OpenWrt-Routern): `DASHBOARD_HOST` (Bindung, z.B. `0.0.0.0`
  für Netzwerkzugriff), `DASHBOARD_PORT` (fester Port statt automatischer
  Suche) und `DASHBOARD_OPEN_BROWSER=0` (kein automatisches Browser-Öffnen
  auf Geräten ohne grafische Oberfläche).
- Neue Anleitung `docs/INSTALL_GL-MT2500A.md`: detaillierte
  Installationsschritte für den Betrieb auf einem GL.iNet Brume 2
  (GL-MT2500A) inkl. Autostart über ein OpenWrt-Init-Skript (procd).

## [1.2.0] – 2026-08-28

### Hinzugefügt
- macOS: Beim Start der `.app` öffnet sich jetzt automatisch ein
  sichtbares **Terminal-Fenster**, in dem das Programm läuft. Grund:
  macOS zeigt Konsolenausgaben von App-Bundles sonst nicht sichtbar an,
  wodurch die Anwendung nur über die Aktivitätsanzeige zu beenden war.
  Jetzt reicht STRG+C oder das Schließen des Terminal-Fensters.
- Neue Datei `packaging/macos/launch_in_terminal.sh`: kleines
  Wrapper-Skript, das im GitHub-Actions-Workflow anstelle der eigentlichen
  Binärdatei in `Contents/MacOS/` eingesetzt wird und per AppleScript ein
  Terminal-Fenster mit der eigentlichen Anwendung öffnet.

## [1.1.0] – 2026-08-28

### Geändert
- Layout von horizontalem Baum auf **radiales Layout** umgestellt: alle
  Zweige breiten sich sternförmig in alle Richtungen vom Broker-Knoten
  (Wurzel, jetzt in der Bildschirmmitte) aus.
- Jeder Hauptzweig (1. Ebene unter dem Broker) erhält automatisch eine
  eigene, konsistente Farbe (`d3.interpolateRainbow`); alle Unterknoten
  eines Zweigs übernehmen dessen Farbe mit leichter Aufhellung nach Tiefe.
  Äste (Linien) sind entsprechend in der Farbe ihres Zielknotens gefärbt.

### Behoben
- CSS-Regeln für ausgewählte/gesuchte Knoten (`selected`, `highlight`)
  nutzen jetzt `!important`, damit sie die pro Zweig dynamisch gesetzte
  Füllfarbe (Inline-Style) korrekt überschreiben.

## [1.0.0] – 2026-08-28

### Hinzugefügt
- Erste Version: lokaler Webserver (Flask + SocketIO) mit MQTT-Anbindung
  (paho-mqtt), der eingehende Topics/Nachrichten als wachsende
  D3-Mindmap (horizontaler Baum) darstellt.
- Marker-Animation: neue Nachrichten wandern vom betroffenen Topic-Knoten
  den Ast entlang zum Broker-Knoten.
- Detailanzeige (Topic, Payload, QoS, Retain, Zähler, Zeitstempel),
  Nachrichtenverlauf, Such-/Hervorhebungsfunktion, Zoom/Pan.
- PyInstaller-Spezifikation sowie GitHub-Actions-Workflow zum Bauen von
  Windows-`.exe` und macOS-`.app`.
