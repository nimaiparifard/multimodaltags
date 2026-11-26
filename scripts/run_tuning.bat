@echo off
setlocal
call "%~dp0run_config.bat" configs\tune.yaml tune
exit /b %errorlevel%
