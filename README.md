<img width="1920" height="985" alt="Chago-hub" src="https://github.com/user-attachments/assets/5c4ac2a1-64aa-4306-9cf8-c8a7ce4dce95" />
# Project Management System

A web-based project management system designed to help teams organize, track, and manage projects effectively.  
Built with **Django** (Python framework), it includes features for handling projects, tasks, teams, notifications, and more.  

---

## 📌 Author
- **Chancy Gondwe**

---

## 📂 Project Structure
- **accounts/** → User authentication and profile management  
- **comments/** → Handles project and task comments  
- **notifications/** → System for sending and managing notifications  
- **projects/** → Core module for project creation and management  
- **static/** → Static files (CSS, JS, images)  
- **swifthub/** → Main Django application settings and configuration  
- **tasks/** → Task creation, assignment, and tracking  
- **teams/** → Team management and collaboration  
- **templates/** → HTML templates for frontend  
- **manage.py** → Django project entry point  
- **requirements.txt** → Python dependencies  
- **.gitignore** → Ignored files and directories  

---

## ⚡ Features
- Project and task management  
- User authentication and roles  
- Team collaboration  
- Commenting system  
- Notifications system  
- Responsive templates  

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/USERNAME/REPO_NAME.git
cd REPO_NAME
Create and activate a virtual environment
python -m venv env
# Windows
env\Scripts\activate
# Linux/Mac
source env/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Run migrations
python manage.py migrate

5. Start the development server
python manage.py runserver


Now visit 👉 http://127.0.0.1:8000/

🛠️ Tech Stack

Backend: Django (Python)

Frontend: HTML, CSS, JavaScript (Django Templates)

Database: SQLite (default, can switch to PostgreSQL/MySQL)

📜 License

This project is open-source and available under the MIT License.
