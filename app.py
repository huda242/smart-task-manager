from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('tasks.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db()
    tasks = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task = request.form['task']
    deadline = request.form['deadline']

    # AI-like priority suggestion
    if "urgent" in task.lower():
        priority = "High"
    elif "important" in task.lower():
        priority = "Medium"
    else:
        priority = "Low"

    conn = get_db()
    conn.execute('INSERT INTO tasks (task, deadline, priority) VALUES (?, ?, ?)',
                 (task, deadline, priority))
    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute('DELETE FROM tasks WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/complete/<int:id>')
def complete(id):
    conn = get_db()
    conn.execute('UPDATE tasks SET status = "Done" WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)