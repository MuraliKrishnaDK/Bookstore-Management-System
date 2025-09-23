# Django Bookstore Management System

A comprehensive Django-based bookstore management system with user authentication, book catalog management, and admin interface.

## 🚀 Features

### Authentication System
- ✅ User Registration with form validation
- ✅ User Login/Logout functionality
- ✅ Protected views and routes
- ✅ Session management
- ✅ Dynamic navigation based on authentication state

### Book Management
- ✅ Book catalog with multiple categories
- ✅ Book categories: Fiction, Romance, Horror, Thriller, History, Biography, Science Fiction, Mystery, Non-Fiction
- ✅ Featured books and top sellers
- ✅ Book search functionality
- ✅ Admin interface for book management
- ✅ Media file support for book covers

### User Interface
- ✅ Responsive design with Bootstrap
- ✅ Modern and clean UI
- ✅ User profile management
- ✅ Password change functionality
- ✅ Category-based book browsing

## 🛠️ Technology Stack

- **Backend**: Django 5.2.6
- **Database**: SQLite (development)
- **Frontend**: HTML, CSS, JavaScript, Bootstrap 5
- **Authentication**: Django's built-in authentication system
- **Media Handling**: Django's file upload system

## 📋 Prerequisites

- Python 3.7+
- Django 5.2.6
- pip (Python package installer)

## 🚀 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/MuraliKrishnaDK/Django-Bookstore-Management-System.git
   cd Django-Bookstore-Management-System
   ```

2. **Install Django**
   ```bash
   pip install django
   ```

3. **Run migrations**
   ```bash
   python manage.py migrate
   ```

4. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
bookstore/
├── app/                    # Main Django application
│   ├── migrations/         # Database migrations
│   ├── static/app/        # Static files (CSS, JS, images)
│   ├── templates/app/     # HTML templates
│   ├── admin.py           # Admin configuration
│   ├── forms.py           # Django forms
│   ├── models.py          # Database models
│   ├── urls.py            # URL routing
│   └── views.py           # View functions
├── bookstore/             # Django project settings
│   ├── settings.py        # Project configuration
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── media/                 # User uploaded files
├── manage.py              # Django management script
└── README.md              # This file
```

## 🔐 Authentication Flow

1. **New Users**: Visit signup page → Fill registration form → Account created → Redirected to success page
2. **Existing Users**: Visit signin page → Enter credentials → Login successful → Access protected pages
3. **Protected Pages**: Profile, Change Password (require authentication)
4. **Logout**: Click logout → Session cleared → Redirected to home page

## 📚 Available URLs

- `/` - Home page with featured books
- `/signup` - User registration
- `/signin` - User login
- `/logout` - User logout
- `/profile` - User profile (protected)
- `/changePwd` - Change password (protected)
- `/category/<category>/` - Browse books by category
- `/search` - Search books
- `/admin/` - Django admin interface

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern Styling**: Clean and professional appearance
- **User Feedback**: Success/error messages for all actions
- **Navigation**: Dynamic menu based on authentication state
- **Book Display**: Attractive book cards with covers and details

## 🔧 Configuration

The project uses Django's default settings with the following customizations:

- **Database**: SQLite for development
- **Media Files**: Configured for book cover uploads
- **Static Files**: Bootstrap and custom CSS/JS
- **Authentication**: Django's built-in user system
- **Security**: CSRF protection enabled

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**Murali Krishna**
- GitHub: [@MuraliKrishnaDK](https://github.com/MuraliKrishnaDK)

## 🙏 Acknowledgments

- Django framework for the robust backend
- Bootstrap for the responsive UI components
- Font Awesome for the icons
- All contributors and testers

---

**Note**: This is a development version. For production deployment, additional security measures and configuration changes are recommended.
