import unittest
import subprocess

class TestHello(unittest.TestCase):

    def test_hello_output(self):
        # Run hello.py and capture its output
        result = subprocess.run(['python', 'hello.py'], capture_output=True, text=True)
        # Assert that the output is "Hello, World!\n"
        self.assertEqual(result.stdout, "Hello, World!\n")

if __name__ == '__main__':
    unittest.main()
