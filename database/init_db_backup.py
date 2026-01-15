import sqlite3
import os
from pathlib import Path


DB_PATH = os.path.join(os.path.dirname(__file__), 'auto_school.db')

def init_db():
    """Инициализирует БД с таблицами в 3-й нормальной форме"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT,
        price INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ticket_number INTEGER NOT NULL UNIQUE,
        category_id INTEGER NOT NULL,
        description TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (category_id) REFERENCES categories(id)
    )
    ''')
    
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ticket_id INTEGER NOT NULL,
        question_text TEXT NOT NULL,
        explanation TEXT,
        question_order INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (ticket_id) REFERENCES tickets(id)
    )
    ''')
    
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS options (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question_id INTEGER NOT NULL,
        option_text TEXT NOT NULL,
        is_correct BOOLEAN DEFAULT FALSE,
        option_order INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (question_id) REFERENCES questions(id)
    )
    ''')
    
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS user_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ticket_id INTEGER NOT NULL,
        correct_answers INTEGER DEFAULT 0,
        total_questions INTEGER DEFAULT 0,
        passed BOOLEAN DEFAULT FALSE,
        passed_at TIMESTAMP,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (ticket_id) REFERENCES tickets(id)
    )
    ''')
    
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS enrollments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        phone TEXT NOT NULL,
        email TEXT NOT NULL,
        category_id INTEGER NOT NULL,
        enrollment_date TIMESTAMP,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (category_id) REFERENCES categories(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS schedule (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_id INTEGER NOT NULL,
        day_of_week TEXT NOT NULL,
        time_start TEXT NOT NULL,
        time_end TEXT NOT NULL,
        instructor_name TEXT,
        room TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (category_id) REFERENCES categories(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS reviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        author_name TEXT NOT NULL,
        category_id INTEGER,
        rating INTEGER NOT NULL,
        review_text TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (category_id) REFERENCES categories(id)
    )
    ''')
    
    conn.commit()
    
    
    cursor.execute('SELECT COUNT(*) FROM categories')
    if cursor.fetchone()[0] == 0:
        insert_sample_data(cursor, conn)
    
    conn.close()

def insert_sample_data(cursor, conn):
    """Вставляет примеры данных"""
    
    
    categories_data = [
        ('A', 'Мотоциклы с объемом двигателя более 125 см³', 25000),
        ('B', 'Легковые автомобили массой до 3.5 тонн', 35000),
        ('C', 'Грузовые автомобили массой более 3.5 тонн', 45000),
        ('D', 'Автобусы для перевозки пассажиров', 55000),
    ]
    
    cursor.executemany(
        'INSERT INTO categories (name, description, price) VALUES (?, ?, ?)',
        categories_data
    )
    conn.commit()
    
    
    cursor.execute("SELECT id FROM categories WHERE name = 'B'")
    category_b_id = cursor.fetchone()[0]
    
    
    for i in range(1, 6):
        cursor.execute(
            'INSERT INTO tickets (ticket_number, category_id, description) VALUES (?, ?, ?)',
            (i, category_b_id, f'Билет {i} для категории B')
        )
    
    conn.commit()
    
    
    cursor.execute("SELECT id FROM tickets WHERE ticket_number = 1")
    ticket_1_id = cursor.fetchone()[0]
    
    
    cursor.execute(
        'INSERT INTO questions (ticket_id, question_text, explanation, question_order) VALUES (?, ?, ?, ?)',
        (ticket_1_id, 
         'В каких направлениях Вам разрешено продолжить движение на легковом автомобиле?',
         'Правила дорожного движения разрешают движение прямо или направо при данном знаке.',
         1)
    )
    conn.commit()
    
    cursor.execute("SELECT id FROM questions WHERE ticket_id = ? ORDER BY id DESC LIMIT 1", (ticket_1_id,))
    question_1_id = cursor.fetchone()[0]
    
    options_1 = [
        ('Только направо', False, 1),
        ('Прямо или направо', True, 2),
        ('В любых', False, 3),
        ('Только прямо', False, 4),
    ]
    
    for text, is_correct, order in options_1:
        cursor.execute(
            'INSERT INTO options (question_id, option_text, is_correct, option_order) VALUES (?, ?, ?, ?)',
            (question_1_id, text, is_correct, order)
        )
    
    conn.commit()
    
    
    cursor.execute(
        'INSERT INTO questions (ticket_id, question_text, explanation, question_order) VALUES (?, ?, ?, ?)',
        (ticket_1_id,
         'Разрешается ли Вам перестроиться на полосу с реверсивным движением?',
         'При включенном реверсивном светофоре перестроение запрещено.',
         2)
    )
    conn.commit()
    
    cursor.execute("SELECT id FROM questions WHERE ticket_id = ? ORDER BY id DESC LIMIT 1", (ticket_1_id,))
    question_2_id = cursor.fetchone()[0]
    
    options_2 = [
        ('Разрешается в любом случае', False, 1),
        ('Запрещается', True, 2),
        ('Разрешается только при наличии прав категории B', False, 3),
    ]
    
    for text, is_correct, order in options_2:
        cursor.execute(
            'INSERT INTO options (question_id, option_text, is_correct, option_order) VALUES (?, ?, ?, ?)',
            (question_2_id, text, is_correct, order)
        )
    
    conn.commit()
    
    
    cursor.execute(
        'INSERT INTO questions (ticket_id, question_text, explanation, question_order) VALUES (?, ?, ?, ?)',
        (ticket_1_id,
         'При движении в каком направлении Вы должны уступить дорогу трамваю?',
         'Трамвай имеет приоритет при пересечении его маршрута.',
         3)
    )
    conn.commit()
    
    cursor.execute("SELECT id FROM questions WHERE ticket_id = ? ORDER BY id DESC LIMIT 1", (ticket_1_id,))
    question_3_id = cursor.fetchone()[0]
    
    options_3 = [
        ('При движении прямо', False, 1),
        ('При движении направо', False, 2),
        ('Во всех направлениях', True, 3),
        ('При движении налево', False, 4),
    ]
    
    for text, is_correct, order in options_3:
        cursor.execute(
            'INSERT INTO options (question_id, option_text, is_correct, option_order) VALUES (?, ?, ?, ?)',
            (question_3_id, text, is_correct, order)
        )
    
    conn.commit()
    
    # Вставляем расписание
    schedule_data = [
        (category_b_id, 'Понедельник', '09:00', '11:00', 'Иван Петров', 'Класс 1'),
        (category_b_id, 'Среда', '15:00', '17:00', 'Мария Сидорова', 'Класс 2'),
        (category_b_id, 'Пятница', '18:00', '20:00', 'Алексей Иванов', 'Класс 1'),
    ]
    
    for cat_id, day, time_start, time_end, instructor, room in schedule_data:
        cursor.execute(
            'INSERT INTO schedule (category_id, day_of_week, time_start, time_end, instructor_name, room) VALUES (?, ?, ?, ?, ?, ?)',
            (cat_id, day, time_start, time_end, instructor, room)
        )
    
    conn.commit()
    
    # Вставляем отзывы
    reviews_data = [
        ('Сергей Морозов', category_b_id, 5, 'Отличная школа! Хороший преподаватель, всё понятно объясняет. Спасибо за помощь в получении прав!'),
        ('Елена Волкова', category_b_id, 5, 'Очень рекомендую. Прошла все тесты с первой попытки. Преподаватель очень внимательный.'),
        ('Дмитрий Петров', category_b_id, 4, 'Хорошее обучение. Преподаватель знает своё дело. Только расписание немного неудобное.'),
        ('Анна Сухова', category_b_id, 5, 'Спасибо большое! Быстро и качественно подготовили к экзамену.'),
    ]
    
    for author, cat_id, rating, review_text in reviews_data:
        cursor.execute(
            'INSERT INTO reviews (author_name, category_id, rating, review_text) VALUES (?, ?, ?, ?)',
            (author, cat_id, rating, review_text)
        )
    
    conn.commit()
