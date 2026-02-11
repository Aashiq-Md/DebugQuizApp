# 🐛 DEBUGGING COMPETITION PLATFORM - QUICK START GUIDE

## 🚀 HOW TO RUN THE APPLICATION

### **Single Command to Start:**

```bash
python run.py
```

The application will start on: **http://127.0.0.1:5000**

---

## 👥 LOGIN CREDENTIALS

### **For Participants:**

**URL:** http://127.0.0.1:5000/login

**Test Credentials:**
- Register Number: `2413181107001` to `2413181107050`
- Email: `{register_number}@event.local`

**Example:**
```
Register Number: 2413181107001
Email: 2413181107001@event.local
```

### **For Admin:**

**URL:** http://127.0.0.1:5000/admin/login

**Credentials:**
```
Username: admin
Password: admin123
```

---

## 📋 COMPLETE SETUP (First Time Only)

If you're setting up for the first time:

```bash
# 1. Install dependencies
pip install Flask Flask-SQLAlchemy Flask-Migrate

# 2. Initialize database
set FLASK_APP=run.py
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# 3. Seed event and questions
python add_prelims_data.py

# 4. Create admin user
python create_admin.py

# 5. Run application
python run.py
```

---

## 🎯 WHAT'S INCLUDED

### **Event Details:**
- **Name:** Python Debugging Prelims 2026
- **Duration:** 30 minutes
- **Questions:** 30 MCQs
- **Participants:** 50 users (pre-registered)

### **Features:**
✅ Secure authentication  
✅ Server-side scoring  
✅ Anti-cheating measures (tab switch detection, copy/paste disabled)  
✅ Real-time timer  
✅ Answer review after submission  
✅ Admin dashboard with leaderboard  
✅ Winner/Runner-up determination  

---

## 🔐 ANTI-CHEATING FEATURES

When participants take the quiz:
- ❌ Copy/Paste disabled
- ❌ Right-click disabled
- ❌ Keyboard shortcuts blocked (F12, Ctrl+Shift+I, etc.)
- ⚠️ Tab switching monitored (Max 2 warnings → Auto-submit)
- ⏱️ Server-side time tracking
- 🔒 Server-side score calculation

---

## 📊 ADMIN DASHBOARD FEATURES

After logging in as admin, you can see:

1. **Statistics:**
   - Total registered users
   - Completed attempts
   - Pending attempts
   - Total questions

2. **Top 3 Winners:**
   - 🥇 Winner (Gold medal)
   - 🥈 Runner-up 1 (Silver medal)
   - 🥉 Runner-up 2 (Bronze medal)

3. **Complete Leaderboard:**
   - Rank based on: Score → Accuracy → Time
   - Shows all participants with detailed stats

---

## 🏆 RANKING ALGORITHM

```
Rank Score = (Score × 1000) + (Accuracy × 10) - (Time / 10)
```

**Priority:**
1. Higher score wins
2. If tied, higher accuracy wins
3. If still tied, faster time wins

---

## 📁 PROJECT STRUCTURE

```
debugging evevnt/
├── app/
│   ├── __init__.py              # App factory
│   ├── models.py                # Database models
│   ├── routes.py                # All routes (user + admin)
│   └── templates/
│       ├── login.html           # Participant login
│       ├── dashboard.html       # Participant dashboard
│       ├── quiz.html            # Quiz interface
│       ├── result.html          # Result with review
│       ├── admin_login.html     # Admin login
│       └── admin_dashboard.html # Admin panel
│
├── instance/
│   └── debug_platform.db        # SQLite database
│
├── migrations/                  # Database migrations
├── config.py                    # Configuration
├── run.py                       # ⭐ START HERE
├── add_prelims_data.py          # Seed data
└── create_admin.py              # Create admin
```

---

## 🎮 TESTING THE SYSTEM

### **Test as Participant:**
1. Start app: `python run.py`
2. Go to: http://127.0.0.1:5000
3. Login with: `2413181107001` / `2413181107001@event.local`
4. Click "Start Quiz"
5. Answer questions (30 min timer)
6. Submit and view results

### **Test as Admin:**
1. Go to: http://127.0.0.1:5000/admin/login
2. Login with: `admin` / `admin123`
3. View dashboard with:
   - Live statistics
   - Top 3 winners
   - Complete leaderboard

---

## 🛠️ TROUBLESHOOTING

### **Issue: "No module named 'flask'"**
```bash
pip install Flask Flask-SQLAlchemy Flask-Migrate
```

### **Issue: "No active event"**
```bash
python add_prelims_data.py
```

### **Issue: "Admin not found"**
```bash
python create_admin.py
```

### **Issue: Database error**
```bash
set FLASK_APP=run.py
flask db upgrade
```

---

## 📞 QUICK REFERENCE

| What | URL | Credentials |
|------|-----|-------------|
| Participant Login | http://127.0.0.1:5000/login | 2413181107001 / 2413181107001@event.local |
| Admin Login | http://127.0.0.1:5000/admin/login | admin / admin123 |
| Start App | Terminal | `python run.py` |

---

## ✅ VERIFICATION CHECKLIST

Before running the competition:

- [ ] Database seeded (`python add_prelims_data.py`)
- [ ] Admin created (`python create_admin.py`)
- [ ] Event is active (Python Debugging Prelims 2026)
- [ ] 30 questions loaded
- [ ] 50 users registered
- [ ] App running (`python run.py`)

---

## 🎓 FOR DEMONSTRATION

**Tell participants:**
1. Visit: http://127.0.0.1:5000
2. Login with your register number and email
3. Click "Start Quiz" when ready
4. You have 30 minutes
5. Don't switch tabs (max 2 warnings)
6. Submit when done

**For admin monitoring:**
1. Visit: http://127.0.0.1:5000/admin/login
2. Login as admin
3. Monitor live progress
4. View winners after competition

---

## 🚀 ONE-LINE START COMMAND

```bash
python run.py
```

**That's it!** The application is ready to use.

---

**Last Updated:** 2026-02-11  
**Version:** 1.0.0  
**Status:** Production Ready ✅
