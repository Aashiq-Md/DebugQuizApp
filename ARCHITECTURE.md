# QUIZ ENGINE ARCHITECTURE

## SYSTEM ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────┐
│                         CLIENT SIDE                          │
├─────────────────────────────────────────────────────────────┤
│  Browser                                                     │
│  ├── login.html          (Authentication)                   │
│  ├── dashboard.html      (Event Selection)                  │
│  ├── quiz.html           (Question Display + Timer)         │
│  └── result.html         (Score Display)                    │
│                                                              │
│  JavaScript Timer (Client-side countdown only)              │
│  └── Auto-submit when time expires                          │
└─────────────────────────────────────────────────────────────┘
                            ↕ HTTPS
┌─────────────────────────────────────────────────────────────┐
│                        SERVER SIDE                           │
├─────────────────────────────────────────────────────────────┤
│  Flask Application (routes.py)                              │
│  ├── /login              (POST) → Authenticate              │
│  ├── /dashboard          (GET)  → Show events               │
│  ├── /quiz/start         (GET)  → Load & shuffle questions  │
│  ├── /quiz/submit        (POST) → Calculate score           │
│  └── /result/<id>        (GET)  → Display result            │
│                                                              │
│  Security Layer                                              │
│  ├── @login_required     (Decorator)                        │
│  ├── Session validation  (Flask session)                    │
│  ├── CSRF protection     (Built-in)                         │
│  └── Result ownership    (User verification)                │
└─────────────────────────────────────────────────────────────┘
                            ↕ SQLAlchemy ORM
┌─────────────────────────────────────────────────────────────┐
│                         DATABASE                             │
├─────────────────────────────────────────────────────────────┤
│  SQLite (models.py)                                          │
│  ├── users               (Authentication + Attempt flag)    │
│  ├── events              (Competition metadata)             │
│  ├── questions           (Questions + Correct answers)      │
│  └── results             (Scores + Time taken)              │
└─────────────────────────────────────────────────────────────┘
```

---

## DATA FLOW: QUIZ SUBMISSION

```
┌──────────────┐
│   Browser    │
│  (quiz.html) │
└──────┬───────┘
       │ POST /quiz/submit
       │ {question_1: "A", question_2: "B", ...}
       ↓
┌──────────────────────────────────────────────┐
│           Flask Route Handler                │
│         /quiz/submit (POST)                  │
├──────────────────────────────────────────────┤
│  1. Verify @login_required                   │
│  2. Check user.has_attempted == False        │
│  3. Validate session['quiz_start_time']      │
│  4. Calculate time_taken (server time)       │
│  5. Fetch questions from database            │
│  6. Compare answers with DB correct_option   │
│  7. Calculate score (server-side)            │
│  8. Create Result record                     │
│  9. Set user.has_attempted = True            │
│  10. Clear session data                      │
│  11. Redirect to /result/<id>                │
└──────────────┬───────────────────────────────┘
               ↓
┌──────────────────────────────────────────────┐
│              Database Write                  │
├──────────────────────────────────────────────┤
│  INSERT INTO results (                       │
│    user_id,                                  │
│    event_id,                                 │
│    score,        ← Calculated server-side    │
│    time_taken,   ← Calculated server-side    │
│    submitted_at                              │
│  )                                           │
│                                              │
│  UPDATE users                                │
│  SET has_attempted = True                    │
│  WHERE id = ?                                │
└──────────────┬───────────────────────────────┘
               ↓
┌──────────────────────────────────────────────┐
│           Response to Browser                │
│         Redirect to /result/<id>             │
└──────────────────────────────────────────────┘
```

---

## SECURITY LAYERS

```
┌─────────────────────────────────────────────────────────┐
│                    ATTACK SURFACE                        │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│  Layer 1: Authentication                                 │
│  ├── Login required for all quiz routes                 │
│  ├── Session token validation                           │
│  └── User verification against database                 │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│  Layer 2: Authorization                                  │
│  ├── Check user.has_attempted before quiz start         │
│  ├── Verify result ownership before display             │
│  └── Validate session data exists                       │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│  Layer 3: Data Validation                                │
│  ├── Server-side score calculation                      │
│  ├── Server-side time calculation                       │
│  ├── Time limit enforcement                             │
│  └── Answer comparison with database                    │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│  Layer 4: Session Management                             │
│  ├── Store start time in server session                 │
│  ├── Clear session after submission                     │
│  └── Prevent session reuse                              │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│  Layer 5: Database Integrity                             │
│  ├── has_attempted flag (prevent reattempt)             │
│  ├── Foreign key constraints                            │
│  └── Immutable correct_option values                    │
└─────────────────────────────────────────────────────────┘
                            ↓
                    ✅ SECURE SYSTEM
```

---

## SCORING COMPARISON

### ❌ INSECURE: Client-Side Scoring

```
Browser                          Server
  │                                │
  ├─ Calculate score = 8          │
  │  (User modifies to 10)        │
  │                                │
  ├─ POST {score: 10} ────────────>│
  │                                │
  │                                ├─ Save score = 10
  │                                │  (Trusts client!)
  │                                │
  │<──────── Success ──────────────┤
  │                                │
```

**Problem:** User can manipulate score in browser

---

### ✅ SECURE: Server-Side Scoring

```
Browser                          Server                    Database
  │                                │                          │
  ├─ POST {                        │                          │
  │   q1: "A",                     │                          │
  │   q2: "B"                      │                          │
  │ } ─────────────────────────────>│                          │
  │                                │                          │
  │                                ├─ Fetch questions ───────>│
  │                                │                          │
  │                                │<─ {q1: correct="A", ─────┤
  │                                │    q2: correct="C"}      │
  │                                │                          │
  │                                ├─ Compare:               │
  │                                │   q1: A == A ✓ (score++) │
  │                                │   q2: B == C ✗           │
  │                                │                          │
  │                                ├─ Final score = 1         │
  │                                │                          │
  │                                ├─ Save score = 1 ────────>│
  │                                │                          │
  │<──────── Success ──────────────┤                          │
  │                                │                          │
```

**Protection:** Server calculates score from database (source of truth)

---

## FILE STRUCTURE

```
debugging evevnt/
│
├── app/
│   ├── __init__.py              # App factory
│   ├── models.py                # Database models
│   ├── routes.py                # Quiz routes ⭐
│   └── templates/
│       ├── login.html           # Authentication
│       ├── dashboard.html       # Event selection
│       ├── quiz.html            # Question display ⭐
│       └── result.html          # Score display ⭐
│
├── instance/
│   └── debug_platform.db        # SQLite database
│
├── migrations/                  # Flask-Migrate
│
├── config.py                    # Configuration
├── run.py                       # Application entry
│
├── seed_data.py                 # Database seeding ⭐
├── test_quiz.py                 # Testing utility ⭐
├── test_auth.py                 # Auth testing
├── add_users.py                 # User management
│
└── Documentation/
    ├── QUIZ_ENGINE_GUIDE.md     # Complete guide ⭐
    ├── IMPLEMENTATION_SUMMARY.md # Summary ⭐
    ├── AUTHENTICATION_GUIDE.md  # Auth docs
    └── QUICK_START.md           # Quick reference
```

⭐ = New files for quiz engine

---

## DEPLOYMENT ARCHITECTURE

```
┌─────────────────────────────────────────────────────────┐
│                    Production Setup                      │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  Load Balancer (Nginx)                                  │
│         │                                                │
│         ├─── Flask App Instance 1                       │
│         ├─── Flask App Instance 2                       │
│         └─── Flask App Instance 3                       │
│                     │                                    │
│                     ↓                                    │
│              PostgreSQL Database                         │
│              (with connection pooling)                   │
│                     │                                    │
│                     ↓                                    │
│              Redis (Session storage)                     │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## MONITORING POINTS

```
1. Authentication Rate
   └── Track login attempts per minute

2. Quiz Start Rate
   └── Monitor concurrent quiz sessions

3. Submission Rate
   └── Track quiz completions

4. Average Score
   └── Monitor question difficulty

5. Average Time
   └── Verify time limits are appropriate

6. Error Rate
   └── Track validation failures

7. Database Performance
   └── Monitor query execution time
```
