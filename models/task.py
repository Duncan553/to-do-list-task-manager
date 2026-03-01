class Task:
    """Represents a single task within a project."""
    def __init__(self, description, status="Pending"):
        self.description = description
        self.status = status

    def to_dict(self):
        """Prepares task data for storage."""
        return {
            "description": self.description,
            "status": self.status
        }