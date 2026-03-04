class Task:
    def __init__(self, title, project, status="Pending"):
        self._title = title
        self.project = project
        self.status = status

    @property
    def title(self):
        return self._title

    def to_dict(self):
        return {
            "title": self.title,
            "project": self.project,
            "status": self.status
        }