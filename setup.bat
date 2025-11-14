```batch
@echo off
echo Setting up Dataset Explorer with Anaconda...

:: Create conda environment
echo Creating conda environment with Python 3.12.12...
call conda create -n dataset-explorer python=3.12.12 -y

:: Activate conda environment
echo Activating conda environment...
call conda activate dataset-explorer

:: Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

:: Install requirements
echo Installing requirements...
pip install -r requirements.txt

:: Create directories
echo Creating directories...
python -c "import config; config.create_directories()"

echo.
echo Setup complete! To start the application:
echo 1. Activate conda environment: conda activate dataset-explorer
echo 2. Run the application: python -m app.main
pause
```