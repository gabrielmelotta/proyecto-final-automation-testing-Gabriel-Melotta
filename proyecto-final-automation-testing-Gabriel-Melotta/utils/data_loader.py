import csv
from pathlib import Path

def load_users_csv(path: str):
    users = []
    file_path = Path(path)
    with file_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            users.append(row)
    return users
