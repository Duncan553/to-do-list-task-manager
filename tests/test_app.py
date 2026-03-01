import unittest
from models.user import User

class TestProjectTracker(unittest.TestCase):
    """Unit tests for the User model."""
    
    def test_user_initialization(self):
        """Test that user attributes are set correctly."""
        user = User("Wachira", "wachira@example.com")
        self.assertEqual(user.name, "Wachira")
        self.assertEqual(user.email, "wachira@example.com")
        self.assertEqual(user.projects, [])

if __name__ == '__main__':
    unittest.main()