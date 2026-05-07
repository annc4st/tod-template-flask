from . import db
from datetime import datetime as dt, timezone

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    date_created = db.Column(db.DateTime(timezone=True), default=lambda: dt.now(timezone.utc))
    completed = db.Column(db.Integer, default=0)

    def __repr__(self):
        return '<Task %r>' % self.id
    
    def to_dto(self):
        return {
            'id': self.id,
            'content': self.content,
            'date_created': self.date_created.strftime('%d-%m-%Y %H:%M'),
            'completed': bool(self.completed)
        }
    