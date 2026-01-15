from flask import Flask, render_template, jsonify, request
import sqlite3
import os
from pathlib import Path
from datetime import datetime

app = Flask(__name__, template_folder='templates', static_folder='static')


DB_PATH = os.path.join(os.path.dirname(__file__), 'database', 'auto_school.db')

def get_db_connection():
    """Создает соединение с БД"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    """Главная страница"""
    return render_template('index.html')

@app.route('/tickets')
def tickets():
    """Страница с билетами"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    
    cursor.execute('''
        SELECT id, ticket_number, description 
        FROM tickets 
        ORDER BY ticket_number
    ''')
    tickets = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return render_template('tickets.html', tickets=tickets)

@app.route('/enrollment')
def enrollment():
    """Страница записи на обучение"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, name, description, price
        FROM categories
        ORDER BY name
    ''')
    categories = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return render_template('enrollment.html', categories=categories)

@app.route('/contacts')
def contacts():
    """Страница контактов"""
    return render_template('contacts.html')

@app.route('/schedule')
def schedule():
    """Страница расписания"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT s.id, s.day_of_week, s.time_start, s.time_end, s.instructor_name, s.room, c.name as category
        FROM schedule s
        LEFT JOIN categories c ON s.category_id = c.id
        ORDER BY CASE WHEN s.day_of_week='Понедельник' THEN 1 
                      WHEN s.day_of_week='Вторник' THEN 2
                      WHEN s.day_of_week='Среда' THEN 3
                      WHEN s.day_of_week='Четверг' THEN 4
                      WHEN s.day_of_week='Пятница' THEN 5
                      WHEN s.day_of_week='Суббота' THEN 6
                      WHEN s.day_of_week='Воскресенье' THEN 7
                 END, s.time_start
    ''')
    schedule_items = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return render_template('schedule.html', schedule=schedule_items)

@app.route('/reviews')
def reviews():
    """Страница с отзывами"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, author_name, category_id, rating, review_text, created_at
        FROM reviews
        ORDER BY created_at DESC
    ''')
    reviews_data = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return render_template('reviews.html', reviews=reviews_data)

@app.route('/admin')
def admin():
    """Админ страница для просмотра заявок"""
    return render_template('admin.html')

@app.route('/api/ticket/<int:ticket_id>')
def get_ticket(ticket_id):
    """API endpoint для получения билета с вопросами"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    
    cursor.execute('''
        SELECT id, ticket_number, description
        FROM tickets
        WHERE id = ?
    ''', (ticket_id,))
    ticket_row = cursor.fetchone()
    
    if not ticket_row:
        conn.close()
        return jsonify({'error': 'Ticket not found'}), 404
    
    ticket = dict(ticket_row)
    
    
    cursor.execute('''
        SELECT id, question_text, explanation, question_order
        FROM questions
        WHERE ticket_id = ?
        ORDER BY question_order
    ''', (ticket_id,))
    questions_rows = cursor.fetchall()
    
    questions = []
    for q_row in questions_rows:
        question = dict(q_row)
        question['question_text'] = question.pop('question_text') if 'question_text' in dict(q_row) else ''
        
        
        cursor.execute('''
            SELECT id, option_text, is_correct, option_order
            FROM options
            WHERE question_id = ?
            ORDER BY option_order
        ''', (question['id'],))
        options_rows = cursor.fetchall()
        
        question['options'] = [
            {
                'id': dict(o)['id'],
                'text': dict(o)['option_text'],
                'is_correct': bool(dict(o)['is_correct'])
            }
            for o in options_rows
        ]
        
        questions.append(question)
    
    ticket['questions'] = questions
    
    conn.close()
    
    return jsonify(ticket)

@app.route('/api/categories')
def get_categories():
    """API endpoint для получения всех категорий"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, name, description, price
        FROM categories
        ORDER BY name
    ''')
    categories = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return jsonify(categories)

@app.route('/api/enroll', methods=['POST'])
def enroll():
    """API endpoint для записи на обучение"""
    data = request.get_json()
    
    
    required_fields = ['full_name', 'phone', 'email', 'category_id']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO enrollments (full_name, phone, email, category_id, enrollment_date)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            data['full_name'],
            data['phone'],
            data['email'],
            data['category_id'],
            datetime.now().isoformat()
        ))
        
        conn.commit()
        return jsonify({'success': True, 'message': 'Спасибо за запись! Мы свяжемся с вами вскоре.'}), 201
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

@app.route('/api/results', methods=['POST'])
def save_result():
    """API endpoint для сохранения результатов"""
    data = request.get_json()
    ticket_id = data.get('ticket_id')
    correct = data.get('correct_answers', 0)
    total = data.get('total_questions', 0)
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
   
    cursor.execute('''
        INSERT INTO user_results (ticket_id, correct_answers, total_questions, passed)
        VALUES (?, ?, ?, ?)
    ''', (ticket_id, correct, total, correct >= (total * 0.7)))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/enrollments')
def get_enrollments():
    """API endpoint для получения всех заявок на обучение"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT e.id, e.full_name, e.phone, e.email, c.name as category, e.enrollment_date
        FROM enrollments e
        LEFT JOIN categories c ON e.category_id = c.id
        ORDER BY e.created_at DESC
    ''')
    enrollments = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return jsonify(enrollments)

@app.route('/api/add-review', methods=['POST'])
def add_review():
    """API endpoint для добавления отзыва"""
    data = request.get_json()
    
    required_fields = ['author_name', 'rating', 'review_text']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO reviews (author_name, category_id, rating, review_text)
            VALUES (?, ?, ?, ?)
        ''', (
            data['author_name'],
            data.get('category_id'),
            data['rating'],
            data['review_text']
        ))
        
        conn.commit()
        return jsonify({'success': True, 'message': 'Спасибо за отзыв!'}), 201
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

if __name__ == '__main__':
    if not os.path.exists(DB_PATH):
        print("БД не найдена. Инициализирую...")
        from database.init_db import init_db
        init_db()
    
    print("Запуск сервера на http://localhost:5000")
    print("Нажмите Ctrl+C для остановки")
    app.run(debug=True, host='localhost', port=5000)
