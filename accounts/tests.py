from django.test import TestCase
from .serializers import RegisterSerializer

class RegisterSerializerTests(TestCase):
    def setUp(self):
        self.data = {
            'username': 'sample_reader',
            'email': 'reader@example.org',
            'first_name': 'Sam',
            'last_name': 'Lee',
            'password': ' Test-phrase-82! ',
            'confirm_password': ' Test-phrase-82! ',
        }

    def test_registration(self):
        serializer = RegisterSerializer(data=self.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        user.refresh_from_db()
        self.assertTrue(user.check_password(self.data['password']))
        self.assertEqual(set(serializer.data), {'username', 'email', 'first_name', 'last_name'})

        duplicate = RegisterSerializer(data=self.data)
        self.assertFalse(duplicate.is_valid())
        self.assertEqual(set(duplicate.errors), {'username', 'email'})

    def test_required_fields(self):
        for field in self.data:
            for value in (None, ''):
                with self.subTest(field=field, value=value):
                    data = self.data.copy()
                    if value is None:
                        del data[field]
                    else:
                        data[field] = value
                    serializer = RegisterSerializer(data=data)
                    self.assertFalse(serializer.is_valid())
                    self.assertIn(field, serializer.errors)

    def test_password_validation(self):
        for password, confirmation, field in [
            ('short', 'short', 'password'),
            ('sample_reader', 'sample_reader', 'password'),
            (' Test-phrase-82! ', 'Test-phrase-82!', 'confirm_password'),
        ]:
            with self.subTest(field=field):
                serializer = RegisterSerializer(data={
                    **self.data, 'password': password, 'confirm_password': confirmation,
                })
                self.assertFalse(serializer.is_valid())
                self.assertIn(field, serializer.errors)
