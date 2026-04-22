import json

FILE = "history.json"

def save_weather(data):
    try:
        with open(FILE, "r") as f:
            history = json.load(f)
    except:
        history = []

    history.append(data)

    with open(FILE, "w") as f:
        json.dump(history, f, indent=4)