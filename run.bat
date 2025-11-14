```batch
@echo off
echo Activating dataset-explorer environment...
call conda activate dataset-explorer
echo Starting application...
python -m app.main
pause
```