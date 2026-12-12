#!/usr/bin/env python3
"""Génère et remplace les 7 audios français CE1D via le service TTS du NAS.
Dépendance : python3 -m pip install requests
Usage : python3 generate_fr_audio.py https://tts-dev.noexicaise.synology.me ./assets/audio
Les fichiers existants sont volontairement écrasés : les anciens MP3 FR sont obsolètes.
"""
import json, sys, time
from pathlib import Path
import requests

BASE = sys.argv[1].rstrip("/")
OUT = Path(sys.argv[2])
MANIFEST = Path(__file__).with_name("audio-manifest-fr.json")
DEFAULT_VOICE = "kokoro|ff_siwis"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    r = session.get(BASE + "/api/health", timeout=20)
    r.raise_for_status()
    voices_r = session.get(BASE + "/api/voices", timeout=30)
    voices_r.raise_for_status()
    available = {v["key"] for v in voices_r.json()}
    required = {DEFAULT_VOICE, "piper|fr_FR-tom-medium"}
    missing = required - available
    if missing:
        raise SystemExit("Voix indisponibles : " + ", ".join(sorted(missing)))

    items = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for n, item in enumerate(items, 1):
        target = OUT / Path(item["output"]).name
        payload = {
            "text": item["text"],
            "voice": item.get("voice", DEFAULT_VOICE),
            "format": "mp3",
            "speed": item.get("speed", 0.92),
            "pause": 0.8,
            "normalize": True,
            "lexicon": True,
            "textfix": True,
            "subs": False,
            "split": False
        }
        while True:
            r = session.post(BASE + "/api/jobs", json=payload, timeout=30)
            if r.status_code == 429:
                wait = int(r.json().get("retry_after", 4))
                print(f"Limite de fréquence : attente {wait}s")
                time.sleep(wait)
                continue
            r.raise_for_status()
            job = r.json()
            break
        jid = job["id"]
        while True:
            time.sleep(2)
            status = session.get(f"{BASE}/api/jobs/{jid}", timeout=30)
            status.raise_for_status()
            job = status.json()
            if job.get("status") == "done":
                break
            if job.get("status") == "error":
                raise RuntimeError(f"{item['id']} : {job.get('error')}")
        result = session.get(f"{BASE}/api/jobs/{jid}/result", timeout=120)
        result.raise_for_status()
        if len(result.content) < 1000:
            raise RuntimeError(f"Fichier audio invalide : {item['id']}")
        target.write_bytes(result.content)
        print(f"[{n}/{len(items)}] Remplacé : {target.name} ({len(result.content)} octets)")
    print("Génération des 7 audios français terminée.")

if __name__ == "__main__":
    main()
