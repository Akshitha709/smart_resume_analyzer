# GitHub + Phone Access Guide

## Your GitHub Repository

**Repo URL:** https://github.com/Akshita709/smart_resume_underscored_plus

---

## Push changes from your PC (after editing code)

Open terminal in project folder and run:

```powershell
cd c:\Users\Akshitha\smart_resume_analyzer
git add .
git status
git commit -m "Describe your change here"
git push origin master
```

Or double-click: **PUSH_TO_GITHUB.bat**

---

## Open on PHONE

### Option A — Same WiFi (instant, while PC is on)

1. Start the app: `python app.py`
2. On phone browser, open:
   ```
   http://192.168.31.54:5000
   ```
   (Use your PC's IP — Flask shows it when starting, e.g. `Running on http://192.168.x.x:5000`)
3. Phone and laptop must be on the **same WiFi**

### Option B — Anywhere (permanent link, best for viva)

1. Push code to GitHub (above)
2. Deploy on Render: https://render.com
3. Connect repo `smart_resume_underscored_plus`
4. Build: `pip install -r requirements.txt`
5. Start: `gunicorn app:app`
6. Open the Render URL on phone from anywhere

### Option C — Temporary public link (any network)

Double-click **publish.bat** → copy the `trycloudflare.com` link → open on phone.
Stops when PC closes.

---

## First-time GitHub login (if push asks for password)

GitHub no longer accepts account password for push. Use a **Personal Access Token**:

1. GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token (classic) → check **repo**
3. Copy token
4. When git asks for password, paste the **token** (not your GitHub password)

Username: `Akshita709`
