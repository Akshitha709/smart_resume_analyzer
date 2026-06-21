# Smart Resume Analyzer - Deploy WITHOUT GitHub

**No GitHub. No phone. Only laptop + browser.**

Choose **ONE** method below. Method 1 (Replit) is the easiest.

---

## METHOD 1 — Replit (EASIEST — 5 minutes)

### Step 1: Sign up
1. Open: **https://replit.com/signup**
2. Sign up with **Email + Password** only (no phone needed)
3. Verify email from your laptop inbox

### Step 2: Create project
1. Click **+ Create Repl**
2. Choose **Import from file upload** (or drag & drop)
3. Upload this file from your PC:
   ```
   c:\Users\Akshitha\smart_resume_analyzer\smart_resume_analyzer_deploy.zip
   ```
4. Name: `smart-resume-analyzer`
5. Click **Import**

### Step 3: Run
1. Replit opens your project
2. Click the green **Run** button at top
3. Wait ~1 minute (it installs packages)
4. A web preview opens on the right

### Step 4: Get permanent public link
1. Click **Deploy** (top right) OR the **Webview** URL
2. Click **Publish** / **Autoscale Deploy**
3. You get a link like:
   ```
   https://smart-resume-analyzer.YOURNAME.repl.co
   ```

This link works even after closing Cursor!

---

## METHOD 2 — PythonAnywhere (Free, browser upload)

### Step 1: Sign up
1. Open: **https://www.pythonanywhere.com/registration/register/beginner/**
2. Email + password only (no phone)

### Step 2: Upload ZIP
1. Go to **Files** tab
2. Click **Upload a file**
3. Upload: `smart_resume_analyzer_deploy.zip`
4. Open **Bash** console (top menu) and run:
   ```bash
   unzip smart_resume_analyzer_deploy.zip -d smart_resume_analyzer
   cd smart_resume_analyzer
   pip3.10 install --user -r requirements.txt
   ```

### Step 3: Web app setup
1. Go to **Web** tab → **Add a new web app**
2. Choose **Manual configuration** → **Python 3.10**
3. Click the **WSGI configuration file** link
4. Delete everything and paste this (change YOURUSERNAME):

```python
import sys
import os

project_home = "/home/YOURUSERNAME/smart_resume_analyzer"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.chdir(project_home)
os.environ["FLASK_DEBUG"] = "false"
os.environ["SECRET_KEY"] = "smart-resume-key-2024"

from app import app as application
```

5. Save → go back to **Web** tab → click **Reload**
6. Your link:
   ```
   https://YOURUSERNAME.pythonanywhere.com
   ```

---

## METHOD 3 — Keep running on your PC (no signup)

Double-click this file anytime you need a public link:
```
c:\Users\Akshitha\smart_resume_analyzer\publish.bat
```

Copy the `https://....trycloudflare.com` link shown.
**Stops when PC/Cursor closes** — use only for quick demo.

---

## ZIP file location

```
c:\Users\Akshitha\smart_resume_analyzer\smart_resume_analyzer_deploy.zip
```

Upload this ONE file to Replit or PythonAnywhere.

---

## Need help?

Tell me which method you chose (Replit or PythonAnywhere) and what screen you are stuck on.
