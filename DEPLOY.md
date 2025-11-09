# Quick Deployment Guide for Render with MySQL (Clever Cloud)

## Files Ready for Render Deployment:
✅ requirements.txt - Python dependencies (MySQL included)
✅ Procfile - Tells Render how to run the app
✅ runtime.txt - Specifies Python version
✅ app.py - Flask app configured for MySQL
✅ .env.example - Environment variables template
✅ README.md - Full documentation

## Prerequisites:
- MySQL database on Clever Cloud (Already configured!)
- GitHub account
- Render account

## Deployment Steps:

### 1. Your MySQL Database (Clever Cloud) ✓
Your database is already set up with these credentials:
- **Host**: `boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com`
- **Database**: `boi0pgurjvnohaskeimp`
- **User**: `uecut3bauoldwhig`
- **Port**: `3306`
- **Password**: (You need to provide this)

### 2. Push Code to GitHub
```bash
git init
git add .
git commit -m "Initial commit - Event Registration App with MySQL"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

### 3. Deploy Web Service on Render
1. Go to https://dashboard.render.com/
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure the service:
   - **Name**: `event-registration-app` (or your choice)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

### 4. Add Environment Variables
In Render Web Service settings, add these environment variables:

| Variable | Value |
|----------|-------|
| `SECRET_KEY` | Generate using: `python -c "import secrets; print(secrets.token_hex(32))"` |
| `MYSQL_HOST` | `boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com` |
| `MYSQL_USER` | `uecut3bauoldwhig` |
| `MYSQL_PASSWORD` | Your Clever Cloud MySQL password |
| `MYSQL_DATABASE` | `boi0pgurjvnohaskeimp` |
| `MYSQL_PORT` | `3306` |

**Important**: Replace the values with your actual credentials!

### 5. Deploy!
- Click "Create Web Service"
- Render will automatically build and deploy your app
- Wait for deployment to complete (2-3 minutes)
- Access your app at the provided URL: `https://your-app-name.onrender.com`

## Generate Secret Key:
Run this command locally to generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```
Copy the output and use it as your `SECRET_KEY` environment variable.

## Testing Locally First:
1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` with your actual MySQL password:
```
SECRET_KEY=your-generated-secret-key
MYSQL_PASSWORD=your-actual-password
```

3. Install dependencies and run:
```bash
pip install -r requirements.txt
python app.py
```

4. Visit: `http://localhost:5000`

## Troubleshooting:
- **Connection Error**: Verify MySQL password and credentials
- **Module Not Found**: Ensure all dependencies are in requirements.txt
- **Database Table Missing**: The app automatically creates tables on first run
- **502 Bad Gateway**: Check Render logs for errors

## Your app is now ready for Render with MySQL! 🚀
