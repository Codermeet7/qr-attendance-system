"""
Flask extensions package.

This file initializes all Flask extensions used by the application.
Initializing extensions here (separate from the application factory)
avoids circular import issues and follows the Application Factory pattern.

Extensions initialized:
- SQLAlchemy: Database ORM
- Flask-Migrate: Database migration management
- Flask-Bcrypt: Password hashing
- Flask-Login: User session management
- Flask-WTF CSRFProtect: Cross-Site Request Forgery protection
"""

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

# SQLAlchemy database instance
db = SQLAlchemy()

# Flask-Migrate instance for handling database migrations
migrate = Migrate()

# Flask-Bcrypt instance for password hashing
bcrypt = Bcrypt()

# Flask-Login instance for user session management
login_manager = LoginManager()

# Flask-WTF CSRFProtect instance for CSRF protection
csrf = CSRFProtect()