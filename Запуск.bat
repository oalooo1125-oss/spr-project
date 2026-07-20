@echo off
cd /d C:\Users\Пользователь\Desktop\spr_project
venv\Scripts\python.exe manage.py runserver
start http://127.0.0.1:8000
pause