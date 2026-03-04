class Person:
    def __init__(self, name, email):
        self._name = name
        self.email = email

    @property
    def name(self):
        return self._name

class User(Person):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "projects": self.projects
        }

    def __str__(self):
        return f"User: {self.name} ({self.email})"