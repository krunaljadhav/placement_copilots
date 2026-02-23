from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
import json
import os
from datetime import datetime

from agents.readiness_agent import evaluate_readiness
from agents.role_agent import recommend_roles
from agents.feedback_agent import analyze_feedback
from agents.action_agent import generate_next_actions
from agents.interview_agent import InterviewAgent
from rules.scoring_rules import SKILL_WEIGHTS
from rules.role_requirements import ROLE_REQUIREMENTS

app = Flask(__name__)
app.secret_key = 'placement-copilot-secret-key-change-in-production'

interview_agent = InterviewAgent()

JOBS_FILE = 'data/jobs.json'
INTERVIEWS_FILE = 'data/interviews.json'

def init_data_files():
    os.makedirs('data', exist_ok=True)
    if not os.path.exists(JOBS_FILE):
        with open(JOBS_FILE, 'w') as f:
            json.dump([], f)
    if not os.path.exists(INTERVIEWS_FILE):
        with open(INTERVIEWS_FILE, 'w') as f:
            json.dump([], f)

init_data_files()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        scores = {
            "Excel": int(request.form["excel"]),
            "SQL": int(request.form["sql"]),
            "Python": int(request.form["python"]),
            "Statistics & Probability": int(request.form["stats"]),
            "Machine Learning": int(request.form["ml"]),
            "Tableau & Power BI": int(request.form["bi"])
        }
        feedback_text = request.form["feedback"]
        
        readiness = evaluate_readiness(scores, feedback_text)
        recommended, rejected = recommend_roles(scores)
        strengths, gaps, plan = analyze_feedback(feedback_text)
        actions = generate_next_actions(readiness, recommended)
        
        return render_template("result.html",
            readiness=readiness, scores=scores, weights=SKILL_WEIGHTS,
            recommended=recommended, rejected=rejected,
            strengths=strengths, gaps=gaps, plan=plan, actions=actions)
    
    return render_template("index.html")

@app.route("/requirements")
def requirements():
    return render_template("requirements.html", ROLE_REQUIREMENTS=ROLE_REQUIREMENTS)

@app.route("/mock-interview")
def mock_interview():
    return render_template("mock_interview.html")

@app.route("/start-interview", methods=["POST"])
def start_interview():
    data = request.json
    role = data.get('role', 'Data Analyst')
    difficulty = data.get('difficulty', 'Medium')
    
    session['interview_active'] = True
    session['current_question'] = 0
    session['role'] = role
    session['difficulty'] = difficulty
    
    questions = interview_agent.generate_questions(role, difficulty)
    session['questions'] = questions
    session['answers'] = []
    
    return jsonify({
        'success': True,
        'question': questions[0],
        'question_number': 1,
        'total_questions': len(questions)
    })

@app.route("/submit-answer", methods=["POST"])
def submit_answer():
    data = request.json
    answer = data.get('answer', '')
    
    if not session.get('interview_active'):
        return jsonify({'success': False, 'message': 'No active interview'})
    
    current_q = session.get('current_question', 0)
    questions = session.get('questions', [])
    answers = session.get('answers', [])
    
    answers.append({
        'question': questions[current_q],
        'answer': answer,
        'timestamp': datetime.now().isoformat()
    })
    session['answers'] = answers
    
    next_q = current_q + 1
    session['current_question'] = next_q
    
    if next_q < len(questions):
        return jsonify({
            'success': True,
            'next_question': questions[next_q],
            'question_number': next_q + 1,
            'total_questions': len(questions),
            'completed': False
        })
    else:
        evaluation = interview_agent.evaluate_interview(
            session.get('role'), session.get('questions'), answers)
        
        save_interview_record(session.get('role'), answers, evaluation)
        session['interview_active'] = False
        
        return jsonify({
            'success': True,
            'completed': True,
            'evaluation': evaluation
        })

@app.route("/interview-history")
def interview_history():
    with open(INTERVIEWS_FILE, 'r') as f:
        interviews = json.load(f)
    return render_template("interview_history.html", interviews=interviews)

@app.route("/admin")
def admin():
    return render_template("admin_login.html")

@app.route("/admin/login", methods=["POST"])
def admin_login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    if username == 'admin' and password == 'admin123':
        session['admin_logged_in'] = True
        return redirect(url_for('admin_dashboard'))
    else:
        flash('Invalid credentials', 'error')
        return redirect(url_for('admin'))

@app.route("/admin/dashboard")
def admin_dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin'))
    
    with open(JOBS_FILE, 'r') as f:
        jobs = json.load(f)
    
    return render_template("admin_dashboard.html", jobs=jobs)

@app.route("/admin/add-job", methods=["GET", "POST"])
def add_job():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin'))
    
    if request.method == "POST":
        job = {
            'id': datetime.now().timestamp(),
            'title': request.form.get('title'),
            'company': request.form.get('company'),
            'location': request.form.get('location'),
            'job_type': request.form.get('job_type'),
            'experience': request.form.get('experience'),
            'salary': request.form.get('salary'),
            'description': request.form.get('description'),
            'requirements': request.form.get('requirements'),
            'skills_required': request.form.get('skills', '').split(','),
            'posted_date': datetime.now().isoformat(),
            'status': 'active'
        }
        
        with open(JOBS_FILE, 'r') as f:
            jobs = json.load(f)
        jobs.append(job)
        
        with open(JOBS_FILE, 'w') as f:
            json.dump(jobs, f, indent=2)
        
        flash('Job posted successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    return render_template("add_job.html")

@app.route("/admin/delete-job/<job_id>", methods=["POST"])
def delete_job(job_id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin'))
    
    with open(JOBS_FILE, 'r') as f:
        jobs = json.load(f)
    
    jobs = [j for j in jobs if str(j['id']) != job_id]
    
    with open(JOBS_FILE, 'w') as f:
        json.dump(jobs, f, indent=2)
    
    flash('Job deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route("/admin/logout")
def admin_logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('admin'))

@app.route("/jobs")
def jobs():
    with open(JOBS_FILE, 'r') as f:
        jobs_list = json.load(f)
    
    active_jobs = [j for j in jobs_list if j.get('status') == 'active']
    return render_template("jobs.html", jobs=active_jobs)

@app.route("/job/<job_id>")
def job_detail(job_id):
    with open(JOBS_FILE, 'r') as f:
        jobs = json.load(f)
    
    job = next((j for j in jobs if str(j['id']) == job_id), None)
    
    if not job:
        flash('Job not found', 'error')
        return redirect(url_for('jobs'))
    
    return render_template("job_detail.html", job=job)

def save_interview_record(role, answers, evaluation):
    with open(INTERVIEWS_FILE, 'r') as f:
        interviews = json.load(f)
    
    record = {
        'id': datetime.now().timestamp(),
        'role': role,
        'date': datetime.now().isoformat(),
        'answers': answers,
        'evaluation': evaluation
    }
    
    interviews.append(record)
    
    with open(INTERVIEWS_FILE, 'w') as f:
        json.dump(interviews, f, indent=2)

if __name__ == "__main__":
    app.run(debug=True)
