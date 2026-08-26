# 🍳 RezeptFaden – TikTok Recipe AI

> **Verwandle chaotische, hektische TikTok-Kochvideos in perfekt strukturierte Rezepte mit klarem Roten Faden, genauen Mengenangaben, Alternativen & interaktivem Koch-Modus.**

---

## ✨ Features

- 🔗 **TikTok-Link Analyse:** TikTok URLs (inkl. `vm.tiktok.com/...` Kurzlinks) direkt analysieren.
- 📹 **Video-Upload:** Beliebige Kochvideos (MP4, MOV, WebM) per Drag & Drop hochladen.
- 🧠 **Multimodale KI (Google Gemini 1.5 / 2.0 Flash):**
  - 👁️ **Video-Analyse:** Erkennt Schnitttechniken, Pfannentemperatur, Ofenanzeigen (OCR) und Garzustände.
  - 👂 **Audio-Analyse:** Hört gesprochene Creator-Geheimtipps und mündliche Mengenangaben.
  - 📝 **Caption & Bio:** Integriert Hashtags, Beschreibungen und Kommentare.
- 🎯 **Der Rote Faden (Schritt-für-Schritt):** Chronologisch sortierte Schritte mit visuellen Hinweisen („Woran sieht man es?“), Kochzeiten und Profi-Tipps.
- ⚖️ **Portionsrechner:** Mengenangaben in Echtzeit für 1, 2, 4 oder 6+ Personen neu berechnen.
- 🔄 **Smarte Alternativen & Diäten:**
  - 🌿 100% Vegan & Vegetarisch
  - 🌾 Glutenfrei
  - 🥛 Laktosefrei
  - 🥫 Vorratskammer-Ersatz (was tun, wenn eine Zutat fehlt?)
- 👨‍🍳 **Interaktiver Vollbild-Kochmodus:**
  - Große, übersichtliche Schrittkarten fürs Smartphone/Tablet in der Küche.
  - Integrierte Koch-Timer mit Audio-Gong (Web Audio API).
  - Fortschrittsanzeige & Tastatur-Steuerung (Pfeiltasten, Leertaste).
- 📋 **Einkaufsliste:** Mit einem Klick für WhatsApp kopieren oder als PDF drucken.
- 🔥 **Virale Demo-Rezepte:** Sofortiges Testen bekannter Hits (*Baked Feta Pasta*, *10-Minuten Chili Oil Ramen*, *Crispy Salmon Rice Bowl*).

---

## 🚀 Schnellstart

### 1. Server starten
```bash
cd C:\Users\cangu\.gemini\antigravity-ide\scratch\tiktok-recipe-ai
python server/app.py
```

### 2. Im Browser öffnen
Öffne [http://localhost:3000](http://localhost:3000) im Browser.

### 3. (Optional) Gemini API Key hinterlegen
Für die **Live-Analyse eigener neuer Videos** klicke oben rechts auf **⚙️ API Key** und trage deinen kostenlosen [Google AI Studio API Key](https://aistudio.google.com/app/apikey) ein.

---

## 📁 Projektstruktur

```
tiktok-recipe-ai/
├── README.md
├── package.json
├── uploads/                     # Temporäre Video-Uploads
├── server/
│   ├── app.py                  # Flask REST API & Web Server
│   ├── gemini_analyzer.py      # Multimodale Video & Audio KI Integration
│   ├── tiktok_resolver.py      # TikTok Video- & Metadaten-Scraper (yt-dlp + oEmbed)
│   └── presets.py              # Virale Demo-Rezepte
└── public/
    ├── index.html              # Modernes User Interface
    ├── style.css               # Dark-Mode Glassmorphism Design
    └── app.js                  # Frontend State & Kochmodus-Logik
```
