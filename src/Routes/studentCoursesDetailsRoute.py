# Importing needed Libraries
from flask import Blueprint, render_template, request, flash, redirect, url_for;
from json import JSONEncoder;
from decimal import Decimal
import json;
from Database import db_connection;
from Database.db_connection import get_db_connection
from . import studentCoursesDetailsRoute_bp;



# fetching the blueprint
studentCoursesDetailsRoute_bp = Blueprint('studentCoursesDetailsRoute_bp', __name__)


# Route for adding a course
@studentCoursesDetailsRoute_bp.route('/addCourse', methods=['GET', 'POST'])
def add_course():
    student_email = request.args.get('email')

    if request.method == 'POST':
        course_name = request.form.get('course_name')
        course_code = request.form.get('course_code')
        course_description = request.form.get('course_description')
        exam_type = request.form.get('exam_type') or 'Not Graded'
        exam_score = request.form.get('exam_score') or 0
        
        db_conn, cursor = get_db_connection()
        try:
            # Insert the course if it doesn't exist
            insert_course_query = """
            INSERT INTO Courses (course_code, course_name, course_description)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE
            course_name = VALUES(course_name),
            course_description = VALUES(course_description)
            """
            cursor.execute(insert_course_query, (course_code, course_name, course_description))

            # Associate the course with the student and add grade information
            associate_course_query = """
            INSERT INTO Grades (grade_student_epita_email_ref, grade_course_code_ref, grade_exam_type_ref, grade_score)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
            grade_exam_type_ref = VALUES(grade_exam_type_ref),
            grade_score = VALUES(grade_score)
            """
            cursor.execute(associate_course_query, (student_email, course_code, exam_type, exam_score))

            db_conn.commit()
            flash('Course added successfully', 'success')
        except Exception as e:
            db_conn.rollback()
            flash(f'Error adding course: {str(e)}', 'error')
        finally:
            cursor.close()
            db_conn.close()
        
        return redirect(url_for('studentCoursesDetailsRoute_bp.viewStudentCoursesDetails', email=student_email))
    
    return render_template('addCourse.html', studentEmail=student_email)

def generate_query(email):
    return """
        SELECT DISTINCT
            c.course_code AS Course_Code,
            c.course_name AS Course_Name,
            c.course_description AS Course_Description,
            g.grade_exam_type_ref AS Exam_Type,
            g.grade_score AS Exam_Score
        FROM
            Courses AS c
        LEFT JOIN
            Grades AS g ON c.course_code = g.grade_course_code_ref
            AND g.grade_student_epita_email_ref = %s
        WHERE
            g.grade_student_epita_email_ref = %s
        ORDER BY c.course_code
    """

@studentCoursesDetailsRoute_bp.route("/coursesDetails")
def viewStudentCoursesDetails():
    emailParam = request.args.get('email')
    print(f"Email parameter received: {emailParam}")

    if not emailParam:
        return "Email parameter is missing", 400

    db_conn, cursor = None, None

    try:
        db_conn, cursor = get_db_connection()
        coursesDetailsQuery = generate_query(emailParam)
        cursor.execute(coursesDetailsQuery, (emailParam, emailParam))
        studentCoursesData = cursor.fetchall()
        
        if not studentCoursesData:
            flash("No course details found for this student.", "info")
        
        print(f"Data fetched: {studentCoursesData}")

        return render_template("coursesDetails.html",
                               studentCoursesData=studentCoursesData,
                               studentEmail=emailParam)
    except Exception as e:
        flash(f"An error occurred while fetching data: {str(e)}", "error")
        return redirect(url_for('home'))
    finally:
        if cursor:
            cursor.close()
        if db_conn:
            db_conn.close()