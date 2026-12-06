# OXY MODS — Render deployment package

## GitHub → Render
1. Extract this ZIP and upload the complete folder contents to a GitHub repository.
2. In Render, choose **New → Blueprint** and connect that repository (or create a Web Service with `pip install -r requirements.txt` and `python server.py`).
3. Add environment variable `ADMIN_PASSWORD` with a long, unique password (at least 12 characters). Never use `ZX24` or share this password.
4. Deploy. Open the Render URL and sign in with that password.

## Notes
- This package adds a login page, a basic responsive control dashboard, Render startup, and admin checks for dashboard stats/progress/log clearing/team creation.
- `AUTOLOAD_BOTS` defaults to `false`. Set it to `true` only if saved team/account data is present on persistent storage and you intend to resume it at startup.
- Render free web services may sleep when idle and their local filesystem is ephemeral. They are not suitable for guaranteed 24/7 bot uptime or durable account storage. Use a persistent disk/paid service or external database for durable state.
- This deploy package is not a guarantee that the upstream game automation will authenticate or operate; test the deployment and comply with the game's rules and service terms.
- Keep account credentials private. Do not commit real account passwords, tokens, or private JSON data to a public GitHub repository.
