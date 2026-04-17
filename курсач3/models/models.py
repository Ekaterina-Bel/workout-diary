from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Exercise(db.Model):
    __tablename__ = 'exercises'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    muscle_group = db.Column(db.String(50))
    unit = db.Column(db.String(20), default='reps')

class WorkoutSet(db.Model):
    __tablename__ = 'workout_sets'
    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    reps = db.Column(db.Integer)
    weight = db.Column(db.Float)
    notes = db.Column(db.Text)
    
    exercise = db.relationship('Exercise', backref='workout_sets')

class Workout(db.Model):
    __tablename__ = 'workouts'
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=datetime.now().date)
    notes = db.Column(db.Text)
    
    sets = db.relationship('WorkoutSet', backref='workout', cascade='all, delete-orphan')