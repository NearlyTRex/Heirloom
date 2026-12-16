import tempfile
import unittest
from pathlib import Path
from unittest import mock

from heirloom.password_functions import password_functions


class EncryptPasswordTest(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp_dir.cleanup)
        key_file = Path(self.tmp_dir.name) / 'encryption.key'
        patches = [
            mock.patch.object(password_functions, 'keyring', None),
            mock.patch.object(password_functions, 'FALLBACK_KEY_FILE', key_file),
        ]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)
        self.key_file = key_file

    def test_first_encryption_creates_the_key(self):
        token = password_functions.encrypt_password('hunter2')

        self.assertTrue(self.key_file.is_file())
        self.assertEqual(password_functions.decrypt_password(token.decode('utf-8')), b'hunter2')

    def test_an_existing_key_is_kept(self):
        password_functions.set_encryption_key()
        key = self.key_file.read_text()

        password_functions.encrypt_password('hunter2')

        self.assertEqual(self.key_file.read_text(), key)


if __name__ == '__main__':
    unittest.main()
