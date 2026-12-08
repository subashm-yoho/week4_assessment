"""Shared Gemini helper: retry on rate limits + cache, so a re-run resumes."""
import hashlib, json, os, time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()
KEY = os.getenv("GEMINI_API_KEY")
if not KEY:
    raise SystemExit("GEMINI_API_KEY missing. Create a .env file (see .env.example).")
client = genai.Client(api_key=KEY)
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite")
CACHE = Path(".cache.json")
cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
Path("results").mkdir(exist_ok=True)


def ask(prompt, temperature=0.0, top_p=None, json_mode=False, run=0):
    raw = json.dumps([MODEL, prompt, temperature, top_p, json_mode, run])
    key = hashlib.sha256(raw.encode()).hexdigest()
    if key in cache:
        return cache[key]
    config = types.GenerateContentConfig(
        temperature=temperature, top_p=top_p,
        response_mime_type="application/json" if json_mode else None)
    for attempt in range(6):
        try:
            r = client.models.generate_content(model=MODEL, contents=prompt, config=config)
            text = (r.text or "").strip()
            cache[key] = text
            CACHE.write_text(json.dumps(cache), encoding="utf-8")
            time.sleep(4)  # stay under free-tier per-minute limit
            return text
        except errors.APIError as e:
            if e.code == 404:
                raise SystemExit(f"Model '{MODEL}' not available. Set GEMINI_MODEL in .env")
            if e.code not in (429, 500, 503) or attempt == 5:
                raise
            wait = 15 * (attempt + 1)
            print(f"API busy ({e.code}), waiting {wait}s...")
            time.sleep(wait)
