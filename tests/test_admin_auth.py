import unittest

from fastapi import HTTPException
from fastapi.security import HTTPBasicCredentials

from src.app import authenticate_teacher


class AdminAuthenticationTests(unittest.TestCase):
    def test_valid_teacher_credentials_are_accepted(self):
        credentials = HTTPBasicCredentials(username="admin", password="admin")

        self.assertEqual(authenticate_teacher(credentials), "admin")

    def test_invalid_teacher_credentials_are_rejected(self):
        credentials = HTTPBasicCredentials(username="admin", password="wrong")

        with self.assertRaises(HTTPException) as context:
            authenticate_teacher(credentials)

        self.assertEqual(context.exception.status_code, 401)


if __name__ == "__main__":
    unittest.main()
