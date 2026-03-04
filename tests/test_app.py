import unittest
from models.user import User
from models.task import Task

class TestProjectTracker(unittest.TestCase):
    
    def test_user_initialization(self):
        user = User("Wachira", "wachira@example.com")
        self.assertEqual(user.name, "Wachira")
        self.assertEqual(user.email, "wachira@example.com")
        self.assertEqual(user.projects, [])

    def test_user_to_dict(self):
        user = User("Wachira", "wachira@example.com")
        data = user.to_dict()
        self.assertEqual(data["name"], "Wachira")
        self.assertEqual(data["email"], "wachira@example.com")
        self.assertEqual(data["projects"], [])

    def test_task_initialization(self):
        task = Task("Complete Python Lab")
        self.assertEqual(task.description, "Complete Python Lab")
        self.assertEqual(task.status, "Pending")

    def test_task_to_dict(self):
        task = Task("Fix bugs", "Completed")
        data = task.to_dict()
        self.assertEqual(data["description"], "Fix bugs")
        self.assertEqual(data["status"], "Completed")

if __name__ == '__main__':
    unittest.main()