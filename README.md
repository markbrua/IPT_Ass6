# Recipe Gallery Web Application

## Project Description

This project is a Django-based Recipe Gallery Web Application where users can upload, edit, and manage recipes with images. The application uses Cloudinary for cloud image storage and PostgreSQL for the production database. The project is deployed online using Render.

---

## Features

* User authentication system
* Upload recipe images
* Create recipes
* Edit recipes
* Delete recipes
* Cloud image storage with Cloudinary
* PostgreSQL database integration
* Responsive user interface

---

## Technologies Used

* Python
* Django
* PostgreSQL
* Cloudinary
* Render
* HTML
* CSS
* GitHub

---

## Installation Guide

### Clone the Repository

```bash
git clone https://github.com/markbrua/IPT_Ass6.git
```

### Navigate to the Project Folder

```bash
cd IPT_Ass6
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Migrations

```bash
python manage.py migrate
```

### Create Superuser

```bash
python manage.py createsuperuser
```

### Run Development Server

```bash
python manage.py runserver
```

---

## Environment Variables

Create a `.env` file and add:

```env
SECRET_KEY=your_secret_key
DEBUG=True

USE_CLOUDINARY=True
CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret

DATABASE_URL=your_postgresql_database_url

ALLOWED_HOSTS=127.0.0.1,localhost
```

---

## Deployment

The project is deployed using:

* Render for web hosting
* PostgreSQL database on Render
* Cloudinary for image storage

---

## Live Application

https://https://ipt-ass6.onrender.com/

---
## Credentials for Live Application Admin same as local django in .env()

## GitHub Repository

https://github.com/markbrua/IPT_Ass6

---




## Author

Mark Brua
