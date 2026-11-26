@echo off
setlocal
call "%~dp0run_config.bat" configs\paper.yaml
exit /b %errorlevel%
