# Deploy to Render (Permanent Public Link)

The Cloudflare tunnel link **stops working** when you close Cursor or shut down your PC.
Render hosts your app 24/7 on the internet — **no PC needed**.

---

## Step 1 — Create GitHub account & repository

1. Go to [https://github.com](https://github.com) and sign up (free).
2. Click **+ → New repository**.
3. Name: `smart-resume-analyzer`
4. Set to **Public**, click **Create repository**.

---

## Step 2 — Upload project to GitHub

### Option A: Upload via browser (easiest, no Git install)

1. On your new repo page, click **Add file → Upload files**.
2. Drag these folders/files from `c:\Users\Akshitha\smart_resume_analyzer`:

   ```
   app.py
   database.py
   job_roles.py
   resume_parser.py
   skill_analyzer.py
   requirements.txt
   Procfile
   render.yaml
   runtime.txt
   .gitignore
   templates/   (entire folder)
   static/      (entire folder)
   README.md
   ```

3. **Do NOT upload** the `venv/` folder.
4. Click **Commit changes**.

### Option B: Using Git (if installed)

```powershell
cd c:\Users\Akshitha\smart_resume_analyzer
git init
git add .
git commit -m "Smart Resume Analyzer - final year project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/smart-resume-analyzer.git
git push -u origin main
```

---

## Step 3 — Deploy on Render

1. Go to [https://render.com](https://render.com) and sign up (use **Sign in with GitHub**).
2. Click **New + → Web Service**.
3. Connect your GitHub account and select `smart-resume-analyzer`.
4. Use these settings:

   | Setting        | Value                                      |
   |----------------|--------------------------------------------|
   | Name           | `smart-resume-analyzer`                    |
   | Region         | Singapore (closest to India)               |
   | Branch         | `main`                                     |
   | Runtime        | Python 3                                   |
   | Build Command  | `pip install -r requirements.txt`          |
   | Start Command  | `gunicorn app:app`                         |
   | Instance Type  | **Free**                                   |

5. Click **Advanced → Add Environment Variable**:

   | Key         | Value                                      |
   |-------------|--------------------------------------------|
   | SECRET_KEY  | any long random string (e.g. `my-secret-2024-xyz`) |
   | FLASK_DEBUG | `false`                                    |

6. Click **Create Web Service**.
7. Wait 3–5 minutes for the build to finish.

---

## Step 4 — Your permanent link

After deploy succeeds, Render gives you a URL like:

```
https://smart-resume-analyzer.onrender.com
```

This link:
- Works 24/7 without your PC
- Works after closing Cursor
- Can be shared with teachers, friends, viva panel
- Free forever (may sleep after 15 min idle — first visit wakes it in ~30 sec)

---

## Updating the site later

1. Change code locally.
2. Upload changed files to GitHub again.
3. Render auto-redeploys in ~2 minutes.

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| Build failed | Check Render logs; ensure `requirements.txt` is uploaded |
| 502 error | Wait 1 min; free tier wakes slowly on first visit |
| App crashes | Check Start Command is `gunicorn app:app` |
| History empty after redeploy | Normal on free tier — SQLite resets on redeploy |
