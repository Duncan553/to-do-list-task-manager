class Project:
    def __init__(self, title, user):
        self._title = title
        self.user = user
        self.tasks = []

    @property
    def title(self):
        return self._title

    def to_dict(self):
        return {
            "title": self.title,
            "user": self.user,
            "tasks": self.tasks
        }