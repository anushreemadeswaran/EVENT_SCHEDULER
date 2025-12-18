# Event Scheduling & Resource Allocation System
A Flask-based web application that allows organizations to create events, manage
shared resources, allocate resources without conflicts, and generate utilisation reports.

## Features
- Event creation with start and end time
- Resource management (rooms, instructors, equipment)
- Conflict-free resource allocation
- Resource utilisation reporting

## Tech Stack
- Python
- Flask
- SQLite
- SQLAlchemy
- HTML, Bootstrap

## How to Run
1. Install dependencies:
   pip install flask flask-sqlalchemy
2. Run the app:
   python app.py
3. Open browser:
   http://127.0.0.1:5000/

## Conflict Logic
Resources are prevented from being double-booked by checking overlapping time intervals
before allocation.

## Screenshots
- Events list page
- Resources list page
- Resource allocation page
- Report page
- SQLite database tables
