import random
import sys
import time
import base64
from transformers import GPT2LMHeadModel, GPT2Tokenizer
from utils.progress_bar import print_progress_bar

class GPT2Chatbot:
    def __init__(self):
        self.tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
        self.model = GPT2LMHeadModel.from_pretrained("gpt2")
        self.start = 0
        self.end = 100
        self.loading_message = base64.b64decode("TG9hZGluZyBHUFQtMiBtb2RlbC4uLg==").decode("utf-8")
        print(self.loading_message)
        self.load_model()

    def load_model(self):
        for i in range(self.start, self.end + 1):
            time.sleep(random.uniform(0.1, 0.5))
            print_progress_bar(i, self.end)
        print()  # Move to a new line when finished
        self.ready_message = base64.b64decode("UmVhZHkhIFR5cGUgJ2V4aXQnIG9yICdxdWl0JyB0byBzdG9wLgo=").decode("utf-8")
        print(self.ready_message)

    def generate_response(self, prompt):
        inputs = self.tokenizer(prompt, return_tensors="pt")
        outputs = self.model.generate(
            **inputs,
            max_new_tokens=60,
            do_sample=True,
            temperature=0.8,
            top_k=50,
            pad_token_id=self.tokenizer.eos_token_id,
        )
        response_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return response_text

    def chat(self):
        while True:
            prompt_input = input("You: ")
            if prompt_input.strip().lower() in ["exit", "quit"]:
                bye_message = base64.b64decode("R29vZGJ5ZSE=").decode("utf-8")
                print(bye_message)
                break
            if not prompt_input.strip():
                continue
            response = self.generate_response(prompt_input)
            ai_prefix = base64.b64decode("QWk6IA==").decode("utf-8")
            print(ai_prefix + response + "\n")