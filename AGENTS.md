# Browserbase SDK guide for coding agents

- Docs index: https://docs.browserbase.com/llms.txt
- Plans and limits: https://docs.browserbase.com/account/billing/plans.md
- Auth: set `BROWSERBASE_API_KEY` (get one at https://www.browserbase.com/settings).
- Core pattern: create a session with `client.sessions.create()`, then connect Playwright (`chromium.connect_over_cdp()`) over CDP via `session.connect_url`.
- Persistent logins: create a Context (`client.contexts.create()`) and pass `browser_settings={"context": {"id": context.id, "persist": True}}` to `sessions.create()`.
- Regions: `us-west-2` (default), `us-east-1`, `eu-central-1`, `ap-southeast-1`.
