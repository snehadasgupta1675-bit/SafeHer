# SafeHer – Smart Women's Safety Application

## Setup on Windows / VS Code
Open this folder in VS Code. In a new PowerShell terminal run:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.

## Pages
Home, Dashboard, SOS Emergency, Live Location, Emergency Contacts, Voice SOS,
Nearby Safe Places, Safety Tips, Alert History, Login, Registration and Admin Dashboard.

## Important limitations
This is a working educational prototype. SOS records are saved in the local database,
but the application does not send SMS, call emergency services, or notify contacts.
Add and test a trusted messaging provider before considering any real-world deployment.
Location and microphone features require browser permission; background tracking and
continuous voice detection are not guaranteed. Nearby places are searched through Google
Maps and are not certified as safe. In India, dial 112 for emergencies.
