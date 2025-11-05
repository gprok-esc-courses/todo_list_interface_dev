from flask import Flask, render_template, redirect, request
import sqlite3

app = Flask(__name__)

def get_db():
    db = sqlite3.connect('todo.db')
    db.row_factory = sqlite3.Row
    return db

conn = sqlite3.connect('todo.db')
cursor = conn.cursor()
cursor.execute("""
               CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL, 
                completed INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
               )
               """)

@app.route('/')
def home():
    db = get_db()
    cursor = db.cursor()
    tasks = cursor.execute("SELECT * FROM tasks WHERE completed=0").fetchall()
    return render_template('home.html', pending_tasks=tasks)


@app.route('/add/task', methods=[ 'GET', 'POST' ])
def add_task():
    if request.method == 'POST':
        task = request.form['task']
        db = get_db()
        cursor = db.cursor()
        cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
        db.commit()
        return redirect('/')
    return render_template('add_task.html')


@app.route('/completed')
def completed():
    db = get_db()
    cursor = db.cursor()
    tasks = cursor.execute("SELECT * FROM tasks WHERE completed=1").fetchall()
    return render_template('completed.html', completed_tasks=tasks)


@app.route('/complete/task/<int:tid>')
def complete_task(tid):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE tasks SET completed=1 WHERE id=?", (tid,))
    db.commit()
    return redirect('/')


@app.route('/undo/task/<int:tid>')
def undo_task(tid):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE tasks SET completed=0 WHERE id=?", (tid,))
    db.commit()
    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)