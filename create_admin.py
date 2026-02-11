"""
Create admin user
Run: python create_admin.py
"""

from app import create_app, db
from app.models import Admin

app = create_app()

with app.app_context():
    # Check if admin exists
    admin = Admin.query.filter_by(username='admin').first()
    
    if admin:
        print("[SKIP] Admin already exists")
        print(f"Username: admin")
        print(f"Password: admin123")
    else:
        # Create admin
        admin = Admin(
            username='admin',
            password='admin123'  # In production, use hashed passwords
        )
        db.session.add(admin)
        db.session.commit()
        
        print("[OK] Admin created successfully!")
        print(f"Username: admin")
        print(f"Password: admin123")
        print(f"\nAdmin Login URL: http://127.0.0.1:5000/admin/login")
