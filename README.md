# Budget Planner — Financial Goal Tracker

![Budget Planner Banner](https://via.placeholder.com/1200x300/4ade80/ffffff?text=Budget+Planner+%E2%80%94+Financial+Goal+Tracker)

A comprehensive personal finance management tool built with Django that helps users set financial goals, track their savings progress, and visualize how long it will take to reach each goal.

## 📋 Table of Contents
- [Features](#features)
- [Screenshots](#screenshots)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Setup Instructions](#setup-instructions)
- [Usage Guide](#usage-guide)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)

## ✨ Features

- **Goal Management**: 
  - Create, edit, and archive financial goals
  - Set target amounts and optional target dates
  - Add descriptions to track purpose of goals
  - Support for multiple currencies (INR, USD, EUR)

- **Contribution Tracking**: 
  - Add and track savings contributions per goal
  - Edit or delete contributions as needed
  - View contribution history with dates and notes

- **Progress Visualization**: 
  - See live progress bars color-coded by completion percentage
  - Interactive monthly contribution charts with Chart.js
  - Visual dashboard of all goals with progress indicators

- **Forecast Calculator**: 
  - Predict months remaining based on current saving trends
  - Calculate required monthly savings to reach goal by target date
  - Track progress percentage towards each goal

- **Dashboard Summary**: 
  - Overview of all active goals with key metrics
  - Quick-access controls for common actions
  - Archive system for completed goals

- **Data Export**: 
  - Export goal contribution history as CSV
  - Maintain records of savings history

- **User Management**:
  - Secure authentication system
  - User profiles with personalized dashboards
  - Privacy protection (goals are only visible to their owners)

## 📸 Screenshots

### Dashboard
![Dashboard](https://via.placeholder.com/800x450/4ade80/ffffff?text=Dashboard+Screenshot)
*The main dashboard showing multiple savings goals with progress bars and forecasts.*

### Goal Detail
![Goal Detail](https://via.placeholder.com/800x450/4ade80/ffffff?text=Goal+Detail+Screenshot)
*Detailed view of a single goal with contribution chart and history.*

### Adding a Contribution
![Adding a Contribution](https://via.placeholder.com/800x450/4ade80/ffffff?text=Add+Contribution+Screenshot)
*Form for adding a new contribution to a savings goal.*

## 🛠️ Technology Stack

- **Backend**: Django 5.x
- **Frontend**: 
  - Django Templates for server-side rendering
  - Tailwind CSS via CDN for styling
  - Responsive design for mobile and desktop
- **Database**: 
  - PostgreSQL for production
  - SQLite for development
- **Visualization**: 
  - Chart.js for interactive graphs and charts
  - Lucide icons for consistent visual elements
- **Deployment Ready**: 
  - Configured for Render / Railway / Heroku
  - Includes production settings and requirements

## 📁 Project Structure

```
budget_tracker/
├── accounts/               # User authentication and profiles
├── budget_tracker/         # Main project settings
├── contributions/          # Contribution models and views
├── goals/                  # Goal management functionality
├── static/                 # Static assets
├── templates/              # HTML templates
│   ├── accounts/           # User-related templates
│   ├── contributions/      # Contribution-related templates
│   ├── goals/              # Goal-related templates
│   └── base.html           # Base template with common elements
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/budget-tracker.git
   cd budget-tracker
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # On macOS/Linux
   python -m venv venv
   source venv/bin/activate
   
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (admin):**
   ```bash
   python manage.py createsuperuser
   # Follow the prompts to create an admin account
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the application:**
   - Visit `http://127.0.0.1:8000/` in your web browser
   - Admin interface is available at `http://127.0.0.1:8000/admin/`

## 📝 Usage Guide

### Creating and Managing Goals

1. **Register and Log In:**
   - Create a new account or log in to an existing one
   - Your dashboard will initially be empty

2. **Create Your First Goal:**
   - Click the "Add Goal" button
   - Enter goal details:
     - Name (e.g., "New Laptop", "Emergency Fund")
     - Description (optional)
     - Target amount
     - Currency (INR/USD/EUR)
     - Target date (optional)
   - Submit the form to create your goal

3. **Track Your Progress:**
   - Add contributions regularly to track your savings
   - View your progress on the dashboard
   - Check detailed analytics on the goal detail page

4. **Manage Goals:**
   - Edit goals to adjust targets or details
   - Archive completed goals
   - View archived goals separately

### Contributions Management

1. **Adding Contributions:**
   - Navigate to a goal's detail page
   - Use the contribution form to add a new amount
   - Include dates and optional notes

2. **Viewing History:**
   - See your contribution history in the table
   - Export as CSV for your records

3. **Analyzing Progress:**
   - View the chart showing monthly contributions
   - Check forecasts based on your saving patterns

## 📊 API Documentation

The application primarily uses Django's view-based architecture, but certain AJAX endpoints are available:

### Goal Endpoints

- `GET /goals/` - List all active goals
- `GET /goals/<id>/` - View details of a specific goal
- `POST /goals/add/` - Create a new goal
- `POST /goals/<id>/edit/` - Update an existing goal
- `POST /goals/<id>/archive/` - Archive a goal

### Contribution Endpoints

- `POST /contributions/add/<goal_id>/` - Add a contribution to a goal
- `POST /contributions/edit/<contribution_id>/` - Edit a contribution
- `POST /contributions/delete/<contribution_id>/` - Delete a contribution

## 🔧 Testing

The application includes a test suite covering key functionality:

```bash
# Run all tests
python manage.py test

# Run tests for a specific app
python manage.py test goals
```

## 🌐 Deployment

### Production Setup

For production deployment, make the following changes:

1. **Update settings:**
   - Set `DEBUG = False` in settings
   - Configure a proper `SECRET_KEY`
   - Update `ALLOWED_HOSTS`

2. **Set up a production database:**
   ```python
   # Example PostgreSQL configuration
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'your_db_name',
           'USER': 'your_db_user',
           'PASSWORD': 'your_db_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

3. **Configure static files:**
   ```bash
   python manage.py collectstatic
   ```

### Deployment Platforms

The application is pre-configured for deployment to:

- **Render**: Connect your repository and use the provided `requirements.txt`
- **Railway**: Set up PostgreSQL and web service
- **Heroku**: Use the included dependencies and Procfile

## 🤝 Contributing

Contributions are welcome! Here's how you can contribute:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

Please make sure your code follows the project's style and includes tests.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Django community for the excellent framework
- Tailwind CSS for the responsive design system
- Chart.js for the powerful visualization tools
- Lucide for the beautiful open-source icons
- All contributors who help improve this project

---

Created with ❤️ by knk4748 - www.grad2geek.com

