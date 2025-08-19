# server.py
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample data (to be replaced with a database or in-memory storage)
players = [
    {'name': 'Alice', 'age': 24, 'skill_level': 'Intermediate', 'sport': 'Tennis'},
    {'name': 'Bob', 'age': 30, 'skill_level': 'Beginner', 'sport': 'Basketball'},
    {'name': 'Charlie', 'age': 27, 'skill_level': 'Advanced', 'sport': 'Soccer'},
    # Add more players as needed
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['GET', 'POST'])
def search():
    if request.method == 'POST':
        sport = request.form.get('sport')
        age_group = request.form.get('age_group')
        skill_level = request.form.get('skill_level')
        
        # Filter players based on search criteria
        matched_players = [p for p in players if (
            p['sport'] == sport and
            p['skill_level'] == skill_level and
            age_group in str(p['age'])
        )]
        
        return render_template('match_results.html', players=matched_players)
    return render_template('search.html')

if __name__ == '__main__':
    app.run(debug=True)
