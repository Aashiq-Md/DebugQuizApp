# 🚀 RENDER DEPLOYMENT GUIDE

## ✅ FILES CREATED FOR DEPLOYMENT

1. ✅ `requirements.txt` - Python dependencies
2. ✅ `build.sh` - Build script for Render
3. ✅ `.gitignore` - Git ignore file

---

## 📋 STEP-BY-STEP DEPLOYMENT

### **Step 1: Prepare Git Repository**

```bash
# Navigate to project folder
cd "c:\Users\gkeer\Desktop\debugging evevnt"

# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Quiz Platform"
```

### **Step 2: Push to GitHub**

1. **Create GitHub Repository:**
   - Go to: https://github.com/new
   - Name: `debugging-competition-platform`
   - Make it **Private** (recommended)
   - Don't initialize with README
   - Click "Create repository"

2. **Push Your Code:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/debugging-competition-platform.git
   git branch -M main
   git push -u origin main
   ```

### **Step 3: Deploy on Render**

1. **Sign Up/Login:**
   - Go to: https://render.com
   - Sign up with GitHub (easiest)

2. **Create New Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select `debugging-competition-platform`

3. **Configure Service:**
   ```
   Name: debugging-quiz-platform
   Region: Choose closest to you
   Branch: main
   Root Directory: (leave blank)
   Runtime: Python 3
   Build Command: ./build.sh
   Start Command: gunicorn run:app
   ```

4. **Set Environment Variables:**
   Click "Advanced" → Add Environment Variables:
   ```
   SECRET_KEY = your-secret-key-here-change-this
   FLASK_ENV = production
   ```

5. **Choose Plan:**
   - Select **Free** plan
   - Click "Create Web Service"

### **Step 4: Wait for Deployment**

- Render will:
  1. Clone your repository
  2. Install dependencies
  3. Run build.sh (create database, seed data)
  4. Start your app
  
- Takes 2-5 minutes
- Watch the logs for progress

### **Step 5: Access Your App**

Once deployed, you'll get a URL like:
```
https://debugging-quiz-platform.onrender.com
```

**Share with students:**
- Participants: `https://your-app.onrender.com/login`
- Admin: `https://your-app.onrender.com/admin/login`

---

## 🔧 IMPORTANT NOTES

### **⚠️ Free Tier Limitations:**

1. **Cold Starts:**
   - App sleeps after 15 min of inactivity
   - First request takes 30-60 seconds to wake up
   - **Solution:** Keep a tab open during competition

2. **Database:**
   - SQLite file resets on each deploy
   - **Solution:** Use persistent storage or PostgreSQL

3. **750 Hours/Month:**
   - Free tier gives 750 hours
   - Enough for competitions

### **🔥 Keep App Awake During Competition:**

**Option A: Use UptimeRobot (Free)**
1. Go to: https://uptimerobot.com
2. Add monitor for your Render URL
3. Pings every 5 minutes
4. Keeps app awake

**Option B: Manual**
- Keep admin dashboard open in browser
- Refreshes automatically

---

## 📱 MOBILE ACCESS

Once deployed, students can access from:
- ✅ Mobile phones
- ✅ Tablets
- ✅ Laptops
- ✅ Any device with internet

**No WiFi restrictions!** Works from anywhere.

---

## 🔄 UPDATE YOUR APP

When you make changes:

```bash
# Make your changes
# Then commit and push

git add .
git commit -m "Updated quiz questions"
git push origin main
```

Render auto-deploys on push! 🎉

---

## 🐛 TROUBLESHOOTING

### **Build Failed:**
- Check build logs in Render dashboard
- Verify all files are committed to Git
- Check requirements.txt has correct versions

### **App Not Starting:**
- Check start command: `gunicorn run:app`
- Verify run.py exists
- Check logs for errors

### **Database Empty:**
- Check build.sh ran successfully
- Verify add_prelims_data.py and create_admin.py exist
- Check build logs

### **500 Error:**
- Check application logs in Render
- Verify SECRET_KEY is set
- Check database was created

---

## 🎯 PRODUCTION CHECKLIST

Before competition:

- [ ] App deployed successfully
- [ ] Test login from mobile
- [ ] Admin dashboard accessible
- [ ] Questions loaded (30 questions)
- [ ] Users created (50 users)
- [ ] Admin account works (admin/admin123)
- [ ] Test quiz submission
- [ ] Check leaderboard displays
- [ ] Set up UptimeRobot (optional)
- [ ] Share URL with students

---

## 💡 ALTERNATIVE: RENDER + POSTGRESQL

For persistent database:

1. **Create PostgreSQL Database on Render:**
   - New → PostgreSQL
   - Free tier available
   - Get connection string

2. **Update config.py:**
   ```python
   import os
   
   class Config:
       SECRET_KEY = os.getenv("SECRET_KEY", "dev-key")
       SQLALCHEMY_DATABASE_URI = os.getenv(
           "DATABASE_URL",
           "sqlite:///debug_platform.db"
       )
   ```

3. **Add DATABASE_URL to Render:**
   - Copy PostgreSQL connection string
   - Add as environment variable

---

## 🚀 QUICK COMMANDS

```bash
# Initialize Git
git init
git add .
git commit -m "Initial commit"

# Push to GitHub
git remote add origin YOUR_GITHUB_URL
git push -u origin main

# Update after changes
git add .
git commit -m "Update"
git push
```

---

## 📞 FINAL URLS

After deployment, you'll have:

```
Main App: https://your-app.onrender.com
Participant Login: https://your-app.onrender.com/login
Admin Login: https://your-app.onrender.com/admin/login
```

**Share these URLs with students!** 📱✅

---

## ⏱️ DEPLOYMENT TIME

- **First Deploy:** 5-10 minutes
- **Updates:** 2-3 minutes
- **Cold Start:** 30-60 seconds

---

**Ready to deploy!** Follow the steps above. 🚀
