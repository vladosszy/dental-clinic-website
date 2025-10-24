# Dental Clinic Website 

A simple full-stack web application for a private dental clinic with online appointment booking, built as a diploma project.

##  Tech stack
- Backend: Python, Flask
- Database: SQLite
- Frontend: HTML, CSS, JavaScript
- WSGI server for deployment: gunicorn

##  Features
- Online appointment booking form (stores requests in local DB)
- Services and special offers pages
- News & articles section
- Reviews / testimonials section
- Contact form (sends email / stores requests) — (specify if email configured)

## How to Run
1. Clone the repository
git clone https://github.com/vladosszy
cd dental-clinic-website

2. Create and activate a virtual environment
Windows:
python -m venv venv
venv\Scripts\activate

macOS / Linux:
python3 -m venv venv
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Run the application locally
python app.py

5. Open in browser
http://127.0.0.1:5000

6. (Optional) Run on Render or another platform
Make sure you have a render.yaml file configured.
Deploy the project following the platform instructions.

##  Project structure
app.py
templates/
static/
requirements.txt
render.yaml
README.md
screenshots/

##  Screenshots

###  Main Page
![Main Page](./screenshots/main-page.jpg)

###  Services List
![Services List](./screenshots/services-list.jpg)

###  About Clinic
![About Clinic](./screenshots/about-clinic.jpg)

###  Special Offers
![Special Offers](./screenshots/special-offers.jpg)

###  Review
![Review](./screenshots/review.jpg)

###  News section
![News section](./screenshots/news-section.jpg)

###  Booking Form
![Booking Form](./screenshots/booking-form.jpg)

**Author:** Vlad Strochuk
