# Importing needed Libraries
from flask import Blueprint, render_template, request;
import json;
from json import JSONEncoder;
from decimal import Decimal


# Importing out custom modules
from Database import db_connection
from Database.db_connection import get_db_connection
from . import indexRoute_bp;

# Using JSON Encoder to convert the decimal value into JSON format
class DecimalEncoder(JSONEncoder):
    def default(self, o):
        if isinstance(o, Decimal):
            return float(o);
        return super(DecimalEncoder, self).default(o);

#for the blueprint
indexRoute_bp = Blueprint('indexRoute_bp', __name__)

@indexRoute_bp.route('/')
def index():
    # getting the connection and cursor
    db_conn, db_cursor = get_db_connection()

    try:
        # Query to Fetch the count/population in each course

        populationQuery = '''
            SELECT student_population_code_ref, student_population_period_ref, student_population_year_ref, COUNT(*) AS Count
            FROM students
            GROUP BY student_population_code_ref, student_population_period_ref, student_population_year_ref
            ORDER BY student_population_code_ref;
        ''';
        db_cursor.execute(populationQuery);
        studentPopulationData = db_cursor.fetchall();

        # Query to Fetch the Percentage of Attendance in each course
        attendanceQuery = '''
            SELECT stu.student_population_code_ref, stu.student_population_period_ref, stu.student_population_year_ref,
            SUM(att.attendance_presence)*100 / COUNT(*) AS Percentage
            FROM students AS stu
            JOIN attendance AS att 
            ON stu.student_epita_email = att.attendance_student_ref
            GROUP BY stu.student_population_code_ref, stu.student_population_period_ref, stu.student_population_year_ref
            ORDER BY stu.student_population_code_ref;
        ''';
        db_cursor.execute(attendanceQuery);
        studentAttendanceData = db_cursor.fetchall();

        # Fetch data for donut chart of population
        donutChartQuery = '''
            SELECT student_population_code_ref, COUNT(*) AS Count
            FROM students
            GROUP BY student_population_code_ref;
        ''';
        db_cursor.execute(donutChartQuery);
        donutChartData = db_cursor.fetchall();

        # Format data as a list of dictionaries
        donut_chart_data = [{'label': row[0], 'value': row[1]} for row in donutChartData];
        # Convert the data to JSON format
        donut_chart_data_json = json.dumps(donut_chart_data);


        # Fetch data for Bar chart of Attendance
        barChartQuery = '''
            SELECT
            stu.student_population_code_ref,
            stu.student_population_year_ref,
            AVG((att.attendance_presence) * 100.0) AS Percentage
            FROM
            students AS stu
            JOIN
            attendance AS att ON stu.student_epita_email = att.attendance_student_ref
            GROUP BY
            stu.student_population_code_ref,
            stu.student_population_year_ref
            ORDER BY
            stu.student_population_code_ref, stu.student_population_year_ref;
        ''';
        db_cursor.execute(barChartQuery);
        barChartData = db_cursor.fetchall();

        

        # Format data as a list of dictionaries
        bar_chart_data = [{'label': f"{row[0]} - {row[1]}", 'value': row[2]} for row in barChartData];
        # Convert the data to JSON format using the custom encoder
        bar_chart_data_json = json.dumps(bar_chart_data, cls=DecimalEncoder);

        # Render the data into webpage
        return render_template('index.html', 
                            students = studentPopulationData, 
                            attendance = studentAttendanceData,
                            donut_chart_data_json=donut_chart_data_json,
                            bar_chart_data_json=bar_chart_data_json
                            );

    finally:
    # making sure to close the ocnnection
        db_cursor.close()
        db_conn.close()

