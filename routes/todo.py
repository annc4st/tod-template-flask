from flask import Blueprint, redirect, render_template, request, url_for
from models import db
from models.Todo import Todo

todo_bp = Blueprint('todo', __name__, url_prefix='/todos')


@todo_bp.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        print("METHOD:", request.method)
        todo_content = request.form.get('content') #id='content'
        if not todo_content:
            return "Missing content", 400
        
        new_task = Todo(content=todo_content)

        try : 
            db.session.add(new_task)
            db.session.commit()
            
        except Exception as e:
            db.session.rollback()
            print(f"Error occurred while adding task: {e}")
            return "An error occurred while adding the task.", 500
        return redirect(url_for('todo.index'))

    if request.method == 'GET':
        print("METHOD:", request.method)
        tasks = Todo.query.order_by(Todo.date_created.asc()).all()
        tasks_dto = [t.to_dto() for t in tasks]
        return render_template('index.html', tasks=tasks_dto)
    

@todo_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    task_to_delete = Todo.query.get_or_404(id)

    try:
        db.session.delete(task_to_delete)
        db.session.commit()
        return redirect(url_for('todo.index'))
    except Exception as e:
        db.session.rollback()
        print(f"Error occurred while deleting task: {e}")
        return "An error occurred while deleting the task.", 500
    
    
@todo_bp.route('/update/<int:id>', methods=['POST', 'GET'])
def update(id):
    task_to_update = Todo.query.get_or_404(id)
    if request.method == 'POST':
        
        print("METHOD:", request.method)
        new_content = request.form.get('content')

        if new_content and new_content.strip():
             task_to_update.content = new_content.strip()
        
        # checkbox handling
        task_to_update.completed = 1 if request.form.get('completed') == '1' else 0

        try:
            db.session.commit()
            return redirect(url_for('todo.index'))
        except Exception as e:
            db.session.rollback()
            print(f"Error occurred while updating task: {e}")
            return "An error occurred while updating the task.", 500

    return render_template('update.html', task=task_to_update)