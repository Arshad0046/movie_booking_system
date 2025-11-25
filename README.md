# Movie Ticket Booking System

A complete Django REST Framework backend system for movie ticket booking with JWT authentication, seat booking, and API documentation.

## 🚀 Features

- **User Authentication**: JWT-based registration and login
- **Movie Management**: Add and view movies
- **Show Management**: Create shows with seat capacity
- **Seat Booking**: Book seats with conflict prevention
- **Booking Management**: View and cancel bookings
- **API Documentation**: Interactive Swagger UI
- **Admin Panel**: Django admin for data management

## 🛠️ Tech Stack

- **Backend**: Django 4.2.7, Django REST Framework
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Database**: SQLite (can be configured for PostgreSQL/MySQL)
- **API Docs**: drf-spectacular (Swagger/OpenAPI)
- **Testing**: Python requests, curl

## 📋 Prerequisites

- Python 3.8+
- pip (Python package manager)

## ⚡ Quick Start

### 1. Clone and Setup
```bash
# Clone repository
git clone <your-repository-url>
cd movie_booking_system

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt