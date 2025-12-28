# Side Raise Tracker - Raspberry Pi

Een pose estimation systeem voor het tellen van side raises herhalingen met voortgangsrapportage.

## Functies

- ✅ Real-time pose detection met MediaPipe
- ✅ Automatische herhalingen teller (alleen >90 graden)
- ✅ Aparte tracking voor linker en rechter arm
- ✅ Training sessie opslag in JSON formaat
- ✅ Uitgebreide voortgangsrapportage met grafieken
- ✅ Geoptimaliseerd voor Raspberry Pi

## Installatie

### Stap 1: Installeer vereiste packages

```bash
pip install opencv-python mediapipe matplotlib numpy
```

Of gebruik het requirements bestand:

```bash
pip install -r requirements.txt
```

### Stap 2: Camera configuratie

Zorg dat je Raspberry Pi camera is ingeschakeld:

```bash
sudo raspi-config
# Ga naar Interface Options > Camera > Enable
```

## Gebruik

### 1. Training uitvoeren

Start de side raise tracker:

```bash
python3 side_raise_tracker.py
```

**Instructies tijdens training:**
- Sta voor de camera met je hele lichaam zichtbaar
- Voer side raises uit met je armen
- Een herhaling wordt geteld wanneer je arm **boven de 90 graden** komt
- Het scherm toont:
  - Real-time hoek van beide armen (groen = >90°, rood = <90°)
  - Aantal herhalingen per arm
  - Totaal aantal herhalingen
- Druk op **'q'** om te stoppen en de sessie op te slaan

### 2. Voortgangsrapport bekijken

Genereer een rapport van je trainingen:

```bash
python3 training_rapport.py
```

**Opties in het rapport menu:**
1. **Tekstuele samenvatting** - Overzicht van al je trainingen
2. **Voortgangsgrafieken** - Visuele weergave van je progressie
3. **Statistische grafieken** - Diepgaande analyse
4. **Volledig rapport** - Alles in één keer

## Grafieken Uitleg

### Voortgangsgrafieken
1. **Totaal Herhalingen per Training** - Met trendlijn
2. **Linker vs Rechter Arm** - Vergelijking tussen beide armen
3. **Laatste 10 Trainingen** - Gedetailleerd overzicht

### Statistieken
1. **Verdeling Herhalingen** - Histogram met gemiddelde
2. **Links vs Rechts Totaal** - Taartdiagram
3. **Voortschrijdend Gemiddelde** - 3-sessie gemiddelde
4. **Top 5 Beste Trainingen** - Jouw beste prestaties

## Data Opslag

Alle trainingsdata wordt opgeslagen in `training_data.json`:

```json
[
    {
        "datum": "2024-12-28",
        "tijd": "14:30:15",
        "linker_arm_herhalingen": 12,
        "rechter_arm_herhalingen": 10,
        "totaal_herhalingen": 22
    }
]
```

## Tips voor Beste Resultaten

1. **Verlichting**: Zorg voor goede verlichting, geen tegenlicht
2. **Positie**: Sta op 1.5-2 meter van de camera
3. **Zichtbaarheid**: Houd je hele lichaam in beeld (hoofd tot knieën)
4. **Kleding**: Draag contrasterende kleding voor betere detectie
5. **Achtergrond**: Gebruik een eenvoudige achtergrond zonder afleiding
6. **Vorm**: Houd je arm gestrekt tijdens de side raise voor accurate hoekmetingen

## Technische Details

### Hoekberekening
De hoek wordt berekend tussen:
- Schouder (shoulder landmark)
- Elleboog (elbow landmark)
- Heup (hip landmark)

Een herhaling wordt geteld wanneer deze hoek **boven de 90 graden** komt.

### Camera Instellingen
- Resolutie: 640x480 (geoptimaliseerd voor Raspberry Pi)
- Frame wordt horizontaal gespiegeld voor natuurlijke beweging
- Minimum detection confidence: 0.5
- Minimum tracking confidence: 0.5

## Probleemoplossing

**Camera wordt niet gevonden:**
```bash
# Test de camera
raspistill -o test.jpg
```

**Lage framerate:**
- Sluit andere toepassingen
- Overweeg een lagere resolutie
- Zorg voor goede koeling van de Raspberry Pi

**MediaPipe errors:**
```bash
# Herinstalleer MediaPipe
pip uninstall mediapipe
pip install mediapipe
```

**Geen herhalingen worden geteld:**
- Controleer of je hele arm zichtbaar is
- Zorg dat je arm boven de 90 graden komt
- Verhoog de verlichting

## Systeemvereisten

- Raspberry Pi 3B+ of nieuwer (aangeraden: Pi 4)
- Raspberry Pi Camera Module of USB webcam
- Python 3.7+
- 1GB+ vrij RAM
- Raspbian/Raspberry Pi OS

## Licentie

Voor gebruik in fysiotherapie en persoonlijke training doeleinden.

## Credits

Ontwikkeld met:
- MediaPipe (Google) voor pose detection
- OpenCV voor camera en beeldverwerking
- Matplotlib voor data visualisatie
