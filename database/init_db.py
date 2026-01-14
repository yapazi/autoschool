import sqlite3
import os
from pathlib import Path

# Путь к БД
DB_PATH = os.path.join(os.path.dirname(__file__), 'auto_school.db')

def init_db():
    """Инициализирует БД с таблицами в 3-й нормальной форме"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Таблица категорий прав
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT,
        price INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Таблица билетов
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
    
    # Таблица вопросов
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
    
    # Таблица вариантов ответов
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
    
    # Таблица результатов пользователей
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
    
    # Таблица записей на обучение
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
    
    conn.commit()
    
    # Проверяем, есть ли уже данные
    cursor.execute('SELECT COUNT(*) FROM categories')
    if cursor.fetchone()[0] == 0:
        insert_sample_data(cursor, conn)
    
    conn.close()

def insert_sample_data(cursor, conn):
    """Вставляет примеры данных"""
    
    # Категории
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
    
    # Получаем ID категории B
    cursor.execute("SELECT id FROM categories WHERE name = 'B'")
    category_b_id = cursor.fetchone()[0]
    
    # Билеты для категории B
    for i in range(1, 6):
        cursor.execute(
            'INSERT INTO tickets (ticket_number, category_id, description) VALUES (?, ?, ?)',
            (i, category_b_id, f'Билет {i} для категории B')
        )
    
    conn.commit()
    
    # Вопросы и варианты ответов для первого билета
    cursor.execute("SELECT id FROM tickets WHERE ticket_number = 1")
    ticket_1_id = cursor.fetchone()[0]
    
    # Вопрос 1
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
    
    # Вопрос 2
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
    
    # Вопрос 3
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

if __name__ == '__main__':
    init_db()
    print("База данных успешно инициализирована!")
    print(f"БД расположена в: {DB_PATH}")
