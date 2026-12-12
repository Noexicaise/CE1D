#!/usr/bin/env python3
"""
Génère les 26 audios néerlandais CE1D depuis le service TTS.
Dépendance : python3 -m pip install requests
Usage :
  python3 generate_nl_audio.py https://tts-dev.noexicaise.synology.me ./assets/audio
Le script conserve la session HTTPS (cookie Secure) et attend chaque tâche avant
de démarrer la suivante afin de respecter les limites de génération du service.
"""
import json, sys, time
from pathlib import Path
import requests

BASE = sys.argv[1].rstrip("/")
OUT = Path(sys.argv[2])
MANIFEST = Path(__file__).with_name("audio-manifest-nl.json")
VOICE = "piper|nl_BE-nathalie-medium"

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    r = session.get(BASE + "/api/health", timeout=20)
    r.raise_for_status()
    voices = session.get(BASE + "/api/voices", timeout=30)
    voices.raise_for_status()
    available = {v["key"] for v in voices.json()}
    if VOICE not in available:
        raise SystemExit(f"Voix indisponible : {VOICE}")

    items = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for n, item in enumerate(items, 1):
        target = OUT / Path(item["output"]).name
        if target.exists() and target.stat().st_size > 1000:
            print(f"[{n}/{len(items)}] Déjà présent : {target.name}")
            continue

        payload = {
            "text": item["text"],
            "voice": VOICE,
            "format": "mp3",
            "speed": 0.88,
            "pause": 0.8,
            "normalize": True,
            "lexicon": True,
            "textfix": True,
            "subs": False,
            "split": False
        }
        # Respect du délai minimal configuré côté serveur.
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
        target.write_bytes(result.content)
        print(f"[{n}/{len(items)}] Généré : {target.name} ({target.stat().st_size} octets)")

    print("Génération terminée. Vérifier les 26 fichiers avant publication.")

if __name__ == "__main__":
    main()
