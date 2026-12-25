
import unittest
import hashlib
from unittest.mock import patch, Mock
import requests

from breach_check import check_breach


class TestBreachCheck(unittest.TestCase):

    def test_breach_found(self):
        password = "sample123"

        sha1_hash = hashlib.sha1(
            password.encode("utf-8")
        ).hexdigest().upper()

        suffix = sha1_hash[5:]

        mock_response = Mock()
        mock_response.text = f"{suffix}:15\n"
        mock_response.raise_for_status.return_value = None

        with patch("breach_check.requests.get",
                   return_value=mock_response):
            result = check_breach(password)

        self.assertEqual(result, 15)

    def test_no_breach_found(self):
        mock_response = Mock()
        mock_response.text = "ABCDEF123456:2\n"
        mock_response.raise_for_status.return_value = None

        with patch("breach_check.requests.get",
                   return_value=mock_response):
            result = check_breach("sample123")

        self.assertEqual(result, 0)

    def test_timeout(self):
        with patch(
            "breach_check.requests.get",
            side_effect=requests.exceptions.Timeout
        ):
            result = check_breach("sample123")

        self.assertIsNone(result)

    def test_connection_error(self):
        with patch(
            "breach_check.requests.get",
            side_effect=requests.exceptions.ConnectionError
        ):
            result = check_breach("sample123")

        self.assertIsNone(result)

    def test_only_five_hash_characters_sent(self):
        password = "sample123"

        mock_response = Mock()
        mock_response.text = ""
        mock_response.raise_for_status.return_value = None

        with patch(
            "breach_check.requests.get",
            return_value=mock_response
        ) as mock_get:

            check_breach(password)

            called_url = mock_get.call_args[0][0]
            prefix = called_url.split("/")[-1]

            self.assertEqual(len(prefix), 5)


if __name__ == "__main__":
    unittest.main()
