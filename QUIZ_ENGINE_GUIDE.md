# SECURE QUIZ ENGINE - PRODUCTION IMPLEMENTATION

## WHY SERVER-SIDE SCORING IS CRITICAL

### Security Threat: Client-Side Score Manipulation

**If scoring is done client-side (INSECURE):**
```javascript
// BAD: Client calculates score and sends to server
let score = 0;
// User can open DevTools and change: score = 100;
fetch('/submit', { method: 'POST', body: JSON.stringify({score: score}) });
```

**Attack Vectors:**
1. **Browser DevTools**: User opens console, modifies JavaScript variables
2. **Network Interception**: User intercepts POST request, changes score value
3. **Modified Client**: User modifies HTML/JS before submission
4. **Replay Attacks**: User captures high-score request, replays it

### Secure Approach: Server-Side Scoring

**Our Implementation (SECURE):**
```python
# GOOD: Server calculates score from database
for question in questions:
    user_answer = submitted_answers.get(f'question_{question.id}')
    if user_answer == question.correct_option:  # Compare with DB
        score += 1
```

**Why This Works:**
1. ✅ **Source of Truth**: Correct answers stored in database (server-side)
2. ✅ **No Trust**: Server never trusts client-submitted scores
3. ✅ **Validation**: Server validates each answer against database
4. ✅ **Immutable**: User cannot modify database correct_option values
5. ✅ **Audit Trail**: All calculations logged server-side

---

## SECURITY FEATURES IMPLEMENTED

### 1. Server-Side Question Shuffling
```python
# SECURITY: Prevents question order manipulation
questions = Question.query.filter_by(event_id=event_id).order_by(func.random()).all()
```
**Why:** Client cannot predict or manipulate question order

### 2. Session-Based Time Tracking
```python
# SECURITY: Store start time in server session
session['quiz_start_time'] = datetime.utcnow().isoformat()
```
**Why:** Client cannot manipulate start time to get more duration

### 3. Server-Side Time Validation
```python
# SECURITY: Calculate time on server, not client
start_time = datetime.fromisoformat(session['quiz_start_time'])
time_taken = int((datetime.utcnow() - start_time).total_seconds())
```
**Why:** Client cannot fake time_taken value

### 4. Reattempt Prevention
```python
# SECURITY: Check before quiz start AND submission
if user.has_attempted:
    flash('You have already attempted this competition', 'error')
    return redirect(url_for('main.dashboard'))
```
**Why:** Prevents multiple attempts to improve score

### 5. Session Validation
```python
# SECURITY: Verify quiz was properly started
if 'quiz_start_time' not in session or 'event_id' not in session:
    flash('Invalid quiz session', 'error')
    return redirect(url_for('main.dashboard'))
```
**Why:** Prevents direct POST to submit endpoint

### 6. Result Ownership Verification
```python
# SECURITY: Verify result belongs to logged-in user
result = Result.query.filter_by(id=result_id, user_id=user.id).first()
```
**Why:** User cannot view other users' results

### 7. Session Cleanup
```python
# SECURITY: Clear sensitive session data after submission
session.pop('quiz_start_time', None)
session.pop('event_id', None)
```
**Why:** Prevents session reuse or manipulation

---

## QUIZ FLOW

### 1. Start Quiz
```
User clicks "Start Quiz"
    ↓
Server validates: user.has_attempted == False
    ↓
Server fetches active event
    ↓
Server shuffles questions (func.random())
    ↓
Server stores: session['quiz_start_time']
    ↓
Render quiz.html with questions
```

### 2. During Quiz
```
Client-side timer counts down
    ↓
User selects answers (radio buttons)
    ↓
Timer auto-submits when time expires
    ↓
Prevent page refresh/back button
```

### 3. Submit Quiz
```
User clicks "Submit"
    ↓
Server validates: user.has_attempted == False
    ↓
Server validates: session exists
    ↓
Server calculates: time_taken (server time)
    ↓
Server validates: time_taken <= duration + grace
    ↓
Server calculates: score (compare with DB)
    ↓
Server stores: Result record
    ↓
Server sets: user.has_attempted = True
    ↓
Server clears: session data
    ↓
Redirect to result page
```

---

## TESTING GUIDE

### 1. Seed Database
```bash
python seed_data.py
```

### 2. Create Test User
```bash
python -c "from test_auth import *; create_test_user()"
```

### 3. Start Application
```bash
python run.py
```

### 4. Test Quiz Flow
1. Visit: http://127.0.0.1:5000
2. Login: REG001 / test@example.com
3. Click "Start Quiz"
4. Answer questions
5. Submit quiz
6. View results

### 5. Test Reattempt Prevention
1. Try to login again with same credentials
2. Should show: "You have already attempted this competition"

### 6. Test Time Validation
1. Start quiz
2. Wait for timer to expire
3. Quiz should auto-submit

### 7. Test Score Calculation
```python
# Verify score is calculated server-side
from app import create_app, db
from app.models import Result, Question

app = create_app()
with app.app_context():
    result = Result.query.first()
    questions = Question.query.filter_by(event_id=result.event_id).all()
    print(f"Score: {result.score}/{len(questions)}")
```

---

## API ENDPOINTS

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/quiz/start` | GET | Yes | Load active event & shuffled questions |
| `/quiz/submit` | POST | Yes | Submit answers & calculate score |
| `/result/<id>` | GET | Yes | Display quiz result |

---

## DATABASE SCHEMA

### Result Table
```sql
CREATE TABLE results (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    event_id INTEGER NOT NULL,
    score INTEGER NOT NULL,        -- Calculated server-side
    time_taken INTEGER NOT NULL,   -- Calculated server-side (seconds)
    submitted_at DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (event_id) REFERENCES events(id)
);
```

---

## SECURITY CHECKLIST

- ✅ Server-side score calculation
- ✅ Server-side time tracking
- ✅ Server-side question shuffling
- ✅ Reattempt prevention (database flag)
- ✅ Session validation
- ✅ Result ownership verification
- ✅ Time limit enforcement
- ✅ Session cleanup after submission
- ✅ Login required decorator
- ✅ CSRF protection (Flask session)

---

## COMMON ATTACK SCENARIOS & DEFENSES

### Attack 1: Modify Score in POST Request
**Attack:** User intercepts POST, changes score=100
**Defense:** Server ignores client score, calculates from database

### Attack 2: Extend Quiz Duration
**Attack:** User modifies client-side timer
**Defense:** Server validates time_taken against session start_time

### Attack 3: View Correct Answers
**Attack:** User inspects HTML/JS for correct answers
**Defense:** Correct answers never sent to client, only stored in DB

### Attack 4: Retake Quiz
**Attack:** User tries to login again after submission
**Defense:** has_attempted flag prevents reattempt

### Attack 5: Submit Without Starting
**Attack:** User directly POSTs to /quiz/submit
**Defense:** Server validates session['quiz_start_time'] exists

### Attack 6: View Other Users' Results
**Attack:** User changes result_id in URL
**Defense:** Server verifies result.user_id == current_user.id

---

## PRODUCTION DEPLOYMENT CHECKLIST

1. ✅ Use PostgreSQL instead of SQLite
2. ✅ Enable HTTPS (SSL/TLS)
3. ✅ Set secure session cookies
4. ✅ Add rate limiting
5. ✅ Enable logging
6. ✅ Add database indexes
7. ✅ Implement backup strategy
8. ✅ Add monitoring/alerting
9. ✅ Use environment variables for secrets
10. ✅ Add input sanitization

---

## NEXT FEATURES

1. Question categories/difficulty levels
2. Partial scoring (negative marking)
3. Question explanations after submission
4. Leaderboard
5. Admin panel for question management
6. Export results to CSV
7. Email notifications
8. Proctoring features (webcam, screen recording)
9. Question images/code snippets
10. Multi-language support
