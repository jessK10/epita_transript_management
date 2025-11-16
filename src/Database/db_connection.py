import mysql.connector
from flask import g, Flask

# Set your MySQL database credentials
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',         # enter your DB password
    'database': 'db',       # enter your DB name
}

def get_db_connection():
    if 'db_conn' not in g:
        g.db_conn = mysql.connector.connect(**db_config)
        g.db_cursor = g.db_conn.cursor()
    return g.db_conn, g.db_cursor

def close_db_connection(e=None):
    db_conn = g.pop('db_conn', None)
    db_cursor = g.pop('db_cursor', None)
    if db_cursor is not None:
        db_cursor.close()
    if db_conn is not None:
        db_conn.close()

# Register close_db_conn function with Flask's teardown_appcontext

app = Flask(__name__)
app.teardown_appcontext(close_db_connection)
