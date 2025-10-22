# Business Networking App Backend

A Django REST API backend for a **business networking application** where users can register, login, manage profiles, search for other users, and reset passwords. This backend uses **JWT authentication**, and is ready to integrate with a frontend (e.g., React).

---

## Features

### User Management
- **User Registration:** Create new accounts.
- **User Login:** JWT authentication.
- **Profile Management:** Users can view and edit their own profiles.
- **Public Profile Viewing:** View basic info of other users and detailed profile on click.

### Searching & Networking
- **Search Users:** Search by username, company name, or company service.
- **List All Users:** Public listing of all users with basic info.

### Authentication & Security
- **JWT Authentication:** Secure token-based login.
- **Token Blacklisting:** Support for logout and refresh token invalidation.
- **Password Reset:** Request password reset via email with secure token links.

### Admin Panel
- Customizable **Django Admin** with `django-jet`.
- Manage users, profiles, and reset password tokens.
- Supports dark/light themes and compact layout.

---

## Technology Stack

- **Backend:** Django, Django REST Framework
- **Authentication:** JWT (via `djangorestframework-simplejwt`)
- **Database:** MySQL
- **Email:** Gmail SMTP for password reset
- **Admin UI:** Django Jet
- **CORS:** `django-cors-headers` for frontend integration

---

## Project Structure

business_network_app/
├── accounts/ # User authentication and management
├── profiles/ # User profiles, search, public listing
├── media/ # Uploaded profile pictures
├── business_network_app/ # Django project settings
├── manage.py
├── requirements.txt
└── .env # Environment variables (secret keys, DB credentials)

## Installation

1. **Clone the repository**
  git clone <your-repo-url>
  cd business_network_app
2. **Create a virtual repository**
   python -m venv venv
3.**Activate the virtual environment**
  For Windows:
    venv\Scripts\activate
  For Linux\MacOs:
    source venv/bin/activate
4.**Install dependencies**
  pip install -r requirements.txt
5.**Create .env file in project root**
  SECRET_KEY=<your-django-secret-key>
  DB_NAME=<mysql-db-name>
  DB_USER=<mysql-username>
  DB_PASSWORD=<mysql-password>
  EMAIL_HOST_USER=<your-email>
  EMAIL_HOST_PASSWORD=<your-email-app-password>
  DEBUG=True
6.**Run migrations**
  python manage.py migrate
7.**Create superuser for admin**
  python manage.py createsuperuser
8.**Run the server**
  python manage.py runserver
