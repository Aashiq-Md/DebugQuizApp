"""
Add Python Debugging Prelims 2024 Event with 30 Questions and 50 Users
Run: python add_prelims_data.py
"""

from app import create_app, db
from app.models import User, Event, Question

app = create_app()

# Event data
EVENT_NAME = "Python Debugging Prelims 2024"
EVENT_DURATION = 30

# Questions data - What will be the output/error?
QUESTIONS = [
    {"text": "print(10 / 0)", "a": "0", "b": "Infinity", "c": "ZeroDivisionError", "d": "None", "correct": "C"},
    {"text": "x = input(\"Enter: \")\nprint(x + 5)", "a": "TypeError", "b": "Works fine", "c": "ValueError", "d": "NameError", "correct": "A"},
    {"text": "if True\n    print(\"Hello\")", "a": "Works fine", "b": "SyntaxError", "c": "IndentationError", "d": "NameError", "correct": "B"},
    {"text": "for i in range(5):\nprint(i)", "a": "Works fine", "b": "IndentationError", "c": "SyntaxError", "d": "NameError", "correct": "B"},
    {"text": "print(y)", "a": "None", "b": "0", "c": "NameError", "d": "ValueError", "correct": "C"},
    {"text": "a = [1, 2, 3]\nprint(a[3])", "a": "None", "b": "IndexError", "c": "ValueError", "d": "KeyError", "correct": "B"},
    {"text": "def add(a, b):\n    return a + b", "a": "SyntaxError", "b": "Works fine", "c": "IndentationError", "d": "NameError", "correct": "B"},
    {"text": "int(\"abc\")", "a": "0", "b": "ValueError", "c": "TypeError", "d": "None", "correct": "B"},
    {"text": "if x = 10:\n    print(x)", "a": "Works fine", "b": "SyntaxError", "c": "NameError", "d": "ValueError", "correct": "B"},
    {"text": "while True:\n    print(\"Loop\")", "a": "SyntaxError", "b": "Works once", "c": "Infinite loop", "d": "NameError", "correct": "C"},
    {"text": "lst = [1, 2, 3]\nlst.append(4, 5)", "a": "Works fine", "b": "TypeError", "c": "ValueError", "d": "AttributeError", "correct": "B"},
    {"text": "print(len(5))", "a": "1", "b": "TypeError", "c": "0", "d": "ValueError", "correct": "B"},
    {"text": "d = {\"a\": 1}\nprint(d[\"b\"])", "a": "None", "b": "KeyError", "c": "ValueError", "d": "AttributeError", "correct": "B"},
    {"text": "import math\nprint(math.PI)", "a": "AttributeError", "b": "Works fine", "c": "ImportError", "d": "NameError", "correct": "A"},
    {"text": "x = [1, 2, 3]\nx.remove(4)", "a": "Works fine", "b": "IndexError", "c": "ValueError", "d": "KeyError", "correct": "C"},
    {"text": "for i in range(3):\n    i += 1\nprint(i)", "a": "SyntaxError", "b": "IndentationError", "c": "Works fine", "d": "NameError", "correct": "C"},
    {"text": "a = (1, 2, 3)\na[0] = 10", "a": "TypeError", "b": "Works fine", "c": "ValueError", "d": "IndexError", "correct": "A"},
    {"text": "float(\"10.5.3\")", "a": "10.5", "b": "10.53", "c": "ValueError", "d": "TypeError", "correct": "C"},
    {"text": "def func():\n    x = 10\n    print(x)", "a": "Works fine", "b": "NameError", "c": "SyntaxError", "d": "IndentationError", "correct": "A"},
    {"text": "import os\nos.remove(\"missing.txt\")", "a": "Works fine", "b": "FileNotFoundError", "c": "OSError", "d": "IOError", "correct": "B"},
    {"text": "a = [1, 2, 3]\nb = a\nb.append(4)\nprint(a)", "a": "[1, 2, 3]", "b": "[1, 2, 3, 4]", "c": "None", "d": "Error", "correct": "B"},
    {"text": "if 5 in \"12345\":\n    print(\"Found\")", "a": "Works fine", "b": "TypeError", "c": "ValueError", "d": "False", "correct": "B"},
    {"text": "try:\n    print(10 / 0)\nexcept:\n    print(\"Error\")", "a": "Works fine", "b": "SyntaxError", "c": "IndentationError", "d": "ZeroDivisionError", "correct": "A"},
    {"text": "x = None\nprint(x + 1)", "a": "1", "b": "TypeError", "c": "None", "d": "ValueError", "correct": "B"},
    {"text": "open(\"data.txt\", \"r\")", "a": "Works fine", "b": "FileNotFoundError", "c": "IOError", "d": "OSError", "correct": "B"},
    {"text": "print(\"Hello\" * \"3\")", "a": "HelloHelloHello", "b": "TypeError", "c": "Hello3", "d": "3", "correct": "B"},
    {"text": "x = [1, 2, 3]\nprint(x.index(5))", "a": "ValueError", "b": "IndexError", "c": "KeyError", "d": "-1", "correct": "A"},
    {"text": "def f(a, b=2, c):\n    return a + b + c", "a": "SyntaxError", "b": "Works fine", "c": "TypeError", "d": "NameError", "correct": "A"},
    {"text": "print(type(type(int)))", "a": "<class 'int'>", "b": "<class 'type'>", "c": "<class 'object'>", "d": "Error", "correct": "B"},
    {"text": "x = 10\nif x > 5:\n    pass\nelse:\nprint(\"Small\")", "a": "Small", "b": "Nothing", "c": "IndentationError", "d": "SyntaxError", "correct": "C"},
]

with app.app_context():
    print("\n" + "="*60)
    print("PYTHON DEBUGGING PRELIMS 2024 - DATA SETUP")
    print("="*60)
    
    # Create event
    event = Event.query.filter_by(name=EVENT_NAME).first()
    
    if not event:
        event = Event(
            name=EVENT_NAME,
            duration_minutes=EVENT_DURATION,
            is_active=True
        )
        db.session.add(event)
        db.session.commit()
        print(f"\n[OK] Created event: {event.name} (ID: {event.id})")
    else:
        print(f"\n[SKIP] Event already exists: {event.name} (ID: {event.id})")
    
    # Add questions
    existing_questions = Question.query.filter_by(event_id=event.id).count()
    questions_added = 0
    
    if existing_questions == 0:
        for idx, q in enumerate(QUESTIONS, 1):
            question = Question(
                event_id=event.id,
                category="Python Debugging",
                question_text=q["text"],
                option_a=q["a"],
                option_b=q["b"],
                option_c=q["c"],
                option_d=q["d"],
                correct_option=q["correct"]
            )
            db.session.add(question)
            questions_added += 1
        
        db.session.commit()
        print(f"[OK] Added {questions_added} questions")
    else:
        print(f"[SKIP] Questions already exist ({existing_questions} questions)")
    
    # Create 50 users
    users_added = 0
    start_reg = 2413181107001
    
    for i in range(50):
        reg_number = str(start_reg + i)
        email = f"{reg_number}@event.local"
        
        existing_user = User.query.filter_by(register_number=reg_number).first()
        
        if not existing_user:
            user = User(
                register_number=reg_number,
                email=email,
                has_attempted=False
            )
            db.session.add(user)
            users_added += 1
    
    db.session.commit()
    
    if users_added > 0:
        print(f"[OK] Added {users_added} users")
    else:
        print(f"[SKIP] All users already exist")
    
    # Summary
    total_users = User.query.count()
    total_questions = Question.query.filter_by(event_id=event.id).count()
    
    print("\n" + "="*60)
    print("SETUP COMPLETE")
    print("="*60)
    print(f"Event ID: {event.id}")
    print(f"Event Name: {event.name}")
    print(f"Duration: {event.duration_minutes} minutes")
    print(f"Active: {event.is_active}")
    print(f"Total Questions: {total_questions}")
    print(f"Total Users: {total_users}")
    print(f"Users Added: {users_added}")
    print(f"Questions Added: {questions_added}")
    print("\nSample Login Credentials:")
    print("  Register: 2413181107001")
    print("  Email: 2413181107001@event.local")
    print("="*60 + "\n")
