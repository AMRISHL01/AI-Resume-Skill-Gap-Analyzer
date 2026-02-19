@echo off
echo Installing dependencies...
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo Error: Failed to install dependencies. Please ensure Python and pip are installed and in your PATH.
    pause
    exit /b %ERRORLEVEL%
)

echo Downloading spaCy model...
python -m spacy download en_core_web_sm
if %ERRORLEVEL% NEQ 0 (
    echo Error: Failed to download spaCy model.
    pause
    exit /b %ERRORLEVEL%
)

echo Setup complete!
pause
