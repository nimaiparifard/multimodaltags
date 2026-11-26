@echo off
setlocal
call "%~dp0run_config.bat" configs\pilot.yaml
exit /b %errorlevel%
