# 🦄 Django Project

A web application built with [Django](https://www.djangoproject.com/) — the high-level Python web framework for perfectionists with deadlines.

---

## 📋 Table of Contents

- [Requirements](#requirements)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Running the App](#running-the-app)
- [Database Setup](#database-setup)
- [Running Tests](#running-tests)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)

---

## ✅ Requirements

- Python 3.10+
- pip
- virtualenv or venv
- (Optional) PostgreSQL / MySQL for production

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/florenbolhano-stack/bolhano_repository.git
cd your-django-project
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# On macOS/Linux
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Copy the example env file and fill in your values:

```bash
cp .env.example .env
```

Update `.env` with your settings:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

---

## 📁 Project Structure

```
bolhano_project/
├── manage.py
├── requirements.txt
├── .env.example
├── config/                  # Project-level settings
│   ├── settings/
│   │   
│   │   
│   │  
│   ├── urls.py
│   
├── floren_app/              # Django apps
│   ├── _pycache_/
│   ├── static/              # Static files
│   └── ...
├── projects/                
├── media/                   # User-uploaded files
└── templates/               # HTML templates
```

---

## ⚙️ Configuration

Settings are split by environment:

| File | Purpose |
|------|---------|
| `config/settings/base.py` | Shared settings |
| `config/settings/development.py` | Local dev overrides |
| `config/settings/production.py` | Production settings |

To select an environment, set the `DJANGO_SETTINGS_MODULE` environment variable:

```bash
export DJANGO_SETTINGS_MODULE=config.settings.development
```

---

## ▶️ Running the App

### Apply migrations

```bash
python manage.py migrate
```

### Create a superuser

```bash
python manage.py createsuperuser
```

### Start the development server

```bash
python manage.py runserver
```

The app will be available at **http://127.0.0.1:8000/**
The admin panel is at **http://127.0.0.1:8000/admin/**

---

## 🗄️ Database Setup

By default, the project uses **SQLite** (suitable for development).

For **PostgreSQL** in production:

1. Install the adapter:
   ```bash
   pip install psycopg2-binary
   ```

2. Update `DATABASE_URL` in `.env`:
   ```env
   DATABASE_URL=postgresql://user:password@localhost:5432/yourdbname
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

---

## 🧪 Running Tests

```bash
python manage.py test
```

With coverage:

```bash
pip install coverage
coverage run manage.py test
coverage report
```

---

## 🚢 Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Collect static files

```bash
python manage.py collectstatic --noinput
```

### Environment checklist

- Set `DEBUG=False`
- Set a strong `SECRET_KEY`
- Configure `ALLOWED_HOSTS`
- Use a production database (PostgreSQL recommended)
- Serve static/media files via a CDN or Nginx

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m 'Add my feature'`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

Please follow [PEP 8](https://peps.python.org/pep-0008/) style guidelines and include tests for new features.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

> Built with ❤️ using [Django](https://www.florenrosebolhano.pythonanywhere.com/)
