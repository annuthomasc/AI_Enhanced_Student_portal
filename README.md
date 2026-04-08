# Scope India Student Portal

A Django-based student portal project inspired by Scope India.  
This project allows students to register, log in, manage their profile, explore courses, sign up for courses, and access a student dashboard.

## Features

- Student registration
- Student login/logout
- Student dashboard
- Edit profile
- Course search & Enrollment
- Remove selected courses
- Contact form with Email Integration
- Password reset / Temporary password request
- Django Admin Panel

## Tech Stack

- Python
- Django
- SQLite
- HTML
- CSS
- Bootstrap
- Django Templates

## Project Screenshots

### Home Page
![Home Page](screenshots/Home.png)

### Register Page
![Signup Page](screenshots/Signup.png)
![Register Page](screenshots/RegistrationPage.png)
![Register Success Message](screenshots/RegSuccessfull.png)
![Confirm Regsitraion Email Message](screenshots/ConfirmRegistrationMessage.png)


### Login Page
![Login Page](screenshots/Login.png)
![Email Verified Display](screenshots/EmailVerified.png)

### Student Dashboard
![Student Dashboard](screenshots/StudentDashboard.png)
![Student Dashboard Edit Profile window](screenshots/StudenDashboardProfileEdit.png)
![Student Dashboard Edit Profile Page](screenshots/StudentDashboardEditProfilePage.png)
![Student Dashboard Password Change](screenshots/StudentDashboardPasswordChange.png)

### About Page
![About Page](screenshots/AboutUs.png)

### Contact Page
![Contact Page](screenshots/Contact.png)
![Contact Pop Up Message Window](screenshots/ContactUsPopUp.png)

### Password
![Reset Password Request](screenshots/ForPasswordReset.png)
![First Time Password Generation](screenshots/generatepasswordviaemail.png)
![Password Reset Email Sent](screenshots/PasswordResetEmailSent.png)
![Password Reset Link Received](screenshots/PasswordResetMessage.png)
![Temporary Password Received](screenshots/TemporaryPassword.png)

### Admin Page
![Admin Page](screenshots/Admin.png)

## How to Run the Project

1. Clone the repository:
   ```bash
   git clone https://github.com/annuthomasc/Scope_India_Project.git
    cd Scope_India_Project

python3 -m venv venv 
source venv/bin/activate

pip install -r requirements.txt

python manage.py migrate 
python manage.py runserver

## Author
Annu Thomas


