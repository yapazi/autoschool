# Скрипт запуска автошколы для Windows PowerShell

Write-Host "======================================" -ForegroundColor Cyan
Write-Host "NeoDrive - Автошкола будущего" -ForegroundColor Cyan
Write-Host "======================================" -ForegroundColor Cyan
Write-Host ""

# Проверяем Python
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[OK] Python найден: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ОШИБКА] Python не установлен!" -ForegroundColor Red
    Write-Host "Скачайте Python с https://www.python.org/downloads/" -ForegroundColor Yellow
    pause
    exit 1
}

Write-Host ""

# Установка зависимостей
Write-Host "[INFO] Проверка зависимостей..." -ForegroundColor Yellow
python -m pip install -q -r requirements.txt 2>$null

# Инициализация БД если нужно
if (-not (Test-Path "database\auto_school.db")) {
    Write-Host "[INFO] Инициализирую БД..." -ForegroundColor Yellow
    python database/init_db.py
}

Write-Host ""
Write-Host "[INFO] Запуск сервера..." -ForegroundColor Yellow
Write-Host ""
Write-Host "======================================" -ForegroundColor Green
Write-Host "Сервер запущен на http://localhost:5000" -ForegroundColor Green
Write-Host "Нажмите Ctrl+C для остановки" -ForegroundColor Yellow
Write-Host "======================================" -ForegroundColor Green
Write-Host ""

# Запуск сервера
python app.py
