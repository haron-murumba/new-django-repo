📦 Django Project

A simple Django project to get back up to speed with Django fundamentals.

🚀 Getting Started
1. Clone the repository
git clone https://github.com/haron-murumba/your-django-repo.git
cd your-django-repo

2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

3. Install dependencies
pip install -r requirements.txt

4. Apply migrations
python manage.py migrate

5. Run the development server
python manage.py runserver


Open http://127.0.0.1:8000
 in your browser.

🛠️ Useful Commands

Create superuser:

python manage.py createsuperuser


Collect static files (prod):

python manage.py collectstatic


Run tests:

python manage.py test

📁 Project Structure (basic)
your-django-repo/
│
├── your_app/           # Your Django app(s)
├── project_name/       # Project settings
├── manage.py
├── requirements.txt
└── README.md

🧰 Tech Stack

Python 3.x

Django x.x

SQLite (default DB)

📌 Notes

This project is meant as a refresher — feel free to expand it with more apps, templates, APIs, or Docker support as needed.
