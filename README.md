# AI Internship Finder and Application Agent

AI Internship Finder and Application Agent is a Django-based web application that helps students find internship opportunities, store internship details, track applications, and manage their internship search process in one place.

This project is built as an agentic AI-based internship assistant. The current version focuses on Django setup, internship data management, user profiles, application tracking, and a basic dashboard. Future versions will include AI-powered internship parsing, resume matching, job recommendations, and automated application support.

## Features

* User profile management
* Add and manage internship details
* Track internship applications
* Application status tracking
* Basic dashboard for internship overview
* Django admin panel support
* SQLite database for development
* Clean project structure using Django apps

## Tech Stack

* Python
* Django
* SQLite
* HTML
* CSS
* Bootstrap
* Git and GitHub

## Project Structure

```bash
AI-Internship-Finder/
│
├── internship_agent/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── finder/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── templates/
│
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

## Models Used

### UserProfile

Stores user-related information such as skills, resume details, education, and preferences.

### Internship

Stores internship details such as title, company name, location, required skills, stipend, application link, and description.

### ApplicationTracker

Tracks user applications for different internships, including application status and date applied.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Internship-Finder.git
cd AI-Internship-Finder
```

### 2. Create a virtual environment

```bash
python -m venv env
```

### 3. Activate the virtual environment

For Windows:

```bash
env\Scripts\activate
```

For macOS/Linux:

```bash
source env/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create superuser

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open the project in your browser:

```bash
http://127.0.0.1:8000/
```

## Admin Panel

To access the Django admin panel:

```bash
http://127.0.0.1:8000/admin/
```

Use the superuser credentials created earlier to log in.

## Current Status

The current version includes the basic Django setup, models, migrations, admin panel, and dashboard. The project is under active development.

## Future Enhancements

* AI-based internship parsing
* Resume and internship matching
* Internship recommendation system
* Automated application tracker
* Integration with job portals
* Resume improvement suggestions
* Django REST Framework API
* React frontend
* PostgreSQL database
* LangGraph-based agent workflow
* RAG-based internship search system

## Purpose of the Project

The main goal of this project is to help students simplify their internship search process using AI and automation. Instead of manually searching, saving, and tracking internships, users can manage everything from one platform.

## Resume Description

AI Internship Finder and Application Agent is a Django-based web application that allows users to manage internship opportunities, track applications, and organize their internship search process. The project uses Django models, SQLite database, admin panel, and dashboard-based views, with future scope for AI-powered internship parsing and recommendation features.

## Author

Skanda B S

## License

This project is for educational and learning purposes.
