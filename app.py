from flask import Flask, render_template, request, redirect, url_for, flash, session
import json
import os
from markupsafe import escape
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

app = Flask(__name__)
app.secret_key = 'supersecretkey' # In a real app, use a strong random key

CONTENT_FILE = 'content.json'

# Hardcoded credentials for now
ADMIN_EMAIL = "deanhauser10@gmail.com"
# In a real app, never store the raw password or hash directly in code like this,
# but for this specific request, we'll set it up as requested.
ADMIN_PASSWORD_HASH = generate_password_hash("25Seabright@")

def load_content():
    with open(CONTENT_FILE, 'r') as f:
        return json.load(f)

def save_content(data):
    with open(CONTENT_FILE, 'w') as f:
        json.dump(data, f, indent=4)

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('logged_in'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def home():
    content = load_content()
    return render_template('index.html', data=content['home'])

@app.route('/about')
def about():
    content = load_content()
    return render_template('about.html', data=content['about'])

@app.route('/artifacts')
def artifacts():
    content = load_content()
    return render_template('artifacts.html', data=content['artifacts'])

@app.route('/reflection')
def reflection():
    content = load_content()
    return render_template('reflection.html', data=content['reflection'])

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if email == ADMIN_EMAIL and check_password_hash(ADMIN_PASSWORD_HASH, password):
            session['logged_in'] = True
            return redirect(url_for('admin'))
        else:
            flash('Invalid email or password')
            
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('home'))

@app.route('/admin', methods=['GET', 'POST'])
@login_required
def admin():
    content = load_content()
    
    if request.method == 'POST':
        # Sanitize and Update Home
        content['home']['title'] = escape(request.form.get('home_title'))
        content['home']['subtitle'] = escape(request.form.get('home_subtitle'))
        content['home']['intro_p1'] = escape(request.form.get('home_p1'))
        content['home']['intro_p2'] = escape(request.form.get('home_p2'))
        content['home']['highlight_1_title'] = escape(request.form.get('h1_title'))
        content['home']['highlight_1_desc'] = escape(request.form.get('h1_desc'))
        content['home']['highlight_2_title'] = escape(request.form.get('h2_title'))
        content['home']['highlight_2_desc'] = escape(request.form.get('h2_desc'))
        content['home']['highlight_3_title'] = escape(request.form.get('h3_title'))
        content['home']['highlight_3_desc'] = escape(request.form.get('h3_desc'))
        
        # Sanitize and Update About
        content['about']['profile_text'] = escape(request.form.get('about_profile'))
        content['about']['industry_text'] = escape(request.form.get('about_industry'))
        content['about']['skills_label'] = escape(request.form.get('about_skills_label'))
        content['about']['skills_list'] = escape(request.form.get('about_skills_list'))
        content['about']['goals_title'] = escape(request.form.get('about_goals_title'))
        content['about']['goals_text'] = escape(request.form.get('about_goals_text'))
        
        # Sanitize and Update Reflection
        content['reflection']['main_text'] = escape(request.form.get('reflection_main'))
        
        # Sanitize and Update Artifacts
        for i in range(len(content['artifacts']['items'])):
            content['artifacts']['items'][i]['title'] = escape(request.form.get(f'art_{i}_title'))
            content['artifacts']['items'][i]['context'] = escape(request.form.get(f'art_{i}_context'))
            content['artifacts']['items'][i]['reflection'] = escape(request.form.get(f'art_{i}_reflection'))
            content['artifacts']['items'][i]['file'] = escape(request.form.get(f'art_{i}_file'))

        save_content(content)
        flash('Content updated successfully!')
        return redirect(url_for('admin'))
        
    return render_template('admin.html', content=content)

if __name__ == '__main__':
    app.run(debug=True)
