@echo off
setlocal
pushd "%~dp0.." || exit /b 1
set "PY=python"
if exist ".venv\Scripts\python.exe" set "PY=.venv\Scripts\python.exe"
if defined MDIV_PYTHON set "PY=%MDIV_PYTHON%"
set "STAGES=prepare fit evaluate report"
if /I "%~2"=="tune" set "STAGES=tune"
for %%S in (%STAGES%) do (
    "%PY%" -m mdiv.run %%S --config "%~1"
    if errorlevel 1 goto failed
)
popd
exit /b 0
:failed
popd
exit /b 1
