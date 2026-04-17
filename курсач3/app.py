from flask import Flask
from models.models import db
from controllers.workout_controller import setup_routes
from services.workout_service import WorkoutService

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///workout_diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()
    WorkoutService.init_exercises()

setup_routes(app)

if __name__ == '__main__':
    app.run(debug=True)