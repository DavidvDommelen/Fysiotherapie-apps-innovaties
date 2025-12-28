# 🚀 Snelstart Gids - Side Raise Tracker

## Installatie in 3 stappen

### 1️⃣ Installeer de benodigde software

```bash
pip install -r requirements.txt
```

### 2️⃣ Test met voorbeelddata

Om direct een rapport te zien zonder eerst te trainen:

```bash
# Kopieer voorbeelddata
cp training_data_voorbeeld.json training_data.json

# Genereer rapport
python3 training_rapport.py
# Kies optie 4 voor volledig rapport
```

### 3️⃣ Start je eerste training

```bash
python3 side_raise_tracker.py
```

- Sta voor de camera
- Voer side raises uit (armen boven 90° = herhaling!)
- Druk 'q' om te stoppen

---

## 📊 Gebruik Overzicht

### Training doen
```bash
python3 side_raise_tracker.py
```
**Wat zie je:**
- Real-time hoeken van beide armen
- Groen = >90° (goede herhaling!)
- Rood = <90° (niet geteld)
- Live herhalingen teller

### Voortgang bekijken
```bash
python3 training_rapport.py
```
**Menu opties:**
1. Samenvatting → Snelle tekst met statistieken
2. Voortgangsgrafieken → 3 grafieken over tijd
3. Statistische grafieken → Diepgaande analyse
4. Volledig rapport → Alles!

---

## 💡 Tips

### Voor beste pose detectie:
- ✅ Hele lichaam in beeld (hoofd tot knieën)
- ✅ 1.5-2 meter van camera
- ✅ Goede verlichting
- ✅ Eenvoudige achtergrond

### Voor accurate telling:
- ✅ Arm volledig strekken tijdens side raise
- ✅ Arm boven 90° tillen (schouder-naar-heup hoek)
- ✅ Gecontroleerde bewegingen
- ✅ Beide armen in beeld houden

---

## 📁 Bestanden Overzicht

| Bestand | Functie |
|---------|---------|
| `side_raise_tracker.py` | 🎥 Hoofdprogramma voor training |
| `training_rapport.py` | 📊 Rapport generator |
| `training_data.json` | 💾 Jouw trainingsdata (automatisch gemaakt) |
| `requirements.txt` | 📦 Benodigde Python packages |
| `README_side_raises.md` | 📖 Volledige documentatie |

---

## ⚙️ Raspberry Pi Specifiek

### Performance optimalisatie:
```bash
# Als je lage framerate hebt, pas resolutie aan in side_raise_tracker.py:
# Regel 12-13:
self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 480)   # Was 640
self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 360)  # Was 480
```

### Camera test:
```bash
# Test of camera werkt:
raspistill -o test.jpg
```

---

## 🎯 Voorbeeld Workflow

**Week 1:**
```bash
# Maandag
python3 side_raise_tracker.py  # Training 1
# Doe je oefeningen, druk 'q' als je klaar bent

# Woensdag
python3 side_raise_tracker.py  # Training 2

# Vrijdag
python3 side_raise_tracker.py  # Training 3
python3 training_rapport.py    # Bekijk je voortgang!
```

**Elke week:**
- Train 2-3x per week
- Bekijk elke week je voortgang
- Probeer je totaal aantal herhalingen te verhogen
- Check de trendlijn in de grafieken

---

## 🆘 Hulp Nodig?

**Geen herhalingen geteld?**
→ Controleer of je arm boven 90° komt (zie groene tekst op scherm)

**Camera werkt niet?**
→ `sudo raspi-config` → Interface Options → Camera → Enable

**Programma loopt traag?**
→ Verlaag resolutie (zie Performance optimalisatie)

**Grafieken worden niet getoond?**
→ Zorg dat je een X-server hebt (normaal op Raspberry Pi OS Desktop)

---

## 📈 Voortgang Volgen

Je trainingsdata wordt automatisch opgeslagen. Elke keer dat je traint:

1. ✅ Data wordt toegevoegd aan `training_data.json`
2. ✅ Rapport toont je verbetering
3. ✅ Grafieken laten trendlijnen zien
4. ✅ Beste prestaties worden bijgehouden

**Doel:** Zie je trendlijn omhoog gaan! 📈

---

Succes met trainen! 💪
