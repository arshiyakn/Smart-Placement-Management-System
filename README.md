# Smart Placement Management System

A web-based placement management application developed using Python and Django to simplify and organize campus recruitment activities.

## Project Overview

The Smart Placement Management System is designed to provide a centralized platform for managing student placement activities and recruitment processes within an educational institution.

The application connects students and companies through a structured placement workflow. Students can register, log in, explore available job opportunities, check eligibility requirements, and apply for positions based on their academic qualifications.

Companies can register on the platform and post job opportunities with specific eligibility criteria, including minimum CGPA requirements. The system checks student eligibility before allowing applications, helping ensure that students apply only for suitable opportunities.

The application also includes an application management workflow that allows placement applications to be reviewed, shortlisted, scheduled for interviews, and updated with final results or offer letters.

Built using Django and SQLite, the project demonstrates how a web-based system can simplify recruitment coordination, student applications, and placement tracking.

## Features

### Student Module
- Student registration with required field validation.
- Secure login and authentication.
- Student dashboard.
- View available job opportunities.
- Check job eligibility requirements.
- Apply for eligible job positions.
- Application confirmation after successful submission.
- Already-applied notification to prevent duplicate applications.

### Company Module
- Company registration.
- Company login.
- Post job opportunities.
- Specify job eligibility criteria.
- Manage job postings.

### Placement Application Management
- View student applications.
- Review and shortlist applications.
- Schedule interviews.
- Update application results.
- Manage offer letter information.
- Track application progress.

### Eligibility Management
- CGPA-based job eligibility checking.
- Prevent applications from students who do not meet the required CGPA.
- Prevent duplicate applications for the same job.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| SQLite | Database management |
| HTML5 | Web page structure |
| CSS3 | Styling |
| Bootstrap | Responsive user interface |

## Application Workflow

1. Students register and log in.
2. Students access their dashboard and browse available jobs.
3. Companies register and publish job opportunities.
4. Students check the eligibility criteria for each job.
5. Eligible students submit applications.
6. The system confirms successful applications and prevents duplicate submissions.
7. Applications can be reviewed and shortlisted.
8. Interviews can be scheduled and final results or offer letters updated.

## Database Structure

The application uses Django models to organize placement-related information.

- **Student:** Stores student information and links student profiles to Django user accounts.
- **Company:** Stores company information.
- **Job:** Stores job postings and eligibility requirements.
- **Application:** Connects students with job opportunities and stores application-related information.

## Project Structure

```text
Smart-Placement-Management-System/
│
├── placement_system/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── placement/
│   ├── migrations/
│   ├── templates/
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── applications.html
│   │   ├── company.html
│   │   └── job.html
│   │
│   ├── views.py
│   ├── models.py
│   ├── urls.py
│   ├── admin.py
│   └── apps.py
│
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd placement_system
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```powershell
venv\Scripts\activate
```

### 5. Install Django

```bash
pip install django
```

If the project has a `requirements.txt` file, install its dependencies instead:

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

### 8. Open the Application

```text
http://127.0.0.1:8000/
```

## Current Development Status

- Student registration and login implemented.
- Company registration and job posting implemented.
- Job listings and eligibility checking implemented.
- Student job applications implemented.
- Duplicate application prevention implemented.
- Application review and placement workflow implemented.
- Django system checks and registration/application tests passing.

## Future Enhancements

- Advanced job search and filtering.
- Improved student dashboards.
- Placement statistics and reports.
- Email notifications for application updates.
- Enhanced company and student profile management.

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing web applications using Python and Django.
- Designing database models and relationships.
- Implementing user authentication and registration.
- Working with Django forms and views.
- Implementing eligibility-based application logic.
- Managing recruitment and application workflows.
- Building responsive interfaces using HTML, CSS, and Bootstrap.

## Author

**Arshiya K N**

GitHub: [@arshiyakn](https://github.com/arshiyakn)

---

*Developed as a practical project to explore Python-based web development and digital campus placement management.*