# ScholarMind AI Ultimate v2.2 — Deployment Pack

Deploy target: **https://shcolarmindai.cc.cd**
(confirm the spelling in DNSHE — `shcolarmindai` vs `scholarmindai` — before pointing DNS.)

This pack is the user's original app, unchanged in features, plus only
what a public deployment needs:

- `app.py` — same grade / extract / papers / AI / library / stats / export
  logic. Production changes only:
  - binds `0.0.0.0:$PORT` (Render / any `$PORT` host) instead of
    `127.0.0.1` on a random port
  - `SCHOLAR_TOKEN` env var, otherwise a fresh random token per process
  - library DB in `SCHOLAR_DATA_DIR`, else `./data/`
  - optional login gate: set `SCHOLAR_PASSWORD` in the host env.
    Without it, the app behaves exactly as the original.
  - `GET /healthz`, security headers, login rate-limiting (5/min/IP)
- `index.html` — original UI + logo untouched, plus PWA tags and
  service-worker registration, and v2.2 model presets in Settings:
  OpenAI, DeepSeek, Qwen, Gemini, Groq and OpenRouter (incl. Claude
  via OpenRouter), each with its endpoint and model list. Keys are
  entered by the user, saved per provider in the browser only
  (localStorage), and a Test connection button calls the new
  `POST /test-model` endpoint (one short call). A Custom model
  option accepts any exact model ID.
- `manifest.webmanifest` + `sw.js` — installable PWA, standalone display
- `assets/icon-192.png` / `icon-512.png` — resized from the official
  `scholarmind-icon.png` (512×512). Original logo files untouched.
- `requirements.txt` — pypdf, python-docx, python-pptx (optional exports)
- `Procfile`, `runtime.txt`, `render.yaml` — Render free web service

## Free hosting plan (no purchase)

1. **Render (free web service)** — runs the Python backend, free HTTPS
   on `*.onrender.com`, custom domain free.
   - Create the service from this folder (GitHub repo, or Render's
     manual deploy). Build: `pip install -r requirements.txt`,
     Start: `python app.py`. Health check: `/healthz`.
   - Env vars: `SCHOLAR_TOKEN` (generate), `SCHOLAR_PASSWORD`
     (choose a strong password — this is the ScholarMind login).
   - Free limits to know: the service sleeps after ~15 min idle, so
     the first load can take 30–50 s; the filesystem is ephemeral,
     so Knowledge Library notes are lost on restart/redeploy.
     AI settings stay in the visitor's browser tab, as in the original.
     No AI provider or API configuration was changed.
2. **Cloudflare (free)** — put the Render hostname behind Cloudflare
   for the custom domain, or add the domain to Cloudflare and proxy it.
   Cloudflare issues the HTTPS certificate for `shcolarmindai.cc.cd`.
3. **DNSHE (free domain)** — in my.dnshe.com, for `shcolarmindai.cc.cd`:
   - If using Cloudflare nameservers: change the domain's nameservers
     to the two Cloudflare nameservers Cloudflare shows, then add the
     DNS record in Cloudflare.
   - If keeping DNSHE DNS: add a CNAME record `@` →
     `<your-render-service>.onrender.com` (proxied/off as you prefer),
     or an A record to Render's IP if Render gives one. CNAME is the
     reliable free choice. Then add the custom domain in Render and
     verify it — Render/Cloudflare will issue HTTPS.
   - Do **not** change any DNS for the Quanshun Glass website.

## Local test

```bash
cd deploy
python3 -m unittest test_app -v
SCHOLAR_PASSWORD='choose-a-password' PORT=8000 python3 app.py
# then open http://127.0.0.1:8000/ — sign in, check the logo,
# Answer checker, Find papers, Knowledge library, CSV stats.
```

## After going live — verify

- `https://shcolarmindai.cc.cd/` loads, logo shows, HTTPS valid
- `https://shcolarmindai.cc.cd/healthz` returns `{"ok":true}`
- `https://shcolarmindai.cc.cd/manifest.webmanifest` loads, browser offers Install
- Sign-in gate works; wrong password is rejected; API without a
  session returns 401
- Answer checker (offline), library save/list, Crossref papers,
  CSV stats all work; AI chat only after the user configures their
  own approved endpoint/model in Settings (unchanged behaviour)
- Renew the DNSHE domain free within 180 days of expiry (1-year term).
