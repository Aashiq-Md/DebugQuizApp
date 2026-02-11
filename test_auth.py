"""
Test authentication system using Flask shell

Run: python -i test_auth.py
"""

from app import create_app, db
from app.models import User

app = create_app()

def create_test_user():
    """Create a test user"""
    with app.app_context():
        user = User(
            register_number="REG001",
            email="test@example.com",
            has_attempted=False
        )
        db.session.add(user)
        db.session.commit()
        print(f"[OK] Created user: {user.register_number}")
        return user

def get_user(register_number):
    """Get user by register number"""
    with app.app_context():
        user = User.query.filter_by(register_number=register_number).first()
        if user:
            print(f"User: {user.register_number}, Email: {user.email}")
            print(f"Has Attempted: {user.has_attempted}")
            print(f"Session Token: {user.session_token}")
        else:
            print("User not found")
        return user

def simulate_login(register_number, email):
    """Simulate login process"""
    with app.app_context():
        user = User.query.filter_by(register_number=register_number, email=email).first()
        
        if not user:
            print("[ERROR] Invalid credentials")
            return None
        
        if user.has_attempted:
            print("[ERROR] User has already attempted")
            return None
        
        import uuid
        new_token = str(uuid.uuid4())
        user.session_token = new_token
        db.session.commit()
        
        print(f"[OK] Login successful")
        print(f"Session Token: {new_token}")
        return user

def simulate_logout(register_number):
    """Simulate logout process"""
    with app.app_context():
        user = User.query.filter_by(register_number=register_number).first()
        if user:
            user.session_token = None
            db.session.commit()
            print(f"[OK] Logged out: {user.register_number}")
        else:
            print("User not found")

def mark_attempted(register_number):
    """Mark user as attempted"""
    with app.app_context():
        user = User.query.filter_by(register_number=register_number).first()
        if user:
            user.has_attempted = True
            db.session.commit()
            print(f"[OK] Marked as attempted: {user.register_number}")
        else:
            print("User not found")

def list_all_users():
    """List all users"""
    with app.app_context():
        users = User.query.all()
        print(f"\nTotal users: {len(users)}\n")
        for user in users:
            print(f"Register: {user.register_number}")
            print(f"Email: {user.email}")
            print(f"Attempted: {user.has_attempted}")
            print(f"Session: {user.session_token}")
            print("-" * 50)

# Auto-run on import
print("\n" + "="*60)
print("DEBUGGING COMPETITION - AUTH TESTING")
print("="*60)
print("\nAvailable functions:")
print("  create_test_user() - Create test user")
print("  get_user('REG001') - Get user details")
print("  simulate_login('REG001', 'test@example.com') - Test login")
print("  simulate_logout('REG001') - Test logout")
print("  mark_attempted('REG001') - Mark as attempted")
print("  list_all_users() - List all users")
print("\n" + "="*60 + "\n")
