import sys
from transformers import GPT2LMHeadModel, GPT2Tokenizer
from utils.progress_bar import print_progress_bar
from utils.encoding import decode_message, encode_message

def main():
    print("Loading GPT-2 model and tokenizer...")
    print_progress_bar(0, 100)

    tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
    model = GPT2LMHeadModel.from_pretrained("gpt2")

    print_progress_bar(100, 100)
    print("Model loaded successfully!")

    while True:
        prompt_input = input("You: ")

        if prompt_input.strip().lower() in ["exit", "quit"]:
            print(decode_message("R29vZGJ5ZSE="))  # Goodbye message
            break

        if not prompt_input.strip():
            continue

        inputs = tokenizer(prompt_input, return_tensors="pt")
        outputs = model.generate(
            **inputs,
            max_new_tokens=60,
            do_sample=True,
            temperature=0.8,
            top_k=50,
            pad_token_id=tokenizer.eos_token_id,
        )

        response_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
        print("AI: " + response_text + "\n")

if __name__ == "__main__":
    main()