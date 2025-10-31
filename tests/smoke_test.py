import unittest
from app import create_app
from config import TestConfig


class SmokeTest(unittest.TestCase):
    def setUp(self):
        self.app = create_app(TestConfig)
        self.client = self.app.test_client()

    def test_index(self):
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)

    def test_login_page(self):
        resp = self.client.get("/auth/login")
        self.assertEqual(resp.status_code, 200)


if __name__ == "__main__":
    unittest.main()
