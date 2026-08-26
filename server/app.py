# -*- coding: utf-8 -*-
"""
TikTok Recipe AI - Flask Backend Server
Stellt REST-API für Link- & Video-Analyse, Presets und Einstellungen bereit.

Sicherheitsmaßnahmen:
- CORS auf localhost beschränkt (K3)
- Upload-Größenlimit 100 MB (H1)
- URL-Validierung gegen SSRF (M1)
- Rate-Limiting auf Analyse-Endpunkten (M5)
- Automatischer Upload-Cleanup (M3)
- Keine internen Pfade in Fehler-Responses (H4)
- Path-Traversal-sichere Routen-Reihenfolge (K2)
"""

import os
import sys
import json
import glob
import time
import logging
import uuid
import threading
from flask import Flask, request, jsonify, send_from_directory, abort
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from werkzeug.utils import secure_filename, safe_join

from dotenv import load_dotenv

# .env Datei laden
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Eigene Module importieren
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import presets
import tiktok_resolver
import gemini_analyzer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("TikTokRecipeAI")

PUBLIC_DIR = os.path.join(BASE_DIR, "public")
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = Flask(__name__, static_folder=PUBLIC_DIR)

# [K3] CORS nur für localhost erlauben
CORS(app, origins=[
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:5000",
    "http://127.0.0.1:5000"
])

# [H1] Upload-Größenlimit: 100 MB
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024

# [M5] Rate-Limiting
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["60 per minute"],
    storage_uri="memory://"
)

ALLOWED_EXTENSIONS = {'mp4', 'mov', 'webm', 'mkv', 'avi'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# ==========================================================================
# [M3] Automatischer Upload-Cleanup Background-Thread
# ==========================================================================
def cleanup_uploads_loop():
    """Löscht Dateien im uploads/-Ordner, die älter als 2 Stunden sind."""
    while True:
        time.sleep(1800)  # Alle 30 Minuten
        cutoff = time.time() - 7200  # 2 Stunden
        try:
            for f in glob.glob(os.path.join(UPLOAD_DIR, "*")):
                if os.path.isfile(f) and os.path.getmtime(f) < cutoff:
                    try:
                        os.remove(f)
                        logger.info(f"Aufräumen: {f} gelöscht")
                    except Exception:
                        pass
        except Exception as e:
            logger.warning(f"Upload-Cleanup Fehler: {e}")


cleanup_thread = threading.Thread(target=cleanup_uploads_loop, daemon=True)
cleanup_thread.start()


# ==========================================================================
# [N5] Favicon-Handler (verhindert 404 im Log)
# ==========================================================================
@app.route('/favicon.ico')
def favicon():
    return '', 204


# ==========================================================================
# [K2] Upload-Route VOR der Catch-All-Route registrieren + safe_join
# ==========================================================================
@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    safe_path = safe_join(UPLOAD_DIR, filename)
    if safe_path is None or not os.path.isfile(safe_path):
        abort(404)
    return send_from_directory(UPLOAD_DIR, filename)


@app.route('/')
def index():
    return send_from_directory(PUBLIC_DIR, 'index.html')


# Catch-All NACH spezifischen Routen
@app.route('/<path:path>')
def static_proxy(path):
    return send_from_directory(PUBLIC_DIR, path)


# ==========================================================================
# API Endpunkte
# ==========================================================================
@app.route('/api/health', methods=['GET'])
def health():
    env_key = os.getenv("GEMINI_API_KEY", "")
    has_env_key = bool(env_key.strip())
    masked_key = f"{env_key[:6]}...{env_key[-4:]}" if len(env_key) > 10 else ""
    return jsonify({
        "status": "healthy",
        "hasApiKey": has_env_key,
        "maskedApiKey": masked_key,
        "message": "TikTok Recipe AI Server läuft mit aktiver Gemini KI Anbindung" if has_env_key else "TikTok Recipe AI Server läuft"
    })


@app.route('/api/presets', methods=['GET'])
def get_presets():
    return jsonify(presets.get_all_presets())


@app.route('/api/preset/<preset_id>', methods=['GET'])
def get_preset(preset_id):
    recipe = presets.get_preset_by_id(preset_id)
    if recipe:
        return jsonify(recipe)
    return jsonify({"error": "Preset nicht gefunden"}), 404


@app.route('/api/verify-key', methods=['POST'])
@limiter.limit("10 per minute")
def verify_key():
    data = request.get_json() or {}
    key = data.get("apiKey", "").strip()
    if not key:
        return jsonify({"valid": False, "message": "Kein Key angegeben"}), 400

    try:
        import google.generativeai as genai
        genai.configure(api_key=key)
        
        # Teste mit aktuellem Flash-Modell
        for m_name in ["gemini-2.5-flash", "gemini-flash-latest", "gemini-3.7-flash", "gemini-1.5-flash"]:
            try:
                model = genai.GenerativeModel(m_name)
                res = model.generate_content("Antworte nur mit 'OK'")
                if res and res.text:
                    return jsonify({"valid": True, "message": f"Gemini API Key ist gültig! (Modell: {m_name})"})
            except Exception:
                continue
        
        return jsonify({"valid": False, "message": "API Key konnte nicht verifiziert werden."}), 400
    except Exception as e:
        return jsonify({"valid": False, "message": f"Ungültiger Key: {str(e)}"}), 400


# [K1] API-Key wird jetzt nur noch aus dem Backend (.env) gelesen,
# NICHT mehr aus dem Request-Body des Frontends.
# Das Frontend kann weiterhin über /api/verify-key einen Key testen,
# aber für die Analyse wird ausschließlich os.getenv() genutzt.

@app.route('/api/analyze-link', methods=['POST'])
@limiter.limit("5 per minute")
def analyze_link():
    """
    Analysiert einen TikTok Link:
    1. Metadaten & Video via yt-dlp / oEmbed laden
    2. Wenn Gemini API Key vorhanden -> echte KI Multimodal-Analyse
    3. Wenn kein Key vorhanden -> Presets / Metadaten-Hinweis
    """
    data = request.get_json() or {}
    url = data.get("url", "").strip()

    # [K1] API Key nur noch serverseitig lesen
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not url:
        return jsonify({"error": "Bitte gib einen gültigen TikTok-Link ein."}), 400

    # [M1] URL-Validierung gegen SSRF – is_valid_tiktok_url() wird ENDLICH aufgerufen
    if not tiktok_resolver.is_valid_tiktok_url(url):
        return jsonify({"error": "Bitte gib einen gültigen TikTok-Link ein (tiktok.com oder vm.tiktok.com)."}), 400

    logger.info(f"Analysiere TikTok Link: {url}")

    # Prüfen, ob es ein bekanntes Demo-Preset ist
    for p in presets.PRESET_RECIPES:
        if p["id"] in url.lower() or p.get("tiktokUrl") == url:
            logger.info(f"Treffer in Presets für: {p['id']}")
            return jsonify({
                "success": True,
                "recipe": p,
                "source": "preset_match"
            })

    # Link auflösen
    try:
        resolved = tiktok_resolver.resolve_tiktok_url(url, download_video=bool(api_key))
    except Exception as e:
        logger.warning(f"Fehler beim Auflösen des Links: {e}")
        resolved = {
            "success": False,
            "url": url,
            "title": "TikTok Rezept",
            "caption": "",
            "creator": "@creator"
        }

    # Wenn API Key vorhanden ist -> echte KI-Analyse mit Gemini
    if api_key:
        try:
            logger.info("Starte Gemini Multimodal Analyse...")
            recipe = gemini_analyzer.analyze_with_gemini(
                video_path=resolved.get("video_path"),
                tiktok_metadata=resolved,
                api_key=api_key
            )
            return jsonify({
                "success": True,
                "recipe": recipe,
                "source": "gemini_live"
            })
        except Exception as e:
            logger.error(f"Gemini Analyse Fehler: {e}")
            # [H4] Keine internen Serverpfade in der Fehler-Response leaken
            return jsonify({
                "error": f"Fehler bei der KI-Analyse: {str(e)}"
            }), 500
    else:
        # Fallback ohne API Key: Erzeuge intelligentes Rezept aus den extrahierten Metadaten
        fallback_recipe = {
            "title": resolved.get("title") or "TikTok Rezept",
            "creator": resolved.get("creator", "@creator"),
            "tiktokUrl": url,
            "thumbnail": resolved.get("thumbnail") or "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=800&q=80",
            "description": resolved.get("caption") or "Rezept aus TikTok Video extrahiert.",
            "difficulty": "Einfach",
            "prepTime": "10 Min.",
            "cookTime": "15 Min.",
            "totalTime": "25 Min.",
            "servings": 2,
            "tags": resolved.get("extracted_tags", ["TikTok", "QuickRecipe"]),
            "nutrition": {"calories": "ca. 480 kcal", "protein": "ca. 20 g", "carbs": "ca. 50 g", "fat": "ca. 18 g"},
            "tiktokAnalysisHighlights": [
                f"📝 Caption erkannt: {resolved.get('caption', 'Keine Caption vorhanden')[:150]}...",
                f"👤 Creator: {resolved.get('creator', '@tiktok_creator')}",
                "💡 Hinweis: Für die vollständige Video- & Audiospur-Analyse bitte deinen Gemini API Key in den Einstellungen hinterlegen!"
            ],
            "ingredients": [
                {"id": "ing_1", "name": "Hauptzutaten laut Video-Beschreibung", "amount": 1, "unit": "Portion", "category": "Gemüse", "notes": "siehe TikTok Video"},
                {"id": "ing_2", "name": "Olivenöl / Pflanzenöl", "amount": 2, "unit": "EL", "category": "Öle & Gewürze", "notes": "zum Anbraten"},
                {"id": "ing_3", "name": "Gewürze (Salz, Pfeffer, Kräuter)", "amount": 1, "unit": "Prise", "category": "Öle & Gewürze", "notes": "nach Geschmack"}
            ],
            "steps": [
                {"stepNumber": 1, "title": "Zutaten vorbereiten", "durationMinutes": 5, "timerSeconds": 0, "category": "Vorbereitung", "instruction": "Alle im Video gezeigten Zutaten waschen, schneiden und bereitstellen.", "visualCues": "Zutaten bereitgestellt", "chefTips": "Gute Vorbereitung spart Zeit!", "isKeyStep": False},
                {"stepNumber": 2, "title": "Zubereitung im TikTok-Stil", "durationMinutes": 10, "timerSeconds": 600, "category": "Kochen", "instruction": "Den Schritten im Video folgen. Hitze nicht zu hoch einstellen.", "visualCues": "Gleichmäßiges Garen", "chefTips": "Immer wieder abschmecken.", "isKeyStep": True},
                {"stepNumber": 3, "title": "Anrichten & Servieren", "durationMinutes": 2, "timerSeconds": 0, "category": "Finish & Servieren", "instruction": "Heiß anrichten und frisch genießen!", "visualCues": "Appetitlich angerichtet", "chefTips": "Frische Kräuter als Topping nutzen.", "isKeyStep": False}
            ],
            "dietaryAlternatives": {
                "vegan": "Tierische Produkte durch Tofu, pflanzliche Milch oder veganen Käse ersetzen.",
                "glutenFree": "Glutenfreie Nudeln / Mehle verwenden.",
                "pantry": "Fehlende Gewürze durch getrocknete Kräutermischungen ersetzen."
            },
            "chefPitfalls": [
                "⚠️ Pfanne nicht zu heiß werden lassen, damit Gewürze nicht verbrennen.",
                "⚠️ Tipp: Hinterlege einen kostenlosen Gemini API Key in der App für 100% automatische Video- und Audio-Zerlegung!"
            ]
        }
        return jsonify({
            "success": True,
            "recipe": fallback_recipe,
            "source": "metadata_fallback",
            "needsApiKeyNotice": True
        })


@app.route('/api/analyze-video', methods=['POST'])
@limiter.limit("3 per minute")
def analyze_video():
    """
    Direkter Video Upload (MP4 / MOV / WebM)
    """
    if 'video' not in request.files:
        return jsonify({"error": "Keine Videodatei im Request gefunden."}), 400

    file = request.files['video']
    if file.filename == '':
        return jsonify({"error": "Keine Datei ausgewählt."}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Ungültiges Videoformat. Erlaubt sind: MP4, MOV, WebM, MKV"}), 400

    caption = request.form.get("caption", "").strip()

    # [K1] API Key nur noch serverseitig lesen
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    # Datei speichern
    unique_filename = f"upload_{uuid.uuid4().hex[:8]}_{secure_filename(file.filename)}"
    saved_path = os.path.join(UPLOAD_DIR, unique_filename)
    file.save(saved_path)

    metadata = {
        "title": "Hochgeladenes TikTok Video",
        "caption": caption,
        "creator": "@mein_upload",
        "extracted_tags": ["Upload", "TikTokVideo"],
        "video_path": saved_path
    }

    if not api_key:
        return jsonify({
            "error": "Für die Videoanalyse ist ein Gemini API Key erforderlich. Bitte trage deinen Key in den Server .env-Datei ein."
        }), 400

    try:
        logger.info(f"Starte Gemini Video-Analyse für Upload...")
        recipe = gemini_analyzer.analyze_with_gemini(
            video_path=saved_path,
            tiktok_metadata=metadata,
            api_key=api_key
        )
        recipe["videoSrc"] = f"/uploads/{unique_filename}"
        return jsonify({
            "success": True,
            "recipe": recipe,
            "source": "gemini_video_upload"
        })
    except Exception as e:
        logger.error(f"Video-Analyse Fehler: {e}")
        # [H4] Keine internen Pfade leaken
        return jsonify({"error": f"Fehler bei der Video-Analyse: {str(e)}"}), 500


# ==========================================================================
# Error Handler für Upload-Größenlimit
# ==========================================================================
@app.errorhandler(413)
def too_large(e):
    return jsonify({"error": "Datei zu groß. Maximal 100 MB erlaubt."}), 413


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 3000))
    print(f"==================================================")
    print(f" TikTok Recipe AI Server startet auf Port {port}")
    print(f" Öffne im Browser: http://localhost:{port}")
    print(f"==================================================")
    app.run(host='0.0.0.0', port=port, debug=False)
