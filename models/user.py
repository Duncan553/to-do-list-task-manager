class Person:
    """Base class demonstrating Inheritance and Encapsulation."""
    def __init__(self, name, email):
        self._name = name  # Protected attribute
        self.email = email

    @property
    def name(self):
        return self._name

class User(Person):
    """User class with a one-to-many relationship with Projects."""
    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []

    def to_dict(self):
        """Converts object to dictionary for JSON storage."""
        return {
            "name": self.name,
            "email": self.email,
            "projects": self.projects
        }

    def __str__(self):
        return f"User: {self.name} ({self.email})"