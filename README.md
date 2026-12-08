# 💜 SafeHer – Smart Women's Safety Application

**SafeHer** is a smart women's safety web application developed using Python and Django. It aims to provide a digital platform that helps women access essential safety features, manage emergency contacts, and respond to potentially unsafe situations.

The application brings together emergency alert management, location access, voice-based SOS detection, and safety awareness features in one platform.

---

## 🌟 Project Overview

Women's safety is an important concern in today's society. SafeHer is designed to make essential safety tools easily accessible through a simple, user-friendly web application.

The system provides features such as SOS emergency alerts, live location access, emergency contact management, voice SOS detection, and nearby safe-place searches.

---

## 🎯 Project Objectives

- To develop a user-friendly women's safety application.
- To provide an SOS emergency alert feature.
- To allow users to manage emergency contact details.
- To provide browser-based live location access.
- To introduce voice-based SOS phrase detection.
- To provide access to nearby safe-place searches.
- To promote safety awareness through useful safety tips.

---

## ✨ Key Features

### 1. User Registration and Login
Secure user registration and login functionality for accessing the application.

### 2. Dashboard
A central dashboard that provides access to the application's safety features.

### 3. SOS Emergency
Allows users to trigger an emergency alert and save the alert record in the database.

### 4. Live Location
Uses browser location permission to access the user's current geographical location.

### 5. Emergency Contacts
Allows users to add and manage emergency contact information.

### 6. Voice SOS
Uses browser speech recognition to detect a predefined emergency phrase.

### 7. Nearby Safe Places
Provides access to Google Maps searches for nearby places.

### 8. Safety Tips
Displays useful safety awareness information and personal safety suggestions.

### 9. Alert History
Allows users to view previously recorded emergency alerts.

### 10. Admin Dashboard
Provides administrative management of registered users, emergency contacts, and emergency alert records through Django Admin.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Django | Backend web framework |
| HTML5 | Website structure |
| CSS3 | Styling and purple-themed interface |
| JavaScript | Frontend interactions |
| SQLite | Database management |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

---

## 📂 Project Structure

```text
SafeHer_Project/
│
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── safeher/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── safety/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── ...
│
├── templates/
│   └── ...
│
└── static/
    ├── css/
    ├── js/
    └── ...
```

---

## ⚙️ System Requirements

- Python 3.x
- Django
- Visual Studio Code
- Git
- Modern web browser (Google Chrome recommended)
- Internet connection for Google Maps access

---

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/snehadasgupta1675-bit/SafeHer.git
```

### Step 2: Navigate to the Project Folder

```bash
cd SafeHer_Project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows CMD:**

```cmd
venv\Scripts\activate.bat
```

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the instructions to create your admin username and password.

### Step 8: Run the Development Server

```bash
python manage.py runserver
```

### Step 9: Open the Application

Open your browser and visit:

**http://127.0.0.1:8000/**

### Django Admin Panel

**http://127.0.0.1:8000/admin/**

---

## 🔐 Security and Limitations

- The current SOS feature stores emergency alert records in the local SQLite database.
- SMS delivery, automatic phone calls, and direct emergency-service notifications are not implemented.
- Live location access depends on browser permission and device support.
- Voice SOS depends on browser speech-recognition support and microphone permission.
- Nearby safe-place searches use Google Maps and do not guarantee that a location is verified or safe.

**Note:** SafeHer is an educational project prototype and should not be considered a replacement for official emergency services.

---

## 🔮 Future Enhancements

- Integration with SMS and emergency notification services.
- Automatic emergency contact notifications.
- Real-time location sharing.
- Improved voice-based emergency detection.
- Verified nearby safe-place information.
- Mobile application development.
- Enhanced security and privacy controls.

---

## 👩‍💻 Project Information

**Project Name:** SafeHer – Smart Women's Safety Application

**Project Category:** Web Application

**Backend:** Python with Django

**Database:** SQLite

**Frontend:** HTML, CSS and JavaScript

**Development Environment:** Visual Studio Code

---

## 💜 Conclusion

SafeHer aims to provide a convenient digital platform for women's safety by bringing together essential safety features in one application. Through emergency alert recording, location access, emergency contact management, voice SOS detection, and safety awareness, the project demonstrates how web technologies can contribute to a more accessible safety-support platform.

**Stay Aware. Stay Prepared. Stay Safe. 💜**

---

*Developed as an educational project.*
