"""
Delete specific user results and reset their attempt status
Run: python reset_users.py
"""

from app import create_app, db
from app.models import User, Result

app = create_app()

# Register numbers to reset
USERS_TO_RESET = [
    '2413181107001',  # 1st prize
    '2413181107002',  # 2nd prize
    '2413181107007',  # 7007
]

with app.app_context():
    print("\n" + "="*60)
    print("RESETTING USER DATA")
    print("="*60)
    
    for reg_number in USERS_TO_RESET:
        user = User.query.filter_by(register_number=reg_number).first()
        
        if user:
            # Delete results for this user
            results = Result.query.filter_by(user_id=user.id).all()
            for result in results:
                db.session.delete(result)
            
            # Reset has_attempted flag
            user.has_attempted = False
            user.session_token = None
            
            db.session.commit()
            
            print(f"[OK] Reset user: {reg_number}")
            print(f"     - Deleted {len(results)} result(s)")
            print(f"     - Reset has_attempted to False")
        else:
            print(f"[SKIP] User not found: {reg_number}")
    
    print("\n" + "="*60)
    print("RESET COMPLETE")
    print("="*60)
    print("\nThese users can now attempt the quiz again:")
    for reg_number in USERS_TO_RESET:
        print(f"  - {reg_number} / {reg_number}@event.local")
    print("="*60 + "\n")
