from flask import Flask, render_template, request, flash, redirect, send_from_directory, session
import mysql.connector
from datetime import datetime
import os

app = Flask(__name__, static_folder='static')

# Get secret key from environment variable or use a placeholder for development
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-here')

# MySQL Database Configuration
# Get database credentials from environment variables
MYSQL_HOST = os.environ.get('MYSQL_HOST', 'boi0pgurjvnohaskeimp-mysql.services.clever-cloud.com')
MYSQL_USER = os.environ.get('MYSQL_USER', 'uecut3bauoldwhig')
MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD', '')
MYSQL_DATABASE = os.environ.get('MYSQL_DATABASE', 'boi0pgurjvnohaskeimp')
MYSQL_PORT = int(os.environ.get('MYSQL_PORT', '3306'))

# Function to get database connection
def get_db_connection():
    """Create and return a MySQL database connection."""
    connection = mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DATABASE,
        port=MYSQL_PORT
    )
    return connection

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)

@app.route('/')
def home():
    return redirect('/registration')

@app.route('/registration', methods=['GET', 'POST'])
def registration():
    if request.method == 'POST':
        # Get form data
        name = request.form['name']
        email = request.form['email']
        mobile = request.form['mobile']
        event = request.form['event']
        password = request.form['password']
        
        # Insert into database
        try:
            connection = get_db_connection()
            cursor = connection.cursor()
            
            query = """
                INSERT INTO registrations (name, email, mobile, event, password, created_at)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            values = (name, email, mobile, event, password, datetime.utcnow())
            
            cursor.execute(query, values)
            connection.commit()
            
            # Get the inserted ID
            user_id = cursor.lastrowid
            
            cursor.close()
            connection.close()
            
            # Store user info in session
            session['user_id'] = user_id
            session['user_name'] = name
            
            # Redirect to dashboard after successful registration
            return redirect('/dashboard')
            
        except mysql.connector.Error as err:
            flash(f"Database error: {err}")
            return render_template('registration.html')
    
    return render_template('registration.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect('/registration')
    
    # Fetch user data from database
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        query = "SELECT id, name, email, mobile, event, created_at FROM registrations WHERE id = %s"
        cursor.execute(query, (session['user_id'],))
        user = cursor.fetchone()
        
        cursor.close()
        connection.close()
        
        if not user:
            return redirect('/registration')
        
        return render_template('dashboard.html', user=user)
        
    except mysql.connector.Error as err:
        flash(f"Database error: {err}")
        return redirect('/registration')

if __name__ == '__main__':
    app.run(debug=True)
