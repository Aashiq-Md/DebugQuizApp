"""
Update Python Debugging Prelims 2024 with exact 30 questions
Run: python update_prelims_questions.py
"""

from app import create_app, db
from app.models import Event, Question

app = create_app()

EVENT_NAME = "Python Debugging Prelims 2024"

QUESTIONS = [
    {
        "text": "What is the output of the following code?\nprint(10 / 0)",
        "a": "0",
        "b": "Infinity",
        "c": "ZeroDivisionError",
        "d": "None",
        "correct": "C"
    },
    {
        "text": "Identify the error in this code:\nx = input(\"Enter number: \")\nprint(x + 5)",
        "a": "TypeError",
        "b": "ValueError",
        "c": "NameError",
        "d": "SyntaxError",
        "correct": "A"
    },
    {
        "text": "Why does this code raise an error?\nif True\n    print(\"Hello\")",
        "a": "IndentationError",
        "b": "SyntaxError",
        "c": "NameError",
        "d": "TypeError",
        "correct": "B"
    },
    {
        "text": "What is the issue in the following code?\nfor i in range(5):\nprint(i)",
        "a": "SyntaxError",
        "b": "IndentationError",
        "c": "NameError",
        "d": "Logic Error",
        "correct": "B"
    },
    {
        "text": "What error will occur?\nprint(y)",
        "a": "ValueError",
        "b": "TypeError",
        "c": "NameError",
        "d": "IndexError",
        "correct": "C"
    },
    {
        "text": "Why does this code fail?\na = [1, 2, 3]\nprint(a[3])",
        "a": "KeyError",
        "b": "IndexError",
        "c": "TypeError",
        "d": "ValueError",
        "correct": "B"
    },
    {
        "text": "What is wrong with this function?\ndef add(a, b):\nreturn a + b",
        "a": "SyntaxError",
        "b": "IndentationError",
        "c": "TypeError",
        "d": "No error",
        "correct": "B"
    },
    {
        "text": "What error occurs here?\nint(\"abc\")",
        "a": "TypeError",
        "b": "ValueError",
        "c": "NameError",
        "d": "IndexError",
        "correct": "B"
    },
    {
        "text": "Why does this code not work?\nx = 5\nif x = 10:\n    print(\"Ten\")",
        "a": "TypeError",
        "b": "SyntaxError",
        "c": "NameError",
        "d": "IndentationError",
        "correct": "B"
    },
    {
        "text": "Identify the issue:\nwhile True:\n    print(\"Loop\")",
        "a": "SyntaxError",
        "b": "RuntimeError",
        "c": "Infinite loop",
        "d": "NameError",
        "correct": "C"
    },
    {
        "text": "What happens here?\nlst = [1, 2, 3]\nlst.append(4, 5)",
        "a": "ValueError",
        "b": "TypeError",
        "c": "IndexError",
        "d": "No error",
        "correct": "B"
    },
    {
        "text": "What is the problem?\nprint(len(5))",
        "a": "NameError",
        "b": "TypeError",
        "c": "ValueError",
        "d": "SyntaxError",
        "correct": "B"
    },
    {
        "text": "What error is raised?\nd = {\"a\": 1}\nprint(d[\"b\"])",
        "a": "IndexError",
        "b": "KeyError",
        "c": "TypeError",
        "d": "NameError",
        "correct": "B"
    },
    {
        "text": "What is wrong with this code?\nimport math\nprint(math.PI)",
        "a": "AttributeError",
        "b": "NameError",
        "c": "TypeError",
        "d": "SyntaxError",
        "correct": "A"
    },
    {
        "text": "Why does this fail?\nx = [1, 2, 3]\nx.remove(4)",
        "a": "IndexError",
        "b": "KeyError",
        "c": "ValueError",
        "d": "TypeError",
        "correct": "C"
    },
    {
        "text": "Identify the bug:\nfor i in range(3):\n    i += 1\nprint(i)",
        "a": "SyntaxError",
        "b": "Logic Error",
        "c": "NameError",
        "d": "IndentationError",
        "correct": "B"
    },
    {
        "text": "What is the issue?\na = (1, 2, 3)\na[0] = 10",
        "a": "TypeError",
        "b": "ValueError",
        "c": "IndexError",
        "d": "AttributeError",
        "correct": "A"
    },
    {
        "text": "What error occurs?\nfloat(\"10.5.3\")",
        "a": "TypeError",
        "b": "SyntaxError",
        "c": "ValueError",
        "d": "NameError",
        "correct": "C"
    },
    {
        "text": "Why is this incorrect?\ndef func():\n    x = 10\nprint(x)",
        "a": "NameError",
        "b": "TypeError",
        "c": "SyntaxError",
        "d": "No error",
        "correct": "A"
    },
    {
        "text": "What error will be thrown?\nimport os\nos.remove(\"file_that_does_not_exist.txt\")",
        "a": "ValueError",
        "b": "FileNotFoundError",
        "c": "ImportError",
        "d": "KeyError",
        "correct": "B"
    },
    {
        "text": "What is the bug?\na = [1, 2, 3]\nb = a\nb.append(4)\nprint(a)",
        "a": "SyntaxError",
        "b": "No bug (unexpected aliasing)",
        "c": "IndexError",
        "d": "NameError",
        "correct": "B"
    },
    {
        "text": "What issue exists?\nif 5 in \"12345\":\n    print(\"Yes\")",
        "a": "SyntaxError",
        "b": "TypeError",
        "c": "Logic Error",
        "d": "NameError",
        "correct": "B"
    },
    {
        "text": "What is wrong here?\ntry:\n    print(10 / 0)\nexcept:\nprint(\"Error\")",
        "a": "IndentationError",
        "b": "SyntaxError",
        "c": "TypeError",
        "d": "ValueError",
        "correct": "A"
    },
    {
        "text": "What happens?\nx = None\nprint(x + 1)",
        "a": "ValueError",
        "b": "TypeError",
        "c": "NameError",
        "d": "SyntaxError",
        "correct": "B"
    },
    {
        "text": "Identify the error:\nopen(\"data.txt\", \"r\")\n(Assume file does not exist)",
        "a": "IOError",
        "b": "FileNotFoundError",
        "c": "ValueError",
        "d": "ImportError",
        "correct": "B"
    },
    {
        "text": "What is the problem?\nprint(\"Hello\" * \"3\")",
        "a": "SyntaxError",
        "b": "TypeError",
        "c": "ValueError",
        "d": "NameError",
        "correct": "B"
    },
    {
        "text": "What error occurs?\nx = [1, 2, 3]\nprint(x.index(5))",
        "a": "ValueError",
        "b": "IndexError",
        "c": "KeyError",
        "d": "TypeError",
        "correct": "A"
    },
    {
        "text": "Why is this code wrong?\ndef f(a, b=2, c):\n    return a + b + c",
        "a": "SyntaxError",
        "b": "TypeError",
        "c": "NameError",
        "d": "IndentationError",
        "correct": "A"
    },
    {
        "text": "What happens here?\nprint(type(type(int)))",
        "a": "<class 'int'>",
        "b": "<class 'type'>",
        "c": "<class 'object'>",
        "d": "Error",
        "correct": "B"
    },
    {
        "text": "Identify the debugging issue:\nx = 10\nif x > 5:\n    pass\nelse:\n    print(\"Small\")",
        "a": "SyntaxError",
        "b": "Logic Error",
        "c": "No error",
        "d": "IndentationError",
        "correct": "C"
    }
]

with app.app_context():
    print("\n" + "="*60)
    print("UPDATING PRELIMS QUESTIONS")
    print("="*60)
    
    event = Event.query.filter_by(name=EVENT_NAME).first()
    
    if not event:
        print("\n[ERROR] Event not found. Run add_prelims_data.py first.")
        exit(1)
    
    # Delete existing questions for this event
    existing_count = Question.query.filter_by(event_id=event.id).count()
    if existing_count > 0:
        Question.query.filter_by(event_id=event.id).delete()
        db.session.commit()
        print(f"\n[OK] Deleted {existing_count} old questions")
    
    # Add new questions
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
    
    db.session.commit()
    
    print(f"[OK] Added {len(QUESTIONS)} new questions")
    
    print("\n" + "="*60)
    print("UPDATE COMPLETE")
    print("="*60)
    print(f"Event: {event.name}")
    print(f"Total Questions: {len(QUESTIONS)}")
    print(f"Duration: {event.duration_minutes} minutes")
    print("="*60 + "\n")
