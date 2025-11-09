# Event Registration App (ASS8)

A Flask web application for event registration with MySQL database (Clever Cloud), deployable on Render.

## Features
- User registration form
- MySQL database integration with Clever Cloud
- Dashboard showing registration details
- Session management
- Ready for Render deployment

## Local Development

### Prerequisites
- Python 3.12+
- MySQL database (or use Clever Cloud)

### Setup
1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and fill in your database credentials:
```bash
cp .env.example .env
```

3. Edit `.env` with your actual database password and secret key

4. Run the application:
```bash
python app.py
```

The app will be available at `http://localhost:5000`

## Deploy to Render

### Prerequisites
You need a MySQL database. This app is configured to use Clever Cloud MySQL.

### Step 1: Set Up MySQL Database on Clever Cloud (Already Done)
Your database is already set up:
- Host: `boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com`
- Database: `boi0pgurjvnohaskeimp`
- User: `uecut3bauoldwhig`
- Port: `3306`

### Step 2: Deploy the Web Service on Render
1. Push your code to GitHub
2. Go to [Render Dashboard](https://dashboard.render.com/)
3. Click "New +" and select "Web Service"
4. Connect your GitHub repository
5. Fill in the details:
   - **Name**: event-registration-app
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   
6. **Add Environment Variables** (Click "Add Environment Variable"):
   - `SECRET_KEY`: Generate a random secret key (use command below)
   - `MYSQL_HOST`: `boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com`
   - `MYSQL_USER`: `uecut3bauoldwhig`
   - `MYSQL_PASSWORD`: Your Clever Cloud MySQL password
   - `MYSQL_DATABASE`: `boi0pgurjvnohaskeimp`
   - `MYSQL_PORT`: `3306`

7. Click "Create Web Service"

### Generate Secret Key
Run this command to generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### Step 3: Access Your App
Once deployed, Render will provide a URL like `https://your-app-name.onrender.com`

## Environment Variables (Required for Deployment)

Add these in Render Dashboard under "Environment":

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Flask secret key for sessions | `abc123...` (64 char hex) |
| `MYSQL_HOST` | MySQL host from Clever Cloud | `boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com` |
| `MYSQL_USER` | MySQL username | `uecut3bauoldwhig` |
| `MYSQL_PASSWORD` | MySQL password | Your password |
| `MYSQL_DATABASE` | Database name | `boi0pgurjvnohaskeimp` |
| `MYSQL_PORT` | MySQL port | `3306` |

## Database Schema
The application will automatically create the following table:
```sql
CREATE TABLE registrations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    mobile VARCHAR(20) NOT NULL,
    event VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Tech Stack
- Flask (Python web framework)
- Flask-SQLAlchemy (ORM)
- MySQL + PyMySQL (Database)
- Clever Cloud (MySQL hosting)
- Gunicorn (WSGI server)
- HTML/CSS (Frontend)
