# KMT Protected Status API (read-only)

This is a separate, minimal Python backend for Render Free. It exposes status only.
It intentionally does NOT include or import `serve_1404.py`, exploit stages, payload
binaries, `/send`, `/cmd`, `/jb`, or any remote PS4 command execution.

## Deploy as a Render Web Service

Create a **New Web Service** from the GitHub repository.

- Root Directory: `kmt-backend`
- Runtime: Python
- Build Command: `pip install -r requirements.txt`
- Start Command: `python app.py`
- Instance: Free
- Health Check Path: `/health`

Set environment variables in Render:
- `KMT_STATUS_TOKEN`: generate a long random secret (at least 32 random bytes).
  Do not put it in GitHub, HTML, JavaScript, screenshots, or share it with customers.
- `ALLOWED_ORIGIN`: `https://v1404.onrender.com`

Render provides a service URL such as `https://kmt-status-api.onrender.com`.
`GET /health` is a minimal public liveness check.
`GET /api/status` requires `Authorization: Bearer <KMT_STATUS_TOKEN>`.

## Important limitations

- This is a read-only status API, not a PS4 exploit/GoldHEN host.
- `ps4_host.status` is always `not_connected` until a separately designed,
  authenticated device-registration/heartbeat system exists.
- Do not put the bearer token in the public static website. A browser-visible
  token is not secret. Keep `/api/status` for an owner/admin tool or add a
  proper user login/session system before exposing customer status.
- Render Free may sleep when idle. It is not an always-on production service.
- Do not deploy the original `serve_1404.py` publicly as-is; it has unauthenticated
  command functionality and shared process state.
