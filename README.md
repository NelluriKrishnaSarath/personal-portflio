# 🚀 Personal Portfolio Website | Krishna Sarath Nelluri

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-green?logo=django&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?logo=whatsapp&logoColor=white)

## 📖 Project Overview

A responsive, dynamic personal portfolio website developed using Python, Django, HTML5, CSS3, and JavaScript. The application showcases professional experience, educational qualifications, technical skills, internships, and projects in Artificial Intelligence, Machine Learning, and Web Development.

The website provides a centralized platform for recruiters, developers, and potential collaborators to explore professional achievements and connect through an integrated WhatsApp contact feature.

The application follows Django's Model-View-Template (MVT) architecture and incorporates responsive web design, server-side form validation, dynamic content rendering, and configurable contact settings.

---

## 📑 Table of Contents

- [Project Objectives](#project-objectives)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Website Sections](#website-sections)
- [Featured Projects](#featured-projects)
- [System Architecture](#system-architecture)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [WhatsApp Integration](#whatsapp-integration)
- [Database Design](#database-design)
- [URL Routing](#url-routing)
- [Testing](#testing)
- [Security Features](#security-features)
- [Future Enhancements](#future-enhancements)
- [Author](#author)

---

## Project Objectives

- Develop a professional and responsive personal portfolio website.
- Showcase technical skills and academic qualifications.
- Present real-world AI, ML, and web development projects.
- Demonstrate practical knowledge of Python and Django.
- Provide a simple communication channel through WhatsApp.
- Implement server-side form validation.
- Maintain a clean and organized project structure.
- Support desktop, tablet, and mobile devices.
- Strengthen professional visibility and career opportunities.

---

## Key Features

### 🏠 1. Home Section

- Professional introduction and profile image.
- Developer name and specialization.
- Career availability indicator.
- Interactive navigation menu.
- Quick navigation to projects and professional background.
- Responsive hero section.

### 👨‍💻 2. About Section

- Personal introduction.
- Educational qualifications.
- Artificial Intelligence and Machine Learning specialization.
- Internship experience.
- Professional background and achievements.

### 💻 3. Projects Section

- Dynamic project rendering using Django templates.
- Interactive project cards.
- Expandable project descriptions.
- Technology stack information.
- Custom SVG illustrations.
- Project categorization.

### 🛠️ 4. Skills Section

Technical skills are organized into multiple categories.

- Programming Languages
- Web Development
- Artificial Intelligence
- Machine Learning
- Deep Learning
- Database Management
- Development Tools

### 📱 5. Responsive Design

- Mobile-friendly user interface.
- CSS media queries.
- Responsive project cards.
- Collapsible navigation menu.
- Flexible layouts.
- Support for reduced-motion preferences.

### 💬 6. WhatsApp Contact Integration

- Direct WhatsApp communication.
- Server-side form validation.
- Automatically formatted messages.
- URL encoding for special characters.
- Support for multilingual messages.
- Configurable destination number.
- Contact availability handling.

### 🔐 7. Security Features

- Django CSRF protection.
- Server-side input validation.
- Locally generated Django secret key.
- Environment-based WhatsApp configuration.
- Restricted tracking of sensitive local files through `.gitignore`.
- Server-controlled WhatsApp destination.

### ⚙️ 8. Django Administration

- Built-in Django administration interface.
- Registered Message model.
- Search and record management functionality.
- Database migration support.

---

## Technology Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Backend Framework | Django 5.2 |
| Frontend | HTML5, CSS3, JavaScript |
| Database | SQLite3 |
| Template Engine | Django Template Language |
| Architecture | Model-View-Template (MVT) |
| Communication | WhatsApp Click-to-Chat |
| Graphics | SVG |
| Version Control | Git |
| Repository Hosting | GitHub |
| Development Environment | Visual Studio Code |
| Testing | Django TestCase |
| Package Management | pip |

---

## Website Sections

| Section | Description |
|---------|-------------|
| Home | Professional introduction and profile image |
| Projects | Technical projects and implementation details |
| About | Educational background and internships |
| Skills | Programming languages and technical expertise |
| Contact | WhatsApp-based communication |
| Footer | Copyright and navigation |

---

## Featured Projects

### 🎨 1. Neural Style Transfer

**Domain:** Artificial Intelligence and Computer Vision

**Technologies:** Python, TensorFlow, Flask, VGG19

Neural Style Transfer is a deep learning project that transforms ordinary photographs into artistic images by combining the content of one image with the artistic style of another.

#### Features

- Image uploading and preprocessing.
- Artistic image transformation.
- Feature extraction using VGG19.
- Content and style loss calculation.
- Gradient descent optimization.
- Interactive image preview.

---

### 🏃 2. Speed Runner

**Domain:** Machine Learning

**Technologies:** Python, Pandas, Scikit-learn

Speed Runner is a machine learning project designed to classify running speed using motion-related data and supervised learning techniques.

#### Features

- Motion data processing.
- Feature engineering.
- Running speed classification.
- Machine learning prediction.
- User-friendly result presentation.

#### Classification Categories

- Slow
- Normal
- Fast

---

### 🌐 3. Responsive Blog Website

**Domain:** Web Development

**Technologies:** HTML5, CSS3, JavaScript

A responsive blogging platform designed to provide an interactive reading experience across different screen sizes.

#### Features

- Responsive website layout.
- Interactive sidebar.
- Category-based filtering.
- Search functionality.
- Comment section.
- Mobile-friendly interface.

#### Blog Categories

- Food
- Technology
- News

> These projects are showcased through portfolio descriptions. Their individual application source code and machine learning models are maintained separately from this portfolio application.

---

## System Architecture

The application follows Django's Model-View-Template architecture.

```mermaid
flowchart TD
    A[User Browser] --> B[Django URL Dispatcher]
    B --> C[Views]
    C --> D[Form Validation]
    C --> E[Django Templates]
    E --> F[HTML CSS JavaScript]
    F --> A
    D --> G{Valid Contact Form?}
    G -->|Yes| H[WhatsApp Redirect]
    G -->|No| E
    H --> I[Review and Send Message]
    B --> J[Django Admin]
    J --> K[SQLite Database]
```

### Model

The model layer defines the database structure and manages database operations using Django ORM.

### View

The view layer processes HTTP requests, handles contact form validation, prepares project information, and generates WhatsApp redirect URLs.

### Template

The template layer renders dynamic HTML content using Django Template Language and displays the portfolio interface.

---

## Project Structure

```text
personal/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── home/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   │
│   ├── management/
│   │   ├── __init__.py
│   │   └── commands/
│   │       └── __init__.py
│   │
│   ├── static/
│   │   ├── image.png
│   │   └── style.css
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
│
├── .gitignore
├── manage.py
├── requirements.txt
├── setup_whatsapp.py
└── README.md
```

### File Descriptions

| File | Purpose |
|------|---------|
| `manage.py` | Executes Django management commands |
| `settings.py` | Contains application configuration |
| `urls.py` | Defines application URL patterns |
| `views.py` | Handles requests and business logic |
| `models.py` | Defines database models |
| `admin.py` | Configures Django administration |
| `tests.py` | Contains automated test cases |
| `index.html` | Main portfolio template |
| `style.css` | Website styling and responsive design |
| `image.png` | Professional profile image |
| `requirements.txt` | Python package dependencies |
| `setup_whatsapp.py` | Configures WhatsApp contact number |
| `.gitignore` | Excludes sensitive and unnecessary files |

---

## Installation and Setup

### Prerequisites

The following software is recommended.

- Python 3.12
- pip
- Git
- Visual Studio Code
- Modern web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/NelluriKrishnaSarath/personal-portflio.git
```

### Step 2: Navigate to the Project Directory

```bash
cd personal-portflio
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

#### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

#### Windows Command Prompt

```cmd
.venv\Scripts\activate.bat
```

#### Linux / macOS

```bash
source .venv/bin/activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 7: Configure WhatsApp

```bash
python setup_whatsapp.py
```

Enter a valid WhatsApp number including the country code and confirm the configuration.

This step is optional. The portfolio remains accessible without a configured WhatsApp number.

### Step 8: Run the Development Server

```bash
python manage.py runserver
```

### Step 9: Open the Application

Open the following URL in a web browser.

```text
http://127.0.0.1:8000/
```

---

## WhatsApp Integration

The portfolio uses WhatsApp Click-to-Chat functionality to establish communication between visitors and the portfolio owner.

### Contact Form Fields

| Field | Data Type | Maximum Length | Required |
|-------|-----------|----------------|----------|
| Name | CharField | 80 | Yes |
| Message | CharField | 1000 | Yes |

### Working Process

1. A visitor enters a name and message.
2. The contact form submits a POST request.
3. Django validates the submitted information.
4. The application retrieves the configured WhatsApp number.
5. The message is formatted and URL-encoded.
6. The visitor is redirected to WhatsApp.
7. The visitor reviews the message and manually selects Send.

### Example Message

```text
Hi Krishna, this is Ravi. I found your portfolio.

I would like to discuss a Python Developer opportunity.
```

### Configuration Using Environment Variables

#### Windows PowerShell

```powershell
$env:WHATSAPP_NUMBER="91XXXXXXXXXX"
```

#### Linux / macOS

```bash
export WHATSAPP_NUMBER="91XXXXXXXXXX"
```

Replace the placeholder with a valid international phone number containing digits only.

Restart the Django development server after configuration.

> The destination number becomes visible in the WhatsApp redirect URL. Use a number suitable for public professional communication.

The contact form does not automatically send messages, store submitted messages in the database, or send emails.

---

## Database Design

The application uses SQLite and Django ORM for database management.

### Message Model

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| id | BigAutoField | Unique record identifier |
| name | CharField | Sender name |
| email | EmailField | Sender email address |
| message | TextField | Message content |
| received | DateTimeField | Automatically recorded timestamp |

### Model Implementation

```python
from django.db import models


class Message(models.Model):
    name = models.CharField(max_length=80)
    email = models.EmailField()
    message = models.TextField(max_length=2000)
    received = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} | {self.email}"
```

The Message model is registered in Django Admin and available for database management. The current WhatsApp contact workflow operates independently of this model.

---

## URL Routing

| URL | Method | Description |
|-----|--------|-------------|
| `/` | GET | Displays the portfolio |
| `/` | POST | Validates the contact form |
| `/admin/` | GET/POST | Django administration |
| `/#projects` | Navigation | Projects section |
| `/#about` | Navigation | About section |
| `/#skills` | Navigation | Skills section |
| `/#contact` | Navigation | Contact section |

---

## Django Admin Panel

Create an administrator account using the following command.

```bash
python manage.py createsuperuser
```

Start the development server.

```bash
python manage.py runserver
```

Access the administration panel.

```text
http://127.0.0.1:8000/admin/
```

### Admin Features

- Administrator authentication.
- User and group management.
- Message record management.
- Search functionality.
- Date-based record ordering.

---

## Testing

The application includes automated test cases using Django's built-in testing framework.

### Run All Tests

```bash
python manage.py test
```

### Run Application Tests

```bash
python manage.py test home
```

### Test Cases

| Test ID | Test Scenario | Expected Result | Status |
|---------|---------------|-----------------|--------|
| TC01 | Load portfolio homepage | WhatsApp contact button is displayed | Passed |
| TC02 | Submit valid contact information | Correct WhatsApp redirect with encoded message | Passed |
| TC03 | Submit an empty message | Form validation error is displayed | Passed |
| TC04 | Missing WhatsApp configuration | Contact unavailable message is displayed | Passed |

### Test Results

```text
Found 4 test(s).
System check identified no issues (0 silenced).

Ran 4 tests

OK
```

- Total Test Cases: 4
- Passed: 4
- Failed: 0
- Test Pass Rate: 100%

---

## Security Features

The application incorporates the following security practices.

- Cross-Site Request Forgery (CSRF) protection.
- Django form validation.
- Automatic HTML escaping through Django templates.
- URL encoding for WhatsApp messages.
- Server-controlled contact destination.
- Locally generated secret key.
- Separation of sensitive configuration files.
- Virtual environment isolation.

### Git Ignore Configuration

```gitignore
.local-key
db.sqlite3
.venv/
__pycache__/
.email.json
.whatsapp
```

These files are excluded from version control to protect local configuration and prevent unnecessary files from being uploaded.

---

## Responsive Design

The website is designed to support different screen sizes.

| Device | Design Support |
|--------|----------------|
| Desktop | Full-width responsive layout |
| Laptop | Flexible content layout |
| Tablet | Adaptive sections |
| Mobile | Collapsible navigation and stacked content |

CSS media queries are used to adjust the website layout for smaller screens.

---

## Deployment Considerations

The current configuration is intended for local development.

Before deploying the application to a production environment, the following changes are recommended.

- Set `DEBUG = False`.
- Configure `ALLOWED_HOSTS`.
- Configure a secure production secret key.
- Configure production static file handling.
- Enable HTTPS.
- Configure secure cookies.
- Configure the WhatsApp environment variable.
- Use a production-ready WSGI or ASGI server.
- Run Django deployment checks.

```bash
python manage.py check --deploy
```

---

## Future Enhancements

- [ ] Dark mode and light mode.
- [ ] Resume download functionality.
- [ ] Dynamic project management through Django Admin.
- [ ] Certificate gallery.
- [ ] Email contact integration.
- [ ] GitHub API integration.
- [ ] Live project demonstration links.
- [ ] AI-powered portfolio chatbot.
- [ ] Visitor analytics dashboard.
- [ ] Blog management system.
- [ ] PostgreSQL database integration.
- [ ] REST API integration.
- [ ] Search engine optimization.
- [ ] Cloud deployment.
- [ ] Multilingual support.
- [ ] Automated CI/CD pipeline.

---

## Learning Outcomes

The development of this project demonstrates practical knowledge of:

- Python programming.
- Django web development.
- Model-View-Template architecture.
- Django Template Language.
- Frontend and backend integration.
- Responsive web design.
- Database management using Django ORM.
- HTTP GET and POST request handling.
- Form validation.
- WhatsApp Click-to-Chat integration.
- Environment variable management.
- Automated testing.
- Git and GitHub version control.

---

## Author

### Krishna Sarath Nelluri

**Python Developer | AI & ML Enthusiast | Web Developer**

Computer Science and Engineering graduate specializing in Artificial Intelligence and Machine Learning, with practical experience in Python, Django, Machine Learning, Deep Learning, and responsive web development.

### 🎓 Education

- **Degree:** Bachelor of Technology (B.Tech)
- **Branch:** Computer Science and Engineering
- **Specialization:** Artificial Intelligence and Machine Learning
- **Institution:** Kakinada Institute of Engineering and Technology
- **Graduation Year:** 2025
- **Location:** Andhra Pradesh, India

### 💼 Internship Experience

- IIIT Hyderabad – Machine Learning Internship
- Google AI-ML Virtual Internship – EduSkills
- Bharat Intern – Web Development Internship

### 🧑‍💻 Technical Skills

| Category | Skills |
|----------|--------|
| Programming | Python, Java, C, JavaScript |
| Frontend | HTML5, CSS3, JavaScript, Bootstrap |
| Backend | Django, Flask |
| Machine Learning | Scikit-learn, Pandas |
| Deep Learning | TensorFlow, Keras, PyTorch |
| Databases | MySQL, MongoDB, SQLite |
| Tools | Git, GitHub, VS Code |

---

## 🔗 Connect With Me

[![GitHub](https://img.shields.io/badge/GitHub-NelluriKrishnaSarath-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/NelluriKrishnaSarath)

- **GitHub:** [NelluriKrishnaSarath](https://github.com/NelluriKrishnaSarath)
- **Project Repository:** [Personal Portfolio](https://github.com/NelluriKrishnaSarath/personal-portflio)

---

## 🤝 Contributing

Suggestions, improvements, and bug reports are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Implement the required changes.
4. Commit the changes.
5. Push the branch.
6. Submit a pull request.

---

## ⭐ Support

If this project is helpful, consider giving the repository a star on GitHub.

Feedback and suggestions are always appreciated.

---

<div align="center">

### Developed by Krishna Sarath Nelluri

**Python | Django | Artificial Intelligence | Machine Learning**

© 2026 Krishna Sarath Nelluri. All Rights Reserved.

</div>
