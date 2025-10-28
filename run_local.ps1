# PowerShell script to create a venv and run the Flask app for development
if (-Not (Test-Path -Path .venv)) {
    python -m venv .venv
}
. .venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:FLASK_APP = "app.py"
$env:FLASK_ENV = "development"
flask run --host=0.0.0.0 --port=5000
