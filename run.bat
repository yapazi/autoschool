@echo off
REM Скрипт запуска автошколы для Windows

echo ======================================
echo NeoDrive - Автошкола будущего
echo ======================================
echo.

REM Проверяем Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ОШИБКА] Python не установлен!
    echo Скачайте Python с https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Python найден
echo.

REM Установка зависимостей если нужно
echo [INFO] Проверка зависимостей...
python -m pip install -r requirements.txt >nul 2>&1

REM Инициализация БД если нужно
if not exist "database\auto_school.db" (
    echo [INFO] Инициализирую БД...
    python database/init_db.py
)

echo.
echo [INFO] Запуск сервера...
echo.
echo ======================================
echo Сервер запущен на http://localhost:5000
echo Нажмите Ctrl+C для остановки
echo ======================================
echo.

python app.py

pause
