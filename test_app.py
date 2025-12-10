import requests
import unittest
import time

time.sleep(1)
API_URL = "http://localhost:5000/health"

class TestApiHealth(unittest.TestCase):
    def test_health_endpoint_status(self):
        try:
            response = requests.get(API_URL, timeout=10)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()['status'], 'ok')
            print("Test passed: Health check successful.")
        except requests.exceptions.ConnectionError:
            self.fail(f"Test failed: Could not connect to API at {API_URL}")

if __name__ == '__main__':
    unittest.main()
