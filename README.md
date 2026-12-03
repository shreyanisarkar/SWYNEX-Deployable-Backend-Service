# SWYNEX – Deployable Backend Service

## Project Overview
This project is a Student Management REST API developed as part of the SWYNEX Internship Task 4.

The application provides RESTful API endpoints to manage student records using Python Flask and SQLite.

## Technologies Used
- Python
- Flask
- Flask-CORS
- SQLite
- Postman
- Git and GitHub

## Features
- Add new student records
- Retrieve all students
- Retrieve a student by ID
- Update student details
- Delete student records
- Health check endpoint
- Automatic database initialization
- Sample student data

## Project Structure

```text
SWYNEX-Deployable-Backend-Service/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── students.db (generated automatically)
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd SWYNEX-Deployable-Backend-Service
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

The backend server will run at:

http://127.0.0.1:5000

## API Documentation

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /api/health | Check API status |
| GET | /api/students | Retrieve all students |
| POST | /api/students | Add a student |
| GET | /api/students/1 | Retrieve student by ID |
| PUT | /api/students/1 | Update student |
| DELETE | /api/students/1 | Delete student |

## Sample POST Request

Endpoint:

`POST /api/students`

Request Body:

```json
{
  "name": "Shreyani Sarkar",
  "email": "shreyani@gmail.com",
  "course": "CSE",
  "year": 3
}
```

Successful response:

```json
{
  "message": "Student added successfully",
  "student_id": 4
}
```

## Sample Data

The application automatically inserts three sample student records when the database is empty.

## Testing

All API endpoints were tested using Postman, including GET, POST, PUT and DELETE requests.

## Deployment

Deployment instructions and the live backend URL will be added after deployment.

## Internship

Developed as part of SWYNEX Internship – Task 4: Deployable Backend Service.