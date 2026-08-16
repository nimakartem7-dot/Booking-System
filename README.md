# Django Booking System

A simple **room booking system** built with **Python and Django**. The project allows users to view available rooms and create and manage bookings.

## Features

* User authentication
* Room and room type management
* Room booking system
* Booking status management
* Django views and templates
* Automated tests
* Database models and relationships

## Models

The project contains three main models:

### RoomType

Stores information about different types of rooms.

* `name`
* `description`

### Room

Stores information about individual rooms.

* `name`
* `description`
* `capacity`
* `price`
* `is_available`
* Linked to a `RoomType`

### Booking

Stores information about room bookings.

* `room`
* `user`
* `start_date`
* `end_date`
* `status`

Bookings can have one of three statuses:

* Pending
* Confirmed
* Cancelled

## Project Structure

```text
project/
├── booking/
│   ├── migrations/
│   ├── templates/
│   ├── tests.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── manage.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository and create a virtual environment:

```bash
git clone <repository-url>
cd <project-folder>

python -m venv venv
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the database migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

The website will then be available at:

```text
http://127.0.0.1:8000/
```

## Running Tests

The project includes tests for the booking system.

Run the tests with:

```bash
python manage.py test
```

## Technologies

* **Python**
* **Django**
* **SQLite**
* **HTML/CSS**
* **Django Authentication**

## Purpose

This project was created to demonstrate a basic booking system using Django, including models, database relationships, views, authentication, and automated testing.
