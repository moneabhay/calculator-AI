import unittest

from app import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(3, 4), 7)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_multiply(self):
        self.assertEqual(multiply(3, 5), 15)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(1, 0)


    def test_cli_direct(self):
        # basic subprocess call to ensure CLI prints results
        import subprocess, sys
        result = subprocess.run([sys.executable, "app.py", "add", "2", "2"],
                                capture_output=True, text=True)
        self.assertEqual(result.stdout.strip(), "4.0")

    def test_cli_interactive(self):
        # simulate interactive input
        import subprocess, sys
        proc = subprocess.Popen([sys.executable, "app.py"],
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        out, _ = proc.communicate("add 1 1\nquit\n")
        self.assertIn("2.0", out)

    def test_web_app(self):
        # use Flask test client
        from app import create_app
        client = create_app().test_client()
        resp = client.post('/calculate', json={'operation': 'add', 'a': 2, 'b': 3})
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.get_json().get('result'), 5)


if __name__ == "__main__":
    unittest.main()
