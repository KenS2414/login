import unittest
from app import create_app
from config import TestConfig
from app.models import db, User


class AuthFlowTest(unittest.TestCase):
    def setUp(self):
        class Cfg(TestConfig):
            SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
        self.app = create_app(Cfg)
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()
        self.client = self.app.test_client()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_register_and_login(self):
        # register
        resp = self.client.post("/auth/register", data={
            "email": "new@user.com",
            "password": "secret123",
            "confirm": "secret123"
        }, follow_redirects=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b"Registro exitoso", resp.data)

        # login
        resp = self.client.post("/auth/login", data={
            "email": "new@user.com",
            "password": "secret123",
        }, follow_redirects=True)
        self.assertEqual(resp.status_code, 200)
        # access protected
        resp = self.client.get("/dashboard")
        self.assertEqual(resp.status_code, 200)


if __name__ == "__main__":
    unittest.main()
