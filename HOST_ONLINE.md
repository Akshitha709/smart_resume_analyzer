# Make Website Available on ALL Laptops (Permanent)

## Important: GitHub alone is NOT enough

| Platform | What it does |
|----------|----------------|
| **GitHub** | Stores your code (like Google Drive for code) |
| **Render.com** | Actually RUNS your website 24/7 on the internet |

GitHub **cannot** run Flask/Python apps directly.
You need: **GitHub (code) + Render (hosting)** = permanent link for everyone.

---

## Your permanent link will look like:

```
https://smart-resume-analyzer.onrender.com
```

Anyone on any laptop/phone can open this — no your PC needed.

---

## STEP 1 — Push code to GitHub (one time)

### 1a. Create repo on GitHub
1. Login: https://github.com/akshitha709
2. Go to: https://github.com/new
3. Name: `smart_resume_analyzer`
4. Public → Create (do NOT add README)

### 1b. Push from your PC
Double-click: **CONNECT_GITHUB.bat**

OR run in terminal:
```powershell
cd c:\Users\Akshitha\smart_resume_analyzer
git add .
git commit -m "Ready for online hosting"
git push -u origin main
```

If password asked → use **Personal Access Token** (not GitHub password)
Create token: GitHub → Settings → Developer settings → Personal access tokens → repo access

---

## STEP 2 — Host on Render (free, 5 minutes)

1. Go to **https://render.com**
2. Click **Get Started** → **Sign in with GitHub**
3. Click **New +** → **Web Service**
4. Select repo: `smart_resume_analyzer`
5. Fill settings:

   | Field | Value |
   |-------|-------|
   | Name | smart-resume-analyzer |
   | Region | Singapore |
   | Branch | main |
   | Runtime | Python 3 |
   | Build Command | `pip install -r requirements.txt` |
   | Start Command | `gunicorn app:app` |
   | Plan | **Free** |

6. Click **Advanced** → Add Environment Variable:
   - `SECRET_KEY` = `my-secret-key-2024`
   - `FLASK_DEBUG` = `false`

7. Click **Create Web Service**
8. Wait 3-5 minutes for build

---

## STEP 3 — Share your link

After deploy succeeds, Render shows:

```
https://smart-resume-analyzer.onrender.com
```

Share this with anyone on any laptop!

---

## Comparison

| Method | Works on other laptops? | Needs your PC on? |
|--------|-------------------------|-------------------|
| localhost:5000 | No (only your PC) | Yes |
| 192.168.x.x:5000 | Yes (same WiFi only) | Yes |
| Cloudflare tunnel | Yes (anywhere) | Yes |
| **Render (GitHub deploy)** | **Yes (anywhere)** | **No** |

---

## Quick answer to your question

> Can I host this in GitHub?

- **Store code on GitHub** → YES
- **Run website on GitHub** → NO (use Render.com with GitHub)

This is the standard way all students deploy Flask projects.
