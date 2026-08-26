# -*- coding: utf-8 -*-
"""
TikTok Link Extractor & Video Downloader.
Nutzt yt-dlp und Fallbacks, um Metadaten (Bio, Caption, Creator)
und ggf. das Video für die KI-Analyse herunterzuladen.
"""

import os
import re
import json
import uuid
import logging
import requests
import yt_dlp

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)


def is_valid_tiktok_url(url: str) -> bool:
    """Prüft, ob der String eine TikTok URL ist."""
    if not url or not isinstance(url, str):
        return False
    patterns = [
        r"https?://(www\.|vm\.|vt\.|m\.)?tiktok\.com/",
        r"https?://v\.douyin\.com/"
    ]
    return any(re.search(p, url.strip()) for p in patterns)


def extract_tiktok_via_oembed(url: str):
    """TikTok offizielle oEmbed API für Basisdaten (Title, Author, Thumbnail)."""
    try:
        oembed_url = f"https://www.tiktok.com/oembed?url={url}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        res = requests.get(oembed_url, headers=headers, timeout=10)
        if res.status_code == 200:
            data = res.json()
            return {
                "title": data.get("title", ""),
                "creator": data.get("author_name", "@tiktok_creator"),
                "creator_url": data.get("author_url", ""),
                "thumbnail": data.get("thumbnail_url", ""),
                "html": data.get("html", "")
            }
    except Exception as e:
        logger.warning(f"oEmbed Fallback Fehler: {e}")
    return None


def resolve_tiktok_url(url: str, download_video: bool = True):
    """
    Extrahiert alle Metadaten (Caption, Creator, Tags) und lädt bei Bedarf
    die Videodatei herunter.
    """
    url = url.strip()
    result = {
        "success": False,
        "url": url,
        "title": "",
        "caption": "",
        "creator": "@creator",
        "thumbnail": "",
        "duration": 0,
        "video_path": None,
        "video_url": None,
        "extracted_tags": []
    }

    # Zuerst oEmbed versuchen für Metadaten
    oembed_data = extract_tiktok_via_oembed(url)
    if oembed_data:
        result["title"] = oembed_data.get("title", "")
        result["caption"] = oembed_data.get("title", "")
        result["creator"] = oembed_data.get("creator", "@creator")
        result["thumbnail"] = oembed_data.get("thumbnail", "")

    # Versuche vollen yt-dlp Download & Extraktion
    unique_id = uuid.uuid4().hex[:10]
    out_template = os.path.join(UPLOAD_DIR, f"tiktok_{unique_id}.%(ext)s")

    ydl_opts = {
        'format': 'mp4/best[ext=mp4]/best',
        'outtmpl': out_template,
        'quiet': True,
        'no_warnings': True,
        'ignoreerrors': True,
        'socket_timeout': 15,
        'user_agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1'
    }

    if not download_video:
        ydl_opts['skip_download'] = True

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=download_video)
            if info:
                result["title"] = info.get("title") or result["title"]
                result["caption"] = info.get("description") or info.get("title") or result["caption"]
                result["creator"] = info.get("uploader") or info.get("channel") or result["creator"]
                result["thumbnail"] = info.get("thumbnail") or result["thumbnail"]
                result["duration"] = info.get("duration") or 0
                result["extracted_tags"] = info.get("tags") or []

                if download_video:
                    # Finde gespeicherte Datei
                    expected_file = os.path.join(UPLOAD_DIR, f"tiktok_{unique_id}.mp4")
                    if os.path.exists(expected_file):
                        result["video_path"] = expected_file
                    else:
                        # Suche nach beliebiger Erweiterung
                        for f in os.listdir(UPLOAD_DIR):
                            if f.startswith(f"tiktok_{unique_id}"):
                                result["video_path"] = os.path.join(UPLOAD_DIR, f)
                                break

                result["success"] = True
                return result
    except Exception as e:
        logger.warning(f"yt-dlp Extraktion mit Fehler: {e}")

    # Fallback: Wenn oEmbed geklappt hat
    if result["title"]:
        result["success"] = True

    # Hashtags aus Caption parsen
    if result["caption"]:
        tags = re.findall(r"#\w+", result["caption"])
        result["extracted_tags"] = list(set(result["extracted_tags"] + tags))

    return result
