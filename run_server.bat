@echo off
REM Activate vnev and start Django server
cd /d "D:\django proj\motivehub"
call .\vnev\Scripts\activate.bat
python manage.py runserver
pause
