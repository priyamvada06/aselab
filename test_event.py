import unittest
from event import register

class TestEvent(unittest.TestCase):

    def test_register(self):
        self.assertEqual(
            register("John"),
            "Registration successful: John"
        )

if __name__ == "__main__":
    unittest.main()