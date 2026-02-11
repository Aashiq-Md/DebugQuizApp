"""
Seed database with test event and questions
Run: python seed_data.py
"""

from app import create_app, db
from app.models import Event, Question

app = create_app()

with app.app_context():
    # Create event
    event = Event.query.filter_by(name="Python Debugging Challenge").first()
    
    if not event:
        event = Event(
            name="Python Debugging Challenge",
            duration_minutes=30,
            is_active=True
        )
        db.session.add(event)
        db.session.commit()
        print(f"[OK] Created event: {event.name}")
    else:
        print(f"[SKIP] Event already exists: {event.name}")
    
    # Create questions
    questions_data = [
        {
            "question_text": "What is the output of: print(type([]))?",
            "option_a": "<class 'list'>",
            "option_b": "<class 'dict'>",
            "option_c": "<class 'tuple'>",
            "option_d": "<class 'set'>",
            "correct_option": "A"
        },
        {
            "question_text": "Which keyword is used to define a function in Python?",
            "option_a": "function",
            "option_b": "def",
            "option_c": "func",
            "option_d": "define",
            "correct_option": "B"
        },
        {
            "question_text": "What is the result of: 10 // 3?",
            "option_a": "3.33",
            "option_b": "3",
            "option_c": "4",
            "option_d": "3.0",
            "correct_option": "B"
        },
        {
            "question_text": "Which of the following is mutable in Python?",
            "option_a": "tuple",
            "option_b": "string",
            "option_c": "list",
            "option_d": "int",
            "correct_option": "C"
        },
        {
            "question_text": "What does the 'len()' function return for an empty list?",
            "option_a": "None",
            "option_b": "0",
            "option_c": "False",
            "option_d": "Error",
            "correct_option": "B"
        },
        {
            "question_text": "Which operator is used for exponentiation in Python?",
            "option_a": "^",
            "option_b": "**",
            "option_c": "exp",
            "option_d": "pow",
            "correct_option": "B"
        },
        {
            "question_text": "What is the output of: bool([])?",
            "option_a": "True",
            "option_b": "False",
            "option_c": "None",
            "option_d": "Error",
            "correct_option": "B"
        },
        {
            "question_text": "Which method is used to add an element to the end of a list?",
            "option_a": "add()",
            "option_b": "insert()",
            "option_c": "append()",
            "option_d": "push()",
            "correct_option": "C"
        },
        {
            "question_text": "What is the correct way to create a dictionary in Python?",
            "option_a": "dict = []",
            "option_b": "dict = ()",
            "option_c": "dict = {}",
            "option_d": "dict = <>",
            "correct_option": "C"
        },
        {
            "question_text": "Which keyword is used to handle exceptions in Python?",
            "option_a": "catch",
            "option_b": "except",
            "option_c": "handle",
            "option_d": "error",
            "correct_option": "B"
        }
    ]
    
    existing_count = Question.query.filter_by(event_id=event.id).count()
    
    if existing_count == 0:
        for q_data in questions_data:
            question = Question(
                event_id=event.id,
                category="Python Basics",
                **q_data
            )
            db.session.add(question)
        
        db.session.commit()
        print(f"[OK] Added {len(questions_data)} questions")
    else:
        print(f"[SKIP] Questions already exist ({existing_count} questions)")
    
    print("\n" + "="*60)
    print("DATABASE SEEDED SUCCESSFULLY")
    print("="*60)
    print(f"Event: {event.name}")
    print(f"Duration: {event.duration_minutes} minutes")
    print(f"Questions: {Question.query.filter_by(event_id=event.id).count()}")
    print(f"Active: {event.is_active}")
    print("="*60)
