@echo off
title College Management System

cd /d "%~dp0"

echo Starting College Management System...
echo.

if not exist "manage.py" (
    echo ERROR: manage.py was not found.
    pause
    exit
)

if not exist "management\Scripts\activate.bat" (
    echo ERROR: Virtual environment was not found.
    pause
    exit
)

call "management\Scripts\activate.bat"

echo Virtual environment activated.
echo.

python manage.py check

if errorlevel 1 (
    echo.
    echo Django project has an error.
    pause
    exit
)

echo.
echo Starting Django server...
echo.

start "" "http://127.0.0.1:8000/"

python manage.py runserver

pause