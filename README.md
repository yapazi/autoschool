# NeoDrive - Автошкола будущего

Профессиональная платформа для обучения вождению с использованием современных технологий.

## 🚀 Быстрый запуск

### Способ 1: Docker (рекомендуется - не требует установки Python)

```bash
# 1. Убедитесь, что установлен Docker Desktop
# Скачать: https://www.docker.com/products/docker-desktop

# 2. Откройте терминал в папке проекта
# 3. Запустите команду:
docker-compose up

# 4. Откройте в браузере:
http://localhost:5000
```

### Способ 2: Python (требует установленный Python 3.11+)

```bash
# 1. Установите зависимости:
pip install -r requirements.txt

# 2. Запустите приложение:
python app.py

# 3. Откройте в браузере:
http://localhost:5000
```

## 🎨 Возможности

- 📅 Расписание занятий
- ⭐ Система отзывов
- 🎓 Тестирование по билетам ПДД
- 📝 Запись на обучение
- 👨‍💼 Админ-панель для просмотра заявок
- 💬 Контакты и информация о школе

## 🏗️ Архитектура

- **Backend:** Flask (Python)
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Database:** SQLite3
- **Containerization:** Docker

## 📁 Структура проекта

```
auto_school/
├── app.py                  # Flask приложение
├── database/
│   ├── init_db.py         # Инициализация БД
│   └── auto_school.db     # SQLite база данных
├── templates/             # HTML шаблоны
│   ├── index.html
│   ├── schedule.html
│   ├── reviews.html
│   └── ...
├── static/                # Статические файлы
│   ├── css/style.css
│   └── js/script.js
├── Dockerfile             # Docker конфигурация
├── docker-compose.yml     # Docker Compose конфигурация
└── requirements.txt       # Python зависимости
```

## 🔧 Требования для Docker

- Docker Desktop (скачать с https://www.docker.com)
- 2GB свободного места на диске

## 📚 Документация

Порты по умолчанию:
- Frontend: http://localhost:5000

API endpoints:
- GET `/api/categories` - Все категории обучения
- GET `/api/ticket/<id>` - Билет с вопросами
- POST `/api/enroll` - Запись на обучение
- POST `/api/add-review` - Добавить отзыв
- GET `/api/enrollments` - Все заявки

## 💡 Советы

- Используйте Docker для максимальной совместимости
- Первый запуск создаст БД с тестовыми данными
- Данные БД сохраняются между перезагрузками

## 🎯 Разработано

NeoDrive - Современная автошкола online
