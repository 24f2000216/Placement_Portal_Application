# Placement Portal Web Application
This project is a web-based application built to manage the placement process of an institute. It allows students to apply for jobs, companies to post drives, and admins to manage the entire system.

## Project Overview
The application is built using a Flask backend and a Vue.js frontend. It uses Flask-Security for managing user roles and Celery with Redis for handling background tasks.

Requirements
To run this project, you need:

Python 3.x

Node.js and npm

Redis server

How to Run the Project
Step 1: Backend
Open your terminal and go to the backend folder.

Create a virtual environment:
python -m venv venv

Activate the virtual environment:

Windows: venv\Scripts\activate

Mac/Linux: source venv/bin/activate

Install the required libraries:
pip install -r requirements.txt

Start the Flask server:
python app.py

Step 2: Celery and Redis
Make sure your Redis server is running.

Open a new terminal and run the Celery worker:
celery -A app.celery worker --loglevel=info

Step 3: Frontend
Open a new terminal and go to the frontend folder.

Install the dependencies:
npm install

Start the Vue application:
npm run serve

Folders
backend: Contains the Flask API, database models, and blueprints.

frontend: Contains the Vue components and frontend logic.

api_definition.yaml: The file containing the API details.