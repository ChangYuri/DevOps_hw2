# https://stackoverflow.com/questions/372885/how-do-i-connect-to-a-mysql-database-in-python
# https://medium.com/@lindaolela/building-a-simple-to-do-list-application-with-python-and-sqlite-a91062f12b9f
# but this is for sqlite, not mysql

# I built the structure and wrote most of the code. but some details, i consulted deepseek as well as gemini
# I finish this back end part and let gemini do the front end part where we can have a niec UI
from flask import Flask, jsonify, request, render_template, redirect, url_for
import os
from flaskext.mysql import MySQL

app = Flask(__name__)
mysql = MySQL()

# configuration
app.config['MYSQL_DATABASE_USER'] = os.getenv('MYSQL_USER', 'root')
app.config['MYSQL_DATABASE_PASSWORD'] = os.getenv('MYSQL_PASSWORD', 'mypassword')
app.config['MYSQL_DATABASE_DB'] = os.getenv('MYSQL_DATABASE', 'todolist')
app.config['MYSQL_DATABASE_HOST'] = os.getenv('MYSQL_HOST', 'database')
mysql.init_app(app)

def get_db_connection():
    return mysql.connect()

@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, title FROM todostable ORDER BY id DESC')
    rows = cursor.fetchall()
    
    todos = [{"id": row[0], "title": row[1]} for row in rows]
    
    cursor.close()
    conn.close()
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add_todo():
    if request.is_json:
        title = request.get_json().get("title")
    else:
        title = request.form.get("title")

    if title:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO todostable (title) VALUES (%s)', (title,))
        conn.commit()
        cursor.close()
        conn.close()

    return redirect(url_for('index')) 

# delete todos
@app.route('/delete/<int:todo_id>', methods=['POST']) # HTML 表单简单处理用 POST 模拟删除
def delete_todo(todo_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM todostable WHERE id = %s', (todo_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)