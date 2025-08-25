Efficient Data Management System (EDM)

A Django-based web application for efficient handling of **employees, departments, and projects** with role-based dashboards.
Designed for businesses and organizations that want to streamline internal operations with secure and centralized data management.


Introduction
Efficient data management is crucial for organizations to improve productivity and reduce manual errors.
This system provides a centralized platform where admins, managers, and employees can interact based on their assigned roles.

Problem Statement
Many organizations still rely on manual or fragmented systems for managing employees, departments, and projects.
This often leads to **inefficiency, data redundancy, and poor coordination**.
EDM solves this by offering a **simple, secure, and scalable** web-based solution.

Objectives

* Build a centralized data management system.
* Implement **role-based access** (Admin, Manager, Employee).
* Enable CRUD operations for employees, departments, and projects.
* Ensure data **security, consistency, and scalability**.
* Deliver a **responsive and user-friendly** interface.

Scope
The system is ideal for **small to medium-sized enterprises (SMEs)**.

**Admin:** Manage employees, assign projects, and create departments.
**Manager:** View employees and their assigned projects.
**Employee:** Access assigned project details.

Key Features

* Role-based dashboards (Admin, Manager, Employee).
* Secure authentication system.
* CRUD functionality for employees, departments, and projects.
* Assignment of users to departments and projects.
* Responsive and mobile-friendly interface.

System Design

* **Use Case Diagrams** for role-based interactions.
* **ER Diagram** (User, Department, Project, Employee).
* **Class Diagrams** using Django ORM models.
* **Simple dashboards** for each role.

Technology Stack

**Backend:** Django (Python)
**Frontend:** HTML, CSS, Bootstrap
**Database:** SQLite (can be upgraded to PostgreSQL/MySQL)
**Version Control:** Git, GitHub

Implementation

* `models.py`: Defines core models (`User`, `Department`, `Employee`, `Project`).
* `views.py`: Business logic and role-based views.
* `templates/`: Dashboards and CRUD pages.
* `middleware.py`: Role restrictions and cache control.
* `forms.py`: User and project creation forms.

Testing

* Unit testing for models and forms.
* Integration testing for views and routing.
* Manual testing for role-based actions.
* Cross-browser compatibility checks.

Future Enhancements

* Email notifications for project updates.
* REST API for mobile app integration.
* File uploads for project documents.
* Advanced reporting & analytics.

Installation & Setup

Clone the repository:

```bash
git clone https://github.com/Ajmal-Riaz8/efficient-data-management.git
cd efficient-data-management
```

Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate   # For Windows
source venv/bin/activate # For Linux/Mac
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations and run server:

```bash
python manage.py migrate
python manage.py runserver
```

Access the system at:

```
http://127.0.0.1:8000/
```
 This project is maintained as part of my **portfolio** to showcase expertise in **Django development, role-based systems, and scalable web applications**.




**Screenshots**
Home page
<img width="1919" height="877" alt="image" src="https://github.com/user-attachments/assets/34935256-008a-46d3-96cf-817aa41cad66" />
Login
<img width="1919" height="943" alt="image" src="https://github.com/user-attachments/assets/effc493a-d76a-428c-9e05-8d1d0733a165" />
<img width="1917" height="949" alt="image" src="https://github.com/user-attachments/assets/5e66f5b8-522e-4069-ab16-bba6980fbe10" />

