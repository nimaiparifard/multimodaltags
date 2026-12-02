@echo off
setlocal
pushd "%~dp0.." || exit /b 1
set "PY=python"
if exist ".venv\Scripts\python.exe" set "PY=.venv\Scripts\python.exe"
if defined MDIV_PYTHON set "PY=%MDIV_PYTHON%"
"%PY%" -u -m scripts.llama11b_sweep %*
set "RESULT=%ERRORLEVEL%"
popd
exit /b %RESULT%
