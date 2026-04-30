from flask import Flask, render_template, request, redirect, url_for
from database import DatabaseManager
from models import Book, ReadingNote
import datetime

app = Flask(__name__)
db_manager = DatabaseManager()

@app.route('/')
def index():
    conn = db_manager.get_connection()
    cursor = conn.cursor()
    search_query = request.args.get('search', '')

    if search_query:
        cursor.execute('''
            SELECT n.*, b.title, b.author 
            FROM notes n 
            JOIN books b ON n.book_id = b.id 
            WHERE n.key_points LIKE ? OR b.title LIKE ?
        ''', (f'%{search_query}%', f'%{search_query}%'))
    else:
        cursor.execute('''
            SELECT n.*, b.title, b.author 
            FROM notes n 
            JOIN books b ON n.book_id = b.id 
            ORDER BY n.id DESC
        ''')

    notes = cursor.fetchall()
    conn.close()
    return render_template('index.html', notes=notes, search_query=search_query)

@app.route('/add', methods=['GET', 'POST'])
def add_note():
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        chapter = request.form.get('chapter')
        key_points = request.form.get('key_points')

        conn = db_manager.get_connection()
        cursor = conn.cursor()

        # check whether the book is existing
        cursor.execute('SELECT id FROM books WHERE title = ?', (title,))
        book = cursor.fetchone()

        if not book:
            cursor.execute('INSERT INTO books (title, author) VALUES (?, ?)', (title, author))
            conn.commit()
            book_id = cursor.lastrowid
        else:
            book_id = book['id']

        # save notes
        today = datetime.date.today().isoformat()
        cursor.execute('''
            INSERT INTO notes (book_id, chapter, key_points, date_recorded)
            VALUES (?, ?, ?, ?)
        ''', (book_id, chapter, key_points, today))
        conn.commit()
        conn.close()

        return redirect(url_for('index'))

    return render_template('add_note.html')

if __name__ == '__main__':
    app.run(debug=True)