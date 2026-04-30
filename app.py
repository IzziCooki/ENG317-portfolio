from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os

app = Flask(__name__)
app.secret_key = 'supersecretkey' # Needed for flashing messages

CONTENT_FILE = 'content.json'

def load_content():
    with open(CONTENT_FILE, 'r') as f:
        return json.load(f)

def save_content(data):
    with open(CONTENT_FILE, 'w') as f:
        json.dump(data, f, indent=4)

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

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    content = load_content()
    
    if request.method == 'POST':
        # Update Home
        content['home']['title'] = request.form.get('home_title')
        content['home']['subtitle'] = request.form.get('home_subtitle')
        content['home']['intro_p1'] = request.form.get('home_p1')
        content['home']['intro_p2'] = request.form.get('home_p2')
        content['home']['highlight_1_title'] = request.form.get('h1_title')
        content['home']['highlight_1_desc'] = request.form.get('h1_desc')
        content['home']['highlight_2_title'] = request.form.get('h2_title')
        content['home']['highlight_2_desc'] = request.form.get('h2_desc')
        content['home']['highlight_3_title'] = request.form.get('h3_title')
        content['home']['highlight_3_desc'] = request.form.get('h3_desc')
        
        # Update About
        content['about']['profile_text'] = request.form.get('about_profile')
        content['about']['industry_text'] = request.form.get('about_industry')
        content['about']['skills_label'] = request.form.get('about_skills_label')
        content['about']['skills_list'] = request.form.get('about_skills_list')
        content['about']['goals_title'] = request.form.get('about_goals_title')
        content['about']['goals_text'] = request.form.get('about_goals_text')
        
        # Update Reflection
        content['reflection']['main_text'] = request.form.get('reflection_main')
        
        # Update Artifacts (Simple handling for 2 items)
        for i in range(len(content['artifacts']['items'])):
            content['artifacts']['items'][i]['title'] = request.form.get(f'art_{i}_title')
            content['artifacts']['items'][i]['context'] = request.form.get(f'art_{i}_context')
            content['artifacts']['items'][i]['reflection'] = request.form.get(f'art_{i}_reflection')
            content['artifacts']['items'][i]['file'] = request.form.get(f'art_{i}_file')

        save_content(content)
        flash('Content updated successfully!')
        return redirect(url_for('admin'))
        
    return render_template('admin.html', content=content)

if __name__ == '__main__':
    app.run(debug=True)
