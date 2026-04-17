from flask import render_template, request, redirect, url_for
from services.workout_service import WorkoutService

def setup_routes(app):
    
    @app.route('/')
    def index():
        exercises = WorkoutService.get_all_exercises()
        workouts = WorkoutService.get_recent_workouts()
        return render_template('index.html', exercises=exercises, workouts=workouts)
    
    @app.route('/add', methods=['POST'])
    def add_workout():
        exercises_data = []
        exercise_ids = request.form.getlist('exercise_id[]')
        reps_list = request.form.getlist('reps[]')
        weights_list = request.form.getlist('weight[]')
        notes_list = request.form.getlist('exercise_notes[]')
        
        for i in range(len(exercise_ids)):
            if exercise_ids[i]:
                exercises_data.append({
                    'exercise_id': int(exercise_ids[i]),
                    'reps': int(reps_list[i]) if reps_list[i] else None,
                    'weight': float(weights_list[i]) if weights_list[i] else None,
                    'notes': notes_list[i] if i < len(notes_list) else ''
                })
        
        data = {
            'exercises': exercises_data,
            'notes': request.form.get('workout_notes', '')
        }
        
        WorkoutService.create_workout(data)
        return redirect(url_for('index'))
    
    @app.route('/stats')
    def stats():
        progress_data = WorkoutService.get_progress_data()
        stats = WorkoutService.get_stats()
        
        return render_template('stats.html',
                             exercises_data=progress_data,
                             total_workouts=stats['total_workouts'],
                             total_reps=stats['total_reps'],
                             max_weight=stats['max_weight'],
                             max_weight_ex=stats['max_weight_ex'])