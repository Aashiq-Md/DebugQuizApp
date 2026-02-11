"""
Add users to the database
Run: python add_users.py
"""

from app import create_app, db
from app.models import User

app = create_app()

users_to_add = [
    {"register_number": "REG002", "email": "student2@example.com"},
    {"register_number": "REG003", "email": "student3@example.com"},
    {"register_number": "REG004", "email": "student4@example.com"},
    {"register_number": "REG005", "email": "student5@example.com"},
]

with app.app_context():
    for user_data in users_to_add:
        existing = User.query.filter_by(register_number=user_data["register_number"]).first()
        if existing:
            print(f"[SKIP] {user_data['register_number']} already exists")
        else:
            user = User(**user_data)
            db.session.add(user)
            print(f"[OK] Added {user_data['register_number']}")
    
    db.session.commit()
    print("\nDone! Total users:", User.query.count())
