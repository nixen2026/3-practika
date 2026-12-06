@echo off
setlocal
python -X utf8 "%~dp0src\main.py" %*
exit /b %errorlevel%
