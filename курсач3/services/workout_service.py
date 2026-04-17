from models.models import db, Workout, WorkoutSet, Exercise
from datetime import datetime

class WorkoutService:
    
    @staticmethod
    def get_all_exercises():
        return Exercise.query.all()
    
    @staticmethod
    def get_recent_workouts(limit=10):
        return Workout.query.order_by(Workout.date.desc()).limit(limit).all()
    
    @staticmethod
    def create_workout(data):
        workout = Workout(
            date=datetime.now().date(),
            notes=data.get('notes', '')
        )
        db.session.add(workout)
        db.session.flush()
        
        exercises = data.get('exercises', [])
        for ex_data in exercises:
            if ex_data.get('exercise_id'):
                workout_set = WorkoutSet(
                    workout_id=workout.id,
                    exercise_id=ex_data['exercise_id'],
                    reps=ex_data.get('reps'),
                    weight=ex_data.get('weight'),
                    notes=ex_data.get('notes', '')
                )
                db.session.add(workout_set)
        
        db.session.commit()
        return workout
    
    @staticmethod
    def get_progress_data():
        workouts = Workout.query.order_by(Workout.date).all()
        progress_data = {}
        
        for workout in workouts:
            for workout_set in workout.sets:
                if workout_set.exercise:
                    name = workout_set.exercise.name
                    if name not in progress_data:
                        progress_data[name] = {
                            'dates': [],
                            'values': []
                        }
                    
                    date_str = workout.date.strftime('%Y-%m-%d')
                    progress_data[name]['dates'].append(date_str)
                    
                    if workout_set.weight:
                        progress_data[name]['values'].append(workout_set.weight)
                    elif workout_set.reps:
                        progress_data[name]['values'].append(workout_set.reps)
        
        return progress_data
    
    @staticmethod
    def get_stats():
        workouts = Workout.query.all()
        total_workouts = len(workouts)
        
        total_reps = 0
        max_weight = 0
        max_weight_ex = ''
        
        for workout in workouts:
            for workout_set in workout.sets:
                if workout_set.reps:
                    total_reps += workout_set.reps
                if workout_set.weight and workout_set.weight > max_weight:
                    max_weight = workout_set.weight
                    if workout_set.exercise:
                        max_weight_ex = workout_set.exercise.name
        
        return {
            'total_workouts': total_workouts,
            'total_reps': total_reps,
            'max_weight': max_weight,
            'max_weight_ex': max_weight_ex
        }
    
    @staticmethod
    def init_exercises():
        if Exercise.query.count() == 0:
            exercises = [
                Exercise(name='Подтягивания', muscle_group='Спина', unit='reps'),
                Exercise(name='Отжимания', muscle_group='Грудь', unit='reps'),
                Exercise(name='Жим лежа', muscle_group='Грудь', unit='kg'),
                Exercise(name='Приседания', muscle_group='Ноги', unit='reps'),
                Exercise(name='Становая тяга', muscle_group='Спина', unit='kg'),
                Exercise(name='Тяга верхнего блока', muscle_group='Спина', unit='kg'),
                Exercise(name='Жим платформы ногами', muscle_group='Ноги', unit='kg'),
            ]
            db.session.add_all(exercises)
            db.session.commit()