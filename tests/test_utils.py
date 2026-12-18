import unittest
from src.utils.progress_bar import print_progress_bar
from src.utils.encoding import encode_message, decode_message

class TestUtils(unittest.TestCase):

    def test_print_progress_bar(self):
        # Test the progress bar output for a specific iteration
        with self.assertLogs(level='INFO') as log:
            print_progress_bar(25, 100)
            self.assertIn("Step 25/100", log.output[0])

    def test_encode_message(self):
        # Test encoding a message
        original_message = "Hello, World!"
        encoded_message = encode_message(original_message)
        self.assertNotEqual(original_message, encoded_message)

    def test_decode_message(self):
        # Test decoding a message
        original_message = "Hello, World!"
        encoded_message = encode_message(original_message)
        decoded_message = decode_message(encoded_message)
        self.assertEqual(original_message, decoded_message)

if __name__ == '__main__':
    unittest.main()