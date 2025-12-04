# Electrical Machines Q&A Chatbot

A Django-powered web application that allows users to ask questions about Electrical Machines using Google's Gemini AI as the backend Large Language Model.

## Features

- 🎯 Electrical Engineering focused Q&A
- 🤖 Google Gemini API integration for intelligent responses
- 🔐 User authentication (login/registration)
- 💾 MySQL database for storing user data and chat history
- 🎨 Responsive web interface
- 📱 Mobile-friendly design

## Project Structure

```
intern_full_stack_development/
├── electrical_qna_project/    # Django project configuration
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py           # Project settings
│   ├── urls.py               # Main URL routing
│   └── wsgi.py
│
├── core/                      # Main application
│   ├── __init__.py
│   ├── admin.py              # Django admin configuration
│   ├── apps.py
│   ├── forms.py              # User forms
│   ├── models.py             # Database models
│   ├── urls.py               # App URL routing
│   ├── utils.py              # Gemini chatbot wrapper
│   ├── views.py              # Application views
│   ├── migrations/           # Database migrations
│   ├── templates/            # HTML templates
│   │   └── core/
│   │       ├── base.html
│   │       ├── index.html
│   │       ├── chat.html
│   │       ├── login.html
│   │       └── register.html
│   └── static/               # Static files
│       └── core/
│           ├── css/
│           │   └── styles.css
│           └── js/
│               └── main.js
│
├── .env.example              # Environment variables template
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Prerequisites

- Python 3.8 or higher
- MySQL Server
- Google Gemini API key
- Virtual environment (recommended)

## Installation & Setup

### 1. Clone and Setup Virtual Environment

```bash
# Clone the repository (if applicable)
# Navigate to project directory

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Configuration

```bash
# Copy the environment variables template
cp .env.example .env

# Edit .env file with your configuration
# You can use any text editor:
# nano .env
# or
# notepad .env
```

Fill in your configuration in the `.env` file:

```env
# Gemini API Configuration
GEMINI_API_KEY=your_gemini_api_key_here

# Database Configuration
DB_NAME=electrical_qna
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306

# Django Security (generate new keys for production)
SECRET_KEY=your_django_secret_key_here
DEBUG=True
```

**Note:** You can generate a Django secret key using:

```python
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 3. Database Setup

```sql
-- Login to MySQL
mysql -u root -p

-- Create database
CREATE DATABASE electrical_qna CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Create user (optional)
CREATE USER 'electrical_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON electrical_qna.* TO 'electrical_user'@'localhost';
FLUSH PRIVILEGES;

-- Exit MySQL
EXIT;
```

### 4. Apply Database Migrations

```bash
# Create database migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### 5. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin user for accessing the Django admin panel.

### 6. Run Development Server

```bash
python manage.py runserver
```

The application will be available at: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

Admin panel: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Getting a Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the API key and add it to your `.env` file

## Usage

1. **Registration/Login**: Create an account or login if you already have one
2. **Ask Questions**: Navigate to the chat interface and ask questions about:
   - Transformers
   - Induction Motors
   - Synchronous Machines
   - DC Machines
   - Electrical Machine Theory
3. **Get Answers**: The AI will provide detailed, context-aware responses

## Example Questions

- "Explain the working principle of a three-phase induction motor"
- "What are the different types of transformer cooling methods?"
- "How does a synchronous generator maintain constant frequency?"
- "Compare DC motor and AC motor applications"

## Configuration Files

### `settings.py` Key Configurations

The project is configured with:

- MySQL database backend
- Environment variable support
- Static and media file handling
- User authentication system
- Security settings for development/production

### `.env.example` Structure

```
GEMINI_API_KEY=           # Your Google Gemini API key
DB_NAME=electrical_qna    # Database name
DB_USER=root              # Database username
DB_PASSWORD=              # Database password
DB_HOST=localhost         # Database host
DB_PORT=3306              # Database port
SECRET_KEY=               # Django secret key
DEBUG=True                # Debug mode
```

## Development

### Running Tests

```bash
python manage.py test
```

### Creating Migrations

```bash
python manage.py makemigrations core
python manage.py migrate
```

### Collecting Static Files (for production)

```bash
python manage.py collectstatic
```

## Dependencies

Key packages included in `requirements.txt`:

- Django (Web framework)
- mysqlclient (MySQL database adapter)
- python-dotenv (Environment variable management)
- google-generativeai (Gemini API client)
- Other Django dependencies

## Troubleshooting

### Common Issues

1. **MySQL Connection Error**:

   - Ensure MySQL server is running
   - Verify database credentials in `.env`
   - Check if user has proper permissions

2. **Gemini API Error**:

   - Verify API key is correct and active
   - Check internet connection
   - Ensure API key has proper permissions

3. **Migration Errors**:
   ```bash
   python manage.py makemigrations --empty core
   python manage.py migrate --fake
   ```

### Logs

Check Django logs in the console where you ran `runserver`. For production, check server error logs.

## Production Deployment

For production deployment, consider:

1. Set `DEBUG=False` in `.env`
2. Generate a new secret key
3. Configure proper database backups
4. Set up HTTPS/SSL
5. Use a production WSGI server (Gunicorn, uWSGI)
6. Configure a web server (Nginx, Apache)
7. Set up static file serving
8. Implement proper logging
9. Configure CORS if needed

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes. Use in compliance with Google's Gemini API terms of service.

## Acknowledgments

- Google Gemini AI for providing the LLM backend
- Django community for the excellent web framework
- Electrical engineering educators and resources

## Contact

For questions or support, please refer to the project documentation or contact the development team.

---

**Note**: This application is for educational purposes. Always verify critical electrical engineering information with certified professionals and official resources.

```

This README file provides comprehensive documentation for your project, including setup instructions, usage guidelines, and troubleshooting tips. You can copy and paste this directly into your `README.md` file.
```
