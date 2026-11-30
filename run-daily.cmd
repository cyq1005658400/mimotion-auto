cd /d "%USERPROFILE%\Documents\deepseek-harness\default-workspace\mimotion"
if not exist "%USERPROFILE%\mimotion-logs" mkdir "%USERPROFILE%\mimotion-logs"
python main.py >> "%USERPROFILE%\mimotion-logs\scheduler.log" 2>&1
