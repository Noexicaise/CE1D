#!/usr/bin/env python3
"""Génère les écoutes longues NL listées dans audio-manifest-nl-long.json via le TTS NAS.
Usage : python3 generate_nl_long_audio.py https://tts-dev.noexicaise.synology.me ./assets/audio
Les fichiers existants sont conservés ; ajouter --force pour les remplacer.
Dépendance : python3 -m pip install requests
"""
import json, sys, time
from pathlib import Path
import requests

if len(sys.argv) < 3:
    raise SystemExit(__doc__)
BASE = sys.argv[1].rstrip("/")
OUT = Path(sys.argv[2])
FORCE = "--force" in sys.argv[3:]
MANIFEST = Path(__file__).with_name("audio-manifest-nl-long.json")

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    r = session.get(BASE + "/api/health", timeout=20); r.raise_for_status()
    voices_r = session.get(BASE + "/api/voices", timeout=30); voices_r.raise_for_status()
    available = {v["key"] for v in voices_r.json()}
    items = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for i, item in enumerate(items, 1):
        voice = item["voice"]
        if voice not in available:
            raise SystemExit(f"Voix indisponible : {voice}")
        target = OUT / Path(item["output"]).name
        if target.exists() and target.stat().st_size > 1000 and not FORCE:
            print(f"[{i}/{len(items)}] Conservé : {target.name} (utiliser --force pour remplacer)")
            continue
        payload = {"text": item["text"], "voice": voice, "format": "mp3",
                   "speed": item.get("speed", 0.88), "pause": 0.8,
                   "normalize": True, "lexicon": True, "textfix": True,
                   "subs": False, "split": False}
        while True:
            r = session.post(BASE + "/api/jobs", json=payload, timeout=30)
            if r.status_code == 429:
                wait = int(r.json().get("retry_after", 4)); print(f"Limite TTS : attente {wait}s"); time.sleep(wait); continue
            r.raise_for_status(); job = r.json(); break
        jid = job["id"]
        while True:
            time.sleep(2)
            r = session.get(f"{BASE}/api/jobs/{jid}", timeout=30); r.raise_for_status(); job = r.json()
            if job.get("status") == "done": break
            if job.get("status") == "error": raise RuntimeError(f"{item['id']} : {job.get('error')}")
        r = session.get(f"{BASE}/api/jobs/{jid}/result", timeout=120); r.raise_for_status()
        if len(r.content) < 1000: raise RuntimeError(f"MP3 invalide : {item['id']}")
        target.write_bytes(r.content)
        print(f"[{i}/{len(items)}] Généré : {target.name} ({len(r.content)} octets)")
    print("Terminé. Écouter et valider les MP3 nouvellement générés avant leur intégration dans la banque CE1D.")

if __name__ == "__main__": main()
