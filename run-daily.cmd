@echo off
set HTTPS_PROXY=
set HTTP_PROXY=
set ALL_PROXY=
set https_proxy=
set http_proxy=
set all_proxy=
cd /d "%USERPROFILE%\Documents\deepseek-harness\default-workspace\mimotion"
if not exist "%USERPROFILE%\mimotion-logs" mkdir "%USERPROFILE%\mimotion-logs"
python main.py >> "%USERPROFILE%\mimotion-logs\scheduler.log" 2>&1
