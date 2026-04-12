from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import requests

BACKEND_URL = "http://localhost:9000"

app = Flask(__name__)


@app.route('/')
def home():
    day_of_week = datetime.today().strftime('%A')
    today_date = datetime.today().strftime('%Y-%m-%d')
    current_time = datetime.now().strftime('%H:%M:%S')

    return render_template(
        'index.html',
        day_of_week=day_of_week,
        today_date=today_date,
        current_time=current_time
    )


@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)
    response = requests.post(BACKEND_URL + '/submit', json=form_data)

    if response.status_code == 200:
        return redirect(url_for('success'))

    return "Submission failed"


@app.route('/success')
def success():
    return render_template('success.html')


@app.route('/get_data')
def get_data():
    response = requests.get(BACKEND_URL + '/view')
    return response.json()

@app.route('/todo')
def todo():
    return render_template('todo.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
