class Task:
    def __init__(self, title, category, priority, due_date):
        self.title = title
        self.done = False
        self.category = category
        self.priority = priority
        self.due_date = due_date
    
    def mark_done(self):
        self.done = True
    
    def mark_undone(self):
        self.done = False

    def to_dict(self):
        task = {
            "title": self.title,
            "category": self.category,
            "priority": self.priority,
            "status": self.done,
            "due_date": self.due_date
        }
        return task
    
    def from_dict(data):
        task = Task(data['title'], data['category'], data['priority'], data['due_date'])
        task.done = data['status']
        return task

