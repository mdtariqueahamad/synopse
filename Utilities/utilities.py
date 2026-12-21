import os

start_ansi = "\033[90m"
end_ansi = "\033[0m"

def log(text):
    if os.getenv("debug") == "True":
        print(f"    {start_ansi}{text}{end_ansi}")