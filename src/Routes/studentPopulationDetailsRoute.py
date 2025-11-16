# Importing needed Libraries
from flask import Blueprint, flash, redirect, render_template, request, url_for;
import json;
from json import JSONEncoder;
from decimal import Decimal


# Importing out custom modules
from Database import db_connection;
from . import studentPopulationDetailsRoute_bp;
# Importing needed Libraries
from Database.db_connection import get_db_connection
 

# fetching the blueprint
studentPopulationDetailsRoute_bp = Blueprint('studentPopulationDetailsRoute_bp', __name__)


# Function for generating a Dynamic Query based on the Parameters that are being passed
def generate_query(program, season, year):
    return f"""
         SELECT 
            c.contact_first_name AS Student_FirstName,
            c.contact_last_name AS Student_LastName,
            s.student_epita_email AS Student_Email,
            s.student_population_code_ref AS Program_Enrolled,
            s.student_population_period_ref AS Program_Season,
            s.student_population_year_ref AS Enrollment_Year,
            SUM(CASE WHEN g.grade_score >= 10 THEN 1 ELSE 0 END) AS No_of_Courses_Passed
        FROM 
            students s
        JOIN 
            contacts c 
            ON s.student_contact_ref = c.contact_email
        LEFT JOIN 
            grades g 
            ON s.student_epita_email = g.grade_student_epita_email_ref
        WHERE 
            s.student_population_year_ref = %s
            AND s.student_population_code_ref = %s
            AND s.student_population_period_ref = %s
        GROUP BY 
            s.student_population_code_ref, s.student_population_period_ref, s.student_population_year_ref, s.student_epita_email, c.contact_first_name, c.contact_last_name
    """


# Route for removing students
@studentPopulationDetailsRoute_bp.route("/remove_student", methods=['POST'])
def remove_student():
    if request.method == 'POST':
        student_email = request.form['student_email']
        program = request.form.get('program')
        season = request.form.get('season')
        year = request.form.get('year')

        db_conn, db_cursor = get_db_connection()
        try:
            # Remove from students table
            delete_student_query = "DELETE FROM students WHERE student_epita_email = %s"
            db_cursor.execute(delete_student_query, (student_email,))

            # Remove from contacts table
            delete_contact_query = "DELETE FROM contacts WHERE contact_email = %s"
            db_cursor.execute(delete_contact_query, (student_email,))

            # Commit the changes
            db_conn.commit()

            # Flash success message and redirect to population details
            flash('Student removed successfully', 'success')
            
        except Exception as e:
            db_conn.rollback()  # Rollback the transaction in case of error
            flash(f'Error removing student: {str(e)}', 'error')
            
        finally:
            db_cursor.close()
            db_conn.close()

        return redirect(url_for('studentPopulationDetailsRoute_bp.viewStudentPopulationDetails',
                                    program=program, season=season, year=year))


# Route for viewing student population details
@studentPopulationDetailsRoute_bp.route("/populationDetails")
def viewStudentPopulationDetails():
    # Fetch query parameters
    programParam = request.args.get('program')
    seasonParam = request.args.get('season')
    yearParam = request.args.get('year')

    # Validate the parameters
    if not programParam or not seasonParam or not yearParam:
        flash('Missing one or more query parameters', 'error')
        return redirect(url_for('home'))

    # Create the SQL query
    populationDetailsQuery = generate_query(programParam, seasonParam, yearParam)

    # Initialize the data list
    studentPopulationData = []

    # Connect to the database
    db_conn, db_cursor = get_db_connection()

    try:
        # Execute the query
        db_cursor.execute(populationDetailsQuery, (yearParam, programParam, seasonParam))

        # Fetch the data and format it
        rows = db_cursor.fetchall()
        for row in rows:
            student = {
                'Student_FirstName': row[0],
                'Student_LastName': row[1],
                'Student_Email': row[2],
                'Program_Enrolled': row[3],
                'Program_Season': row[4],
                'Enrollment_Year': row[5],
                'No_of_Courses_Passed': row[6]
            }
            studentPopulationData.append(student)

    except Exception as e:
        flash(f'Error fetching student data: {str(e)}', 'error')

    finally:
        # Close the database connection
        db_cursor.close()
        db_conn.close()

    # Render the template with the fetched data
    return render_template(
        "populationDetails.html",
        studentPopulationData=studentPopulationData,
        enrolledProgram=programParam,
        enrolledSeason=seasonParam,
        enrolledYear=yearParam
    )




# Route for adding a student
@studentPopulationDetailsRoute_bp.route('/add_student', methods=['POST'])
def addStudentRoute():
    # Get form data
    first_name = request.form.get('first_name')
    last_name = request.form.get('last_name')
    email = request.form.get('email')
    program = request.form.get('program')
    season = request.form.get('season')
    year = request.form.get('year')

    # Check if data is provided
    if not all([first_name, last_name, email, program, season, year]):
        flash("All fields are required", "error")
        return redirect(url_for('studentPopulationDetailsRoute_bp.show_add_student_form'))

    db_conn, db_cursor = get_db_connection()

    try:
        # Insert into contacts table if not exists
        db_cursor.execute("""
            INSERT INTO contacts (contact_email, contact_first_name, contact_last_name)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE
            contact_first_name = VALUES(contact_first_name),
            contact_last_name = VALUES(contact_last_name)
        """, (email, first_name, last_name))

        # Insert into students table
        db_cursor.execute("""
            INSERT INTO students (student_epita_email, student_contact_ref, student_enrollment_status, student_population_period_ref, student_population_year_ref, student_population_code_ref)
            VALUES (%s, %s, 'active', %s, %s, %s)
            ON DUPLICATE KEY UPDATE
            student_enrollment_status = 'active',
            student_population_period_ref = VALUES(student_population_period_ref),
            student_population_year_ref = VALUES(student_population_year_ref),
            student_population_code_ref = VALUES(student_population_code_ref)
        """, (email, email, season, year, program))

        db_conn.commit()
        flash('Student added successfully', 'success')
    except Exception as e:
        db_conn.rollback()
        flash(f'Error adding student: {str(e)}', 'error')
    finally:
        db_cursor.close()
        db_conn.close()

    return redirect(url_for('studentPopulationDetailsRoute_bp.viewStudentPopulationDetails',
                            program=program, season=season, year=year))

    

# Route for displaying the add student form
@studentPopulationDetailsRoute_bp.route('/add_student_form', methods=['GET'])
def show_add_student_form():
    return render_template('add_Student.html')
