def print_progress_bar(iteration, total, length=50):
    percent = (iteration / total) * 100
    filled_length = int(length * iteration // total)
    bar = "█" * filled_length + "-" * (length - filled_length)

    progress_str = f"\rStep {iteration}/{total} |{bar}| {percent:.2f}% Complete"
    print(progress_str, end="", flush=True)