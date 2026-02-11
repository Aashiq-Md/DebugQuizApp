# 🚀 VERCEL DEPLOYMENT GUIDE

## ⚠️ CRITICAL LIMITATIONS

**Vercel Issues with Your App:**
1. ❌ SQLite database resets on each deploy (serverless)
2. ❌ File uploads don't persist
3. ❌ Sessions may not work reliably
4. ❌ Database writes lost between requests

**Solution:** Use external database (PostgreSQL/MySQL)

---

## 📋 PREREQUISITES

1. GitHub account
2. Vercel account (free)
3. External database (recommended: Supabase/PlanetScale)

---

## 🔧 STEP-BY-STEP DEPLOYMENT

### **Step 1: Create Required Files**

#### A. Create `vercel.json`:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "run.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "run.py"
    }
  ]
}
```

#### B. Create `requirements.txt`:
```
Flask==3.1.2
Flask-SQLAlchemy==3.1.1
Flask-Migrate==4.1.0
gunicorn==21.2.0
psycopg2-binary==2.9.9
```

#### C. Update `run.py`:
```python
from app import create_app

app = create_app()

# Vercel needs this
if __name__ != "__main__":
    # Production mode for Vercel
    app.config['DEBUG'] = False
```

---

### **Step 2: Setup External Database (REQUIRED)**

**Option A: Supabase (Recommended - FREE)**

1. Go to: https://supabase.com
2. Create new project
3. Get connection string:
   ```
   postgresql://user:pass@host:5432/database
   ```

**Option B: PlanetScale (FREE)**

1. Go to: https://planetscale.com
2. Create database
3. Get connection string

---

### **Step 3: Update config.py**

```python
import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    
    # Use PostgreSQL for Vercel
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql://user:pass@host:5432/database"  # Your Supabase URL
    )
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    SESSION_COOKIE_SECURE = True  # HTTPS only
```

---

### **Step 4: Push to GitHub**

```bash
# Initialize git (if not already)
git init

# Add all files
git add .

# Commit
git commit -m "Prepare for Vercel deployment"

# Create GitHub repo and push
git remote add origin https://github.com/yourusername/quiz-app.git
git branch -M main
git push -u origin main
```

---

### **Step 5: Deploy on Vercel**

1. **Go to:** https://vercel.com
2. **Sign up/Login** with GitHub
3. **Click:** "New Project"
4. **Import** your GitHub repository
5. **Configure:**
   - Framework Preset: Other
   - Build Command: (leave empty)
   - Output Directory: (leave empty)
6. **Add Environment Variables:**
   ```
   DATABASE_URL = postgresql://your-connection-string
   SECRET_KEY = your-random-secret-key
   ```
7. **Click:** Deploy

---

### **Step 6: Initialize Database**

After deployment, you need to create tables:

```bash
# Install Vercel CLI
npm i -g vercel

# Login
vercel login

# Run migration (one-time)
vercel env pull
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
```

Then run your seed scripts:
```bash
python add_prelims_data.py
python create_admin.py
```

---

## 🎯 BETTER ALTERNATIVES FOR YOUR APP

### **Recommended: Render (Better for Flask + Database)**

**Why Render is Better:**
- ✅ Persistent database included
- ✅ SQLite works (or free PostgreSQL)
- ✅ No serverless limitations
- ✅ Easier setup

**Render Deployment:**

1. **Create `requirements.txt`:**
   ```
   Flask==3.1.2
   Flask-SQLAlchemy==3.1.1
   Flask-Migrate==4.1.0
   gunicorn==21.2.0
   ```

2. **Create `build.sh`:**
   ```bash
   #!/usr/bin/env bash
   pip install -r requirements.txt
   python add_prelims_data.py
   python create_admin.py
   ```

3. **Push to GitHub**

4. **Deploy on Render:**
   - Go to: https://render.com
   - New → Web Service
   - Connect GitHub repo
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn run:app`
   - Click "Create Web Service"

5. **Access:** `https://yourapp.onrender.com`

---

## 🆚 COMPARISON

| Feature | Vercel | Render | Local Network |
|---------|--------|--------|---------------|
| Setup | Complex | Easy | Easiest |
| Database | External required | Included | SQLite works |
| Cost | Free | Free | Free |
| Speed | Fast | Medium | Fastest |
| Best For | Static sites | Flask apps | College labs |

---

## 💡 RECOMMENDATION FOR YOUR COMPETITION

### **Best Option: Local Network**

**Why:**
- ✅ No deployment needed
- ✅ SQLite works perfectly
- ✅ No database migration
- ✅ Fastest performance
- ✅ Complete control
- ✅ Works offline

**Setup (2 minutes):**
```bash
# Already configured!
python run.py

# Share: http://YOUR_IP:5000
```

### **If You Need Public URL: Use ngrok**

```bash
# 1. Download ngrok from ngrok.com
# 2. Start Flask
python run.py

# 3. In new terminal
ngrok http 5000

# 4. Share the https URL
https://abc123.ngrok.io
```

---

## ⚡ QUICK DECISION GUIDE

**Choose Local Network if:**
- ✅ All students in same building
- ✅ Competition is today/tomorrow
- ✅ You want it to "just work"

**Choose ngrok if:**
- ✅ Need public URL quickly
- ✅ Remote participants
- ✅ Don't want to setup hosting

**Choose Render if:**
- ✅ Need 24/7 hosting
- ✅ Have time to setup
- ✅ Want permanent URL

**Avoid Vercel because:**
- ❌ Complex database setup
- ❌ Serverless limitations
- ❌ Not designed for Flask + SQLite

---

## 🎓 FOR YOUR COLLEGE COMPETITION

**Recommended Setup:**

```bash
# Day before competition:
1. Test on your laptop: python run.py
2. Get your IP: ipconfig
3. Test on your mobile
4. Write URL on whiteboard

# Competition day:
1. python run.py
2. Share: http://192.168.1.100:5000
3. Students access from mobile
4. Monitor admin dashboard
```

**Backup Plan:**
- Have ngrok ready if WiFi fails
- Keep laptop plugged in
- Disable sleep mode

---

## 📱 MOBILE ACCESS WORKS WITH ALL OPTIONS

Your app is already mobile-responsive!
- ✅ Local network
- ✅ ngrok
- ✅ Render
- ✅ Vercel (with database setup)

All work perfectly on mobile browsers! 📱✅
