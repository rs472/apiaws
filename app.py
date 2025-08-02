from flask import Flask, render_template, request, redirect, jsonify
import sqlite3

app = Flask(__name__)

# Create table if it doesn't exist
def init_db():
    conn = sqlite3.connect('credentials.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS credentials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def credentials_form():
    return render_template('credentials.html')

@app.route('/save_credentials', methods=['POST'])
def save_credentials():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('credentials.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO credentials (username, password)
        VALUES (?, ?)
    ''', (username, password))
    conn.commit()
    conn.close()

    return redirect('/')
    
# Função para checar login
def check_credentials(username, password):
    conn = sqlite3.connect('credentials.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM credentials WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user is not None

# Página de login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        if check_credentials(username, password):
            return jsonify({'status': 'success', 'message': 'Login successful'})
        else:
            return jsonify({'status': 'fail', 'message': 'Invalid credentials'})
    return render_template('login.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)

