# Canvas → Notion Sync (Render + Python)

This tiny worker reads your **Canvas** assignments and **upserts** them into a **Notion** database on a schedule.

## What you’ll get
- A Render **Background Worker** that runs every N minutes.
- A Notion database that fills with pages for each Canvas assignment (created or updated as things change).

---

## 1) Create your Notion database + integration (once)

1. In Notion, create a database (Table view is easiest) called **Assignments**.
2. Add properties (case-sensitive names):
   - **Name** (Title – this already exists)
   - **Course** (Rich text)
   - **Canvas ID** (Rich text)
   - **URL** (URL)
   - **Points** (Number)
   - **Due Date** (Date)
   - **Status** (Rich text or Select – optional)
3. Go to **Settings & members → Connections → Develop your own integrations → + New integration**.
4. Copy the **Internal Integration Token** (starts with `secret_…`).
5. Back on your database page, click **Share → Invite → your integration** so it has access.

## 2) Create your Canvas access token

1. Log in to your school’s Canvas (e.g., `https://your-school.instructure.com`).  
2. Click your **Profile/Account → Settings**.
3. In **Approved Integrations / Access Tokens**, click **+ New Access Token**. Give it a name, set an expiry date, and **Create**.
4. Copy the token (looks like `11~xxxxxxxx…`). This shows **once**—keep it safe.
5. Your **Canvas Base URL** is your domain, e.g. `https://your-school.instructure.com`.

## 3) Get the code into your GitHub

Option A (fastest): Upload these files as a new repo.  
Option B: `git` from your computer:

```bash
mkdir canvas-to-notion-sync
cd canvas-to-notion-sync
# add the files from this zip here, then:
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<your-username>/canvas-to-notion-sync.git
git push -u origin main
```

Files included:
- `app.py` – the sync script (worker loop)
- `requirements.txt` – Python deps
- `render.yaml` – Render config (worker)
- `.env.example` – example env vars
- `README.md` – this guide

## 4) Deploy on Render as a **Background Worker**

1. Go to **dashboard.render.com → New → Blueprint** (to use `render.yaml`) **or** **New → Background Worker** and point at your repo.
2. If you used **Background Worker** (no blueprint), set:
   - **Environment**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
3. Add **Environment Variables** (from `.env.example`):
   - `NOTION_TOKEN`
   - `NOTION_DATABASE_ID`
   - `CANVAS_TOKEN`
   - `CANVAS_BASE_URL`
   - (optional) `SYNC_INTERVAL_MINUTES` (default 30)
4. Deploy. Open **Logs** to watch the first sync.

> Tip: For a one-time local test, set `RUN_ONCE=true` to make it sync and exit.

## 5) Verify data in Notion

- After the worker runs, your Notion database should start filling with pages.  
- If a property name doesn’t match, either rename it in Notion or set the corresponding `NOTION_PROP_*` environment variable.

## How it works (in short)

- The script lists your **active courses** then pulls **assignments** for each course from Canvas.
- For each assignment, it **upserts** into Notion using the `Canvas ID` property to avoid duplicates.
- It throttles requests to respect Notion rate limits.

## Customization

- Change the sync interval: `SYNC_INTERVAL_MINUTES=15`
- Only future-due assignments? Add a filter in `app.py` before `upsert_assignment`.
- Want a button to trigger sync on demand? Convert this to a web service (FastAPI/Flask) and add an endpoint—Render’s **Web Service** is perfect for that.

## Troubleshooting

- 400/401 from Notion → Check that the database is **shared** with your integration and the **property names** match.
- 401 from Canvas → Token expired or wrong domain.
- Nothing appears in Notion → Watch Render logs; enable `RUN_ONCE=true` for a single run and clearer output.

---

### Safety
- **Never** commit your secrets. Put them only in Render’s **Environment Variables**.
- If you clone this repo locally, use a `.env` file and something like `python-dotenv` if you prefer.

Happy syncing!
