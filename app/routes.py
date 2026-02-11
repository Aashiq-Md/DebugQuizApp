from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify
from app import db
from app.models import User, Event, Question, Result, Admin
from sqlalchemy import func, desc
from datetime import datetime
import uuid
from functools import wraps

bp = Blueprint('main', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'session_token' not in session:
            flash('Please login first', 'error')
            return redirect(url_for('main.login'))
        
        user = User.query.filter_by(session_token=session['session_token']).first()
        if not user:
            session.clear()
            flash('Invalid session. Please login again', 'error')
            return redirect(url_for('main.login'))
        
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            flash('Admin login required', 'error')
            return redirect(url_for('main.admin_login'))
        
        admin = Admin.query.get(session['admin_id'])
        if not admin:
            session.clear()
            flash('Invalid admin session', 'error')
            return redirect(url_for('main.admin_login'))
        
        return f(*args, **kwargs)
    return decorated_function

@bp.route('/')
def index():
    return redirect(url_for('main.login'))

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        register_number = request.form.get('register_number', '').strip()
        email = request.form.get('email', '').strip()
        
        if not register_number or not email:
            flash('Register number and email are required', 'error')
            return render_template('login.html')
        
        user = User.query.filter_by(register_number=register_number, email=email).first()
        
        if not user:
            flash('Invalid credentials', 'error')
            return render_template('login.html')
        
        if user.has_attempted:
            flash('You have already attempted this competition', 'error')
            return render_template('login.html')
        
        new_session_token = str(uuid.uuid4())
        user.session_token = new_session_token
        db.session.commit()
        
        session['session_token'] = new_session_token
        session['user_id'] = user.id
        session['register_number'] = user.register_number
        
        flash('Login successful!', 'success')
        return redirect(url_for('main.dashboard'))
    
    return render_template('login.html')

@bp.route('/dashboard')
@login_required
def dashboard():
    user = User.query.filter_by(session_token=session['session_token']).first()
    
    # Check if there's an active event
    active_event = Event.query.filter_by(is_active=True).first()
    
    return render_template('dashboard.html', user=user, active_event=active_event)

@bp.route('/logout')
def logout():
    if 'session_token' in session:
        user = User.query.filter_by(session_token=session['session_token']).first()
        if user:
            user.session_token = None
            db.session.commit()
    
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('main.login'))

@bp.route('/quiz/start')
@login_required
def start_quiz():
    """
    Load active event and shuffled questions
    Security: Server-side shuffling prevents question order manipulation
    """
    user = User.query.filter_by(session_token=session['session_token']).first()
    
    # SECURITY: Verify user hasn't already attempted
    if user.has_attempted:
        flash('You have already attempted this competition', 'error')
        return redirect(url_for('main.dashboard'))
    
    # Fetch active event
    active_event = Event.query.filter_by(is_active=True).first()
    
    if not active_event:
        flash('No active competition available', 'error')
        return redirect(url_for('main.dashboard'))
    
    # SECURITY: Server-side random shuffling using SQLAlchemy func.random()
    # This prevents client-side manipulation of question order
    questions = Question.query.filter_by(event_id=active_event.id).order_by(func.random()).all()
    
    if not questions:
        flash('No questions available for this event', 'error')
        return redirect(url_for('main.dashboard'))
    
    # Store quiz start time in session for accurate time calculation
    session['quiz_start_time'] = datetime.utcnow().isoformat()
    session['event_id'] = active_event.id
    session['question_ids'] = [q.id for q in questions]  # Store order for validation
    
    return render_template(
        'quiz.html',
        event=active_event,
        questions=questions,
        duration_minutes=active_event.duration_minutes
    )

@bp.route('/quiz/submit', methods=['POST'])
@login_required
def submit_quiz():
    """
    Handle quiz submission with server-side scoring
    Security: Never trust client-submitted scores - always calculate server-side
    """
    user = User.query.filter_by(session_token=session['session_token']).first()
    
    # SECURITY: Verify user hasn't already attempted
    if user.has_attempted:
        flash('You have already submitted your attempt', 'error')
        return redirect(url_for('main.dashboard'))
    
    # SECURITY: Verify quiz was started (session exists)
    if 'quiz_start_time' not in session or 'event_id' not in session:
        flash('Invalid quiz session', 'error')
        return redirect(url_for('main.dashboard'))
    
    event_id = session['event_id']
    event = Event.query.get(event_id)
    
    if not event:
        flash('Event not found', 'error')
        return redirect(url_for('main.dashboard'))
    
    # Calculate time taken (server-side)
    start_time = datetime.fromisoformat(session['quiz_start_time'])
    end_time = datetime.utcnow()
    time_taken_seconds = int((end_time - start_time).total_seconds())
    
    # SECURITY: Verify time hasn't exceeded duration
    max_time_seconds = event.duration_minutes * 60
    if time_taken_seconds > max_time_seconds + 60:  # 60 sec grace period
        flash('Time limit exceeded', 'error')
        return redirect(url_for('main.dashboard'))
    
    # Get user's submitted answers from form
    submitted_answers = request.form.to_dict()
    
    # SECURITY: Calculate score SERVER-SIDE by comparing with database
    # NEVER trust client-submitted scores
    score = 0
    total_questions = 0
    
    # Fetch all questions for this event from database
    questions = Question.query.filter_by(event_id=event_id).all()
    
    for question in questions:
        total_questions += 1
        question_key = f'question_{question.id}'
        
        # Get user's answer (default to empty if not submitted)
        user_answer = submitted_answers.get(question_key, '').strip().upper()
        
        # SECURITY: Compare with database correct_option (source of truth)
        if user_answer == question.correct_option.upper():
            score += 1
    
    # Store result in database
    result = Result(
        user_id=user.id,
        event_id=event_id,
        score=score,
        time_taken=time_taken_seconds,
        user_answers=str(submitted_answers),
        submitted_at=datetime.utcnow()
    )
    db.session.add(result)
    
    # SECURITY: Mark user as attempted to prevent reattempts
    user.has_attempted = True
    
    # Commit all changes
    db.session.commit()
    
    # SECURITY: Clear session data after submission
    session.pop('quiz_start_time', None)
    session.pop('event_id', None)
    session.pop('question_ids', None)
    
    flash(f'Quiz submitted! Your score: {score}/{total_questions}', 'success')
    return redirect(url_for('main.result', result_id=result.id))

@bp.route('/result/<int:result_id>')
@login_required
def result(result_id):
    """
    Display quiz result with answer review
    Security: Verify result belongs to logged-in user
    """
    user = User.query.filter_by(session_token=session['session_token']).first()
    
    # SECURITY: Verify result belongs to this user
    result = Result.query.filter_by(id=result_id, user_id=user.id).first()
    
    if not result:
        flash('Result not found', 'error')
        return redirect(url_for('main.dashboard'))
    
    event = Event.query.get(result.event_id)
    questions = Question.query.filter_by(event_id=result.event_id).all()
    
    # Parse user answers
    import ast
    user_answers = {}
    if result.user_answers:
        try:
            user_answers = ast.literal_eval(result.user_answers)
        except:
            user_answers = {}
    
    # Create review data
    review_data = []
    for q in questions:
        user_ans = user_answers.get(f'question_{q.id}', 'Not Answered')
        is_correct = user_ans.upper() == q.correct_option.upper()
        review_data.append({
            'question': q,
            'user_answer': user_ans,
            'correct_answer': q.correct_option,
            'is_correct': is_correct
        })
    
    return render_template(
        'result.html',
        result=result,
        event=event,
        total_questions=len(questions),
        review_data=review_data
    )

# ADMIN ROUTES

@bp.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        admin = Admin.query.filter_by(username=username, password=password).first()
        
        if admin:
            session['admin_id'] = admin.id
            session['admin_username'] = admin.username
            flash('Admin login successful!', 'success')
            return redirect(url_for('main.admin_dashboard'))
        else:
            flash('Invalid admin credentials', 'error')
    
    return render_template('admin_login.html')

@bp.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    # Get active event
    active_event = Event.query.filter_by(is_active=True).first()
    
    if not active_event:
        flash('No active event', 'error')
        return render_template('admin_dashboard.html', stats=None)
    
    # Get all results for active event
    results = Result.query.filter_by(event_id=active_event.id).all()
    
    # Calculate statistics
    total_questions = Question.query.filter_by(event_id=active_event.id).count()
    total_participants = len(results)
    total_registered = User.query.count()
    completed = User.query.filter_by(has_attempted=True).count()
    pending = total_registered - completed
    
    # Calculate leaderboard with ranking criteria
    leaderboard = []
    for r in results:
        user = User.query.get(r.user_id)
        accuracy = (r.score / total_questions * 100) if total_questions > 0 else 0
        
        # Ranking score: Higher score, higher accuracy, less time = better rank
        # Formula: (score * 1000) + (accuracy * 10) - (time_taken / 10)
        rank_score = (r.score * 1000) + (accuracy * 10) - (r.time_taken / 10)
        
        leaderboard.append({
            'user': user,
            'result': r,
            'accuracy': accuracy,
            'rank_score': rank_score
        })
    
    # Sort by rank_score (descending)
    leaderboard.sort(key=lambda x: x['rank_score'], reverse=True)
    
    # Assign ranks
    for idx, entry in enumerate(leaderboard, 1):
        entry['rank'] = idx
    
    # Get top 3
    winner = leaderboard[0] if len(leaderboard) > 0 else None
    runner1 = leaderboard[1] if len(leaderboard) > 1 else None
    runner2 = leaderboard[2] if len(leaderboard) > 2 else None
    
    # Get all participants (including those who haven't attempted)
    all_users = User.query.all()
    all_participants = []
    for user in all_users:
        result = Result.query.filter_by(user_id=user.id, event_id=active_event.id).first()
        if result:
            accuracy = (result.score / total_questions * 100) if total_questions > 0 else 0
            all_participants.append({
                'user': user,
                'status': 'Completed',
                'score': result.score,
                'accuracy': accuracy,
                'time_taken': result.time_taken,
                'submitted_at': result.submitted_at
            })
        else:
            all_participants.append({
                'user': user,
                'status': 'Pending' if not user.has_attempted else 'Not Submitted',
                'score': '-',
                'accuracy': '-',
                'time_taken': '-',
                'submitted_at': '-'
            })
    
    stats = {
        'event': active_event,
        'total_questions': total_questions,
        'total_participants': total_participants,
        'total_registered': total_registered,
        'completed': completed,
        'pending': pending,
        'leaderboard': leaderboard,
        'winner': winner,
        'runner1': runner1,
        'runner2': runner2,
        'all_participants': all_participants
    }
    
    return render_template('admin_dashboard.html', stats=stats)

@bp.route('/admin/logout')
def admin_logout():
    session.pop('admin_id', None)
    session.pop('admin_username', None)
    flash('Admin logged out', 'success')
    return redirect(url_for('main.admin_login'))
