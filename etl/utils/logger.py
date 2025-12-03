from datetime import datetime
from config import LOG_FILE

def log(message):
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    print(timestamp, message)

    with open(LOG_FILE, "a") as f:
        f.write(timestamp + " " + message + "\n")
