@echo off
title Personal Finance Tracker Server
echo Starting Personal Finance Tracker Backend Server...
cd /d C:\Users\gopal\Downloads\financetracker
python -m uvicorn backend.main:app --port 8000
pause
