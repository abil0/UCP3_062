import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "perpus.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS perpus (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        idpeminjam VARCHAR(100) NOT NULL,
                        tanggal VARCHAR(100) NOT NULL
                    )''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = connectdb()
    books = conn.execute("SELECT * FROM perpus").fetchall()
    conn.close()
    return render_template('index.html', perpus=books)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        idpeminjam = request.form['idpeminjam']
        tanggal = request.form['tanggal']
        conn = connectdb()
        conn.execute("INSERT INTO perpus (idpeminjam, tanggal) VALUES (?, ?)", (idpeminjam, tanggal))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    book = conn.execute("SELECT * FROM perpus WHERE id = ?", (id,)).fetchone()
    if not book:
        return "Data tidak ditemukan", 404
    
    if request.method == 'POST':
        idpeminjam = request.form['idpeminjam']
        tanggal = request.form['tanggal']
        conn.execute("UPDATE perpus SET idpeminjam = ?, tanggal = ? WHERE id = ?", (idpeminjam, tanggal, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
@app.route('/delete/<int:id>')
def delete(id):
        conn = connectdb()
        conn.execute("DELETE FROM perpus WHERE id = ?", (id,))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)