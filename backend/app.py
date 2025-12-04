from flask import Flask, request, jsonify
import sqlite3
import os

DB_FILE = '/data/blog.db'  # volume path

app = Flask(__name__)

def init_db():
    os.makedirs('/data', exist_ok=True)
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/posts', methods=['GET'])
def get_posts():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT id, title, content FROM posts")
    posts = [{"id": row[0], "title": row[1], "content": row[2]} for row in c.fetchall()]
    conn.close()
    return jsonify(posts)

@app.route('/posts', methods=['POST'])
def add_post():
    data = request.json
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO posts (title, content) VALUES (?, ?)", (data['title'], data['content']))
    conn.commit()
    conn.close()
    return jsonify({"message": "Post added!"})

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
