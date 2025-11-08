@echo off
echo Starting AI Chat Portal...
echo.

echo Starting Django Backend...
start cmd /k "cd backend && python manage.py runserver"

timeout /t 3

echo Starting React Frontend...
start cmd /k "cd frontend && npm start"

echo.
echo Both servers are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
pause