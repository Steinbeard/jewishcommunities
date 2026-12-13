@echo off
cd /d "%~dp0.."
python scripts\kehillah_quarter_position_editor.py
if errorlevel 1 pause
