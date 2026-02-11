# QUICK START GUIDE

## 1. START APPLICATION

```bash
cd "c:\Users\gkeer\Desktop\debugging evevnt"
python run.py
```

Visit: http://127.0.0.1:5000

## 2. CREATE TEST USER

```bash
python -c "from test_auth import *; create_test_user()"
```

## 3. TEST LOGIN

Credentials:
- Register Number: REG001
- Email: test@example.com

## 4. KEY COMMANDS

```bash
# List all users
python -c "from test_auth import *; list_all_users()"

# Simulate login
python -c "from test_auth import *; simulate_login('REG001', 'test@example.com')"

# Mark as attempted
python -c "from test_auth import *; mark_attempted('REG001')"

# Logout
python -c "from test_auth import *; simulate_logout('REG001')"
```

## 5. WHY DUAL STORAGE?

**Database (session_token column)**:
- Persistent across server restarts
- Enables logout from all devices
- Prevents multiple simultaneous logins
- Security audit trail

**Flask Session (encrypted cookie)**:
- Fast access (no DB query per request)
- Automatic expiration
- CSRF protection
- Client-side storage

## 6. SECURITY FLOW

```
Login → Generate UUID → Store in DB + Session → Access Granted
                ↓
        Invalidates old session_token
```

## 7. PROTECTED ROUTES

```python
@bp.route('/dashboard')
@login_required  # ← Decorator checks session
def dashboard():
    # Only accessible if logged in
    pass
```

## 8. FILES CREATED

✅ app/routes.py - Complete auth system
✅ app/templates/login.html - Login page
✅ app/templates/dashboard.html - Protected page
✅ config.py - Updated with session security
✅ test_auth.py - Testing utilities
✅ AUTHENTICATION_GUIDE.md - Full documentation

## 9. PRODUCTION READY

- ✅ UUID session tokens
- ✅ Session invalidation
- ✅ Reattempt prevention
- ✅ CSRF protection
- ✅ HTTPOnly cookies
- ✅ Decorator-based auth
- ✅ Database validation

## 10. NEXT: ADD USERS

```python
from app import create_app, db
from app.models import User

app = create_app()
with app.app_context():
    user = User(
        register_number="REG002",
        email="user2@example.com"
    )
    db.session.add(user)
    db.session.commit()
```
