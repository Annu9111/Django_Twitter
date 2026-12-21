# ✨ Tweetbar – Django Twitter

A simple and interactive social media web application built using **Python and Django**. Tweetbar allows users to create, share, explore, edit and delete tweets through a modern and attractive interface.

## 🚀 Features

- **User Registration:** New users can create an account.
- **User Login & Logout:** Secure authentication.
- **Create Tweets:** Share thoughts, ideas and messages.
- **Explore Tweets:** View tweets shared by users.
- **Edit Tweets:** Update your own tweets.
- **Delete Tweets:** Remove your own tweets.
- **Image Upload:** Attach images to tweets.
- **Responsive UI:** Modern interface built with Bootstrap.
- **Rich Text Editing:** Django TinyMCE integration.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling and animations |
| Bootstrap 5 | Responsive design |
| SQLite | Database |
| Pillow | Image processing |
| Django TinyMCE | Rich text editing |
| JavaScript | Interactive elements |

## 📁 Project Structure

```text
Django_Twitter/
│
├── .venv/
│
├── Screenshots/
│
├── Twitter/
│   ├── media/
│   ├── static/
│   ├── templates/
│   │   └── registration/
│   │
│   ├── tweet/
│   │   ├── migrations/
│   │   ├── templates/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── urls.py
│   │   └── admin.py
│   │
│   ├── Twitter/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   └── manage.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Django_Twitter
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and configure your Django secret key and other required environment settings.

Never upload your actual secret key to GitHub.

### 6. Apply database migrations

```bash
cd Twitter
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

### 8. Open the application

Visit:

```text
http://127.0.0.1:8000/
```

## 📸 Screenshots

Project screenshots are available in the `Screenshots/` directory.

Add your home page, tweet listing, registration and tweet creation screenshots here.

## 🎯 Project Goal

The main goal of Tweetbar is to understand and implement Django fundamentals, including:

- Django Models and ORM
- Views and URL Routing
- Django Templates
- Forms and Form Validation
- User Authentication
- CRUD Operations
- Static and Media File Handling

## 👩‍💻 Author

**Annu**

Built with ❤️ using Python and Django.

---

⭐ If you like this project, consider giving it a star!
