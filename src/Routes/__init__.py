# Importing needed libraries
from flask import Blueprint;

# Initialize the blueprints for (Routes)
indexRoute_bp = Blueprint('indexRoute', __name__);
studentPopulationDetailsRoute_bp = Blueprint('studentPopulationDetailsRoute', __name__);
studentCoursesDetailsRoute_bp = Blueprint('studentCoursesDetailsRoute', __name__);

# Import route files
from . import indexRoute, studentPopulationDetailsRoute, studentCoursesDetailsRoute;
