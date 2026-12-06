import asyncio
import os
import aiohttp.web
import main as core

async def _startup(app):
    if os.environ.get("AUTOLOAD_BOTS", "false").lower() == "true":
        count = await core._load_and_start_existing_bots()
        print(f"OXY MODS autoloaded {count} saved bot(s)", flush=True)

async def _cleanup(app):
    tasks = list(core.bot_state.account_workers.values())
    for task in tasks:
        if not task.done(): task.cancel()
    if tasks:
        await asyncio.gather(*tasks, return_exceptions=True)

app = core.create_web_app()
app.on_startup.append(_startup)
app.on_cleanup.append(_cleanup)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    aiohttp.web.run_app(app, host="0.0.0.0", port=port, access_log=None)
