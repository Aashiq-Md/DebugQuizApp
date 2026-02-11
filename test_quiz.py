"""
Test Quiz Engine
Run: python test_quiz.py
"""

from app import create_app, db
from app.models import User, Event, Question, Result

app = create_app()

def test_quiz_data():
    """Verify quiz data is ready"""
    with app.app_context():
        print("\n" + "="*60)
        print("QUIZ ENGINE TEST")
        print("="*60)
        
        # Check event
        event = Event.query.filter_by(is_active=True).first()
        if event:
            print(f"\n[OK] Active Event: {event.name}")
            print(f"     Duration: {event.duration_minutes} minutes")
        else:
            print("\n[ERROR] No active event found")
            return
        
        # Check questions
        questions = Question.query.filter_by(event_id=event.id).all()
        print(f"\n[OK] Questions: {len(questions)} loaded")
        
        # Show sample question
        if questions:
            q = questions[0]
            print(f"\n     Sample Question:")
            print(f"     Q: {q.question_text}")
            print(f"     A: {q.option_a}")
            print(f"     B: {q.option_b}")
            print(f"     C: {q.option_c}")
            print(f"     D: {q.option_d}")
            print(f"     Correct: {q.correct_option}")
        
        # Check users
        users = User.query.all()
        print(f"\n[OK] Users: {len(users)} registered")
        
        available_users = User.query.filter_by(has_attempted=False).all()
        print(f"     Available to attempt: {len(available_users)}")
        
        if available_users:
            print(f"\n     Test Credentials:")
            for user in available_users[:3]:
                print(f"     - {user.register_number} / {user.email}")
        
        # Check results
        results = Result.query.all()
        print(f"\n[OK] Results: {len(results)} submissions")
        
        if results:
            print(f"\n     Recent Results:")
            for result in results[-3:]:
                user = User.query.get(result.user_id)
                print(f"     - {user.register_number}: {result.score}/10 in {result.time_taken}s")
        
        print("\n" + "="*60)
        print("READY TO TEST")
        print("="*60)
        print("\n1. Start app: python run.py")
        print("2. Visit: http://127.0.0.1:5000")
        print("3. Login with credentials above")
        print("4. Click 'Start Quiz'")
        print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    test_quiz_data()
