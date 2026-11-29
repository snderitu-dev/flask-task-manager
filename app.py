from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# This acts as our database for now
tasks = []

# --- HTML TEMPLATE ---
# In a real app, this would be in a separate 'templates' folder.
# We are using a string here so you can run it easily in one file.
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Python Flask Task Manager</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #1e1e2f; color: #fff; display: flex; justify-content: center; margin-top: 50px; }
        .container { background-color: #2a2a40; padding: 30px; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.5); width: 400px; }
        h1 { text-align: center; color: #00d2ff; }
        .task { display: flex; justify-content: space-between; background: #3a3a55; padding: 10px; margin-bottom: 10px; border-radius: 5px; align-items: center; }
        .task.completed { text-decoration: line-through; opacity: 0.6; }
        form { display: flex; gap: 10px; margin-bottom: 20px; }
        input[type="text"] { flex-grow: 1; padding: 10px; border: none; border-radius: 5px; outline: none; }
        button { padding: 10px 15px; background-color: #00d2ff; border: none; border-radius: 5px; cursor: pointer; font-weight: bold; color: #000; transition: 0.3s; }
        button:hover { background-color: #00ffcc; }
        .actions a { text-decoration: none; font-size: 18px; margin-left: 10px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🐍 My Python Tasks</h1>
        
        <form action="/add" method="POST">
            <input type="text" name="task" placeholder="Enter a new task..." required>
            <button type="submit">Add</button>
        </form>

        <div>
            {% for task in tasks %}
                <div class="task {% if task['done'] %}completed{% endif %}">
                    <span>{{ task['name'] }}</span>
                    <div class="actions">
                        <a href="/toggle/{{ loop.index0 }}" title="Toggle Complete">✅</a>
                        <a href="/delete/{{ loop.index0 }}" title="Delete Task" style="color: red;">❌</a>
                    </div>
                </div>
            {% else %}
                <p style="text-align: center; color: #888;">No tasks yet. Add one above!</p>
            {% endfor %}
        </div>
    </div>
</body>
</html>
"""

# --- ROUTES ---
@app.route('/')
def home():
    # Renders the HTML template and passes the tasks list to it
    return render_template_string(HTML_TEMPLATE, tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task_name = request.form.get('task')
    if task_name:
        # Add task to our list as a dictionary
        tasks.append({"name": task_name, "done": False})
    return redirect(url_for('home'))

@app.route('/toggle/<int:index>')
def toggle_task(index):
    if 0 <= index < len(tasks):
        tasks[index]['done'] = not tasks[index]['done']
    return redirect(url_for('home'))

@app.route('/delete/<int:index>')
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for('home'))

if __name__ == '__main__':
    # Runs the app on localhost (your computer) on port 5000
    print("🚀 Server starting! Open your browser and go to http://127.0.0.1:5000")
    app.run(debug=True)