@echo off
chcp 65001 >nul
cd /d "%~dp0"
python -m pip install -r requirements-dev.txt
if errorlevel 1 goto failed
python -c "import pygame, sphinx"
if errorlevel 1 goto failed
python -c "import unittest; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('.')); raise SystemExit(not r.wasSuccessful() or bool(r.skipped) or r.testsRun == 0)"
if errorlevel 1 goto failed
python -m sphinx -E -a -W --keep-going -b html docs docs/_build/html
if errorlevel 1 goto failed
if not exist "docs\_build\html\index.html" goto failed
start "" "docs\_build\html\index.html"
echo Все тесты прошли без пропусков. HTML собран. Запустите Start_Game.cmd для ручной проверки.
pause
exit /b 0
:failed
echo Проверка или сборка не удалась. Смотрите сообщение выше.
pause
exit /b 1
