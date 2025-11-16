from flask import Flask, render_template, request, redirect, url_for, session, flash, make_response
from Routes.indexRoute import indexRoute_bp
from Routes.studentPopulationDetailsRoute import studentPopulationDetailsRoute_bp
from Routes.studentCoursesDetailsRoute import studentCoursesDetailsRoute_bp
from Database.db_connection import close_db_connection

# Initialize Flask app and set secret key
app = Flask(__name__)
app.secret_key = 'your_secret_key'  

# Register the teardown function
@app.teardown_appcontext
def teardown_db(exception):
    close_db_connection(exception)


# Register the blueprint
print("Registering blueprint...")
app.register_blueprint(indexRoute_bp)
app.register_blueprint(studentPopulationDetailsRoute_bp)
app.register_blueprint(studentCoursesDetailsRoute_bp, url_prefix='/courses')


# Sample users for demonstration purposes
users = {
    "admin": "password123",
    "user": "userpass"
}

# snippet to ensure that flask recognizes the routes
for rule in app.url_map.iter_rules():
    print(rule.endpoint, rule)

# Home route that checks if the user is logged in
@app.route('/')
def home():
    if 'username' in session:
        return render_template('index.html')
    else:
        print ('You are not logged in')
        return redirect(url_for('login'))

# Login route that handles login logic
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('home'))
        else:
            flash('Invalid Credentials, please try again.')
            return render_template('login.html', error='Invalid Credentials')
    
    return render_template('login.html')




# Logout route to clear the session and redirect to login
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# for clearing cache
@app.after_request
def add_header(response):
    response.cache_control.no_store = True
    response.cache_control.max_age = 0
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response


# for the feature of adding the student on the existing page by the button
@app.after_request
def add_header(response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


if __name__ == '__main__':
    app.run(debug=True)


