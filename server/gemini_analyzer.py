# -*- coding: utf-8 -*-
"""
Gemini Multimodal Recipe Analyzer.
Verarbeitet Video-Dateien, Audio-Spuren und TikTok-Beschreibungen
mit Google Gemini 1.5/2.0 Flash / Pro.
"""

import os
import json
import time
import logging
import google.generativeai as genai

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

RECIPE_SYSTEM_PROMPT = """
Du bist ein weltklasse Chefkoch und Food-Experte, spezialisiert darauf, chaotische, schnelle TikTok-Kochvideos in perfekt strukturierte, leicht verständliche Rezepte mit einem glasklaren „Roten Faden“ zu verwandeln.

Deine Aufgabe:
1. Analysiere das Video, die Audiospur (gesprochene Anweisungen & Tipps), On-Screen-Texte (z. B. Ofentemperaturen, Mengeneinblendungen) und die Caption/Bio.
2. Bringe Ordnung in das Chaos: Chronologische, logische Schritte von der Vorbereitung bis zum Servieren.
3. Mengenangaben standardisieren: TikTok-Videos sagen oft nur "ein Schuss", "etwas Käse", "eine Handvoll". Übersetze das in genaue, realistische metrische Mengenangaben (Gramm, Milliliter, Esslöffel, Stück).
4. Erstelle Alternativen & Diätoptionen: Was tun, wenn eine Zutat im Vorratsschrank fehlt? Wie macht man es vegan, laktosefrei oder glutenfrei?
5. Decke Geheimtipps & typische Fehler auf: Was wurde im schnellen Videoschnitt vielleicht ausgelassen oder nur kurz gezeigt?

Antworte IMMER im folgenden gültigen JSON-Format (keine Markdown-Umrandung wie ```json, nur das reine JSON-Objekt):
{
  "title": "Titel des Rezepts (prägnant & ansprechend)",
  "description": "Kurze, appetitanregende Zusammenfassung des Gerichts und worum es in diesem TikTok geht.",
  "difficulty": "Sehr einfach" | "Einfach" | "Mittel" | "Anspruchsvoll",
  "prepTime": "z.B. 10 Min.",
  "cookTime": "z.B. 20 Min.",
  "totalTime": "z.B. 30 Min.",
  "servings": 2,
  "tags": ["Pasta", "Quick", "Viral", ...],
  "nutrition": {
    "calories": "ca. 550 kcal",
    "protein": "ca. 25 g",
    "carbs": "ca. 60 g",
    "fat": "ca. 20 g"
  },
  "tiktokAnalysisHighlights": [
    "👁️ Video-Analyse: Was wurde visuell erkannt (z. B. Pfannentemperatur, Schnitttechnik)",
    "👂 Audio-Transkription: Welche geheimen Tipps hat der Creator gesagt",
    "📝 Caption & Text: Wichtige Notizen aus der Beschreibung"
  ],
  "ingredients": [
    {
      "id": "eindeutige_id",
      "name": "Zutatenname (z. B. Feta, Knoblauch, Olivenöl)",
      "amount": 200,
      "unit": "g" | "ml" | "EL" | "TL" | "Zehen" | "Stück" | "Prise" | "Handvoll",
      "category": "Gemüse" | "Käse & Milchprodukte" | "Pasta & Getreide" | "Fleisch & Fisch" | "Öle & Gewürze" | "Saucen & Würzmittel" | "Kräuter" | "Sonstiges",
      "notes": "Ergänzender Hinweis (z.B. 'fein gewürfelt' oder 'zimmerwarm')"
    }
  ],
  "steps": [
    {
      "stepNumber": 1,
      "title": "Schritt-Titel (z. B. Gemüse vorbereiten & anbraten)",
      "durationMinutes": 5,
      "timerSeconds": 300,
      "category": "Vorbereitung" | "Zubereitung" | "Kochen" | "Backen" | "Finish & Servieren",
      "instruction": "Detaillierte, klare Anleitung mit präzisen Handgriffen ohne Hektik.",
      "visualCues": "Woran sieht man, dass der Schritt fertig ist (z. B. 'bis die Zwiebeln glasig sind und duften')",
      "chefTips": "Profi-Tipp für ein perfektes Ergebnis",
      "isKeyStep": true
    }
  ],
  "dietaryAlternatives": {
    "vegan": "Wie man das Rezept 100% pflanzlich zubereitet",
    "vegetarian": "Falls Fleisch/Fisch enthalten ist, pflanzliche Alternative",
    "glutenFree": "Glutenfreie Alternativen für Mehl/Pasta/Saucen",
    "lactoseFree": "Laktosefreie Alternativen für Milchprodukte",
    "lowCarb": "Low-Carb Variante",
    "pantry": "Was tun, wenn eine Hauptzutat nicht im Haus ist? (Beste Vorratskammer-Ersatzstoffe)"
  },
  "chefPitfalls": [
    "⚠️ Typischer Fehler 1: Was man auf keinen Fall tun sollte (z. B. Knoblauch verbrennen lassen)",
    "⚠️ Typischer Fehler 2: Warum TikTok-Rezepte oft scheitern und wie man es richtig macht"
  ]
}
"""


def clean_json_text(text: str) -> str:
    """Sicherheitsnetz-Fallback: Entfernt Markdown Codeblocks ```json ... ``` falls vorhanden.
    Wird normalerweise durch response_mime_type='application/json' überflüssig,
    bleibt aber als Guard für Modelle, die Structured Output nicht unterstützen."""
    text = text.strip()
    if text.startswith("```json"):
        text = text[7:]
    elif text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    return text.strip()


def analyze_with_gemini(video_path: str = None, tiktok_metadata: dict = None, api_key: str = None) -> dict:
    """
    Analysiert Video und Metadaten über Google Gemini.
    """
    key = api_key or os.getenv("GEMINI_API_KEY")
    if not key:
        raise ValueError("Kein Gemini API Key vorhanden. Bitte API Key in den Einstellungen oder als GEMINI_API_KEY hinterlegen.")

    genai.configure(api_key=key)

    # Bevorzugte Modelle der Gemini Generation
    candidate_models = ["gemini-2.5-flash", "gemini-flash-latest", "gemini-3.7-flash", "gemini-2.5-pro", "gemini-1.5-flash"]
    
    # Multimodaler Prompt Inhalt
    contents = []
    uploaded_file = None

    try:
        # Wenn Videodatei vorhanden ist, lade sie hoch
        if video_path and os.path.exists(video_path):
            try:
                logger.info(f"Lade Video zur Gemini File API hoch: {video_path}")
                uploaded_file = genai.upload_file(path=video_path)
                
                # Warten bis Video verarbeitet ist (Maximal ~60 Sekunden)
                max_attempts = 30
                attempts = 0
                while uploaded_file.state.name == "PROCESSING" and attempts < max_attempts:
                    logger.info("Video wird von Gemini verarbeitet...")
                    time.sleep(2)
                    uploaded_file = genai.get_file(uploaded_file.name)
                    attempts += 1

                if uploaded_file.state.name == "PROCESSING":
                    raise TimeoutError("Gemini Video-Verarbeitung hat zu lange gedauert (Timeout).")

                if uploaded_file.state.name == "FAILED":
                    logger.warning("Gemini Video-Verarbeitung fehlgeschlagen, nutze Metadaten")
                    uploaded_file = None
                else:
                    contents.append(uploaded_file)
                    logger.info(f"Video erfolgreich hochgeladen: {uploaded_file.uri}")
            except Exception as e:
                logger.warning(f"Video Upload zu Gemini fehlgeschlagen: {e}")
                uploaded_file = None

        # Text Prompt erstellen
        metadata_text = ""
        if tiktok_metadata:
            metadata_text = f"""
TIKTOK METADATEN ZUM REZEPT:
- Titel / Caption: {tiktok_metadata.get('caption', '') or tiktok_metadata.get('title', '')}
- Creator: {tiktok_metadata.get('creator', '@creator')}
- Hashtags: {', '.join(tiktok_metadata.get('extracted_tags', []))}
- URL: {tiktok_metadata.get('url', '')}
"""

        prompt = f"""
{RECIPE_SYSTEM_PROMPT}

{metadata_text}

Bitte analysiere dieses TikTok-Kochvideo bzw. die Angaben im Detail.
Erstelle ein vollständiges, strukturiertes deutsches Rezept mit genauem roten Faden, Zutaten-Grammzahlen, Zubereitungsschritten mit Timern, Alternativen und Profi-Tipps im vorgegebenen JSON-Format.
"""
        contents.append(prompt)

        # Native Structured Output Konfiguration
        generation_config = {
            "response_mime_type": "application/json",
            "temperature": 0.2
        }

        # API Aufruf mit automatischem Modell-Fallback
        response = None
        last_error = None
        for model_name in candidate_models:
            try:
                logger.info(f"Versuche Generierung mit Modell: {model_name}")
                model = genai.GenerativeModel(
                    model_name=model_name,
                    generation_config=generation_config
                )
                response = model.generate_content(contents)
                if response and response.text:
                    break
            except Exception as e:
                logger.warning(f"Modell {model_name} fehlgeschlagen: {e}")
                last_error = e

        if not response or not response.text:
            raise ValueError(f"Keine Antwort von Gemini Modellen erhalten: {last_error}")

        raw_text = response.text
        cleaned = clean_json_text(raw_text)

        recipe_data = json.loads(cleaned)
        recipe_data["creator"] = tiktok_metadata.get("creator") if tiktok_metadata else "@tiktok_creator"
        recipe_data["tiktokUrl"] = tiktok_metadata.get("url") if tiktok_metadata else ""
        if tiktok_metadata and tiktok_metadata.get("thumbnail") and not recipe_data.get("thumbnail"):
            recipe_data["thumbnail"] = tiktok_metadata["thumbnail"]
        return recipe_data

    except Exception as e:
        logger.error(f"Fehler bei der Gemini-Analyse: {e}")
        raise ValueError(f"KI-Antwort konnte nicht verarbeitet werden: {e}")

    finally:
        # Automatische Bereinigung von Cloud-Dateien
        if uploaded_file:
            try:
                logger.info(f"Lösche temporäre Cloud-Datei bei Gemini: {uploaded_file.name}")
                genai.delete_file(uploaded_file.name)
            except Exception as ex:
                logger.warning(f"Konnte Gemini Cloud-Datei nicht löschen: {ex}")
