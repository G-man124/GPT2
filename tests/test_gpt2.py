import unittest
from src.gpt2 import load_model, generate_response

class TestGPT2(unittest.TestCase):

    def setUp(self):
        self.model = load_model()

    def test_model_loading(self):
        self.assertIsNotNone(self.model, "Model should be loaded successfully.")

    def test_generate_response(self):
        prompt = "Hello, how are you?"
        response = generate_response(self.model, prompt)
        self.assertIsInstance(response, str, "Response should be a string.")
        self.assertGreater(len(response), 0, "Response should not be empty.")

if __name__ == '__main__':
    unittest.main()