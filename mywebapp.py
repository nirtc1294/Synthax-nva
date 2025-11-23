from flask import Flask, request, render_template
from backend import json
import backend
import secrets
import os

app = Flask(__name__)

@app.route('/<quiz_id>/attempt')
def return_quiz_id (quiz_id):
    try :
        with open(f'quiz-{ quiz_id }.json') as file:
            o = json.load(file)
            the_questions = o['quiz']
            time = o['time']
        return render_template('index2.html', quiz_id = quiz_id,questions = the_questions, title = f"Quizzer Id : {quiz_id}", time = time)
    except FileNotFoundError:
        return render_template('404.html')
        
        
@app.route('/<quiz_id>/submit', methods=["POST"])
def submitquiz (quiz_id):
    the_questions : any
    with open(f'quiz-{ quiz_id }.json') as file:
        o = json.load(file)
        the_questions = o['quiz']
        name = request.form['name']
    resp = [{'your_answer' : request.form[f'optgroup{index}'], "correct_answer" : question['answer'], 'question' : question['question']} for index, question in enumerate(the_questions)]
    os.makedirs(f'attempts-{quiz_id}', exist_ok=True)
    try:
        with open(f'attempts-{quiz_id}/{name}.json', 'xt') as file:
            json.dump(resp, file) # Record the attempt
    except FileExistsError:
        return render_template('failure.html')
    
    
    return render_template('display_table.html', questions = resp, title = "Check your answers")
        
@app.route('/generate-quiz', methods=['POST'])
def generate_quiz ():
    grade = int(request.form['grade'])
    topic = request.form['topic'].strip()
    timer = request.form['time']
    questions = int(request.form['questions'])
    has_valid_filename = False
    filename : str
    file = None
    while (not has_valid_filename):
        try:
            filename = secrets.token_urlsafe(16)
            file = open(f'quiz-{filename}.json', 'tx')
            has_valid_filename = True
        except FileExistsError :
            pass
    backend.generate(grade, topic, questions, timer, file)
    file.close()
    
    return render_template('generate.html', code=filename, title='Quiz generated!')

@app.route('/')
def homepage () :
    return render_template('Homepage.html')

@app.route('/attendance')
def attendance_page ():
    return render_template('attendance2.html')

@app.route('/mainquiz')
def create ():
    return render_template('quizform.html', title='Generate your own quiz!')

@app.route('/crmindex')
def crm_index ():
    return render_template('crmindex.html')

@app.route('/<quiz_id>/result')
def show_attempties (quiz_id):
    if not os.path.exists(f'attempts-{quiz_id}'):
        return render_template('404.html')
    else:
        files = [name[:-5] for name in os.listdir(f'attempts-{quiz_id}')]
        return render_template('list.html', attempties=files, quiz_id=quiz_id, title='Results')

@app.route('/<quiz_id>/result/<name>')
def fetch_results (quiz_id, name):
    print(f'attempts-{quiz_id}/{name}.json')
    with open(f'attempts-{quiz_id}/{name}.json') as file:
        response = json.load(file)
        return render_template('display_table.html', questions = response, title = f'Check {name}\'s answers')
app.run(debug=True)