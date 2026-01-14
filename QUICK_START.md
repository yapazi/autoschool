# 🚀 БЫСТРЫЙ СТАРТ - NeoDrive Автошкола

## За 5 минут до запуска сервера

### Вариант 1: Через .bat файл (самый простой)

1. Откройте папку `C:\Users\yapazze\Desktop\auto_school`
2. **Дважды кликните на `run.bat`**
3. Откройте браузер на **http://localhost:5000**

✅ Готово! Сервер автошколы работает и доступен в браузере.

---

### Вариант 2: Через PowerShell

1. Откройте PowerShell в папке проекта
2. Выполните команду:
```powershell
powershell -ExecutionPolicy Bypass -File .\run.ps1
```

3. Откройте браузер на **http://localhost:5000**

---

### Вариант 3: Ручной запуск сервера

```powershell
# 1. Перейти в папку проекта
cd C:\Users\yapazze\Desktop\auto_school

# 2. Установить Flask (если еще не установлен)
pip install Flask

# 3. Инициализировать БД (первый раз)
python database/init_db.py

# 4. Запустить Flask сервер
python app.py
```

После этого откройте браузер на **http://localhost:5000**

---

## ✨ Что стало доступно?

### Компоненты сервера:

✅ **Главная страница** с красивым зеленым дизайном  
✅ **Страница регистрации** на обучение (`/enrollment`)  
✅ **Страница контактов** (`/contacts`)  
✅ **Категории прав** (A, B, C, D)  
✅ **Интерактивные билеты** с вопросами ПДД  
✅ **Решение вопросов** прямо на странице  
✅ **API endpoints** для получения данных  
✅ **Сохранение результатов и заявок** в БД  

---

## 🛑 Остановка сервера

**Нажмите в терминале**: `Ctrl + C`

---

## 🐛 Частые ошибки

### "ModuleNotFoundError: No module named 'flask'"
```powershell
pip install Flask
```

### "Port 5000 is already in use"
Измените порт в `app.py`:
```python
app.run(debug=True, host='localhost', port=5001)
```

---

**Версия**: 2.0  
**Автор**: NeoDrive Team
