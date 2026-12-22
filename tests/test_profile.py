"""MCP discovery should not have to create a LibreOffice profile."""
import unittest
from pathlib import Path
from unittest.mock import patch


class ProfileTests(unittest.TestCase):
    def test_profile_is_lazy_and_uri_encoded(self):
        with patch("tempfile.gettempdir", side_effect=PermissionError):
            from src import libremcp
        folder = Path.cwd() / "folder with spaces #1"
        with patch("tempfile.gettempdir", return_value=str(folder)):
            args = libremcp._lo_base_args()
        expected = (folder / "libremcp_lo_profile").as_uri()
        self.assertIn("-env:UserInstallation=" + expected, args)
