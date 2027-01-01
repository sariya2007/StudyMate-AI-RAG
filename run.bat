@echo off
cd /d "%~dp0"
python -m pip install -r requirements.txt || (echo Python install karein & pause & exit /b)
python -m streamlit run app.py --theme.base light --theme.primaryColor #0f766e
pause
