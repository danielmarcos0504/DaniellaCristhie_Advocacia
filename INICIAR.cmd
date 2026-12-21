@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  python -m venv .venv || goto erro
)
if not exist ".venv\cotai-instalada" (
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto erro
  echo ok > ".venv\cotai-instalada"
)
".venv\Scripts\python.exe" -m iniciar
:erro
pause
