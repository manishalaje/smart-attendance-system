
# Smart Attendance System Using Face Recognition

A web-based attendance management system built with Python and Flask that uses facial recognition to identify students and automate attendance tracking.

## Overview

The Smart Attendance System aims to simplify traditional attendance management by using face recognition technology. Students can register their faces, and the system identifies registered individuals to mark attendance automatically.

It also provides an administrative dashboard for monitoring attendance records, tracking student participation, and viewing subject-wise attendance summaries.

## Features

- **Face Registration:** Register students using facial images and generate face encodings.
- **Face Recognition:** Identify registered students using facial recognition.
- **Automated Attendance:** Mark attendance based on recognized faces.
- **Duplicate Prevention:** Prevent multiple attendance entries for the same student, subject, and date.
- **Admin Dashboard:** View attendance records and student statistics.
- **Student Login:** Separate student and administrator access.
- **Subject-wise Tracking:** Monitor attendance for different subjects.
- **Live Data:** Retrieve attendance statistics through API endpoints.
- **Remote Synchronization:** Synchronize registered users and attendance records with a remote server.
- **Database Flexibility:** SQLite by default, with optional PostgreSQL support.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web application framework |
| face_recognition | Facial identification |
| NumPy | Numerical processing |
| Pillow | Image processing |
| SQLite | Default database |
| PostgreSQL | Optional database support |
| REST APIs | Remote data synchronization |
| HTML, CSS, JavaScript | Frontend interface |

## Project Structure

```text
smart-attendance-system/
│
├── app.py
├── database.py
├── recognition.py
├── requirements.txt
├── Procfile
├── haarcascade_frontalface_default.xml
│
├── encodings/
│
├── static/
│
└── templates/
    ├── dashboard.html
    ├── student.html
    ├── login.html
    └── signup.html
```

## How It Works

1. **Student Registration:** A student registers by providing their name and facial image.
2. **Face Encoding:** The system processes the image and generates a facial encoding.
3. **Face Identification:** When attendance is requested, the system captures an image and compares its facial encoding with registered users.
4. **Attendance Verification:** If a matching face is found, the system checks whether attendance has already been recorded for that subject and date.
5. **Attendance Recording:** The attendance record is stored in the database.
6. **Dashboard Monitoring:** Administrators can view attendance records, student counts, and subject-wise summaries.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/manishalaje/smart-attendance-system.git
cd smart-attendance-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

For the optional real face-recognition mode, install the additional dependency set:

```bash
pip install -r requirements-ai.txt
```

The `face-recognition` package may require a compatible `dlib` build and native build tools on some Windows systems. For a dependency-light workflow demo, set `USE_AI=False` before starting the app. The app will then use its demo identity instead of camera-based matching.

Student usernames should match the registered face name so the student dashboard can show that student’s attendance. Face encodings are generated at runtime and stored locally in the database; do not commit real biometric data.

### 4. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Database Configuration

The application uses SQLite by default and creates its database automatically.

For optional PostgreSQL support, configure the following environment variable:

```text
DATABASE_URL=your_postgresql_connection_string
```

The application attempts to use PostgreSQL when this variable is configured and the PostgreSQL driver is available.

## Application Modes

The application supports two recognition modes:

- **AI Mode:** Uses facial recognition to identify registered students.
- **Demo Mode:** Uses a demonstration identity to test the attendance workflow without facial recognition.

The AI mode is controlled through the `USE_AI` environment variable.

```text
USE_AI=True
```

Set it to `False` to enable demo mode.

## Future Improvements

- Enhanced authentication and password security.
- Improved face recognition accuracy under different lighting conditions.
- Attendance reports with export functionality.
- More detailed student attendance analytics.
- Improved cloud synchronization and deployment configuration.

## Author

**Manish A M**

Computer Science and Engineering Student

GitHub: [@manishalaje](https://github.com/manishalaje)

---

*Smart Attendance System – Automating attendance management through facial recognition technology.*


## Privacy and deployment notes

This is a learning/prototype project, not a production-ready attendance service. Face embeddings, face images, user records and attendance databases are sensitive data: generate test records locally and keep them out of Git. The repository ignores the runtime `encodings/` directory and local database files. Do not use real student data without appropriate notice, consent, access controls and a retention policy.

Before any real deployment, replace demo credentials and development secret fallbacks with securely managed environment variables, enforce strong authentication and HTTPS, and review the remote synchronization endpoint and database access controls.
